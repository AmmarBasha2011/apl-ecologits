"""مولّد تلقائياً — مكتبة ecologits لـ APL.

مكتبة ecologits للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecologits، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECOLOGITS_FUNCS = {
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_اسينك_ميساج_تدفق": "ecologits.tracers.anthropic_tracer.AsyncMessageStream",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_اسينك_ميساج_تدفق_ماناجير": "ecologits.tracers.anthropic_tracer.AsyncMessageStreamManager",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_انثروبيك_اسينك_تدفق_تشات_غلاف": "ecologits.tracers.anthropic_tracer.anthropic_async_stream_chat_wrapper",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_انثروبيك_اسينك_تشات_غلاف": "ecologits.tracers.anthropic_tracer.anthropic_async_chat_wrapper",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_انثروبيك_تدفق_تشات_غلاف": "ecologits.tracers.anthropic_tracer.anthropic_stream_chat_wrapper",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_انثروبيك_تشات_غلاف": "ecologits.tracers.anthropic_tracer.anthropic_chat_wrapper",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_انثروبيك_ينسترومينتور": "ecologits.tracers.anthropic_tracer.AnthropicInstrumentor",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_انثروبيك_ينسترومينتور_ينسترومينت": "ecologits.tracers.anthropic_tracer.AnthropicInstrumentor.instrument",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_ميساج": "ecologits.tracers.anthropic_tracer.Message",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_ميساج_تدفق": "ecologits.tracers.anthropic_tracer.MessageStream",
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_ميساج_تدفق_ماناجير": "ecologits.tracers.anthropic_tracer.MessageStreamManager",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_تشات_كومبليتيون_اوتبوت": "ecologits.tracers.huggingface_tracer.ChatCompletionOutput",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_تشات_كومبليتيون_تدفق_اوتبوت": "ecologits.tracers.huggingface_tracer.ChatCompletionStreamOutput",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_اسينك_تشات_غلاف": "ecologits.tracers.huggingface_tracer.huggingface_async_chat_wrapper",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_اسينك_تشات_غلاف_تدفق": "ecologits.tracers.huggingface_tracer.huggingface_async_chat_wrapper_stream",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_اسينك_تشات_غلاف_نون_تدفق": "ecologits.tracers.huggingface_tracer.huggingface_async_chat_wrapper_non_stream",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_تشات_غلاف": "ecologits.tracers.huggingface_tracer.huggingface_chat_wrapper",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_تشات_غلاف_تدفق": "ecologits.tracers.huggingface_tracer.huggingface_chat_wrapper_stream",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_تشات_غلاف_نون_تدفق": "ecologits.tracers.huggingface_tracer.huggingface_chat_wrapper_non_stream",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_ينسترومينتور": "ecologits.tracers.huggingface_tracer.HuggingfaceInstrumentor",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_هوجينجفاك_ينسترومينتور_ينسترومينت": "ecologits.tracers.huggingface_tracer.HuggingfaceInstrumentor.instrument",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_افتح_AI_ينسترومينتور": "ecologits.tracers.openai_tracer.OpenAIInstrumentor",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_افتح_AI_ينسترومينتور_ينسترومينت": "ecologits.tracers.openai_tracer.OpenAIInstrumentor.instrument",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_بارسيد_تشات_كومبليتيون": "ecologits.tracers.openai_tracer.ParsedChatCompletion",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_بارسيد_ريسبونس": "ecologits.tracers.openai_tracer.ParsedResponse",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_تشات_كومبليتيون": "ecologits.tracers.openai_tracer.ChatCompletion",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_تشات_كومبليتيون_مقطع": "ecologits.tracers.openai_tracer.ChatCompletionChunk",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_ريسبونس": "ecologits.tracers.openai_tracer.Response",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_تشات_بارس_غلاف": "ecologits.tracers.openai_tracer.openai_async_chat_parse_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_تشات_غلاف": "ecologits.tracers.openai_tracer.openai_async_chat_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_تشات_غلاف_أساس": "ecologits.tracers.openai_tracer.openai_async_chat_wrapper_base",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_تشات_غلاف_تدفق": "ecologits.tracers.openai_tracer.openai_async_chat_wrapper_stream",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_ريسبونسيس_بارس_غلاف": "ecologits.tracers.openai_tracer.openai_async_responses_parse_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_ريسبونسيس_غلاف": "ecologits.tracers.openai_tracer.openai_async_responses_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_ريسبونسيس_غلاف_أساس": "ecologits.tracers.openai_tracer.openai_async_responses_wrapper_base",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_اسينك_ريسبونسيس_غلاف_تدفق": "ecologits.tracers.openai_tracer.openai_async_responses_wrapper_stream",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_تشات_بارس_غلاف": "ecologits.tracers.openai_tracer.openai_chat_parse_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_تشات_غلاف": "ecologits.tracers.openai_tracer.openai_chat_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_تشات_غلاف_تدفق": "ecologits.tracers.openai_tracer.openai_chat_wrapper_stream",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_تشات_غلاف_نون_تدفق": "ecologits.tracers.openai_tracer.openai_chat_wrapper_non_stream",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_ريسبونسيس_بارس_غلاف": "ecologits.tracers.openai_tracer.openai_responses_parse_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_ريسبونسيس_غلاف": "ecologits.tracers.openai_tracer.openai_responses_wrapper",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_ريسبونسيس_غلاف_تدفق": "ecologits.tracers.openai_tracer.openai_responses_wrapper_stream",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_وبيني_ريسبونسيس_غلاف_نون_تدفق": "ecologits.tracers.openai_tracer.openai_responses_wrapper_non_stream",
    "يكولوجيتس_تراسيرس_وتيلس_اسينك_يمباكتس_تدفق": "ecologits.tracers.utils.AsyncImpactsStream",
    "يكولوجيتس_تراسيرس_وتيلس_لم_يمباكتس": "ecologits.tracers.utils.llm_impacts",
    "يكولوجيتس_تراسيرس_وتيلس_هل_راو_ريسبونس_ريكويست": "ecologits.tracers.utils.is_raw_response_request",
    "يكولوجيتس_تراسيرس_وتيلس_يمباكتس_اوتبوت": "ecologits.tracers.utils.ImpactsOutput",
    "يكولوجيتس_تراسيرس_وتيلس_يمباكتس_اوتبوت_أضف_وارنينج": "ecologits.tracers.utils.ImpactsOutput.add_warning",
    "يكولوجيتس_تراسيرس_وتيلس_يمباكتس_اوتبوت_أضف_يرورس": "ecologits.tracers.utils.ImpactsOutput.add_errors",
    "يكولوجيتس_تراسيرس_وتيلس_يمباكتس_تدفق": "ecologits.tracers.utils.ImpactsStream",
    "يكولوجيتس_تراكينج_جلب_اكتيف_تراكيرس": "ecologits.tracking.get_active_trackers",
    "يكولوجيتس_تراكينج_ريكورد_يمباكتس": "ecologits.tracking.record_impacts",
    "يكولوجيتس_تراكينج_هل_تراكينج_ينابليد": "ecologits.tracking.is_tracking_enabled",
    "يكولوجيتس_تراكينج_يمباكتس_تراكير": "ecologits.tracking.ImpactsTracker",
    "يكولوجيتس_ستاتوس_ميساجيس_خطأ_ميساج": "ecologits.status_messages.ErrorMessage",
    "يكولوجيتس_ستاتوس_ميساجيس_خطأ_ميساج_فروم_كود": "ecologits.status_messages.ErrorMessage.from_code",
    "يكولوجيتس_ستاتوس_ميساجيس_زون_نوت_ريجيستيريد_خطأ": "ecologits.status_messages.ZoneNotRegisteredError",
    "يكولوجيتس_ستاتوس_ميساجيس_موديل_ارتش_مولتيمودال_وارنينج": "ecologits.status_messages.ModelArchMultimodalWarning",
    "يكولوجيتس_ستاتوس_ميساجيس_موديل_ارتش_نوت_ريليسيد_وارنينج": "ecologits.status_messages.ModelArchNotReleasedWarning",
    "يكولوجيتس_ستاتوس_ميساجيس_موديل_اسم_فوزي_طابق_وارنينج": "ecologits.status_messages.ModelNameFuzzyMatchWarning",
    "يكولوجيتس_ستاتوس_ميساجيس_موديل_نوت_ريجيستيريد_خطأ": "ecologits.status_messages.ModelNotRegisteredError",
    "يكولوجيتس_ستاتوس_ميساجيس_وارنينج_ميساج": "ecologits.status_messages.WarningMessage",
    "يكولوجيتس_ستاتوس_ميساجيس_وارنينج_ميساج_فروم_كود": "ecologits.status_messages.WarningMessage.from_code",
    "يكولوجيتس_ستاتوس_ميساجيس_يليكتريسيتي_ميكس_AD_بي_افتراضي_وارنينج": "ecologits.status_messages.ElectricityMixADPeDefaultWarning",
    "يكولوجيتس_ستاتوس_ميساجيس_يليكتريسيتي_ميكس_PE_افتراضي_وارنينج": "ecologits.status_messages.ElectricityMixPEDefaultWarning",
    "يكولوجيتس_ستاتوس_ميساجيس_يليكتريسيتي_ميكس_WUE_افتراضي_وارنينج": "ecologits.status_messages.ElectricityMixWUEDefaultWarning",
    "يكولوجيتس_سجل_يكو_لوجيتس_لوجير": "ecologits.log.EcoLogitsLogger",
    "يكولوجيتس_سجل_يكو_لوجيتس_لوجير_خطأ_ونك": "ecologits.log.EcoLogitsLogger.error_once",
    "يكولوجيتس_سجل_يكو_لوجيتس_لوجير_ديبوج_ونك": "ecologits.log.EcoLogitsLogger.debug_once",
    "يكولوجيتس_سجل_يكو_لوجيتس_لوجير_كريتيكال_ونك": "ecologits.log.EcoLogitsLogger.critical_once",
    "يكولوجيتس_سجل_يكو_لوجيتس_لوجير_معلومات_ونك": "ecologits.log.EcoLogitsLogger.info_once",
    "يكولوجيتس_سجل_يكو_لوجيتس_لوجير_وارنينج_ونك": "ecologits.log.EcoLogitsLogger.warning_once",
    "يكولوجيتس_موديل_ريبوسيتوري_ارتشيتيكتور": "ecologits.model_repository.Architecture",
    "يكولوجيتس_موديل_ريبوسيتوري_ارتشيتيكتور_أنواع": "ecologits.model_repository.ArchitectureTypes",
    "يكولوجيتس_موديل_ريبوسيتوري_الياس": "ecologits.model_repository.Alias",
    "يكولوجيتس_موديل_ريبوسيتوري_باراميتيرس_مو_E": "ecologits.model_repository.ParametersMoE",
    "يكولوجيتس_موديل_ريبوسيتوري_بروفيديرس": "ecologits.model_repository.Providers",
    "يكولوجيتس_موديل_ريبوسيتوري_ديبلويمينت": "ecologits.model_repository.Deployment",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل": "ecologits.model_repository.Model",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل_ريبوسيتوري": "ecologits.model_repository.ModelRepository",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل_ريبوسيتوري_أضف_موديل": "ecologits.model_repository.ModelRepository.add_model",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل_ريبوسيتوري_جد_موديل": "ecologits.model_repository.ModelRepository.find_model",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل_ريبوسيتوري_فروم_جسون": "ecologits.model_repository.ModelRepository.from_json",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل_ريبوسيتوري_قائمة_موديلس": "ecologits.model_repository.ModelRepository.list_models",
    "يكولوجيتس_موديل_ريبوسيتوري_موديل_فروم_جسون": "ecologits.model_repository.Model.from_json",
    "يكولوجيتس_وتيلس_مدى_قيمة_مدى_قيمة": "ecologits.utils.range_value.RangeValue",
    "يكولوجيتس_وتيلس_مدى_قيمة_مدى_قيمة_تشيك_وردير": "ecologits.utils.range_value.RangeValue.check_order",
    "يكولوجيتس_يستيماتيونس_فيديو_بارس_ريسولوتيون": "ecologits.estimations.video.parse_resolution",
    "يكولوجيتس_يستيماتيونس_فيديو_بارس_قيمة_ور_مدى": "ecologits.estimations.video.parse_value_or_range",
    "يكولوجيتس_يستيماتيونس_فيديو_دوراتيون_إلى_فراميس": "ecologits.estimations.video.duration_to_frames",
    "يكولوجيتس_يستيماتيونس_فيديو_فيديو_يمباكتس": "ecologits.estimations.video.video_impacts",
    "يكولوجيتس_يستيماتيونس_نص_نص_يمباكتس": "ecologits.estimations.text.text_impacts",
    "يكولوجيتس_يكسيبتيونس_تراسير_ينيتياليزاتيون_خطأ": "ecologits.exceptions.TracerInitializationError",
    "يكولوجيتس_يكسيبتيونس_موديلينج_خطأ": "ecologits.exceptions.ModelingError",
    "يكولوجيتس_يكسيبتيونس_يكو_لوجيتس_خطأ": "ecologits.exceptions.EcoLogitsError",
    "يكولوجيتس_يليكتريسيتي_ميكس_ريبوسيتوري_يليكتريسيتي_ميكس": "ecologits.electricity_mix_repository.ElectricityMix",
    "يكولوجيتس_يليكتريسيتي_ميكس_ريبوسيتوري_يليكتريسيتي_ميكس_ريبوسيتوري": "ecologits.electricity_mix_repository.ElectricityMixRepository",
    "يكولوجيتس_يليكتريسيتي_ميكس_ريبوسيتوري_يليكتريسيتي_ميكس_ريبوسيتوري_جد_يليكتريسيتي_ميكس": "ecologits.electricity_mix_repository.ElectricityMixRepository.find_electricity_mix",
    "يكولوجيتس_يليكتريسيتي_ميكس_ريبوسيتوري_يليكتريسيتي_ميكس_ريبوسيتوري_فروم_جسون": "ecologits.electricity_mix_repository.ElectricityMixRepository.from_json",
    "يكولوجيتس_يليكتريسيتي_ميكس_ريبوسيتوري_يليكتريسيتي_ميكس_ريبوسيتوري_قائمة_يليكتريسيتي_ميكسيس": "ecologits.electricity_mix_repository.ElectricityMixRepository.list_electricity_mixes",
    "يكولوجيتس_يليكتريسيتي_ميكس_ريبوسيتوري_يليكتريسيتي_ميكس_فروم_جسون": "ecologits.electricity_mix_repository.ElectricityMix.from_json",
    "يكولوجيتس_يمباكتس_داج_DAG": "ecologits.impacts.dag.DAG",
    "يكولوجيتس_يمباكتس_داج_DAG_اسيت": "ecologits.impacts.dag.DAG.asset",
    "يكولوجيتس_يمباكتس_داج_DAG_بويلد_داج": "ecologits.impacts.dag.DAG.build_dag",
    "يكولوجيتس_يمباكتس_داج_DAG_يكسيكوت": "ecologits.impacts.dag.DAG.execute",
    "يكولوجيتس_يمباكتس_فيديو_جينيراتيون_لاتينسي": "ecologits.impacts.video.generation_latency",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_وساج_ادب": "ecologits.impacts.video.request_usage_adpe",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_وساج_بي": "ecologits.impacts.video.request_usage_pe",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_وساج_جوب": "ecologits.impacts.video.request_usage_gwp",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_وساج_وكف": "ecologits.impacts.video.request_usage_wcf",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_يمبوديد_ادب": "ecologits.impacts.video.request_embodied_adpe",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_يمبوديد_بي": "ecologits.impacts.video.request_embodied_pe",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_يمبوديد_جوب": "ecologits.impacts.video.request_embodied_gwp",
    "يكولوجيتس_يمباكتس_فيديو_ريكويست_ينيرجي": "ecologits.impacts.video.request_energy",
    "يكولوجيتس_يمباكتس_فيديو_سيرفير_اكسيليراتور_يمبوديد_ادب": "ecologits.impacts.video.server_accelerator_embodied_adpe",
    "يكولوجيتس_يمباكتس_فيديو_سيرفير_اكسيليراتور_يمبوديد_بي": "ecologits.impacts.video.server_accelerator_embodied_pe",
    "يكولوجيتس_يمباكتس_فيديو_سيرفير_اكسيليراتور_يمبوديد_جوب": "ecologits.impacts.video.server_accelerator_embodied_gwp",
    "يكولوجيتس_يمباكتس_فيديو_سيرفير_اكسيليراتور_ينيرجي": "ecologits.impacts.video.server_accelerator_energy",
    "يكولوجيتس_يمباكتس_فيديو_كومبوت_فيديو_يمباكتس": "ecologits.impacts.video.compute_video_impacts",
    "يكولوجيتس_يمباكتس_فيديو_كومبوت_فيديو_يمباكتس_داج": "ecologits.impacts.video.compute_video_impacts_dag",
    "يكولوجيتس_يمباكتس_لم_جبو_ريكويريد_عدد": "ecologits.impacts.llm.gpu_required_count",
    "يكولوجيتس_يمباكتس_لم_جبو_ينيرجي": "ecologits.impacts.llm.gpu_energy",
    "يكولوجيتس_يمباكتس_لم_جينيراتيون_لاتينسي": "ecologits.impacts.llm.generation_latency",
    "يكولوجيتس_يمباكتس_لم_ريكويست_وساج_ادب": "ecologits.impacts.llm.request_usage_adpe",
    "يكولوجيتس_يمباكتس_لم_ريكويست_وساج_بي": "ecologits.impacts.llm.request_usage_pe",
    "يكولوجيتس_يمباكتس_لم_ريكويست_وساج_جوب": "ecologits.impacts.llm.request_usage_gwp",
    "يكولوجيتس_يمباكتس_لم_ريكويست_وساج_وكف": "ecologits.impacts.llm.request_usage_wcf",
    "يكولوجيتس_يمباكتس_لم_ريكويست_يت_ينيرجي": "ecologits.impacts.llm.request_it_energy",
    "يكولوجيتس_يمباكتس_لم_ريكويست_يمبوديد_ادب": "ecologits.impacts.llm.request_embodied_adpe",
    "يكولوجيتس_يمباكتس_لم_ريكويست_يمبوديد_بي": "ecologits.impacts.llm.request_embodied_pe",
    "يكولوجيتس_يمباكتس_لم_ريكويست_يمبوديد_جوب": "ecologits.impacts.llm.request_embodied_gwp",
    "يكولوجيتس_يمباكتس_لم_ريكويست_ينيرجي": "ecologits.impacts.llm.request_energy",
    "يكولوجيتس_يمباكتس_لم_سيرفير_جبو_يمبوديد_ادب": "ecologits.impacts.llm.server_gpu_embodied_adpe",
    "يكولوجيتس_يمباكتس_لم_سيرفير_جبو_يمبوديد_بي": "ecologits.impacts.llm.server_gpu_embodied_pe",
    "يكولوجيتس_يمباكتس_لم_سيرفير_جبو_يمبوديد_جوب": "ecologits.impacts.llm.server_gpu_embodied_gwp",
    "يكولوجيتس_يمباكتس_لم_سيرفير_ينيرجي": "ecologits.impacts.llm.server_energy",
    "يكولوجيتس_يمباكتس_لم_كومبوت_لم_يمباكتس": "ecologits.impacts.llm.compute_llm_impacts",
    "يكولوجيتس_يمباكتس_لم_كومبوت_لم_يمباكتس_داج": "ecologits.impacts.llm.compute_llm_impacts_dag",
    "يكولوجيتس_يمباكتس_لم_موديل_ريكويريد_ميموري": "ecologits.impacts.llm.model_required_memory",
    "يكولوجيتس_يمباكتس_موديلينج_AD_بي": "ecologits.impacts.modeling.ADPe",
    "يكولوجيتس_يمباكتس_موديلينج_GWP": "ecologits.impacts.modeling.GWP",
    "يكولوجيتس_يمباكتس_موديلينج_PE": "ecologits.impacts.modeling.PE",
    "يكولوجيتس_يمباكتس_موديلينج_WCF": "ecologits.impacts.modeling.WCF",
    "يكولوجيتس_يمباكتس_موديلينج_أساس_يمباكت": "ecologits.impacts.modeling.BaseImpact",
    "يكولوجيتس_يمباكتس_موديلينج_فاس": "ecologits.impacts.modeling.Phase",
    "يكولوجيتس_يمباكتس_موديلينج_وساج": "ecologits.impacts.modeling.Usage",
    "يكولوجيتس_يمباكتس_موديلينج_يمباكتس": "ecologits.impacts.modeling.Impacts",
    "يكولوجيتس_يمباكتس_موديلينج_يمبوديد": "ecologits.impacts.modeling.Embodied",
    "يكولوجيتس_يمباكتس_موديلينج_ينيرجي": "ecologits.impacts.modeling.Energy",
}

ECOLOGITS_CONSTS = {
    "يكولوجيتس_تراسيرس_انثروبيك_تراسير_بروفيدير": "ecologits.tracers.anthropic_tracer.PROVIDER",
    "يكولوجيتس_تراسيرس_هوجينجفاك_تراسير_بروفيدير": "ecologits.tracers.huggingface_tracer.PROVIDER",
    "يكولوجيتس_تراسيرس_وبيني_تراسير_بروفيدير": "ecologits.tracers.openai_tracer.PROVIDER",
    "يكولوجيتس_تراسيرس_وتيلس_RAW_ريسبونس_هيدير": "ecologits.tracers.utils.RAW_RESPONSE_HEADER",
    "يكولوجيتس_تراكينج_TYPE_تشيكينج": "ecologits.tracking.TYPE_CHECKING",
    "يكولوجيتس_ستاتوس_ميساجيس_ستاتوس_DOCS_URL": "ecologits.status_messages.STATUS_DOCS_URL",
    "يكولوجيتس_يمباكتس_فيديو_سيرفير_اكسيليراتورس": "ecologits.impacts.video.SERVER_ACCELERATORS",
    "يكولوجيتس_يمباكتس_فيديو_هاردوار_ليفيسبان": "ecologits.impacts.video.HARDWARE_LIFESPAN",
    "يكولوجيتس_يمباكتس_لم_BATCH_SIZE": "ecologits.impacts.llm.BATCH_SIZE",
    "يكولوجيتس_يمباكتس_لم_GPU_ميموري": "ecologits.impacts.llm.GPU_MEMORY",
    "يكولوجيتس_يمباكتس_لم_GPU_يمبوديد_يمباكت_ADPE": "ecologits.impacts.llm.GPU_EMBODIED_IMPACT_ADPE",
    "يكولوجيتس_يمباكتس_لم_GPU_يمبوديد_يمباكت_GWP": "ecologits.impacts.llm.GPU_EMBODIED_IMPACT_GWP",
    "يكولوجيتس_يمباكتس_لم_GPU_يمبوديد_يمباكت_PE": "ecologits.impacts.llm.GPU_EMBODIED_IMPACT_PE",
    "يكولوجيتس_يمباكتس_لم_GPU_ينيرجي_ALPHA": "ecologits.impacts.llm.GPU_ENERGY_ALPHA",
    "يكولوجيتس_يمباكتس_لم_GPU_ينيرجي_BETA": "ecologits.impacts.llm.GPU_ENERGY_BETA",
    "يكولوجيتس_يمباكتس_لم_GPU_ينيرجي_GAMMA": "ecologits.impacts.llm.GPU_ENERGY_GAMMA",
    "يكولوجيتس_يمباكتس_لم_MODEL_كوانتيزاتيون_BITS": "ecologits.impacts.llm.MODEL_QUANTIZATION_BITS",
    "يكولوجيتس_يمباكتس_لم_سيرفير_GPUS": "ecologits.impacts.llm.SERVER_GPUS",
    "يكولوجيتس_يمباكتس_لم_سيرفير_POWER": "ecologits.impacts.llm.SERVER_POWER",
    "يكولوجيتس_يمباكتس_لم_سيرفير_يمبوديد_يمباكت_ADPE": "ecologits.impacts.llm.SERVER_EMBODIED_IMPACT_ADPE",
    "يكولوجيتس_يمباكتس_لم_سيرفير_يمبوديد_يمباكت_GWP": "ecologits.impacts.llm.SERVER_EMBODIED_IMPACT_GWP",
    "يكولوجيتس_يمباكتس_لم_سيرفير_يمبوديد_يمباكت_PE": "ecologits.impacts.llm.SERVER_EMBODIED_IMPACT_PE",
    "يكولوجيتس_يمباكتس_لم_لاتينسي_ALPHA": "ecologits.impacts.llm.LATENCY_ALPHA",
    "يكولوجيتس_يمباكتس_لم_لاتينسي_BETA": "ecologits.impacts.llm.LATENCY_BETA",
    "يكولوجيتس_يمباكتس_لم_لاتينسي_GAMMA": "ecologits.impacts.llm.LATENCY_GAMMA",
    "يكولوجيتس_يمباكتس_لم_هاردوار_ليفيسبان": "ecologits.impacts.llm.HARDWARE_LIFESPAN",
}

IMPORT_MODULES = ['ecologits', 'ecologits.electricity_mix_repository', 'ecologits.estimations.text', 'ecologits.estimations.video', 'ecologits.exceptions', 'ecologits.impacts.dag', 'ecologits.impacts.llm', 'ecologits.impacts.modeling', 'ecologits.impacts.video', 'ecologits.log', 'ecologits.model_repository', 'ecologits.status_messages', 'ecologits.tracers.anthropic_tracer', 'ecologits.tracers.huggingface_tracer', 'ecologits.tracers.openai_tracer', 'ecologits.tracers.utils', 'ecologits.tracking', 'ecologits.utils.range_value']
IMPORT_CHECK = r"(?<![\w.])(?:ecologits)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECOLOGITS_HELP = [
    "# ecologits - مكتبة ecologits للغة APL",
]

_ECOLOGITS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecologits_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECOLOGITS_CONSTS:
        return ECOLOGITS_CONSTS[word]
    if word in ECOLOGITS_FUNCS:
        return ECOLOGITS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECOLOGITS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECOLOGITS_TOKEN.sub(_ecologits_replace, text)
