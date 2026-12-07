# مكتبة sqlalchemy_citext للغة APL

مكتبة citext للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `citext`.

## التثبيت

```
عمار مكتبة تحميل sqlalchemy_citext
```

أو من داخل مشروعك:

```apl
استورد citext
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `citext`، فلازم تكون متسطبة:

```
pip install sqlalchemy-citext
```

## الكلمات اللي بتضيفها

**6 عنصراً عربياً** (الدوال: 6، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيتيكست_CI_نص` | `citext.CIText` | دالة |
| `سيتيكست_CI_نص_بيند_بروسيسور` | `citext.CIText.bind_processor` | دالة |
| `سيتيكست_CI_نص_جلب_كول_سبيك` | `citext.CIText.get_col_spec` | دالة |
| `سيتيكست_CI_نص_ليتيرال_بروسيسور` | `citext.CIText.literal_processor` | دالة |
| `سيتيكست_CI_نص_نتيجة_بروسيسور` | `citext.CIText.result_processor` | دالة |
| `سيتيكست_ريجيستير_سيتيكست_اري` | `citext.register_citext_array` | دالة |
