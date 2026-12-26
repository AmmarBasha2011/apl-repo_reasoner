"""مولّد تلقائياً — مكتبة repo_reasoner لـ APL.

مكتبة repo_reasoner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية source، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPO_REASONER_FUNCS = {
    "مكتبة_جيثوب_ريبوسيتوري_جيت_هوب_ريبوسيتوري": "source.github_repository.GitHubRepository",
    "مكتبة_جيثوب_ريبوسيتوري_جيت_هوب_ريبوسيتوري_جلب_مفتاح_ميتريكس": "source.github_repository.GitHubRepository.get_key_metrics",
    "مكتبة_جيثوب_ريبوسيتوري_جيت_هوب_ريبوسيتوري_فيتش_ريبوسيتوري_بيانات": "source.github_repository.GitHubRepository.fetch_repository_data",
    "مكتبة_جيثوب_ريبوسيتوري_ريبوسيتوري_ميتريكس": "source.github_repository.RepositoryMetrics",
    "مكتبة_كلي_صفّي_ونمينتينيد": "source.cli.filter_unmaintained",
    "مكتبة_كلي_مين": "source.cli.main",
    "مكتبة_كلي_هل_مينتينيد": "source.cli.is_maintained",
}

REPO_REASONER_CONSTS = {
    "مكتبة_NAME": "source.NAME",
    "مكتبة_جيثوب_ريبوسيتوري_جيت_هوب_ريبوسيتوري_BASE_URL": "source.github_repository.GitHubRepository.BASE_URL",
    "مكتبة_كلي_NAME": "source.cli.NAME",
}

IMPORT_MODULES = ['source', 'source.cli', 'source.github_repository']
IMPORT_CHECK = r"(?<![\w.])(?:source)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPO_REASONER_HELP = [
    "# repo_reasoner - مكتبة repo_reasoner للغة APL",
]

_REPO_REASONER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _repo_reasoner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPO_REASONER_CONSTS:
        return REPO_REASONER_CONSTS[word]
    if word in REPO_REASONER_FUNCS:
        return REPO_REASONER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPO_REASONER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPO_REASONER_TOKEN.sub(_repo_reasoner_replace, text)
