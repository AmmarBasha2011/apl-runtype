"""مولّد تلقائياً — مكتبة runtype لـ APL.

مكتبة runtype للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية runtype، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUNTYPE_FUNCS = {
    "رونتيب_أساس_أنواع_أي_نوع": "runtype.base_types.AnyType",
    "رونتيب_أساس_أنواع_بيانات_نوع": "runtype.base_types.DataType",
    "رونتيب_أساس_أنواع_جي": "runtype.base_types.ge",
    "رونتيب_أساس_أنواع_جينيريك_نوع": "runtype.base_types.GenericType",
    "رونتيب_أساس_أنواع_رونتيب_خطأ": "runtype.base_types.RuntypeError",
    "رونتيب_أساس_أنواع_سينجليتون_نوع": "runtype.base_types.SingletonType",
    "رونتيب_أساس_أنواع_ضرب_نوع": "runtype.base_types.ProductType",
    "رونتيب_أساس_أنواع_ضرب_نوع_إنشاء": "runtype.base_types.ProductType.create",
    "رونتيب_أساس_أنواع_فاريانك": "runtype.base_types.Variance",
    "رونتيب_أساس_أنواع_فاليداتور": "runtype.base_types.Validator",
    "رونتيب_أساس_أنواع_فاليداتور_تيست_ينستانك": "runtype.base_types.Validator.test_instance",
    "رونتيب_أساس_أنواع_فاليداتور_فاليدات_ينستانك": "runtype.base_types.Validator.validate_instance",
    "رونتيب_أساس_أنواع_فانتوم_جينيريك_نوع": "runtype.base_types.PhantomGenericType",
    "رونتيب_أساس_أنواع_فانتوم_نوع": "runtype.base_types.PhantomType",
    "رونتيب_أساس_أنواع_كل_نوع": "runtype.base_types.AllType",
    "رونتيب_أساس_أنواع_كونتينير_نوع": "runtype.base_types.ContainerType",
    "رونتيب_أساس_أنواع_كونسترينت": "runtype.base_types.Constraint",
    "رونتيب_أساس_أنواع_كونسترينت_تيست_ينستانك": "runtype.base_types.Constraint.test_instance",
    "رونتيب_أساس_أنواع_كونسترينت_فاليدات_ينستانك": "runtype.base_types.Constraint.validate_instance",
    "رونتيب_أساس_أنواع_لي": "runtype.base_types.le",
    "رونتيب_أساس_أنواع_مجموع_نوع": "runtype.base_types.SumType",
    "رونتيب_أساس_أنواع_مجموع_نوع_إنشاء": "runtype.base_types.SumType.create",
    "رونتيب_أساس_أنواع_نوع": "runtype.base_types.Type",
    "رونتيب_أساس_أنواع_نوع_ميسماتش_خطأ": "runtype.base_types.TypeMismatchError",
    "رونتيب_أساس_أنواع_يق": "runtype.base_types.eq",
    "رونتيب_بيتيبيس_A_نوع_كاستير": "runtype.pytypes.ATypeCaster",
    "رونتيب_بيتيبيس_A_نوع_كاستير_إلى_كانون": "runtype.pytypes.ATypeCaster.to_canon",
    "رونتيب_بيتيبيس_أي_نوع": "runtype.pytypes.AnyType",
    "رونتيب_بيتيبيس_أي_نوع_تيست_ينستانك": "runtype.pytypes.AnyType.test_instance",
    "رونتيب_بيتيبيس_أي_نوع_كاست_فروم": "runtype.pytypes.AnyType.cast_from",
    "رونتيب_بيتيبيس_بيثون_بيانات_نوع": "runtype.pytypes.PythonDataType",
    "رونتيب_بيتيبيس_بيثون_بيانات_نوع_تيست_ينستانك": "runtype.pytypes.PythonDataType.test_instance",
    "رونتيب_بيتيبيس_بيثون_بيانات_نوع_كاست_فروم": "runtype.pytypes.PythonDataType.cast_from",
    "رونتيب_بيتيبيس_بيثون_نوع": "runtype.pytypes.PythonType",
    "رونتيب_بيتيبيس_بيثون_نوع_كاست_فروم": "runtype.pytypes.PythonType.cast_from",
    "رونتيب_بيتيبيس_تسلسل_نوع": "runtype.pytypes.SequenceType",
    "رونتيب_بيتيبيس_تسلسل_نوع_تيست_ينستانك_عناصر": "runtype.pytypes.SequenceType.test_instance_items",
    "رونتيب_بيتيبيس_تسلسل_نوع_فاليدات_ينستانك_عناصر": "runtype.pytypes.SequenceType.validate_instance_items",
    "رونتيب_بيتيبيس_تسلسل_نوع_كاست_فروم_عناصر": "runtype.pytypes.SequenceType.cast_from_items",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع": "runtype.pytypes.GenericContainerType",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_تيست_ينستانك": "runtype.pytypes.GenericContainerType.test_instance",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_تيست_ينستانك_عناصر": "runtype.pytypes.GenericContainerType.test_instance_items",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_فاليدات_ينستانك": "runtype.pytypes.GenericContainerType.validate_instance",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_فاليدات_ينستانك_عناصر": "runtype.pytypes.GenericContainerType.validate_instance_items",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_كاست_فروم": "runtype.pytypes.GenericContainerType.cast_from",
    "رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_كاست_فروم_عناصر": "runtype.pytypes.GenericContainerType.cast_from_items",
    "رونتيب_بيتيبيس_جينيريك_نوع": "runtype.pytypes.GenericType",
    "رونتيب_بيتيبيس_صف_نوع": "runtype.pytypes.TupleType",
    "رونتيب_بيتيبيس_صف_نوع_تيست_ينستانك": "runtype.pytypes.TupleType.test_instance",
    "رونتيب_بيتيبيس_صف_يليبسيس_نوع": "runtype.pytypes.TupleEllipsisType",
    "رونتيب_بيتيبيس_ضرب_نوع": "runtype.pytypes.ProductType",
    "رونتيب_بيتيبيس_ضرب_نوع_تيست_ينستانك": "runtype.pytypes.ProductType.test_instance",
    "رونتيب_بيتيبيس_ضرب_نوع_فاليدات_ينستانك": "runtype.pytypes.ProductType.validate_instance",
    "رونتيب_بيتيبيس_طول_ميسماتش_خطأ": "runtype.pytypes.LengthMismatchError",
    "رونتيب_بيتيبيس_قاموس_نوع": "runtype.pytypes.DictType",
    "رونتيب_بيتيبيس_قاموس_نوع_تيست_ينستانك_عناصر": "runtype.pytypes.DictType.test_instance_items",
    "رونتيب_بيتيبيس_قاموس_نوع_فاليدات_ينستانك_عناصر": "runtype.pytypes.DictType.validate_instance_items",
    "رونتيب_بيتيبيس_قاموس_نوع_كاست_فروم_عناصر": "runtype.pytypes.DictType.cast_from_items",
    "رونتيب_بيتيبيس_كاست_فيليد": "runtype.pytypes.CastFailed",
    "رونتيب_بيتيبيس_كالابل_نوع": "runtype.pytypes.CallableType",
    "رونتيب_بيتيبيس_كل_نوع": "runtype.pytypes.AllType",
    "رونتيب_بيتيبيس_كل_نوع_تيست_ينستانك": "runtype.pytypes.AllType.test_instance",
    "رونتيب_بيتيبيس_كل_نوع_كاست_فروم": "runtype.pytypes.AllType.cast_from",
    "رونتيب_بيتيبيس_كونسترينت": "runtype.pytypes.Constraint",
    "رونتيب_بيتيبيس_كونسترينت_كاست_فروم": "runtype.pytypes.Constraint.cast_from",
    "رونتيب_بيتيبيس_لي": "runtype.pytypes.le",
    "رونتيب_بيتيبيس_مجموع_نوع": "runtype.pytypes.SumType",
    "رونتيب_بيتيبيس_مجموع_نوع_تيست_ينستانك": "runtype.pytypes.SumType.test_instance",
    "رونتيب_بيتيبيس_مجموع_نوع_فاليدات_ينستانك": "runtype.pytypes.SumType.validate_instance",
    "رونتيب_بيتيبيس_مجموع_نوع_كاست_فروم": "runtype.pytypes.SumType.cast_from",
    "رونتيب_بيتيبيس_نوع_كاستير": "runtype.pytypes.TypeCaster",
    "رونتيب_بيتيبيس_نوع_كاستير_إلى_كانون": "runtype.pytypes.TypeCaster.to_canon",
    "رونتيب_بيتيبيس_نوع_نوع": "runtype.pytypes.TypeType",
    "رونتيب_بيتيبيس_نوع_نوع_تيست_ينستانك": "runtype.pytypes.TypeType.test_instance",
    "رونتيب_بيتيبيس_واحد_من": "runtype.pytypes.OneOf",
    "رونتيب_بيتيبيس_واحد_من_تيست_ينستانك": "runtype.pytypes.OneOf.test_instance",
    "رونتيب_بيتيبيس_واحد_من_كاست_فروم": "runtype.pytypes.OneOf.cast_from",
    "رونتيب_بيتيبيس_يق": "runtype.pytypes.eq",
    "رونتيب_بيثون_ديسباتش": "runtype.PythonDispatch",
    "رونتيب_بيثون_ديسباتش_ديكورات": "runtype.PythonDispatch.decorate",
    "رونتيب_تاريخ_ووقت_بارس_بارس_تاريخ": "runtype.datetime_parse.parse_date",
    "رونتيب_تاريخ_ووقت_بارس_بارس_تاريخ_ووقت": "runtype.datetime_parse.parse_datetime",
    "رونتيب_تاريخ_ووقت_بارس_بارس_دوراتيون": "runtype.datetime_parse.parse_duration",
    "رونتيب_تاريخ_ووقت_بارس_بارس_وقت": "runtype.datetime_parse.parse_time",
    "رونتيب_تاريخ_ووقت_بارس_تاريخ_وقت_خطأ": "runtype.datetime_parse.DateTimeError",
    "رونتيب_تاريخ_ووقت_بارس_جلب_نوميريك": "runtype.datetime_parse.get_numeric",
    "رونتيب_تاريخ_ووقت_بارس_فروم_ونيكس_ثوانٍ": "runtype.datetime_parse.from_unix_seconds",
    "رونتيب_ديسباتش": "runtype.Dispatch",
    "رونتيب_ديسباتش_ديسباتش_خطأ": "runtype.dispatch.DispatchError",
    "رونتيب_ديسباتش_كل_يق": "runtype.dispatch.all_eq",
    "رونتيب_ديسباتش_مولتي_ديسباتش": "runtype.dispatch.MultiDispatch",
    "رونتيب_ديسباتش_مولتي_ديسباتش_ويث_خيارات": "runtype.dispatch.MultiDispatchWithOptions",
    "رونتيب_ديسباتش_نوع_تري": "runtype.dispatch.TypeTree",
    "رونتيب_ديسباتش_نوع_تري_تشوس_موست_سبيسيفيك_فونكتيون": "runtype.dispatch.TypeTree.choose_most_specific_function",
    "رونتيب_ديسباتش_نوع_تري_جد_فونكتيون": "runtype.dispatch.TypeTree.find_function",
    "رونتيب_ديسباتش_نوع_تري_جد_فونكتيون_مخزّن": "runtype.dispatch.TypeTree.find_function_cached",
    "رونتيب_ديسباتش_نوع_تري_جلب_ارج_أنواع": "runtype.dispatch.TypeTree.get_arg_types",
    "رونتيب_ديسباتش_نوع_تري_ديفين_فونكتيون": "runtype.dispatch.TypeTree.define_function",
    "رونتيب_ديسباتش_نوع_نود": "runtype.dispatch.TypeNode",
    "رونتيب_ديسباتش_نوع_نود_فولو_ارج": "runtype.dispatch.TypeNode.follow_arg",
    "رونتيب_فاليداتيون_اسيرت_يسا": "runtype.validation.assert_isa",
    "رونتيب_فاليداتيون_بيثون_تيبينج": "runtype.validation.PythonTyping",
    "رونتيب_فاليداتيون_بيثون_تيبينج_يسوبكلاس": "runtype.validation.PythonTyping.issubclass",
    "رونتيب_فاليداتيون_بيثون_تيبينج_يسينستانك": "runtype.validation.PythonTyping.isinstance",
    "رونتيب_فاليداتيون_فاليدات_فونك": "runtype.validation.validate_func",
    "رونتيب_فاليداتيون_هل_سوبتيب": "runtype.validation.is_subtype",
    "رونتيب_فاليداتيون_يسا": "runtype.validation.isa",
    "رونتيب_فاليداتيون_يسوبكلاس": "runtype.validation.issubclass",
    "رونتيب_فاليداتيون_ينسور_يسا": "runtype.validation.ensure_isa",
    "رونتيب_كتكس_كونتيكست_ماناجير": "runtype.ctx.ContextManager",
    "رونتيب_كتكس_كونتيكست_ماناجير_بوش": "runtype.ctx.ContextManager.push",
    "رونتيب_كتكس_يكسامبل_وساج": "runtype.ctx.example_usage",
    "رونتيب_وتيلس_جلب_فونك_سيجناتوريس": "runtype.utils.get_func_signatures",
    "رونتيب_وتيلس_كونتيكست_فار": "runtype.utils.ContextVar",
    "رونتيب_وتيلس_كونتيكست_فار_جلب": "runtype.utils.ContextVar.get",
}

RUNTYPE_CONSTS = {
    "رونتيب_TYPE_تشيكينج": "runtype.TYPE_CHECKING",
    "رونتيب_بيتيبيس_واحد_من_ALLOW_ديسباتش": "runtype.pytypes.OneOf.ALLOW_DISPATCH",
    "رونتيب_تاريخ_ووقت_بارس_MAX_رقم": "runtype.datetime_parse.MAX_NUMBER",
    "رونتيب_تاريخ_ووقت_بارس_MS_واتيرشيد": "runtype.datetime_parse.MS_WATERSHED",
    "رونتيب_فاليداتيون_CHECK_TYPES": "runtype.validation.CHECK_TYPES",
    "رونتيب_كومون_CHECK_TYPES": "runtype.common.CHECK_TYPES",
}

IMPORT_MODULES = ['runtype', 'runtype.base_types', 'runtype.common', 'runtype.ctx', 'runtype.dataclass', 'runtype.datetime_parse', 'runtype.dispatch', 'runtype.pytypes', 'runtype.typesystem', 'runtype.utils', 'runtype.validation']
IMPORT_CHECK = r"(?<![\w.])(?:runtype)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUNTYPE_HELP = [
    "# runtype - مكتبة runtype للغة APL",
]

_RUNTYPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _runtype_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUNTYPE_CONSTS:
        return RUNTYPE_CONSTS[word]
    if word in RUNTYPE_FUNCS:
        return RUNTYPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUNTYPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUNTYPE_TOKEN.sub(_runtype_replace, text)
