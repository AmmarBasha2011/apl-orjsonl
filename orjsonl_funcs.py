"""مولّد تلقائياً — مكتبة orjsonl لـ APL.

مكتبة orjsonl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية orjsonl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ORJSONL_FUNCS = {
    "ورجسونل_ورجسونل_ألحق": "orjsonl.orjsonl.append",
    "ورجسونل_ورجسونل_تدفق": "orjsonl.orjsonl.stream",
    "ورجسونل_ورجسونل_حمّل": "orjsonl.orjsonl.load",
    "ورجسونل_ورجسونل_ساف": "orjsonl.orjsonl.save",
    "ورجسونل_ورجسونل_مدّد": "orjsonl.orjsonl.extend",
}

ORJSONL_CONSTS = {
}

IMPORT_MODULES = ['orjsonl', 'orjsonl.orjsonl']
IMPORT_CHECK = r"(?<![\w.])(?:orjsonl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ORJSONL_HELP = [
    "# orjsonl - مكتبة orjsonl للغة APL",
]

_ORJSONL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _orjsonl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ORJSONL_CONSTS:
        return ORJSONL_CONSTS[word]
    if word in ORJSONL_FUNCS:
        return ORJSONL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ORJSONL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ORJSONL_TOKEN.sub(_orjsonl_replace, text)
