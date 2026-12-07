"""مولّد تلقائياً — مكتبة sqlalchemy_citext لـ APL.

مكتبة citext للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية citext، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_CITEXT_FUNCS = {
    "سيتيكست_CI_نص": "citext.CIText",
    "سيتيكست_CI_نص_بيند_بروسيسور": "citext.CIText.bind_processor",
    "سيتيكست_CI_نص_جلب_كول_سبيك": "citext.CIText.get_col_spec",
    "سيتيكست_CI_نص_ليتيرال_بروسيسور": "citext.CIText.literal_processor",
    "سيتيكست_CI_نص_نتيجة_بروسيسور": "citext.CIText.result_processor",
    "سيتيكست_ريجيستير_سيتيكست_اري": "citext.register_citext_array",
}

SQLALCHEMY_CITEXT_CONSTS = {
}

IMPORT_MODULES = ['citext']
IMPORT_CHECK = r"(?<![\w.])(?:citext)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_CITEXT_HELP = [
    "# sqlalchemy_citext - مكتبة citext للغة APL",
]

_SQLALCHEMY_CITEXT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_citext_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_CITEXT_CONSTS:
        return SQLALCHEMY_CITEXT_CONSTS[word]
    if word in SQLALCHEMY_CITEXT_FUNCS:
        return SQLALCHEMY_CITEXT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_CITEXT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_CITEXT_TOKEN.sub(_sqlalchemy_citext_replace, text)
