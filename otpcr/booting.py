# This file is placed in the Public Domain.


"in the beginning"


import threading
import time
import _thread


from .brokers import Broker
from .configs import Main
from .display import Client
from .package import Mods
from .persist import Workdir
from .threads import Errors, Threads
from .utility import MD5, Event, Log, Logging, Utils


logger = Log(__name__)


class Boot:

    "at startup"

    running = Event()
    stopped = Event()
    core = {}

    @classmethod
    def configure(cls):
        "setup basic variables."
        Logging.configure()
        Workdir.configure()
        Mods.configure()
        MD5.core()
        Errors.bork = Main.bork

    @classmethod
    def forever(cls):
        "run forever until ctrl-c."
        cls.running.set()
        while cls.running.is_set():
            try:
                time.sleep(0.1)
            except (KeyboardInterrupt, EOFError):
                break
        cls.stopped.set()

    @classmethod
    def init(cls):
        "call init of modules that have an init function."
        thrs = []
        for name in Utils.spl(Main.mods):
            mod = Mods.get(name)
            if not mod or "init" not in dir(mod):
                continue
            thrs.append(Threads.start(mod.init, name=f"init {name}"))
        if Main.wait:
            for thr in thrs:
                thr.join()
        return thrs

    @classmethod
    def shutdown(cls):
        "call stop on clients."
        logger.info("shutdown")
        for client in Broker.objs("wait"):
            logger.debug("wait %s", client)
            try:
                client.wait()
            except (KeyboardInterrupt, EOFError):
                pass
        time.sleep(0.01)
        for client in Broker.objs("stop"):
            logger.debug("stop %s", client)
            try:
                client.stop()
            except (KeyboardInterrupt, EOFError):
                pass
        time.sleep(0.01)
        if Main.wait:
            while True:
                if len(threading.enumerate()) <= 1:
                    break
                time.sleep(0.01)
        cls.stopped.set()

    @classmethod
    def table(cls):
        "read table,"
        try:
            from .statics import CORE
            cls.core.update(CORE)
        except (ImportError, SyntaxError, ValueError):
            pass
        if cls.core:
            MD5.check(cls.core)

    @classmethod
    def wrapped(cls, func, *args):
        "wrap function in a try/except, silence ctrl-c/ctrl-d."
        try:
            func(*args)
        except (KeyboardInterrupt, EOFError):
            Client.block.set()
            _thread.interrupt_main()


def __dir__():
    return (
        'Boot',
    )
