"""مولّد تلقائياً — مكتبة flask_alembic لـ APL.

مكتبة flask_alembic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_alembic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_ALEMBIC_FUNCS = {
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك": "flask_alembic.extension.Alembic",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_برانتشيس": "flask_alembic.extension.Alembic.branches",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_برودوك_ميجراتيونس": "flask_alembic.extension.Alembic.produce_migrations",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_دونجراد": "flask_alembic.extension.Alembic.downgrade",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_ريف_يد": "flask_alembic.extension.Alembic.rev_id",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_ريفيسيون": "flask_alembic.extension.Alembic.revision",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_ستامب": "flask_alembic.extension.Alembic.stamp",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_سجل": "flask_alembic.extension.Alembic.log",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_شغّل_ميجراتيونس": "flask_alembic.extension.Alembic.run_migrations",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_كورينت": "flask_alembic.extension.Alembic.current",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_كومبار_ميتاداتا": "flask_alembic.extension.Alembic.compare_metadata",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_مكدير": "flask_alembic.extension.Alembic.mkdir",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_ميرج": "flask_alembic.extension.Alembic.merge",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_نيدس_ريفيسيون": "flask_alembic.extension.Alembic.needs_revision",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_نيدس_وبجراد": "flask_alembic.extension.Alembic.needs_upgrade",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_هيدس": "flask_alembic.extension.Alembic.heads",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_وبجراد": "flask_alembic.extension.Alembic.upgrade",
    "فلاسك_اليمبيك_يكستينسيون_اليمبيك_ينيت_اب": "flask_alembic.extension.Alembic.init_app",
}

FLASK_ALEMBIC_CONSTS = {
}

IMPORT_MODULES = ['flask_alembic', 'flask_alembic.extension']
IMPORT_CHECK = r"(?<![\w.])(?:flask_alembic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_ALEMBIC_HELP = [
    "# flask_alembic - مكتبة flask_alembic للغة APL",
]

_FLASK_ALEMBIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_alembic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_ALEMBIC_CONSTS:
        return FLASK_ALEMBIC_CONSTS[word]
    if word in FLASK_ALEMBIC_FUNCS:
        return FLASK_ALEMBIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_ALEMBIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_ALEMBIC_TOKEN.sub(_flask_alembic_replace, text)
