Last updated: 2026-12-08

# مكتبة openclassifier للغة APL

مكتبة openclassifier للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openclassifier`.

## التثبيت

```
عمار مكتبة تحميل openclassifier
```

أو من داخل مشروعك:

```apl
استورد openclassifier
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openclassifier`، فلازم تكون متسطبة:

```
pip install openclassifier
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 34، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينكلاسيفير_أنواع_API_خطأ` | `openclassifier.types.APIError` | دالة |
| `وبينكلاسيفير_أنواع_PDF_أساس_64_ينبوت` | `openclassifier.types.PDFBase64Input` | دالة |
| `وبينكلاسيفير_أنواع_PDF_باج_نتيجة` | `openclassifier.types.PDFPageResult` | دالة |
| `وبينكلاسيفير_أنواع_PDF_كلاسيفي_بارامس` | `openclassifier.types.PDFClassifyParams` | دالة |
| `وبينكلاسيفير_أنواع_PDF_كلاسيفي_ريسبونس` | `openclassifier.types.PDFClassifyResponse` | دالة |
| `وبينكلاسيفير_أنواع_باج_مدى` | `openclassifier.types.PageRange` | دالة |
| `وبينكلاسيفير_أنواع_بدفورل_ينبوت` | `openclassifier.types.PDFURLInput` | دالة |
| `وبينكلاسيفير_أنواع_خطأ_ريسبونس` | `openclassifier.types.ErrorResponse` | دالة |
| `وبينكلاسيفير_أنواع_دوكومينت_لابيل_نتيجة` | `openclassifier.types.DocumentLabelResult` | دالة |
| `وبينكلاسيفير_أنواع_سينجل_لابيل_نتيجة` | `openclassifier.types.SingleLabelResult` | دالة |
| `وبينكلاسيفير_أنواع_مولتي_لابيل_نتيجة` | `openclassifier.types.MultiLabelResult` | دالة |
| `وبينكلاسيفير_أنواع_نص_كلاسيفي_بارامس` | `openclassifier.types.TextClassifyParams` | دالة |
| `وبينكلاسيفير_أنواع_نص_كلاسيفي_ريسبونس` | `openclassifier.types.TextClassifyResponse` | دالة |
| `وبينكلاسيفير_أنواع_يماج_URL_ينبوت` | `openclassifier.types.ImageURLInput` | دالة |
| `وبينكلاسيفير_أنواع_يماج_أساس_64_ينبوت` | `openclassifier.types.ImageBase64Input` | دالة |
| `وبينكلاسيفير_أنواع_يماج_كلاسيفي_بارامس` | `openclassifier.types.ImageClassifyParams` | دالة |
| `وبينكلاسيفير_أنواع_يماج_كلاسيفي_ريسبونس` | `openclassifier.types.ImageClassifyResponse` | دالة |
| `وبينكلاسيفير_أنواع_يماج_كلاسيفي_نتيجة` | `openclassifier.types.ImageClassifyResult` | دالة |
| `وبينكلاسيفير_كلاسيفي_كلاسيفي` | `openclassifier.classify.Classify` | دالة |
| `وبينكلاسيفير_كلاسيفي_كلاسيفي_بدف` | `openclassifier.classify.Classify.pdf` | دالة |
| `وبينكلاسيفير_كلاسيفي_كلاسيفي_نص` | `openclassifier.classify.Classify.text` | دالة |
| `وبينكلاسيفير_كلاسيفي_كلاسيفي_يماج` | `openclassifier.classify.Classify.image` | دالة |
| `وبينكلاسيفير_كلينت_افتح_كلاسيفير` | `openclassifier.client.OpenClassifier` | دالة |
| `وبينكلاسيفير_كلينت_افتح_كلاسيفير_أغلق` | `openclassifier.client.OpenClassifier.close` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_API_خطأ` | `openclassifier.exceptions.APIError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_افتح_كلاسيفير_خطأ` | `openclassifier.exceptions.OpenClassifierError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `openclassifier.exceptions.AuthenticationError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_ريس_فور_خطأ` | `openclassifier.exceptions.raise_for_error` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_كلاسيفيكاتيون_خطأ` | `openclassifier.exceptions.ClassificationError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_كونيكتيون_خطأ` | `openclassifier.exceptions.ConnectionError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_معدل_حد_خطأ` | `openclassifier.exceptions.RateLimitError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_مهلة_خطأ` | `openclassifier.exceptions.TimeoutError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_ينسوفيسينت_بالانك_خطأ` | `openclassifier.exceptions.InsufficientBalanceError` | دالة |
| `وبينكلاسيفير_يكسيبتيونس_ينفاليد_ريكويست_خطأ` | `openclassifier.exceptions.InvalidRequestError` | دالة |
| `وبينكلاسيفير_كلاسيفي_TYPE_تشيكينج` | `openclassifier.classify.TYPE_CHECKING` | ثابت |
