"""مولّد تلقائياً — مكتبة ttach لـ APL.

مكتبة ttach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ttach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TTACH_FUNCS = {
    "تاتش_أساس_أساس_ترانسفورم": "ttach.base.BaseTransform",
    "تاتش_أساس_أساس_ترانسفورم_ابلي_اوج_يماج": "ttach.base.BaseTransform.apply_aug_image",
    "تاتش_أساس_أساس_ترانسفورم_ابلي_ديوج_كيبوينتس": "ttach.base.BaseTransform.apply_deaug_keypoints",
    "تاتش_أساس_أساس_ترانسفورم_ابلي_ديوج_لابيل": "ttach.base.BaseTransform.apply_deaug_label",
    "تاتش_أساس_أساس_ترانسفورم_ابلي_ديوج_ماسك": "ttach.base.BaseTransform.apply_deaug_mask",
    "تاتش_أساس_ترانسفورمير": "ttach.base.Transformer",
    "تاتش_أساس_ترانسفورمير_اوجمينت_يماج": "ttach.base.Transformer.augment_image",
    "تاتش_أساس_ترانسفورمير_ديوجمينت_كيبوينتس": "ttach.base.Transformer.deaugment_keypoints",
    "تاتش_أساس_ترانسفورمير_ديوجمينت_لابيل": "ttach.base.Transformer.deaugment_label",
    "تاتش_أساس_ترانسفورمير_ديوجمينت_ماسك": "ttach.base.Transformer.deaugment_mask",
    "تاتش_أساس_دوال_ترانسفورم": "ttach.base.DualTransform",
    "تاتش_أساس_سلسلة": "ttach.base.Chain",
    "تاتش_أساس_كومبوس": "ttach.base.Compose",
    "تاتش_أساس_ميرجير": "ttach.base.Merger",
    "تاتش_أساس_ميرجير_ألحق": "ttach.base.Merger.append",
    "تاتش_أساس_يماج_فقط_ترانسفورم": "ttach.base.ImageOnlyTransform",
    "تاتش_أساس_يماج_فقط_ترانسفورم_ابلي_ديوج_كيبوينتس": "ttach.base.ImageOnlyTransform.apply_deaug_keypoints",
    "تاتش_أساس_يماج_فقط_ترانسفورم_ابلي_ديوج_لابيل": "ttach.base.ImageOnlyTransform.apply_deaug_label",
    "تاتش_أساس_يماج_فقط_ترانسفورم_ابلي_ديوج_ماسك": "ttach.base.ImageOnlyTransform.apply_deaug_mask",
    "تاتش_الياسيس_تين_كروب_ترانسفورم": "ttach.aliases.ten_crop_transform",
    "تاتش_الياسيس_د_4_ترانسفورم": "ttach.aliases.d4_transform",
    "تاتش_الياسيس_فليب_ترانسفورم": "ttach.aliases.flip_transform",
    "تاتش_الياسيس_فليب_ترانسفورم_2": "ttach.aliases.vlip_transform",
    "تاتش_الياسيس_فيف_كروب_ترانسفورم": "ttach.aliases.five_crop_transform",
    "تاتش_الياسيس_مولتيسكال_ترانسفورم": "ttach.aliases.multiscale_transform",
    "تاتش_الياسيس_هفليب_ترانسفورم": "ttach.aliases.hflip_transform",
    "تاتش_ترانسفورمس_أضف": "ttach.transforms.Add",
    "تاتش_ترانسفورمس_أضف_ابلي_اوج_يماج": "ttach.transforms.Add.apply_aug_image",
    "تاتش_ترانسفورمس_دوّر_90": "ttach.transforms.Rotate90",
    "تاتش_ترانسفورمس_دوّر_90_ابلي_اوج_يماج": "ttach.transforms.Rotate90.apply_aug_image",
    "تاتش_ترانسفورمس_دوّر_90_ابلي_ديوج_كيبوينتس": "ttach.transforms.Rotate90.apply_deaug_keypoints",
    "تاتش_ترانسفورمس_دوّر_90_ابلي_ديوج_لابيل": "ttach.transforms.Rotate90.apply_deaug_label",
    "تاتش_ترانسفورمس_دوّر_90_ابلي_ديوج_ماسك": "ttach.transforms.Rotate90.apply_deaug_mask",
    "تاتش_ترانسفورمس_ريسيز": "ttach.transforms.Resize",
    "تاتش_ترانسفورمس_ريسيز_ابلي_اوج_يماج": "ttach.transforms.Resize.apply_aug_image",
    "تاتش_ترانسفورمس_ريسيز_ابلي_ديوج_كيبوينتس": "ttach.transforms.Resize.apply_deaug_keypoints",
    "تاتش_ترانسفورمس_ريسيز_ابلي_ديوج_لابيل": "ttach.transforms.Resize.apply_deaug_label",
    "تاتش_ترانسفورمس_ريسيز_ابلي_ديوج_ماسك": "ttach.transforms.Resize.apply_deaug_mask",
    "تاتش_ترانسفورمس_سكال": "ttach.transforms.Scale",
    "تاتش_ترانسفورمس_سكال_ابلي_اوج_يماج": "ttach.transforms.Scale.apply_aug_image",
    "تاتش_ترانسفورمس_سكال_ابلي_ديوج_كيبوينتس": "ttach.transforms.Scale.apply_deaug_keypoints",
    "تاتش_ترانسفورمس_سكال_ابلي_ديوج_لابيل": "ttach.transforms.Scale.apply_deaug_label",
    "تاتش_ترانسفورمس_سكال_ابلي_ديوج_ماسك": "ttach.transforms.Scale.apply_deaug_mask",
    "تاتش_ترانسفورمس_فيرتيكال_فليب": "ttach.transforms.VerticalFlip",
    "تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_اوج_يماج": "ttach.transforms.VerticalFlip.apply_aug_image",
    "تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_ديوج_كيبوينتس": "ttach.transforms.VerticalFlip.apply_deaug_keypoints",
    "تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_ديوج_لابيل": "ttach.transforms.VerticalFlip.apply_deaug_label",
    "تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_ديوج_ماسك": "ttach.transforms.VerticalFlip.apply_deaug_mask",
    "تاتش_ترانسفورمس_فيف_كروبس": "ttach.transforms.FiveCrops",
    "تاتش_ترانسفورمس_فيف_كروبس_ابلي_اوج_يماج": "ttach.transforms.FiveCrops.apply_aug_image",
    "تاتش_ترانسفورمس_فيف_كروبس_ابلي_ديوج_كيبوينتس": "ttach.transforms.FiveCrops.apply_deaug_keypoints",
    "تاتش_ترانسفورمس_فيف_كروبس_ابلي_ديوج_ماسك": "ttach.transforms.FiveCrops.apply_deaug_mask",
    "تاتش_ترانسفورمس_مولتيبلي": "ttach.transforms.Multiply",
    "تاتش_ترانسفورمس_مولتيبلي_ابلي_اوج_يماج": "ttach.transforms.Multiply.apply_aug_image",
    "تاتش_ترانسفورمس_هوريزونتال_فليب": "ttach.transforms.HorizontalFlip",
    "تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_اوج_يماج": "ttach.transforms.HorizontalFlip.apply_aug_image",
    "تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_ديوج_كيبوينتس": "ttach.transforms.HorizontalFlip.apply_deaug_keypoints",
    "تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_ديوج_لابيل": "ttach.transforms.HorizontalFlip.apply_deaug_label",
    "تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_ديوج_ماسك": "ttach.transforms.HorizontalFlip.apply_deaug_mask",
    "تاتش_فونكتيونال_أدنى": "ttach.functional.min",
    "تاتش_فونكتيونال_أضف": "ttach.functional.add",
    "تاتش_فونكتيونال_أقصى": "ttach.functional.max",
    "تاتش_فونكتيونال_روت_90": "ttach.functional.rot90",
    "تاتش_فونكتيونال_ريسيز": "ttach.functional.resize",
    "تاتش_فونكتيونال_سكال": "ttach.functional.scale",
    "تاتش_فونكتيونال_سينتير_كروب": "ttach.functional.center_crop",
    "تاتش_فونكتيونال_فليب": "ttach.functional.vflip",
    "تاتش_فونكتيونال_كروب": "ttach.functional.crop",
    "تاتش_فونكتيونال_كروب_رب": "ttach.functional.crop_rb",
    "تاتش_فونكتيونال_كروب_رت": "ttach.functional.crop_rt",
    "تاتش_فونكتيونال_كروب_لب": "ttach.functional.crop_lb",
    "تاتش_فونكتيونال_كروب_لت": "ttach.functional.crop_lt",
    "تاتش_فونكتيونال_كيبوينتس_روت_90": "ttach.functional.keypoints_rot90",
    "تاتش_فونكتيونال_كيبوينتس_فليب": "ttach.functional.keypoints_vflip",
    "تاتش_فونكتيونال_كيبوينتس_هفليب": "ttach.functional.keypoints_hflip",
    "تاتش_فونكتيونال_مجموع": "ttach.functional.sum",
    "تاتش_فونكتيونال_مولتيبلي": "ttach.functional.multiply",
    "تاتش_فونكتيونال_هفليب": "ttach.functional.hflip",
    "تاتش_ورابيرس_سيجمينتاتيون_TTA_غلاف": "ttach.wrappers.SegmentationTTAWrapper",
    "تاتش_ورابيرس_سيجمينتاتيون_TTA_غلاف_فوروارد": "ttach.wrappers.SegmentationTTAWrapper.forward",
    "تاتش_ورابيرس_كلاسيفيكاتيون_TTA_غلاف": "ttach.wrappers.ClassificationTTAWrapper",
    "تاتش_ورابيرس_كلاسيفيكاتيون_TTA_غلاف_فوروارد": "ttach.wrappers.ClassificationTTAWrapper.forward",
    "تاتش_ورابيرس_كيبوينتس_TTA_غلاف": "ttach.wrappers.KeypointsTTAWrapper",
    "تاتش_ورابيرس_كيبوينتس_TTA_غلاف_فوروارد": "ttach.wrappers.KeypointsTTAWrapper.forward",
}

TTACH_CONSTS = {
}

IMPORT_MODULES = ['ttach', 'ttach.aliases', 'ttach.base', 'ttach.functional', 'ttach.transforms', 'ttach.wrappers']
IMPORT_CHECK = r"(?<![\w.])(?:ttach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TTACH_HELP = [
    "# ttach - مكتبة ttach للغة APL",
]

_TTACH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ttach_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TTACH_CONSTS:
        return TTACH_CONSTS[word]
    if word in TTACH_FUNCS:
        return TTACH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TTACH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TTACH_TOKEN.sub(_ttach_replace, text)
