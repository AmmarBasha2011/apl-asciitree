"""مولّد تلقائياً — مكتبة asciitree لـ APL.

مكتبة asciitree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asciitree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASCIITREE_FUNCS = {
    "اسيتري_ترافيرسال_اتريبوت_ترافيرسال": "asciitree.traversal.AttributeTraversal",
    "اسيتري_ترافيرسال_اتريبوت_ترافيرسال_جلب_تشيلدرين": "asciitree.traversal.AttributeTraversal.get_children",
    "اسيتري_ترافيرسال_ترافيرسال": "asciitree.traversal.Traversal",
    "اسيتري_ترافيرسال_ترافيرسال_جلب_تشيلدرين": "asciitree.traversal.Traversal.get_children",
    "اسيتري_ترافيرسال_ترافيرسال_جلب_روت": "asciitree.traversal.Traversal.get_root",
    "اسيتري_ترافيرسال_ترافيرسال_جلب_نص": "asciitree.traversal.Traversal.get_text",
    "اسيتري_ترافيرسال_قاموس_ترافيرسال": "asciitree.traversal.DictTraversal",
    "اسيتري_ترافيرسال_قاموس_ترافيرسال_جلب_تشيلدرين": "asciitree.traversal.DictTraversal.get_children",
    "اسيتري_ترافيرسال_قاموس_ترافيرسال_جلب_روت": "asciitree.traversal.DictTraversal.get_root",
    "اسيتري_ترافيرسال_قاموس_ترافيرسال_جلب_نص": "asciitree.traversal.DictTraversal.get_text",
    "اسيتري_دراو_تري": "asciitree.draw_tree",
    "اسيتري_دراوينج_بوكس_ستيل": "asciitree.drawing.BoxStyle",
    "اسيتري_دراوينج_بوكس_ستيل_آخر_تشيلد_ذيل": "asciitree.drawing.BoxStyle.last_child_tail",
    "اسيتري_دراوينج_بوكس_ستيل_آخر_تشيلد_رأس": "asciitree.drawing.BoxStyle.last_child_head",
    "اسيتري_دراوينج_بوكس_ستيل_تشيلد_ذيل": "asciitree.drawing.BoxStyle.child_tail",
    "اسيتري_دراوينج_بوكس_ستيل_تشيلد_رأس": "asciitree.drawing.BoxStyle.child_head",
    "اسيتري_دراوينج_ستيل": "asciitree.drawing.Style",
    "اسيتري_دراوينج_ستيل_آخر_تشيلد_ذيل": "asciitree.drawing.Style.last_child_tail",
    "اسيتري_دراوينج_ستيل_آخر_تشيلد_رأس": "asciitree.drawing.Style.last_child_head",
    "اسيتري_دراوينج_ستيل_تشيلد_ذيل": "asciitree.drawing.Style.child_tail",
    "اسيتري_دراوينج_ستيل_تشيلد_رأس": "asciitree.drawing.Style.child_head",
    "اسيتري_دراوينج_ستيل_نود_لابيل": "asciitree.drawing.Style.node_label",
    "اسيتري_ليجاسي_ستيل": "asciitree.LegacyStyle",
    "اسيتري_ليجاسي_ستيل_آخر_تشيلد_ذيل": "asciitree.LegacyStyle.last_child_tail",
    "اسيتري_ليجاسي_ستيل_آخر_تشيلد_رأس": "asciitree.LegacyStyle.last_child_head",
    "اسيتري_ليجاسي_ستيل_تشيلد_ذيل": "asciitree.LegacyStyle.child_tail",
    "اسيتري_ليجاسي_ستيل_تشيلد_رأس": "asciitree.LegacyStyle.child_head",
    "اسيتري_ليجاسي_ستيل_نود_لابيل": "asciitree.LegacyStyle.node_label",
    "اسيتري_وتيل_مفتاح_ارجس_كونستروكتور": "asciitree.util.KeyArgsConstructor",
    "اسيتري_يسار_اليجنيد": "asciitree.LeftAligned",
    "اسيتري_يسار_اليجنيد_ريندير": "asciitree.LeftAligned.render",
}

ASCIITREE_CONSTS = {
}

IMPORT_MODULES = ['asciitree', 'asciitree.drawing', 'asciitree.traversal', 'asciitree.util']
IMPORT_CHECK = r"(?<![\w.])(?:asciitree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASCIITREE_HELP = [
    "# asciitree - مكتبة asciitree للغة APL",
]

_ASCIITREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asciitree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASCIITREE_CONSTS:
        return ASCIITREE_CONSTS[word]
    if word in ASCIITREE_FUNCS:
        return ASCIITREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASCIITREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASCIITREE_TOKEN.sub(_asciitree_replace, text)
