# This file is placed in the Public Domain.


"show path to website"




from otpcr.defines import Mods
from otpcr.utility import a, e, j


def pth(msg):
    "create and show path to website."
    path = j(a(Mods.moddir("monitor")), "index.html")
    if e(path):
        msg.reply(f"file://{path}")
    else:
        msg.reply("no index.html")
