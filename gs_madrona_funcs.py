"""مولّد تلقائياً — مكتبة gs_madrona لـ APL.

مكتبة gs_madrona للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gs_madrona، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GS_MADRONA_FUNCS = {
    "جس_مادرونا_رينديرير_جس_جيوم_ريتريفير": "gs_madrona.renderer_gs.GeomRetriever",
    "جس_مادرونا_رينديرير_جس_جيوم_ريتريفير_ريتريف_ريجيد_بروبيرتي_تورتش": "gs_madrona.renderer_gs.GeomRetriever.retrieve_rigid_property_torch",
    "جس_مادرونا_رينديرير_جس_جيوم_ريتريفير_ريتريف_ريجيد_حالة_تورتش": "gs_madrona.renderer_gs.GeomRetriever.retrieve_rigid_state_torch",
    "جس_مادرونا_رينديرير_جس_جيوم_ريتريفير_ريتريف_ريجيد_ميشيس_ستاتيك": "gs_madrona.renderer_gs.GeomRetriever.retrieve_rigid_meshes_static",
    "جس_مادرونا_رينديرير_جس_مادرونا_باتش_رينديرير_ادابتير": "gs_madrona.renderer_gs.MadronaBatchRendererAdapter",
    "جس_مادرونا_رينديرير_جس_مادرونا_باتش_رينديرير_ادابتير_جلب_كاميرا_بوس_روت_تورتش": "gs_madrona.renderer_gs.MadronaBatchRendererAdapter.get_camera_pos_rot_torch",
    "جس_مادرونا_رينديرير_جس_مادرونا_باتش_رينديرير_ادابتير_جلب_ليغتس_بروبيرتيس_تورتش": "gs_madrona.renderer_gs.MadronaBatchRendererAdapter.get_lights_properties_torch",
    "جس_مادرونا_رينديرير_جس_مادرونا_باتش_رينديرير_ادابتير_ريندير": "gs_madrona.renderer_gs.MadronaBatchRendererAdapter.render",
    "جس_مادرونا_رينديرير_جس_مادرونا_باتش_رينديرير_ادابتير_ينيت": "gs_madrona.renderer_gs.MadronaBatchRendererAdapter.init",
}

GS_MADRONA_CONSTS = {
}

IMPORT_MODULES = ['gs_madrona', 'gs_madrona.renderer_gs']
IMPORT_CHECK = r"(?<![\w.])(?:gs_madrona)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GS_MADRONA_HELP = [
    "# gs_madrona - مكتبة gs_madrona للغة APL",
]

_GS_MADRONA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gs_madrona_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GS_MADRONA_CONSTS:
        return GS_MADRONA_CONSTS[word]
    if word in GS_MADRONA_FUNCS:
        return GS_MADRONA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GS_MADRONA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GS_MADRONA_TOKEN.sub(_gs_madrona_replace, text)
