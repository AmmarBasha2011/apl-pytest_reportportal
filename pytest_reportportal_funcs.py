"""مولّد تلقائياً — مكتبة pytest_reportportal لـ APL.

مكتبة pytest_reportportal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_reportportal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_REPORTPORTAL_FUNCS = {
    "مكتبة_رب_تسجيل_باتشينج_ثريد_كلاس": "pytest_reportportal.rp_logging.patching_thread_class",
    "مكتبة_رب_تسجيل_باتشينج_لوجير_كلاس": "pytest_reportportal.rp_logging.patching_logger_class",
    "مكتبة_رب_تسجيل_هل_ابي_وركير": "pytest_reportportal.rp_logging.is_api_worker",
    "مكتبة_يرورس_بيتيست_وارنينج": "pytest_reportportal.errors.PytestWarning",
}

PYTEST_REPORTPORTAL_CONSTS = {
    "مكتبة_لاونتش_WAIT_مهلة": "pytest_reportportal.LAUNCH_WAIT_TIMEOUT",
}

IMPORT_MODULES = ['pytest_reportportal', 'pytest_reportportal.errors', 'pytest_reportportal.rp_logging']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_reportportal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_REPORTPORTAL_HELP = [
    "# pytest_reportportal - مكتبة pytest_reportportal للغة APL",
]

_PYTEST_REPORTPORTAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_reportportal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_REPORTPORTAL_CONSTS:
        return PYTEST_REPORTPORTAL_CONSTS[word]
    if word in PYTEST_REPORTPORTAL_FUNCS:
        return PYTEST_REPORTPORTAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_REPORTPORTAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_REPORTPORTAL_TOKEN.sub(_pytest_reportportal_replace, text)
