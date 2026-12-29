"""مولّد تلقائياً — مكتبة demus_dl لـ APL.

مكتبة demus_dl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية demus_dl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DEMUS_DL_FUNCS = {
    "مكتبة_ارتورك_دونلود_ارتورك": "demus_dl.artwork.download_artwork",
    "مكتبة_ارتورك_يمبيد_ثومبنيل": "demus_dl.artwork.embed_thumbnail",
    "مكتبة_بليليست_حمّل_بليليست": "demus_dl.playlist.load_playlist",
    "مكتبة_دونلودير_دونلود_بليليست": "demus_dl.downloader.download_playlist",
    "مكتبة_دونلودير_دونلود_سونج": "demus_dl.downloader.download_song",
    "مكتبة_كلي_مين": "demus_dl.cli.main",
}

DEMUS_DL_CONSTS = {
}

IMPORT_MODULES = ['demus_dl', 'demus_dl.artwork', 'demus_dl.cli', 'demus_dl.downloader', 'demus_dl.playlist']
IMPORT_CHECK = r"(?<![\w.])(?:demus_dl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DEMUS_DL_HELP = [
    "# demus_dl - مكتبة demus_dl للغة APL",
]

_DEMUS_DL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _demus_dl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DEMUS_DL_CONSTS:
        return DEMUS_DL_CONSTS[word]
    if word in DEMUS_DL_FUNCS:
        return DEMUS_DL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DEMUS_DL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DEMUS_DL_TOKEN.sub(_demus_dl_replace, text)
