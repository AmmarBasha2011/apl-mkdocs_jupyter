"""مولّد تلقائياً — مكتبة mkdocs_jupyter لـ APL.

مكتبة mkdocs_jupyter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_jupyter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_JUPYTER_FUNCS = {
    "مكدوكس_جوبيتير_إعداد_سيتينجس": "mkdocs_jupyter.config.Settings",
    "مكدوكس_جوبيتير_بريبروسيسورس_سوب_سيل": "mkdocs_jupyter.preprocessors.SubCell",
    "مكدوكس_جوبيتير_بريبروسيسورس_سوب_سيل_بريبروسيس": "mkdocs_jupyter.preprocessors.SubCell.preprocess",
    "مكدوكس_جوبيتير_بريبروسيسورس_شريحة_فهرس": "mkdocs_jupyter.preprocessors.SliceIndex",
    "مكدوكس_جوبيتير_بريبروسيسورس_شريحة_فهرس_فاليدات": "mkdocs_jupyter.preprocessors.SliceIndex.validate",
    "مكدوكس_جوبيتير_بلوجين_بلوجين": "mkdocs_jupyter.plugin.Plugin",
    "مكدوكس_جوبيتير_بلوجين_بلوجين_شاولد_تضمين": "mkdocs_jupyter.plugin.Plugin.should_include",
    "مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بر_باج": "mkdocs_jupyter.plugin.Plugin.on_pre_page",
    "مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بر_بويلد": "mkdocs_jupyter.plugin.Plugin.on_pre_build",
    "مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بوست_باج": "mkdocs_jupyter.plugin.Plugin.on_post_page",
    "مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بوست_بويلد": "mkdocs_jupyter.plugin.Plugin.on_post_build",
    "مكدوكس_جوبيتير_بلوجين_بلوجين_عند_فيليس": "mkdocs_jupyter.plugin.Plugin.on_files",
    "مكدوكس_جوبيتير_بلوجين_جلب_نب_توك": "mkdocs_jupyter.plugin.get_nb_toc",
    "مكدوكس_جوبيتير_بلوجين_نوتيبوك_ملف": "mkdocs_jupyter.plugin.NotebookFile",
    "مكدوكس_جوبيتير_بلوجين_نوتيبوك_ملف_هل_دوكومينتاتيون_باج": "mkdocs_jupyter.plugin.NotebookFile.is_documentation_page",
    "مكدوكس_جوبيتير_كونفيرت_أضف_انتشور_لوير_يد": "mkdocs_jupyter.convert.add_anchor_lower_id",
    "مكدوكس_جوبيتير_كونفيرت_جديد_هيدينج": "mkdocs_jupyter.convert.new_heading",
    "مكدوكس_جوبيتير_نبكونفيرت_2_جلب_نبكونفيرت_اب": "mkdocs_jupyter.nbconvert2.get_nbconvert_app",
    "مكدوكس_جوبيتير_نبكونفيرت_2_كود_هتمل_فورماتير": "mkdocs_jupyter.nbconvert2.CodeHtmlFormatter",
    "مكدوكس_جوبيتير_نبكونفيرت_2_كود_هتمل_فورماتير_وراب": "mkdocs_jupyter.nbconvert2.CodeHtmlFormatter.wrap",
    "مكدوكس_جوبيتير_نبكونفيرت_2_كوستوم_ماركدون_2_هتمل": "mkdocs_jupyter.nbconvert2.custom_markdown2html",
    "مكدوكس_جوبيتير_نبكونفيرت_2_كوستوم_ماركدون_رينديريد": "mkdocs_jupyter.nbconvert2.CustomMarkdownRendered",
    "مكدوكس_جوبيتير_نبكونفيرت_2_كوستوم_ماركدون_رينديريد_بلوك_كود": "mkdocs_jupyter.nbconvert2.CustomMarkdownRendered.block_code",
    "مكدوكس_جوبيتير_نبكونفيرت_2_مك_كوستوم_هيغليغت_كود": "mkdocs_jupyter.nbconvert2.mk_custom_highlight_code",
    "مكدوكس_جوبيتير_نبكونفيرت_2_نب_2_مد": "mkdocs_jupyter.nbconvert2.nb2md",
    "مكدوكس_جوبيتير_نبكونفيرت_2_نب_2_هتمل": "mkdocs_jupyter.nbconvert2.nb2html",
    "مكدوكس_جوبيتير_وتيلس_سلوجيفي": "mkdocs_jupyter.utils.slugify",
}

MKDOCS_JUPYTER_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_jupyter', 'mkdocs_jupyter.config', 'mkdocs_jupyter.convert', 'mkdocs_jupyter.nbconvert2', 'mkdocs_jupyter.plugin', 'mkdocs_jupyter.preprocessors', 'mkdocs_jupyter.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_jupyter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_JUPYTER_HELP = [
    "# mkdocs_jupyter - مكتبة mkdocs_jupyter للغة APL",
]

_MKDOCS_JUPYTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_jupyter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_JUPYTER_CONSTS:
        return MKDOCS_JUPYTER_CONSTS[word]
    if word in MKDOCS_JUPYTER_FUNCS:
        return MKDOCS_JUPYTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_JUPYTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_JUPYTER_TOKEN.sub(_mkdocs_jupyter_replace, text)
