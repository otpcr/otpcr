# This file is placed in the Public Domain.


"non-blocking"


import time
import traceback
import _thread


from .objects import Methods
from .utility import Event, Log, Queue, RLock, Thread


logger = Log(__name__)


class Errors:

    "error management"

    block = Event()
    bork = False

    @classmethod
    def format(cls, exc):
        "format an exception."
        return traceback.format_exception(type(exc), exc, exc.__traceback__)

    @classmethod
    def throw(cls, exc):
        "log the exception and interrupt main loop."
        if cls.bork:
            cls.block.set()
            logger.exception(exc)
            _thread.interrupt_main()
        else:
            raise exc from exc


class Task(Thread):

    "unit of work"

    lock = RLock()

    def __init__(self, func, *args, **kwargs):
        super().__init__(
            None,
            self.run,
            None,
            (),
            daemon=kwargs.get("daemon",True)
        )
        self.name = kwargs.get("name", Methods.getname(func))
        self.queue = Queue()
        self.result = None
        self.sleep = 0.0
        self.starttime = time.time()
        self.state = {}
        self.queue.put((func, args))

    def __iter__(self):
        return self

    def __next__(self):
        yield from dir(self)

    def join(self, timeout=None):
        "join thread and return result."
        try:
            super().join(timeout or None)
            return self.result
        except Exception as ex:
            Errors.throw(ex)

    def run(self):
        "run function."
        func, args = self.queue.get()
        if Errors.block.is_set():
            return
        try:
            self.result = func(*args)
        except Exception as ex:
            try:
                args[0].ready()
            except (IndexError, AttributeError):
                pass
            Errors.throw(ex)


class Threads:

    "start a task"

    lock = RLock()

    @classmethod
    def start(cls, func, *args, **kwargs):
        "start a new thread running function with arguments."
        with cls.lock:
            while True:
                try:
                    task = Task(func, *args, **kwargs)
                    task.start()
                    return task
                except RuntimeError:
                    time.sleep(0.1)


def __dir__():
    return (
        'Errors',
        'Task',
        'Threads'
    )
