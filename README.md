# مكتبة igwn_auth_utils للغة APL

مكتبة igwn_auth_utils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `igwn_auth_utils`.

## التثبيت

```
عمار مكتبة تحميل igwn_auth_utils
```

أو من داخل مشروعك:

```apl
استورد igwn_auth_utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `igwn_auth_utils`، فلازم تكون متسطبة:

```
pip install igwn-auth-utils
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 23، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يجون_اوث_وتيلس_خطأ_يجون_اوث_خطأ` | `igwn_auth_utils.error.IgwnAuthError` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_HTTP_سي_توكين_اوث` | `igwn_auth_utils.requests.HTTPSciTokenAuth` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_HTTP_سي_توكين_اوث_جد_توكين` | `igwn_auth_utils.requests.HTTPSciTokenAuth.find_token` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_ريكويست` | `igwn_auth_utils.requests.request` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_سيسيون` | `igwn_auth_utils.requests.Session` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_سيسيون_اوث_ميكسين` | `igwn_auth_utils.requests.SessionAuthMixin` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_سيسيون_خطأ_ميكسين` | `igwn_auth_utils.requests.SessionErrorMixin` | دالة |
| `يجون_اوث_وتيلس_ريكويستس_سيسيون_ريكويست` | `igwn_auth_utils.requests.Session.request` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_افتراضي_بيرير_توكين_ملف` | `igwn_auth_utils.scitokens.default_bearer_token_file` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_تارجيت_اودينك` | `igwn_auth_utils.scitokens.target_audience` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_توكين_اوثوريزاتيون_هيدير` | `igwn_auth_utils.scitokens.token_authorization_header` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_جد_توكين` | `igwn_auth_utils.scitokens.find_token` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_جلب_سيتوكين` | `igwn_auth_utils.scitokens.get_scitoken` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_حمّل_توكين_ملف` | `igwn_auth_utils.scitokens.load_token_file` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_ديسيرياليز_توكين` | `igwn_auth_utils.scitokens.deserialize_token` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_هل_فاليد_توكين` | `igwn_auth_utils.scitokens.is_valid_token` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_ينفورسير` | `igwn_auth_utils.scitokens.Enforcer` | دالة |
| `يجون_اوث_وتيلس_كس_509_جد_كريدينتيالس` | `igwn_auth_utils.x509.find_credentials` | دالة |
| `يجون_اوث_وتيلس_كس_509_حمّل_كس_509_سيرتيفيكات_ملف` | `igwn_auth_utils.x509.load_x509_certificate_file` | دالة |
| `يجون_اوث_وتيلس_كس_509_فاليدات_سيرتيفيكات` | `igwn_auth_utils.x509.validate_certificate` | دالة |
| `يجون_اوث_وتيلس_كس_509_كس_509_ديبريكاتيون` | `igwn_auth_utils.x509.x509_deprecation` | دالة |
| `يجون_اوث_وتيلس_كس_509_هل_فاليد_سيرتيفيكات` | `igwn_auth_utils.x509.is_valid_certificate` | دالة |
| `يجون_اوث_وتيلس_كيربيروس_كينيت` | `igwn_auth_utils.kerberos.kinit` | دالة |
| `يجون_اوث_وتيلس_سيتوكينس_نوافذ` | `igwn_auth_utils.scitokens.WINDOWS` | ثابت |
| `يجون_اوث_وتيلس_كس_509_X509_ديبريكاتيون_دوكسترينج_وارنينج` | `igwn_auth_utils.x509.X509_DEPRECATION_DOCSTRING_WARNING` | ثابت |
| `يجون_اوث_وتيلس_كس_509_X509_ديبريكاتيون_ميساج` | `igwn_auth_utils.x509.X509_DEPRECATION_MESSAGE` | ثابت |
| `يجون_اوث_وتيلس_كيربيروس_BAD_كيتاب_بيرميسيونس` | `igwn_auth_utils.kerberos.BAD_KEYTAB_PERMISSIONS` | ثابت |
