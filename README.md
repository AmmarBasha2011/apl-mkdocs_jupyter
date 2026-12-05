# مكتبة mkdocs_jupyter للغة APL

مكتبة mkdocs_jupyter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mkdocs_jupyter`.

## التثبيت

```
عمار مكتبة تحميل mkdocs_jupyter
```

أو من داخل مشروعك:

```apl
استورد mkdocs_jupyter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mkdocs_jupyter`، فلازم تكون متسطبة:

```
pip install mkdocs-jupyter
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكدوكس_جوبيتير_إعداد_سيتينجس` | `mkdocs_jupyter.config.Settings` | دالة |
| `مكدوكس_جوبيتير_بريبروسيسورس_سوب_سيل` | `mkdocs_jupyter.preprocessors.SubCell` | دالة |
| `مكدوكس_جوبيتير_بريبروسيسورس_سوب_سيل_بريبروسيس` | `mkdocs_jupyter.preprocessors.SubCell.preprocess` | دالة |
| `مكدوكس_جوبيتير_بريبروسيسورس_شريحة_فهرس` | `mkdocs_jupyter.preprocessors.SliceIndex` | دالة |
| `مكدوكس_جوبيتير_بريبروسيسورس_شريحة_فهرس_فاليدات` | `mkdocs_jupyter.preprocessors.SliceIndex.validate` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين` | `mkdocs_jupyter.plugin.Plugin` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين_شاولد_تضمين` | `mkdocs_jupyter.plugin.Plugin.should_include` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بر_باج` | `mkdocs_jupyter.plugin.Plugin.on_pre_page` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بر_بويلد` | `mkdocs_jupyter.plugin.Plugin.on_pre_build` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بوست_باج` | `mkdocs_jupyter.plugin.Plugin.on_post_page` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين_عند_بوست_بويلد` | `mkdocs_jupyter.plugin.Plugin.on_post_build` | دالة |
| `مكدوكس_جوبيتير_بلوجين_بلوجين_عند_فيليس` | `mkdocs_jupyter.plugin.Plugin.on_files` | دالة |
| `مكدوكس_جوبيتير_بلوجين_جلب_نب_توك` | `mkdocs_jupyter.plugin.get_nb_toc` | دالة |
| `مكدوكس_جوبيتير_بلوجين_نوتيبوك_ملف` | `mkdocs_jupyter.plugin.NotebookFile` | دالة |
| `مكدوكس_جوبيتير_بلوجين_نوتيبوك_ملف_هل_دوكومينتاتيون_باج` | `mkdocs_jupyter.plugin.NotebookFile.is_documentation_page` | دالة |
| `مكدوكس_جوبيتير_كونفيرت_أضف_انتشور_لوير_يد` | `mkdocs_jupyter.convert.add_anchor_lower_id` | دالة |
| `مكدوكس_جوبيتير_كونفيرت_جديد_هيدينج` | `mkdocs_jupyter.convert.new_heading` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_جلب_نبكونفيرت_اب` | `mkdocs_jupyter.nbconvert2.get_nbconvert_app` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_كود_هتمل_فورماتير` | `mkdocs_jupyter.nbconvert2.CodeHtmlFormatter` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_كود_هتمل_فورماتير_وراب` | `mkdocs_jupyter.nbconvert2.CodeHtmlFormatter.wrap` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_كوستوم_ماركدون_2_هتمل` | `mkdocs_jupyter.nbconvert2.custom_markdown2html` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_كوستوم_ماركدون_رينديريد` | `mkdocs_jupyter.nbconvert2.CustomMarkdownRendered` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_كوستوم_ماركدون_رينديريد_بلوك_كود` | `mkdocs_jupyter.nbconvert2.CustomMarkdownRendered.block_code` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_مك_كوستوم_هيغليغت_كود` | `mkdocs_jupyter.nbconvert2.mk_custom_highlight_code` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_نب_2_مد` | `mkdocs_jupyter.nbconvert2.nb2md` | دالة |
| `مكدوكس_جوبيتير_نبكونفيرت_2_نب_2_هتمل` | `mkdocs_jupyter.nbconvert2.nb2html` | دالة |
| `مكدوكس_جوبيتير_وتيلس_سلوجيفي` | `mkdocs_jupyter.utils.slugify` | دالة |
