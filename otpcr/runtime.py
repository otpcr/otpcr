# This file is placed in the Public Domain.


"runtime"


import os
import sys
import time


from argparse import SUPPRESS, ArgumentParser, RawTextHelpFormatter


from .defines import Boot, Client, Command, Commands, Main, MD5
from .defines import Methods, Mods, Workdir


class Arguments:

    "comamnd line arguments"

    @classmethod
    def getargs(cls):
        "parse commandline arguments."
        Main.name = Main.name or Methods.pkgname(Main)
        theparser = cls.getparser()
        group = theparser.add_mutually_exclusive_group()
        group.add_argument("-c", "--console", action="store_true", help="start a console.")
        group.add_argument("-d", "--daemon", action="store_true", help="run as background daemon.")
        group.add_argument("-s", "--service", action="store_true", help="run as service.")
        parser = theparser.add_argument_group()
        parser.add_argument("-a", "--all", action="store_true", help="load all modules.")
        parser.add_argument("-l", "--level", default="info", help='set loglevel.', metavar="level")
        parser.add_argument("-v", "--verbose", action='store_true', help='enable verbose.')
        parser.add_argument("-w", "--wait", action='store_true', help='wait for services to start.')
        optionparser = theparser.add_argument_group()
        optionparser.add_argument("-m", "--mods", default="", help='modules to load.', metavar="m1,m2")
        optionparser.add_argument("-p", "--path", default='', help='path to modules directory.', metavar="path")
        optparser = theparser.add_argument_group()
        optparser.add_argument("--admin", action="store_true", help="enable admin mode.")
        optparser.add_argument("--bork", action="store_true", help=SUPPRESS)
        optparser.add_argument("--channel", default="", help=SUPPRESS)
        optparser.add_argument("--nochdir", action="store_true", help=SUPPRESS)
        optparser.add_argument("--scanner", action="store_true", help="do full modules scan on boot.")
        optparser.add_argument("--wdr", default="", help="set modules directory.")
        args, arguments = theparser.parse_known_args()
        Methods.update(Main, vars(args))
        Main.otxt = " ".join(arguments)

    @classmethod
    def getparser(cls):
        "create parser."
        return ArgumentParser(
            prog=Main.name,
            description=f'{Main.name.upper()}',
            epilog='use "%(prog)s cmd" for a list of commands.',
            formatter_class=RawTextHelpFormatter,
            usage="%(prog)s [options] [cmd] [key=val] [key==val] [key-=val] [arguments]"
        )


class Cmd:

    "basic commands"

    @staticmethod
    def cmd(msg):
        "show commands."
        check = len(Commands.cmds) > len(Commands.names)
        msg.reply(",".join(sorted((check and Commands.cmds) or Commands.names)))

    @staticmethod
    def ver(msg):
        "show verson."
        msg.reply(f"{Main.name.upper()} {MD5.coremd5}")


class Daemon:

    "detach from console"

    @classmethod
    def daemon(cls):
        "run in the background."
        pid = os.fork()
        if pid != 0:
            os._exit(0)
        os.setsid()
        pid2 = os.fork()
        if pid2 != 0:
            os._exit(0)
        if not Main.verbose:
            cls.null(sys.stdin)
            cls.null(sys.stdout)
            cls.null(sys.stderr)
        os.umask(0o077)
        if not Main.nochdir:
            os.chdir("/")
        os.nice(10)

    @classmethod
    def null(cls, iostream):
        "route to /dev/null."
        with open('/dev/null', 'r', encoding="utf-8") as sis:
            os.dup2(sis.fileno(), iostream.fileno())

    @classmethod
    def pid(cls):
        "return pid path."
        return Workdir.pid(Main.name)

    @classmethod
    def privileges(cls):
        "drop privileges."
        import getpass
        import pwd
        pwnam2 = pwd.getpwnam(getpass.getuser())
        os.setgid(pwnam2.pw_gid)
        os.setuid(pwnam2.pw_uid)


class Kernel(Boot, Daemon):

    "init/shutdown"

    @classmethod
    def banner(cls, force=True):
        "hello."
        if not force and not Main.verbose:
            return
        tmr = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        print(f"{Main.name.upper()} {MD5.coremd5} {tmr} {Main.level.upper() or 'INFO'} {Methods.uppers(Main)}")
        sys.stdout.flush()

    @classmethod
    def boot(cls, **kwargs):
        "start the kernel."
        if kwargs:
            Methods.update(Main, kwargs)
        if Main.readline:
            import readline
            readline.redisplay()
        if Main.admin:
            Mods.dir("minimal", Mods.moddir("minimal"))
        cls.configure()
        if Main.verbose:
            cls.banner()
        if Main.all:
            Main.mods = ",".join(Mods.list())
        cls.table()
        Commands.table()
        Mods.table()
        if Main.scanner:
            Commands.scanner()
        Commands.add(Cmd.cmd)

    @classmethod
    def command(cls, text):
        "run text as a command."
        for txt in Commands.cmd(text):
            print(txt)

    @classmethod
    def create(cls, clz, **kwargs):
        "create a class"
        obj = clz()
        if kwargs:
            Methods.update(obj, kwargs)
        obj.start()
        return obj

    @classmethod
    def wrap(cls, func, *args, dofinal=None):
        "restore console."
        import termios
        try:
            old = termios.tcgetattr(sys.stdin.fileno())
        except termios.error:
            old = None
        try:
            cls.wrapped(func, *args)
        except (KeyboardInterrupt, EOFError):
            pass
        if old and old[0]:
            termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, old)
        if dofinal:
            dofinal()


class Console(Client):

    "prompt"

    def __init__(self):
        super().__init__()
        self.register("command", Commands.command)
        self.silent = True

    def handle(self, msg):
        "wait for result."
        super().handle(msg)
        msg.wait()

    def poll(self):
        "return msg."
        msg = Command()
        msg.text = input("> ")
        self.put(msg)
        return msg

    def raw(self, text):
        "write to console."
        print(text.encode('utf-8', 'replace').decode("utf-8"))
        sys.stdout.flush()


class Scripts:

    "actual runtime"

    @staticmethod
    def background():
        "background script."
        Kernel.boot(all=True)
        Kernel.daemon()
        Kernel.privileges()
        Kernel.pid()
        Kernel.init()
        Kernel.forever()

    @staticmethod
    def console():
        "console script."
        Kernel.boot(readline=True)
        Kernel.init()
        Kernel.create(Console)
        Kernel.forever()

    @staticmethod
    def control():
        "cli script."
        Kernel.boot()
        Kernel.command(Main.otxt)

    @staticmethod
    def service():
        "service script."
        Kernel.boot(all=True)
        Kernel.privileges()
        Kernel.pid()
        Kernel.banner()
        Kernel.init()
        Kernel.forever()


def main():
    "dispatch to runtime."
    Arguments.getargs()
    if Main.console:
        Kernel.wrap(Scripts.console)
    elif Main.service:
        Kernel.wrap(Scripts.service)
    elif Main.daemon:
        Kernel.wrap(Scripts.background)
    else:
        Kernel.wrap(Scripts.control)


# if __name__ == "__main__":
#     main()
