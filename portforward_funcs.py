"""مولّد تلقائياً — مكتبة portforward لـ APL.

مكتبة portforward للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية portforward، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PORTFORWARD_FUNCS = {
    "بورتفوروارد_اسينك_بورت_فورواردير": "portforward.AsyncPortForwarder",
    "بورتفوروارد_اسينك_بورت_فورواردير_إيقاف": "portforward.AsyncPortForwarder.stop",
    "بورتفوروارد_اسينك_بورت_فورواردير_فوروارد": "portforward.AsyncPortForwarder.forward",
    "بورتفوروارد_اسينك_بورت_فورواردير_هل_ستوبيد": "portforward.AsyncPortForwarder.is_stopped",
    "بورتفوروارد_بورت_فورواردير": "portforward.PortForwarder",
    "بورتفوروارد_بورت_فورواردير_إيقاف": "portforward.PortForwarder.stop",
    "بورتفوروارد_بورت_فورواردير_فوروارد": "portforward.PortForwarder.forward",
    "بورتفوروارد_بورتفوروارد_خطأ": "portforward.PortforwardError",
    "بورتفوروارد_سجل_ليفيل": "portforward.LogLevel",
    "بورتفوروارد_فوروارد": "portforward.forward",
}

PORTFORWARD_CONSTS = {
}

IMPORT_MODULES = ['portforward']
IMPORT_CHECK = r"(?<![\w.])(?:portforward)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PORTFORWARD_HELP = [
    "# portforward - مكتبة portforward للغة APL",
]

_PORTFORWARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _portforward_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PORTFORWARD_CONSTS:
        return PORTFORWARD_CONSTS[word]
    if word in PORTFORWARD_FUNCS:
        return PORTFORWARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PORTFORWARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PORTFORWARD_TOKEN.sub(_portforward_replace, text)
