"""مولّد تلقائياً — مكتبة bpemb لـ APL.

مكتبة bpemb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bpemb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BPEMB_FUNCS = {
    "بيمب_بيمب_BP_يمب": "bpemb.bpemb.BPEmb",
    "بيمب_بيمب_BP_يمب_افيلابل_فوكاب_سيزيس": "bpemb.bpemb.BPEmb.available_vocab_sizes",
    "بيمب_بيمب_BP_يمب_بريبروسيس": "bpemb.bpemb.BPEmb.preprocess",
    "بيمب_بيمب_BP_يمب_ديكود": "bpemb.bpemb.BPEmb.decode",
    "بيمب_بيمب_BP_يمب_ديكود_يدس": "bpemb.bpemb.BPEmb.decode_ids",
    "بيمب_بيمب_BP_يمب_يمبيد": "bpemb.bpemb.BPEmb.embed",
    "بيمب_بيمب_BP_يمب_ينكود": "bpemb.bpemb.BPEmb.encode",
    "بيمب_بيمب_BP_يمب_ينكود_ويث_بوس_يوس": "bpemb.bpemb.BPEmb.encode_with_bos_eos",
    "بيمب_بيمب_BP_يمب_ينكود_ويث_يوس": "bpemb.bpemb.BPEmb.encode_with_eos",
    "بيمب_بيمب_BP_يمب_ينكود_يدس": "bpemb.bpemb.BPEmb.encode_ids",
    "بيمب_بيمب_BP_يمب_ينكود_يدس_ويث_بوس_يوس": "bpemb.bpemb.BPEmb.encode_ids_with_bos_eos",
    "بيمب_بيمب_BP_يمب_ينكود_يدس_ويث_يوس": "bpemb.bpemb.BPEmb.encode_ids_with_eos",
    "بيمب_وتيل_أضف_يمبيدينجس": "bpemb.util.add_embeddings",
    "بيمب_وتيل_حمّل_كلمة_2_فيك_ملف": "bpemb.util.load_word2vec_file",
    "بيمب_وتيل_سينتينسيبيك_حمّل": "bpemb.util.sentencepiece_load",
    "بيمب_وتيل_هتب_جلب": "bpemb.util.http_get",
    "بيمب_وتيل_هتب_جلب_تيمب": "bpemb.util.http_get_temp",
}

BPEMB_CONSTS = {
}

IMPORT_MODULES = ['bpemb', 'bpemb.bpemb', 'bpemb.util']
IMPORT_CHECK = r"(?<![\w.])(?:bpemb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BPEMB_HELP = [
    "# bpemb - مكتبة bpemb للغة APL",
]

_BPEMB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bpemb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BPEMB_CONSTS:
        return BPEMB_CONSTS[word]
    if word in BPEMB_FUNCS:
        return BPEMB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BPEMB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BPEMB_TOKEN.sub(_bpemb_replace, text)
