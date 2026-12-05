"""مولّد تلقائياً — مكتبة arize_otel لـ APL.

مكتبة arize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARIZE_OTEL_FUNCS = {
    "اريز_وتيل_بلوب_اريز_بلوب_وبلودير": "arize.otel.blob.ArizeBlobUploader",
    "اريز_وتيل_بلوب_اريز_بلوب_وبلودير_شوتدون": "arize.otel.blob.ArizeBlobUploader.shutdown",
    "اريز_وتيل_بلوب_اريز_بلوب_وبلودير_وبلود": "arize.otel.blob.ArizeBlobUploader.upload",
    "اريز_وتيل_بلوب_بلوب": "arize.otel.blob.Blob",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_جرانت": "arize.otel.blob_client.types.BlobGrant",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ديستيناتيون": "arize.otel.blob_client.types.BlobDestination",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس": "arize.otel.blob_client.types.BlobStatus",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ميتاداتا": "arize.otel.blob_client.types.BlobMetadata",
    "اريز_وتيل_بلوب_كلينت_أنواع_يكسيستينج_بلوب_ريفيرينك": "arize.otel.blob_client.types.ExistingBlobReference",
    "اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت": "arize.otel.blob_client.client.ArizeBlobClient",
    "اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_أغلق": "arize.otel.blob_client.client.ArizeBlobClient.close",
    "اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_جلب_ستاتوس": "arize.otel.blob_client.client.ArizeBlobClient.get_status",
    "اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_ريكويست_وبلود": "arize.otel.blob_client.client.ArizeBlobClient.request_upload",
    "اريز_وتيل_بلوب_كلينت_كلينت_اريز_بلوب_كلينت_وبلود_بايتات": "arize.otel.blob_client.client.ArizeBlobClient.upload_bytes",
    "اريز_وتيل_بلوب_كلينت_يرورس_بلوب_HTTP_خطأ": "arize.otel.blob_client.errors.BlobHTTPError",
    "اريز_وتيل_بلوب_كلينت_يرورس_بلوب_بروتوكول_خطأ": "arize.otel.blob_client.errors.BlobProtocolError",
    "اريز_وتيل_بلوب_كلينت_يرورس_بلوب_ترانسبورت_خطأ": "arize.otel.blob_client.errors.BlobTransportError",
    "اريز_وتيل_بلوب_كلينت_يرورس_بلوب_كلينت_خطأ": "arize.otel.blob_client.errors.BlobClientError",
    "اريز_وتيل_بلوب_كلينت_يرورس_بلوب_وبلود_خطأ": "arize.otel.blob_client.errors.BlobUploadError",
    "اريز_وتيل_سيتينجس_بارس_بروجيكت_نوع": "arize.otel.settings.parse_project_type",
    "اريز_وتيل_سيتينجس_جلب_ينف_اريز_ابي_مفتاح": "arize.otel.settings.get_env_arize_api_key",
    "اريز_وتيل_سيتينجس_جلب_ينف_اريز_سباك_يد": "arize.otel.settings.get_env_arize_space_id",
    "اريز_وتيل_سيتينجس_جلب_ينف_بروجيكت_اسم": "arize.otel.settings.get_env_project_name",
    "اريز_وتيل_سيتينجس_جلب_ينف_بروجيكت_نوع": "arize.otel.settings.get_env_project_type",
    "اريز_وتيل_سيتينجس_جلب_ينف_بلوب_يندبوينت": "arize.otel.settings.get_env_blob_endpoint",
    "اريز_وتيل_سيتينجس_جلب_ينف_كوليكتور_يندبوينت": "arize.otel.settings.get_env_collector_endpoint",
    "اريز_وتيل_وتيل_GRPC_سبان_يكسبورتير": "arize.otel.otel.GRPCSpanExporter",
    "اريز_وتيل_وتيل_GRPC_سبان_يكسبورتير_هيديرس": "arize.otel.otel.GRPCSpanExporter.headers",
    "اريز_وتيل_وتيل_HTTP_سبان_يكسبورتير": "arize.otel.otel.HTTPSpanExporter",
    "اريز_وتيل_وتيل_HTTP_سبان_يكسبورتير_هيديرس": "arize.otel.otel.HTTPSpanExporter.headers",
    "اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور": "arize.otel.otel.ArizeRoutingSpanProcessor",
    "اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_شوتدون": "arize.otel.otel.ArizeRoutingSpanProcessor.shutdown",
    "اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_عند_بدء": "arize.otel.otel.ArizeRoutingSpanProcessor.on_start",
    "اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_عند_نهاية": "arize.otel.otel.ArizeRoutingSpanProcessor.on_end",
    "اريز_وتيل_وتيل_اريز_راوتينج_سبان_بروسيسور_فورك_فلوش": "arize.otel.otel.ArizeRoutingSpanProcessor.force_flush",
    "اريز_وتيل_وتيل_باتش_سبان_بروسيسور": "arize.otel.otel.BatchSpanProcessor",
    "اريز_وتيل_وتيل_تراسير_بروفيدير": "arize.otel.otel.TracerProvider",
    "اريز_وتيل_وتيل_تراسير_بروفيدير_أضف_سبان_بروسيسور": "arize.otel.otel.TracerProvider.add_span_processor",
    "اريز_وتيل_وتيل_ترانسبورت": "arize.otel.otel.Transport",
    "اريز_وتيل_وتيل_ريجيستير": "arize.otel.otel.register",
    "اريز_وتيل_وتيل_ريجيستير_ويث_راوتينج": "arize.otel.otel.register_with_routing",
    "اريز_وتيل_وتيل_سيمبل_سبان_بروسيسور": "arize.otel.otel.SimpleSpanProcessor",
    "اريز_وتيل_وتيل_ضبط_راوتينج_كونتيكست": "arize.otel.otel.set_routing_context",
    "اريز_وتيل_وتيل_يندبوينت": "arize.otel.otel.Endpoint",
}

ARIZE_OTEL_CONSTS = {
    "اريز_وتيل_ARIZE_SPACE_ID_ATTR": "arize.otel.ARIZE_SPACE_ID_ATTR",
    "اريز_وتيل_ARIZE_بروجيكت_NAME_ATTR": "arize.otel.ARIZE_PROJECT_NAME_ATTR",
    "اريز_وتيل_ARIZE_بروجيكت_TYPE_ATTR": "arize.otel.ARIZE_PROJECT_TYPE_ATTR",
    "اريز_وتيل_بروجيكت_NAME": "arize.otel.PROJECT_NAME",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس_ريكويستيد": "arize.otel.blob_client.types.BlobStatus.REQUESTED",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس_سوكسيسفول": "arize.otel.blob_client.types.BlobStatus.SUCCESSFUL",
    "اريز_وتيل_بلوب_كلينت_أنواع_بلوب_ستاتوس_فيليد": "arize.otel.blob_client.types.BlobStatus.FAILED",
    "اريز_وتيل_سيتينجس_ENV_ARIZE_API_KEY": "arize.otel.settings.ENV_ARIZE_API_KEY",
    "اريز_وتيل_سيتينجس_ENV_ARIZE_BLOB_يندبوينت": "arize.otel.settings.ENV_ARIZE_BLOB_ENDPOINT",
    "اريز_وتيل_سيتينجس_ENV_ARIZE_SPACE_ID": "arize.otel.settings.ENV_ARIZE_SPACE_ID",
    "اريز_وتيل_سيتينجس_ENV_ARIZE_بروجيكت_NAME": "arize.otel.settings.ENV_ARIZE_PROJECT_NAME",
    "اريز_وتيل_سيتينجس_ENV_ARIZE_بروجيكت_TYPE": "arize.otel.settings.ENV_ARIZE_PROJECT_TYPE",
    "اريز_وتيل_سيتينجس_ENV_ARIZE_كوليكتور_يندبوينت": "arize.otel.settings.ENV_ARIZE_COLLECTOR_ENDPOINT",
    "اريز_وتيل_سيتينجس_افتراضي_بروجيكت_TYPE": "arize.otel.settings.DEFAULT_PROJECT_TYPE",
    "اريز_وتيل_وتيل_ARIZE_SPACE_ID_ATTR": "arize.otel.otel.ARIZE_SPACE_ID_ATTR",
    "اريز_وتيل_وتيل_ARIZE_بروجيكت_NAME_ATTR": "arize.otel.otel.ARIZE_PROJECT_NAME_ATTR",
    "اريز_وتيل_وتيل_ARIZE_بروجيكت_TYPE_ATTR": "arize.otel.otel.ARIZE_PROJECT_TYPE_ATTR",
    "اريز_وتيل_وتيل_ENV_ARIZE_API_KEY": "arize.otel.otel.ENV_ARIZE_API_KEY",
    "اريز_وتيل_وتيل_ENV_ARIZE_SPACE_ID": "arize.otel.otel.ENV_ARIZE_SPACE_ID",
    "اريز_وتيل_وتيل_ENV_ARIZE_بروجيكت_NAME": "arize.otel.otel.ENV_ARIZE_PROJECT_NAME",
    "اريز_وتيل_وتيل_SDK_باكاج_NAME": "arize.otel.otel.SDK_PACKAGE_NAME",
    "اريز_وتيل_وتيل_SDK_لانجواج": "arize.otel.otel.SDK_LANGUAGE",
    "اريز_وتيل_وتيل_بروجيكت_NAME": "arize.otel.otel.PROJECT_NAME",
    "اريز_وتيل_وتيل_بيثون_فيرسيون": "arize.otel.otel.PYTHON_VERSION",
    "اريز_وتيل_وتيل_ترانسبورت_GRPC": "arize.otel.otel.Transport.GRPC",
    "اريز_وتيل_وتيل_ترانسبورت_HTTP": "arize.otel.otel.Transport.HTTP",
    "اريز_وتيل_وتيل_ترانسبورت_HTTPS": "arize.otel.otel.Transport.HTTPS",
    "اريز_وتيل_وتيل_يندبوينت_ARIZE": "arize.otel.otel.Endpoint.ARIZE",
    "اريز_وتيل_وتيل_يندبوينت_ARIZE_يوروب": "arize.otel.otel.Endpoint.ARIZE_EUROPE",
}

IMPORT_MODULES = ['arize', 'arize.otel', 'arize.otel.blob', 'arize.otel.blob_client.client', 'arize.otel.blob_client.errors', 'arize.otel.blob_client.types', 'arize.otel.otel', 'arize.otel.settings']
IMPORT_CHECK = r"(?<![\w.])(?:arize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARIZE_OTEL_HELP = [
    "# arize_otel - مكتبة arize للغة APL",
]

_ARIZE_OTEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arize_otel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARIZE_OTEL_CONSTS:
        return ARIZE_OTEL_CONSTS[word]
    if word in ARIZE_OTEL_FUNCS:
        return ARIZE_OTEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARIZE_OTEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARIZE_OTEL_TOKEN.sub(_arize_otel_replace, text)
