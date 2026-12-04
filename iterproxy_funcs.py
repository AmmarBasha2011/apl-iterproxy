"""مولّد تلقائياً — مكتبة iterproxy لـ APL.

مكتبة iterproxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iterproxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ITERPROXY_FUNCS = {
    "يتيربروكسي_يتيربروكسي_اند": "iterproxy.iterproxy.and_",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي": "iterproxy.iterproxy.IterProxy",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_تكرار_تشونكس": "iterproxy.iterproxy.IterProxy.iter_chunks",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_سكيب": "iterproxy.iterproxy.IterProxy.skip",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_صفّي": "iterproxy.iterproxy.IterProxy.filter",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_كثير": "iterproxy.iterproxy.IterProxy.many",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_كل": "iterproxy.iterproxy.IterProxy.all",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_واحد": "iterproxy.iterproxy.IterProxy.one",
    "يتيربروكسي_يتيربروكسي_تكرار_بروكسي_واحد_ور_لاشيء": "iterproxy.iterproxy.IterProxy.one_or_none",
    "يتيربروكسي_يتيربروكسي_نوت": "iterproxy.iterproxy.not_",
    "يتيربروكسي_يتيربروكسي_ور": "iterproxy.iterproxy.or_",
}

ITERPROXY_CONSTS = {
}

IMPORT_MODULES = ['iterproxy', 'iterproxy.iterproxy']
IMPORT_CHECK = r"(?<![\w.])(?:iterproxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ITERPROXY_HELP = [
    "# iterproxy - مكتبة iterproxy للغة APL",
]

_ITERPROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iterproxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ITERPROXY_CONSTS:
        return ITERPROXY_CONSTS[word]
    if word in ITERPROXY_FUNCS:
        return ITERPROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ITERPROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ITERPROXY_TOKEN.sub(_iterproxy_replace, text)
