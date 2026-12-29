Last updated: 2026-12-06

# مكتبة ttach للغة APL

مكتبة ttach للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ttach`.

## التثبيت

```
عمار مكتبة تحميل ttach
```

أو من داخل مشروعك:

```apl
استورد ttach
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ttach`، فلازم تكون متسطبة:

```
pip install ttach
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 84، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تاتش_أساس_أساس_ترانسفورم` | `ttach.base.BaseTransform` | دالة |
| `تاتش_أساس_أساس_ترانسفورم_ابلي_اوج_يماج` | `ttach.base.BaseTransform.apply_aug_image` | دالة |
| `تاتش_أساس_أساس_ترانسفورم_ابلي_ديوج_كيبوينتس` | `ttach.base.BaseTransform.apply_deaug_keypoints` | دالة |
| `تاتش_أساس_أساس_ترانسفورم_ابلي_ديوج_لابيل` | `ttach.base.BaseTransform.apply_deaug_label` | دالة |
| `تاتش_أساس_أساس_ترانسفورم_ابلي_ديوج_ماسك` | `ttach.base.BaseTransform.apply_deaug_mask` | دالة |
| `تاتش_أساس_ترانسفورمير` | `ttach.base.Transformer` | دالة |
| `تاتش_أساس_ترانسفورمير_اوجمينت_يماج` | `ttach.base.Transformer.augment_image` | دالة |
| `تاتش_أساس_ترانسفورمير_ديوجمينت_كيبوينتس` | `ttach.base.Transformer.deaugment_keypoints` | دالة |
| `تاتش_أساس_ترانسفورمير_ديوجمينت_لابيل` | `ttach.base.Transformer.deaugment_label` | دالة |
| `تاتش_أساس_ترانسفورمير_ديوجمينت_ماسك` | `ttach.base.Transformer.deaugment_mask` | دالة |
| `تاتش_أساس_دوال_ترانسفورم` | `ttach.base.DualTransform` | دالة |
| `تاتش_أساس_سلسلة` | `ttach.base.Chain` | دالة |
| `تاتش_أساس_كومبوس` | `ttach.base.Compose` | دالة |
| `تاتش_أساس_ميرجير` | `ttach.base.Merger` | دالة |
| `تاتش_أساس_ميرجير_ألحق` | `ttach.base.Merger.append` | دالة |
| `تاتش_أساس_يماج_فقط_ترانسفورم` | `ttach.base.ImageOnlyTransform` | دالة |
| `تاتش_أساس_يماج_فقط_ترانسفورم_ابلي_ديوج_كيبوينتس` | `ttach.base.ImageOnlyTransform.apply_deaug_keypoints` | دالة |
| `تاتش_أساس_يماج_فقط_ترانسفورم_ابلي_ديوج_لابيل` | `ttach.base.ImageOnlyTransform.apply_deaug_label` | دالة |
| `تاتش_أساس_يماج_فقط_ترانسفورم_ابلي_ديوج_ماسك` | `ttach.base.ImageOnlyTransform.apply_deaug_mask` | دالة |
| `تاتش_الياسيس_تين_كروب_ترانسفورم` | `ttach.aliases.ten_crop_transform` | دالة |
| `تاتش_الياسيس_د_4_ترانسفورم` | `ttach.aliases.d4_transform` | دالة |
| `تاتش_الياسيس_فليب_ترانسفورم` | `ttach.aliases.flip_transform` | دالة |
| `تاتش_الياسيس_فليب_ترانسفورم_2` | `ttach.aliases.vlip_transform` | دالة |
| `تاتش_الياسيس_فيف_كروب_ترانسفورم` | `ttach.aliases.five_crop_transform` | دالة |
| `تاتش_الياسيس_مولتيسكال_ترانسفورم` | `ttach.aliases.multiscale_transform` | دالة |
| `تاتش_الياسيس_هفليب_ترانسفورم` | `ttach.aliases.hflip_transform` | دالة |
| `تاتش_ترانسفورمس_أضف` | `ttach.transforms.Add` | دالة |
| `تاتش_ترانسفورمس_أضف_ابلي_اوج_يماج` | `ttach.transforms.Add.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_دوّر_90` | `ttach.transforms.Rotate90` | دالة |
| `تاتش_ترانسفورمس_دوّر_90_ابلي_اوج_يماج` | `ttach.transforms.Rotate90.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_دوّر_90_ابلي_ديوج_كيبوينتس` | `ttach.transforms.Rotate90.apply_deaug_keypoints` | دالة |
| `تاتش_ترانسفورمس_دوّر_90_ابلي_ديوج_لابيل` | `ttach.transforms.Rotate90.apply_deaug_label` | دالة |
| `تاتش_ترانسفورمس_دوّر_90_ابلي_ديوج_ماسك` | `ttach.transforms.Rotate90.apply_deaug_mask` | دالة |
| `تاتش_ترانسفورمس_ريسيز` | `ttach.transforms.Resize` | دالة |
| `تاتش_ترانسفورمس_ريسيز_ابلي_اوج_يماج` | `ttach.transforms.Resize.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_ريسيز_ابلي_ديوج_كيبوينتس` | `ttach.transforms.Resize.apply_deaug_keypoints` | دالة |
| `تاتش_ترانسفورمس_ريسيز_ابلي_ديوج_لابيل` | `ttach.transforms.Resize.apply_deaug_label` | دالة |
| `تاتش_ترانسفورمس_ريسيز_ابلي_ديوج_ماسك` | `ttach.transforms.Resize.apply_deaug_mask` | دالة |
| `تاتش_ترانسفورمس_سكال` | `ttach.transforms.Scale` | دالة |
| `تاتش_ترانسفورمس_سكال_ابلي_اوج_يماج` | `ttach.transforms.Scale.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_سكال_ابلي_ديوج_كيبوينتس` | `ttach.transforms.Scale.apply_deaug_keypoints` | دالة |
| `تاتش_ترانسفورمس_سكال_ابلي_ديوج_لابيل` | `ttach.transforms.Scale.apply_deaug_label` | دالة |
| `تاتش_ترانسفورمس_سكال_ابلي_ديوج_ماسك` | `ttach.transforms.Scale.apply_deaug_mask` | دالة |
| `تاتش_ترانسفورمس_فيرتيكال_فليب` | `ttach.transforms.VerticalFlip` | دالة |
| `تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_اوج_يماج` | `ttach.transforms.VerticalFlip.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_ديوج_كيبوينتس` | `ttach.transforms.VerticalFlip.apply_deaug_keypoints` | دالة |
| `تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_ديوج_لابيل` | `ttach.transforms.VerticalFlip.apply_deaug_label` | دالة |
| `تاتش_ترانسفورمس_فيرتيكال_فليب_ابلي_ديوج_ماسك` | `ttach.transforms.VerticalFlip.apply_deaug_mask` | دالة |
| `تاتش_ترانسفورمس_فيف_كروبس` | `ttach.transforms.FiveCrops` | دالة |
| `تاتش_ترانسفورمس_فيف_كروبس_ابلي_اوج_يماج` | `ttach.transforms.FiveCrops.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_فيف_كروبس_ابلي_ديوج_كيبوينتس` | `ttach.transforms.FiveCrops.apply_deaug_keypoints` | دالة |
| `تاتش_ترانسفورمس_فيف_كروبس_ابلي_ديوج_ماسك` | `ttach.transforms.FiveCrops.apply_deaug_mask` | دالة |
| `تاتش_ترانسفورمس_مولتيبلي` | `ttach.transforms.Multiply` | دالة |
| `تاتش_ترانسفورمس_مولتيبلي_ابلي_اوج_يماج` | `ttach.transforms.Multiply.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_هوريزونتال_فليب` | `ttach.transforms.HorizontalFlip` | دالة |
| `تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_اوج_يماج` | `ttach.transforms.HorizontalFlip.apply_aug_image` | دالة |
| `تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_ديوج_كيبوينتس` | `ttach.transforms.HorizontalFlip.apply_deaug_keypoints` | دالة |
| `تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_ديوج_لابيل` | `ttach.transforms.HorizontalFlip.apply_deaug_label` | دالة |
| `تاتش_ترانسفورمس_هوريزونتال_فليب_ابلي_ديوج_ماسك` | `ttach.transforms.HorizontalFlip.apply_deaug_mask` | دالة |
| `تاتش_فونكتيونال_أدنى` | `ttach.functional.min` | دالة |
| `تاتش_فونكتيونال_أضف` | `ttach.functional.add` | دالة |
| `تاتش_فونكتيونال_أقصى` | `ttach.functional.max` | دالة |
| `تاتش_فونكتيونال_روت_90` | `ttach.functional.rot90` | دالة |
| `تاتش_فونكتيونال_ريسيز` | `ttach.functional.resize` | دالة |
| `تاتش_فونكتيونال_سكال` | `ttach.functional.scale` | دالة |
| `تاتش_فونكتيونال_سينتير_كروب` | `ttach.functional.center_crop` | دالة |
| `تاتش_فونكتيونال_فليب` | `ttach.functional.vflip` | دالة |
| `تاتش_فونكتيونال_كروب` | `ttach.functional.crop` | دالة |
| `تاتش_فونكتيونال_كروب_رب` | `ttach.functional.crop_rb` | دالة |
| `تاتش_فونكتيونال_كروب_رت` | `ttach.functional.crop_rt` | دالة |
| `تاتش_فونكتيونال_كروب_لب` | `ttach.functional.crop_lb` | دالة |
| `تاتش_فونكتيونال_كروب_لت` | `ttach.functional.crop_lt` | دالة |
| `تاتش_فونكتيونال_كيبوينتس_روت_90` | `ttach.functional.keypoints_rot90` | دالة |
| `تاتش_فونكتيونال_كيبوينتس_فليب` | `ttach.functional.keypoints_vflip` | دالة |
| `تاتش_فونكتيونال_كيبوينتس_هفليب` | `ttach.functional.keypoints_hflip` | دالة |
| `تاتش_فونكتيونال_مجموع` | `ttach.functional.sum` | دالة |
| `تاتش_فونكتيونال_مولتيبلي` | `ttach.functional.multiply` | دالة |
| `تاتش_فونكتيونال_هفليب` | `ttach.functional.hflip` | دالة |
| `تاتش_ورابيرس_سيجمينتاتيون_TTA_غلاف` | `ttach.wrappers.SegmentationTTAWrapper` | دالة |
| `تاتش_ورابيرس_سيجمينتاتيون_TTA_غلاف_فوروارد` | `ttach.wrappers.SegmentationTTAWrapper.forward` | دالة |
| `تاتش_ورابيرس_كلاسيفيكاتيون_TTA_غلاف` | `ttach.wrappers.ClassificationTTAWrapper` | دالة |
| `تاتش_ورابيرس_كلاسيفيكاتيون_TTA_غلاف_فوروارد` | `ttach.wrappers.ClassificationTTAWrapper.forward` | دالة |
| `تاتش_ورابيرس_كيبوينتس_TTA_غلاف` | `ttach.wrappers.KeypointsTTAWrapper` | دالة |
| `تاتش_ورابيرس_كيبوينتس_TTA_غلاف_فوروارد` | `ttach.wrappers.KeypointsTTAWrapper.forward` | دالة |
