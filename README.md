Last updated: 2026-12-05

# مكتبة arize_otel للغة APL

مكتبة arize للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `arize`.

## التثبيت

```
عمار مكتبة تحميل arize_otel
```

أو من داخل مشروعك:

```apl
استورد arize
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `arize`، فلازم تكون متسطبة:

```
pip install arize-otel
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 44، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اريز_وتيل_بلوب_اريز_بلوب_وبلودير` | `arize.otel.blob.ArizeBlobUploader` | دالة |
| `اريز_وتيل_بلوب_اريز_بلوب_وبلودير_شوتدون` | `arize.otel.blob.ArizeBlobUploader.shutdown` | دالة |
| `اريز_وتيل_بلوب_اريز_بلوب_وبلودير_وبلود` | `arize.otel.blob.ArizeBlobUploader.upload` | دالة |
| `اريز_وتيل_بلوب_بلوب` | `arize.otel.blob.Blob` | دالة |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_جرانت` | `arize.otel.blob_client.types.BlobGrant` | دالة |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ديستيناتيون` | `arize.otel.blob_client.types.BlobDestination` | دالة |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس` | `arize.otel.blob_client.types.BlobStatus` | دالة |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ميتاداتا` | `arize.otel.blob_client.types.BlobMetadata` | دالة |
| `اريز_وتيل_بلوب_كلينت_أنواع_يكسيستينج_بلوب_ريفيرينك` | `arize.otel.blob_client.types.ExistingBlobReference` | دالة |
| `اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت` | `arize.otel.blob_client.client.ArizeBlobClient` | دالة |
| `اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_أغلق` | `arize.otel.blob_client.client.ArizeBlobClient.close` | دالة |
| `اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_جلب_ستاتوس` | `arize.otel.blob_client.client.ArizeBlobClient.get_status` | دالة |
| `اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_ريكويست_وبلود` | `arize.otel.blob_client.client.ArizeBlobClient.request_upload` | دالة |
| `اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_وبلود_بايتات` | `arize.otel.blob_client.client.ArizeBlobClient.upload_bytes` | دالة |
| `اريز_وتيل_بلوب_كلينت_يرورس_بلوب_HTTP_خطأ` | `arize.otel.blob_client.errors.BlobHTTPError` | دالة |
| `اريز_وتيل_بلوب_كلينت_يرورس_بلوب_بروتوكول_خطأ` | `arize.otel.blob_client.errors.BlobProtocolError` | دالة |
| `اريز_وتيل_بلوب_كلينت_يرورس_بلوب_ترانسبورت_خطأ` | `arize.otel.blob_client.errors.BlobTransportError` | دالة |
| `اريز_وتيل_بلوب_كلينت_يرورس_بلوب_كلينت_خطأ` | `arize.otel.blob_client.errors.BlobClientError` | دالة |
| `اريز_وتيل_بلوب_كلينت_يرورس_بلوب_وبلود_خطأ` | `arize.otel.blob_client.errors.BlobUploadError` | دالة |
| `اريز_وتيل_سيتينجس_بارس_بروجيكت_نوع` | `arize.otel.settings.parse_project_type` | دالة |
| `اريز_وتيل_سيتينجس_جلب_ينف_اريز_ابي_مفتاح` | `arize.otel.settings.get_env_arize_api_key` | دالة |
| `اريز_وتيل_سيتينجس_جلب_ينف_اريز_سباك_يد` | `arize.otel.settings.get_env_arize_space_id` | دالة |
| `اريز_وتيل_سيتينجس_جلب_ينف_بروجيكت_اسم` | `arize.otel.settings.get_env_project_name` | دالة |
| `اريز_وتيل_سيتينجس_جلب_ينف_بروجيكت_نوع` | `arize.otel.settings.get_env_project_type` | دالة |
| `اريز_وتيل_سيتينجس_جلب_ينف_بلوب_يندبوينت` | `arize.otel.settings.get_env_blob_endpoint` | دالة |
| `اريز_وتيل_سيتينجس_جلب_ينف_كوليكتور_يندبوينت` | `arize.otel.settings.get_env_collector_endpoint` | دالة |
| `اريز_وتيل_وتيل_GRPC_سبان_يكسبورتير` | `arize.otel.otel.GRPCSpanExporter` | دالة |
| `اريز_وتيل_وتيل_GRPC_سبان_يكسبورتير_هيديرس` | `arize.otel.otel.GRPCSpanExporter.headers` | دالة |
| `اريز_وتيل_وتيل_HTTP_سبان_يكسبورتير` | `arize.otel.otel.HTTPSpanExporter` | دالة |
| `اريز_وتيل_وتيل_HTTP_سبان_يكسبورتير_هيديرس` | `arize.otel.otel.HTTPSpanExporter.headers` | دالة |
| `اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور` | `arize.otel.otel.ArizeRoutingSpanProcessor` | دالة |
| `اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_شوتدون` | `arize.otel.otel.ArizeRoutingSpanProcessor.shutdown` | دالة |
| `اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_عند_بدء` | `arize.otel.otel.ArizeRoutingSpanProcessor.on_start` | دالة |
| `اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_عند_نهاية` | `arize.otel.otel.ArizeRoutingSpanProcessor.on_end` | دالة |
| `اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_فورك_فلوش` | `arize.otel.otel.ArizeRoutingSpanProcessor.force_flush` | دالة |
| `اريز_وتيل_وتيل_باتش_سبان_بروسيسور` | `arize.otel.otel.BatchSpanProcessor` | دالة |
| `اريز_وتيل_وتيل_تراسير_بروفيدير` | `arize.otel.otel.TracerProvider` | دالة |
| `اريز_وتيل_وتيل_تراسير_بروفيدير_أضف_سبان_بروسيسور` | `arize.otel.otel.TracerProvider.add_span_processor` | دالة |
| `اريز_وتيل_وتيل_ترانسبورت` | `arize.otel.otel.Transport` | دالة |
| `اريز_وتيل_وتيل_ريجيستير` | `arize.otel.otel.register` | دالة |
| `اريز_وتيل_وتيل_ريجيستير_ويث_راوتينج` | `arize.otel.otel.register_with_routing` | دالة |
| `اريز_وتيل_وتيل_سيمبل_سبان_بروسيسور` | `arize.otel.otel.SimpleSpanProcessor` | دالة |
| `اريز_وتيل_وتيل_ضبط_راوتينج_كونتيكست` | `arize.otel.otel.set_routing_context` | دالة |
| `اريز_وتيل_وتيل_يندبوينت` | `arize.otel.otel.Endpoint` | دالة |
| `اريز_وتيل_ARIZE_SPACE_ID_ATTR` | `arize.otel.ARIZE_SPACE_ID_ATTR` | ثابت |
| `اريز_وتيل_ARIZE_بروجيكت_NAME_ATTR` | `arize.otel.ARIZE_PROJECT_NAME_ATTR` | ثابت |
| `اريز_وتيل_ARIZE_بروجيكت_TYPE_ATTR` | `arize.otel.ARIZE_PROJECT_TYPE_ATTR` | ثابت |
| `اريز_وتيل_بروجيكت_NAME` | `arize.otel.PROJECT_NAME` | ثابت |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس_ريكويستيد` | `arize.otel.blob_client.types.BlobStatus.REQUESTED` | ثابت |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس_سوكسيسفول` | `arize.otel.blob_client.types.BlobStatus.SUCCESSFUL` | ثابت |
| `اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس_فيليد` | `arize.otel.blob_client.types.BlobStatus.FAILED` | ثابت |
| `اريز_وتيل_سيتينجس_ENV_ARIZE_API_KEY` | `arize.otel.settings.ENV_ARIZE_API_KEY` | ثابت |
| `اريز_وتيل_سيتينجس_ENV_ARIZE_BLOB_يندبوينت` | `arize.otel.settings.ENV_ARIZE_BLOB_ENDPOINT` | ثابت |
| `اريز_وتيل_سيتينجس_ENV_ARIZE_SPACE_ID` | `arize.otel.settings.ENV_ARIZE_SPACE_ID` | ثابت |
| `اريز_وتيل_سيتينجس_ENV_ARIZE_بروجيكت_NAME` | `arize.otel.settings.ENV_ARIZE_PROJECT_NAME` | ثابت |
| `اريز_وتيل_سيتينجس_ENV_ARIZE_بروجيكت_TYPE` | `arize.otel.settings.ENV_ARIZE_PROJECT_TYPE` | ثابت |
| `اريز_وتيل_سيتينجس_ENV_ARIZE_كوليكتور_يندبوينت` | `arize.otel.settings.ENV_ARIZE_COLLECTOR_ENDPOINT` | ثابت |
| `اريز_وتيل_سيتينجس_افتراضي_بروجيكت_TYPE` | `arize.otel.settings.DEFAULT_PROJECT_TYPE` | ثابت |
| `اريز_وتيل_وتيل_ARIZE_SPACE_ID_ATTR` | `arize.otel.otel.ARIZE_SPACE_ID_ATTR` | ثابت |
| `اريز_وتيل_وتيل_ARIZE_بروجيكت_NAME_ATTR` | `arize.otel.otel.ARIZE_PROJECT_NAME_ATTR` | ثابت |
| `اريز_وتيل_وتيل_ARIZE_بروجيكت_TYPE_ATTR` | `arize.otel.otel.ARIZE_PROJECT_TYPE_ATTR` | ثابت |
| `اريز_وتيل_وتيل_ENV_ARIZE_API_KEY` | `arize.otel.otel.ENV_ARIZE_API_KEY` | ثابت |
| `اريز_وتيل_وتيل_ENV_ARIZE_SPACE_ID` | `arize.otel.otel.ENV_ARIZE_SPACE_ID` | ثابت |
| `اريز_وتيل_وتيل_ENV_ARIZE_بروجيكت_NAME` | `arize.otel.otel.ENV_ARIZE_PROJECT_NAME` | ثابت |
| `اريز_وتيل_وتيل_SDK_باكاج_NAME` | `arize.otel.otel.SDK_PACKAGE_NAME` | ثابت |
| `اريز_وتيل_وتيل_SDK_لانجواج` | `arize.otel.otel.SDK_LANGUAGE` | ثابت |
| `اريز_وتيل_وتيل_بروجيكت_NAME` | `arize.otel.otel.PROJECT_NAME` | ثابت |
| `اريز_وتيل_وتيل_بيثون_فيرسيون` | `arize.otel.otel.PYTHON_VERSION` | ثابت |
| `اريز_وتيل_وتيل_ترانسبورت_GRPC` | `arize.otel.otel.Transport.GRPC` | ثابت |
| `اريز_وتيل_وتيل_ترانسبورت_HTTP` | `arize.otel.otel.Transport.HTTP` | ثابت |
| `اريز_وتيل_وتيل_ترانسبورت_HTTPS` | `arize.otel.otel.Transport.HTTPS` | ثابت |
| `اريز_وتيل_وتيل_يندبوينت_ARIZE` | `arize.otel.otel.Endpoint.ARIZE` | ثابت |
| `اريز_وتيل_وتيل_يندبوينت_ARIZE_يوروب` | `arize.otel.otel.Endpoint.ARIZE_EUROPE` | ثابت |
