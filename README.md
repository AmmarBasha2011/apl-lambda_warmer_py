Last updated: 2026-12-07

# مكتبة lambda_warmer_py للغة APL

مكتبة lambdawarmer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lambdawarmer`.

## التثبيت

```
عمار مكتبة تحميل lambda_warmer_py
```

أو من داخل مشروعك:

```apl
استورد lambdawarmer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lambdawarmer`، فلازم تكون متسطبة:

```
pip install lambda-warmer-py
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 11، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لامبداوارمير_سجل_كورينت_حالة` | `lambdawarmer.log_current_state` | دالة |
| `لامبداوارمير_فاكيس_جلب_كلينت` | `lambdawarmer.fakes.get_client` | دالة |
| `لامبداوارمير_فاكيس_جلب_كونتيكست` | `lambdawarmer.fakes.get_context` | دالة |
| `لامبداوارمير_فاكيس_فاك_كلاودواتش_كلينت` | `lambdawarmer.fakes.FakeCloudwatchClient` | دالة |
| `لامبداوارمير_فاكيس_فاك_كلاودواتش_كلينت_بوت_متري_بيانات` | `lambdawarmer.fakes.FakeCloudwatchClient.put_metric_data` | دالة |
| `لامبداوارمير_فاكيس_فاك_لامبدا_كلينت` | `lambdawarmer.fakes.FakeLambdaClient` | دالة |
| `لامبداوارمير_فاكيس_فاك_لامبدا_كلينت_ينفوك` | `lambdawarmer.fakes.FakeLambdaClient.invoke` | دالة |
| `لامبداوارمير_فاكيس_فاك_لوجير` | `lambdawarmer.fakes.FakeLogger` | دالة |
| `لامبداوارمير_فاكيس_فاك_لوجير_معلومات` | `lambdawarmer.fakes.FakeLogger.info` | دالة |
| `لامبداوارمير_وارمير` | `lambdawarmer.warmer` | دالة |
| `لامبداوارمير_وارمير_فان_اوت` | `lambdawarmer.warmer_fan_out` | دالة |
