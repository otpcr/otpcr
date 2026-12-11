# This file is placed in the Public Domain.


"find objects."


import time


from otpcr.defines import Dicts, Locater, Parser, Time, Workdir


def fnd(msg):
    "find objects."
    Parser.parse(msg)
    if not msg.rest:
        res = sorted([x.split('.')[-1].lower() for x in Workdir.kinds()])
        if res:
            msg.reply(",".join(res))
        else:
            msg.reply("no data.")
        return
    otype = msg.args[0]
    nmr = 0
    for fnm, dct in sorted(
        Locater.find(otype, msg.gets),
        key=lambda x: Locater.fntime(x[0])
    ):
        diff = time.time()-Locater.fntime(fnm)
        msg.reply(f"{nmr} {Dicts.fmt(dct)} {Time.elapsed(diff)}")
        nmr += 1
    if not nmr:
        msg.reply("no result")
