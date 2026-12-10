"""مولّد تلقائياً — مكتبة msal_extensions لـ APL.

مكتبة msal_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية msal_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MSAL_EXTENSIONS_FUNCS = {
    "مسال_يكستينسيونس_بيرسيستينك_أساس_بيرسيستينك": "msal_extensions.persistence.BasePersistence",
    "مسال_يكستينسيونس_بيرسيستينك_أساس_بيرسيستينك_جلب_لوكاتيون": "msal_extensions.persistence.BasePersistence.get_location",
    "مسال_يكستينسيونس_بيرسيستينك_أساس_بيرسيستينك_حمّل": "msal_extensions.persistence.BasePersistence.load",
    "مسال_يكستينسيونس_بيرسيستينك_أساس_بيرسيستينك_ساف": "msal_extensions.persistence.BasePersistence.save",
    "مسال_يكستينسيونس_بيرسيستينك_أساس_بيرسيستينك_وقت_آخر_موديفيد": "msal_extensions.persistence.BasePersistence.time_last_modified",
    "مسال_يكستينسيونس_بيرسيستينك_بويلد_ينكريبتيد_بيرسيستينك": "msal_extensions.persistence.build_encrypted_persistence",
    "مسال_يكستينسيونس_بيرسيستينك_بيرسيستينك_خطأ": "msal_extensions.persistence.PersistenceError",
    "مسال_يكستينسيونس_بيرسيستينك_بيرسيستينك_ديكريبتيون_خطأ": "msal_extensions.persistence.PersistenceDecryptionError",
    "مسال_يكستينسيونس_بيرسيستينك_بيرسيستينك_نوت_فاوند": "msal_extensions.persistence.PersistenceNotFound",
    "مسال_يكستينسيونس_بيرسيستينك_بيرسيستينك_ينكريبتيون_خطأ": "msal_extensions.persistence.PersistenceEncryptionError",
    "مسال_يكستينسيونس_بيرسيستينك_كيتشين_بيرسيستينك": "msal_extensions.persistence.KeychainPersistence",
    "مسال_يكستينسيونس_بيرسيستينك_كيتشين_بيرسيستينك_جلب_لوكاتيون": "msal_extensions.persistence.KeychainPersistence.get_location",
    "مسال_يكستينسيونس_بيرسيستينك_كيتشين_بيرسيستينك_حمّل": "msal_extensions.persistence.KeychainPersistence.load",
    "مسال_يكستينسيونس_بيرسيستينك_كيتشين_بيرسيستينك_ساف": "msal_extensions.persistence.KeychainPersistence.save",
    "مسال_يكستينسيونس_بيرسيستينك_كيتشين_بيرسيستينك_وقت_آخر_موديفيد": "msal_extensions.persistence.KeychainPersistence.time_last_modified",
    "مسال_يكستينسيونس_بيرسيستينك_ليبسيكريت_بيرسيستينك": "msal_extensions.persistence.LibsecretPersistence",
    "مسال_يكستينسيونس_بيرسيستينك_ليبسيكريت_بيرسيستينك_جلب_لوكاتيون": "msal_extensions.persistence.LibsecretPersistence.get_location",
    "مسال_يكستينسيونس_بيرسيستينك_ليبسيكريت_بيرسيستينك_حمّل": "msal_extensions.persistence.LibsecretPersistence.load",
    "مسال_يكستينسيونس_بيرسيستينك_ليبسيكريت_بيرسيستينك_ساف": "msal_extensions.persistence.LibsecretPersistence.save",
    "مسال_يكستينسيونس_بيرسيستينك_ليبسيكريت_بيرسيستينك_وقت_آخر_موديفيد": "msal_extensions.persistence.LibsecretPersistence.time_last_modified",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك": "msal_extensions.persistence.FilePersistence",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_تاوتش": "msal_extensions.persistence.FilePersistence.touch",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_جلب_لوكاتيون": "msal_extensions.persistence.FilePersistence.get_location",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_حمّل": "msal_extensions.persistence.FilePersistence.load",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_ساف": "msal_extensions.persistence.FilePersistence.save",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_وقت_آخر_موديفيد": "msal_extensions.persistence.FilePersistence.time_last_modified",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_ويث_بيانات_بروتيكتيون": "msal_extensions.persistence.FilePersistenceWithDataProtection",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_ويث_بيانات_بروتيكتيون_حمّل": "msal_extensions.persistence.FilePersistenceWithDataProtection.load",
    "مسال_يكستينسيونس_بيرسيستينك_ملف_بيرسيستينك_ويث_بيانات_بروتيكتيون_ساف": "msal_extensions.persistence.FilePersistenceWithDataProtection.save",
    "مسال_يكستينسيونس_توكين_ذاكرة_مؤقتة_بيرسيستيد_توكين_ذاكرة_مؤقتة": "msal_extensions.token_cache.PersistedTokenCache",
    "مسال_يكستينسيونس_توكين_ذاكرة_مؤقتة_بيرسيستيد_توكين_ذاكرة_مؤقتة_سيرتش": "msal_extensions.token_cache.PersistedTokenCache.search",
    "مسال_يكستينسيونس_توكين_ذاكرة_مؤقتة_بيرسيستيد_توكين_ذاكرة_مؤقتة_موديفي": "msal_extensions.token_cache.PersistedTokenCache.modify",
    "مسال_يكستينسيونس_ذاكرة_مؤقتة_قفل_كروس_بلات_قفل": "msal_extensions.cache_lock.CrossPlatLock",
    "مسال_يكستينسيونس_فيليلوك_قفل_خطأ": "msal_extensions.filelock.LockError",
    "مسال_يكستينسيونس_فيليلوك_كروس_بلات_قفل": "msal_extensions.filelock.CrossPlatLock",
}

MSAL_EXTENSIONS_CONSTS = {
}

IMPORT_MODULES = ['msal_extensions', 'msal_extensions.cache_lock', 'msal_extensions.filelock', 'msal_extensions.persistence', 'msal_extensions.token_cache']
IMPORT_CHECK = r"(?<![\w.])(?:msal_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MSAL_EXTENSIONS_HELP = [
    "# msal_extensions - مكتبة msal_extensions للغة APL",
]

_MSAL_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _msal_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MSAL_EXTENSIONS_CONSTS:
        return MSAL_EXTENSIONS_CONSTS[word]
    if word in MSAL_EXTENSIONS_FUNCS:
        return MSAL_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MSAL_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MSAL_EXTENSIONS_TOKEN.sub(_msal_extensions_replace, text)
