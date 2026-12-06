"""مولّد تلقائياً — مكتبة igwn_auth_utils لـ APL.

مكتبة igwn_auth_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية igwn_auth_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IGWN_AUTH_UTILS_FUNCS = {
    "يجون_اوث_وتيلس_خطأ_يجون_اوث_خطأ": "igwn_auth_utils.error.IgwnAuthError",
    "يجون_اوث_وتيلس_ريكويستس_HTTP_سي_توكين_اوث": "igwn_auth_utils.requests.HTTPSciTokenAuth",
    "يجون_اوث_وتيلس_ريكويستس_HTTP_سي_توكين_اوث_جد_توكين": "igwn_auth_utils.requests.HTTPSciTokenAuth.find_token",
    "يجون_اوث_وتيلس_ريكويستس_ريكويست": "igwn_auth_utils.requests.request",
    "يجون_اوث_وتيلس_ريكويستس_سيسيون": "igwn_auth_utils.requests.Session",
    "يجون_اوث_وتيلس_ريكويستس_سيسيون_اوث_ميكسين": "igwn_auth_utils.requests.SessionAuthMixin",
    "يجون_اوث_وتيلس_ريكويستس_سيسيون_خطأ_ميكسين": "igwn_auth_utils.requests.SessionErrorMixin",
    "يجون_اوث_وتيلس_ريكويستس_سيسيون_ريكويست": "igwn_auth_utils.requests.Session.request",
    "يجون_اوث_وتيلس_سيتوكينس_افتراضي_بيرير_توكين_ملف": "igwn_auth_utils.scitokens.default_bearer_token_file",
    "يجون_اوث_وتيلس_سيتوكينس_تارجيت_اودينك": "igwn_auth_utils.scitokens.target_audience",
    "يجون_اوث_وتيلس_سيتوكينس_توكين_اوثوريزاتيون_هيدير": "igwn_auth_utils.scitokens.token_authorization_header",
    "يجون_اوث_وتيلس_سيتوكينس_جد_توكين": "igwn_auth_utils.scitokens.find_token",
    "يجون_اوث_وتيلس_سيتوكينس_جلب_سيتوكين": "igwn_auth_utils.scitokens.get_scitoken",
    "يجون_اوث_وتيلس_سيتوكينس_حمّل_توكين_ملف": "igwn_auth_utils.scitokens.load_token_file",
    "يجون_اوث_وتيلس_سيتوكينس_ديسيرياليز_توكين": "igwn_auth_utils.scitokens.deserialize_token",
    "يجون_اوث_وتيلس_سيتوكينس_هل_فاليد_توكين": "igwn_auth_utils.scitokens.is_valid_token",
    "يجون_اوث_وتيلس_سيتوكينس_ينفورسير": "igwn_auth_utils.scitokens.Enforcer",
    "يجون_اوث_وتيلس_كس_509_جد_كريدينتيالس": "igwn_auth_utils.x509.find_credentials",
    "يجون_اوث_وتيلس_كس_509_حمّل_كس_509_سيرتيفيكات_ملف": "igwn_auth_utils.x509.load_x509_certificate_file",
    "يجون_اوث_وتيلس_كس_509_فاليدات_سيرتيفيكات": "igwn_auth_utils.x509.validate_certificate",
    "يجون_اوث_وتيلس_كس_509_كس_509_ديبريكاتيون": "igwn_auth_utils.x509.x509_deprecation",
    "يجون_اوث_وتيلس_كس_509_هل_فاليد_سيرتيفيكات": "igwn_auth_utils.x509.is_valid_certificate",
    "يجون_اوث_وتيلس_كيربيروس_كينيت": "igwn_auth_utils.kerberos.kinit",
}

IGWN_AUTH_UTILS_CONSTS = {
    "يجون_اوث_وتيلس_سيتوكينس_نوافذ": "igwn_auth_utils.scitokens.WINDOWS",
    "يجون_اوث_وتيلس_كس_509_X509_ديبريكاتيون_دوكسترينج_وارنينج": "igwn_auth_utils.x509.X509_DEPRECATION_DOCSTRING_WARNING",
    "يجون_اوث_وتيلس_كس_509_X509_ديبريكاتيون_ميساج": "igwn_auth_utils.x509.X509_DEPRECATION_MESSAGE",
    "يجون_اوث_وتيلس_كيربيروس_BAD_كيتاب_بيرميسيونس": "igwn_auth_utils.kerberos.BAD_KEYTAB_PERMISSIONS",
}

IMPORT_MODULES = ['igwn_auth_utils', 'igwn_auth_utils.error', 'igwn_auth_utils.kerberos', 'igwn_auth_utils.requests', 'igwn_auth_utils.scitokens', 'igwn_auth_utils.x509']
IMPORT_CHECK = r"(?<![\w.])(?:igwn_auth_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IGWN_AUTH_UTILS_HELP = [
    "# igwn_auth_utils - مكتبة igwn_auth_utils للغة APL",
]

_IGWN_AUTH_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _igwn_auth_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IGWN_AUTH_UTILS_CONSTS:
        return IGWN_AUTH_UTILS_CONSTS[word]
    if word in IGWN_AUTH_UTILS_FUNCS:
        return IGWN_AUTH_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IGWN_AUTH_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IGWN_AUTH_UTILS_TOKEN.sub(_igwn_auth_utils_replace, text)
