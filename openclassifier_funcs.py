"""مولّد تلقائياً — مكتبة openclassifier لـ APL.

مكتبة openclassifier للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openclassifier، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENCLASSIFIER_FUNCS = {
    "وبينكلاسيفير_أنواع_API_خطأ": "openclassifier.types.APIError",
    "وبينكلاسيفير_أنواع_PDF_أساس_64_ينبوت": "openclassifier.types.PDFBase64Input",
    "وبينكلاسيفير_أنواع_PDF_باج_نتيجة": "openclassifier.types.PDFPageResult",
    "وبينكلاسيفير_أنواع_PDF_كلاسيفي_بارامس": "openclassifier.types.PDFClassifyParams",
    "وبينكلاسيفير_أنواع_PDF_كلاسيفي_ريسبونس": "openclassifier.types.PDFClassifyResponse",
    "وبينكلاسيفير_أنواع_باج_مدى": "openclassifier.types.PageRange",
    "وبينكلاسيفير_أنواع_بدفورل_ينبوت": "openclassifier.types.PDFURLInput",
    "وبينكلاسيفير_أنواع_خطأ_ريسبونس": "openclassifier.types.ErrorResponse",
    "وبينكلاسيفير_أنواع_دوكومينت_لابيل_نتيجة": "openclassifier.types.DocumentLabelResult",
    "وبينكلاسيفير_أنواع_سينجل_لابيل_نتيجة": "openclassifier.types.SingleLabelResult",
    "وبينكلاسيفير_أنواع_مولتي_لابيل_نتيجة": "openclassifier.types.MultiLabelResult",
    "وبينكلاسيفير_أنواع_نص_كلاسيفي_بارامس": "openclassifier.types.TextClassifyParams",
    "وبينكلاسيفير_أنواع_نص_كلاسيفي_ريسبونس": "openclassifier.types.TextClassifyResponse",
    "وبينكلاسيفير_أنواع_يماج_URL_ينبوت": "openclassifier.types.ImageURLInput",
    "وبينكلاسيفير_أنواع_يماج_أساس_64_ينبوت": "openclassifier.types.ImageBase64Input",
    "وبينكلاسيفير_أنواع_يماج_كلاسيفي_بارامس": "openclassifier.types.ImageClassifyParams",
    "وبينكلاسيفير_أنواع_يماج_كلاسيفي_ريسبونس": "openclassifier.types.ImageClassifyResponse",
    "وبينكلاسيفير_أنواع_يماج_كلاسيفي_نتيجة": "openclassifier.types.ImageClassifyResult",
    "وبينكلاسيفير_كلاسيفي_كلاسيفي": "openclassifier.classify.Classify",
    "وبينكلاسيفير_كلاسيفي_كلاسيفي_بدف": "openclassifier.classify.Classify.pdf",
    "وبينكلاسيفير_كلاسيفي_كلاسيفي_نص": "openclassifier.classify.Classify.text",
    "وبينكلاسيفير_كلاسيفي_كلاسيفي_يماج": "openclassifier.classify.Classify.image",
    "وبينكلاسيفير_كلينت_افتح_كلاسيفير": "openclassifier.client.OpenClassifier",
    "وبينكلاسيفير_كلينت_افتح_كلاسيفير_أغلق": "openclassifier.client.OpenClassifier.close",
    "وبينكلاسيفير_يكسيبتيونس_API_خطأ": "openclassifier.exceptions.APIError",
    "وبينكلاسيفير_يكسيبتيونس_افتح_كلاسيفير_خطأ": "openclassifier.exceptions.OpenClassifierError",
    "وبينكلاسيفير_يكسيبتيونس_اوثينتيكاتيون_خطأ": "openclassifier.exceptions.AuthenticationError",
    "وبينكلاسيفير_يكسيبتيونس_ريس_فور_خطأ": "openclassifier.exceptions.raise_for_error",
    "وبينكلاسيفير_يكسيبتيونس_كلاسيفيكاتيون_خطأ": "openclassifier.exceptions.ClassificationError",
    "وبينكلاسيفير_يكسيبتيونس_كونيكتيون_خطأ": "openclassifier.exceptions.ConnectionError",
    "وبينكلاسيفير_يكسيبتيونس_معدل_حد_خطأ": "openclassifier.exceptions.RateLimitError",
    "وبينكلاسيفير_يكسيبتيونس_مهلة_خطأ": "openclassifier.exceptions.TimeoutError",
    "وبينكلاسيفير_يكسيبتيونس_ينسوفيسينت_بالانك_خطأ": "openclassifier.exceptions.InsufficientBalanceError",
    "وبينكلاسيفير_يكسيبتيونس_ينفاليد_ريكويست_خطأ": "openclassifier.exceptions.InvalidRequestError",
}

OPENCLASSIFIER_CONSTS = {
    "وبينكلاسيفير_كلاسيفي_TYPE_تشيكينج": "openclassifier.classify.TYPE_CHECKING",
}

IMPORT_MODULES = ['openclassifier', 'openclassifier.classify', 'openclassifier.client', 'openclassifier.exceptions', 'openclassifier.types']
IMPORT_CHECK = r"(?<![\w.])(?:openclassifier)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENCLASSIFIER_HELP = [
    "# openclassifier - مكتبة openclassifier للغة APL",
]

_OPENCLASSIFIER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openclassifier_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENCLASSIFIER_CONSTS:
        return OPENCLASSIFIER_CONSTS[word]
    if word in OPENCLASSIFIER_FUNCS:
        return OPENCLASSIFIER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENCLASSIFIER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENCLASSIFIER_TOKEN.sub(_openclassifier_replace, text)
