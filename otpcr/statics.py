# This file is placed in the Public Domain.


"tables"


CORE = {
    "booting": "78a1471a755b3f3eccbc6dbed22fa3cf",
    "brokers": "ef820d77aaf883160c4da671312488c6",
    "command": "eb8ec6dac9bca77b912aad8b785ee0c3",
    "configs": "cd319642c4cc5771a3645c75c3240181",
    "defines": "76579b90ca82f4f5bd9a9c6f55c09491",
    "display": "f004cbeea76e35189c8bf96cad125da4",
    "encoder": "51af17efa43d131b6726426c32c7e124",
    "handler": "0ee7651225deb149cb16bbe16ec429ad",
    "message": "9b6bb956dc3180e4a6a126644fcfdf38",
    "objects": "6aa1f8df47735556a42a9a206f5118c1",
    "package": "1d117074c8f3c551fba6ee01d0e666c5",
    "parsers": "e0a22bc9e56c75f3330e89b1b742bdf1",
    "persist": "146b5383ebd5dc20d12c29dfa06e8e86",
    "repeats": "ef7553f20b0c6eeda90c9927792e7e21",
    "runtime": "42b9eeebb68d8b9826fb22e5aec4f37f",
    "threads": "f4f0168ee6e98e558babc15208c35d58",
    "utility": "dbadee4f089fa6edba3999a455317492"
}


MODULES = {
    "adm": "4150ec11943ceb2d75750dea04a351d5",
    "cfg": "6051bd20684f1e0f938b6c4caf595305",
    "eml": "8f8ad115a092f2e171160e0db177fbb7",
    "fie": "e0948c44074b267584648686af9f1608",
    "flt": "8340e338a341ed063efdea52be71249b",
    "fnd": "ed93a267de0be9eae21e201d32d36939",
    "hlp": "72fd7db51941841409e6f28ec729c4e6",
    "irc": "0853d11fbc43a212884b46c294c37a05",
    "log": "34a8062830b861d08ed48442dc2a177b",
    "man": "3db94f5a1876aa097c7bb245715cbb48",
    "mdl": "f96e10401f47c62341fad1897f20365a",
    "pro": "cf48b541badfd6521bf53672a2133f7f",
    "pth": "78e2710799a892b58a31f12ef8333b9a",
    "req": "619556083bb7657227ee0f9a96b62588",
    "rss": "0ecc01f80959983bd0848eaf5d9fb308",
    "sil": "66689a85cb936317ee15a893921b8e29",
    "slg": "a3fa59a370d28f5cca787e2fba6032f3",
    "tdo": "ced5063567ac4cf9a9872cdd3fc40861",
    "thr": "f27fa7b8a94ce8cef7a4258c8b4b63de",
    "tmr": "078932ed31f6e6503f834b5a89b697fc",
    "udp": "b953beadf04641188f61d6c8e01e024a",
    "upt": "ed5cf411d891a0cc8588ec13f9980606",
    "ver": "00e7d0a15f9162be14da75ae42fdb6d9",
    "wsd": "179d3a55d46166db91f2b2ff807aca85"
}


NAMES = {
    "atr": "rss",
    "cfg": "cfg",
    "dis": "mdl",
    "dne": "tdo",
    "dpl": "rss",
    "eml": "eml",
    "exp": "rss",
    "fie": "fie",
    "flt": "flt",
    "fnd": "fnd",
    "hlp": "hlp",
    "imp": "rss",
    "log": "log",
    "lou": "sil",
    "man": "man",
    "mbx": "eml",
    "nme": "rss",
    "now": "mdl",
    "pro": "pro",
    "pth": "pth",
    "pwd": "irc",
    "rem": "rss",
    "req": "req",
    "res": "rss",
    "rss": "rss",
    "sil": "sil",
    "slg": "slg",
    "srv": "adm",
    "syn": "rss",
    "tbl": "adm",
    "tdo": "tdo",
    "thr": "thr",
    "tmr": "tmr",
    "udp": "udp",
    "upt": "upt",
    "ver": "ver",
    "wsd": "wsd"
}


def __dir__():
    return (
        'CORE',
        'MODULES',
        'NAMES'
    )
