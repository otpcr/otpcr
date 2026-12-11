# This file is placed in the Public Domain.


"show version"


from otpcr.defines import MD5, Main


def ver(msg):
    "show verson."
    msg.reply(f"{Main.name.upper()} {MD5.core()}")
