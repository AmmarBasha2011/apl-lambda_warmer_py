"""مولّد تلقائياً — مكتبة lambda_warmer_py لـ APL.

مكتبة lambdawarmer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lambdawarmer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAMBDA_WARMER_PY_FUNCS = {
    "لامبداوارمير_سجل_كورينت_حالة": "lambdawarmer.log_current_state",
    "لامبداوارمير_فاكيس_جلب_كلينت": "lambdawarmer.fakes.get_client",
    "لامبداوارمير_فاكيس_جلب_كونتيكست": "lambdawarmer.fakes.get_context",
    "لامبداوارمير_فاكيس_فاك_كلاودواتش_كلينت": "lambdawarmer.fakes.FakeCloudwatchClient",
    "لامبداوارمير_فاكيس_فاك_كلاودواتش_كلينت_بوت_متري_بيانات": "lambdawarmer.fakes.FakeCloudwatchClient.put_metric_data",
    "لامبداوارمير_فاكيس_فاك_لامبدا_كلينت": "lambdawarmer.fakes.FakeLambdaClient",
    "لامبداوارمير_فاكيس_فاك_لامبدا_كلينت_ينفوك": "lambdawarmer.fakes.FakeLambdaClient.invoke",
    "لامبداوارمير_فاكيس_فاك_لوجير": "lambdawarmer.fakes.FakeLogger",
    "لامبداوارمير_فاكيس_فاك_لوجير_معلومات": "lambdawarmer.fakes.FakeLogger.info",
    "لامبداوارمير_وارمير": "lambdawarmer.warmer",
    "لامبداوارمير_وارمير_فان_اوت": "lambdawarmer.warmer_fan_out",
}

LAMBDA_WARMER_PY_CONSTS = {
}

IMPORT_MODULES = ['lambdawarmer', 'lambdawarmer.fakes']
IMPORT_CHECK = r"(?<![\w.])(?:lambdawarmer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAMBDA_WARMER_PY_HELP = [
    "# lambda_warmer_py - مكتبة lambdawarmer للغة APL",
]

_LAMBDA_WARMER_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lambda_warmer_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAMBDA_WARMER_PY_CONSTS:
        return LAMBDA_WARMER_PY_CONSTS[word]
    if word in LAMBDA_WARMER_PY_FUNCS:
        return LAMBDA_WARMER_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAMBDA_WARMER_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAMBDA_WARMER_PY_TOKEN.sub(_lambda_warmer_py_replace, text)
