# مكتبة runtype للغة APL

مكتبة runtype للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `runtype`.

## التثبيت

```
عمار مكتبة تحميل runtype
```

أو من داخل مشروعك:

```apl
استورد runtype
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `runtype`، فلازم تكون متسطبة:

```
pip install runtype
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 115، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رونتيب_أساس_أنواع_أي_نوع` | `runtype.base_types.AnyType` | دالة |
| `رونتيب_أساس_أنواع_بيانات_نوع` | `runtype.base_types.DataType` | دالة |
| `رونتيب_أساس_أنواع_جي` | `runtype.base_types.ge` | دالة |
| `رونتيب_أساس_أنواع_جينيريك_نوع` | `runtype.base_types.GenericType` | دالة |
| `رونتيب_أساس_أنواع_رونتيب_خطأ` | `runtype.base_types.RuntypeError` | دالة |
| `رونتيب_أساس_أنواع_سينجليتون_نوع` | `runtype.base_types.SingletonType` | دالة |
| `رونتيب_أساس_أنواع_ضرب_نوع` | `runtype.base_types.ProductType` | دالة |
| `رونتيب_أساس_أنواع_ضرب_نوع_إنشاء` | `runtype.base_types.ProductType.create` | دالة |
| `رونتيب_أساس_أنواع_فاريانك` | `runtype.base_types.Variance` | دالة |
| `رونتيب_أساس_أنواع_فاليداتور` | `runtype.base_types.Validator` | دالة |
| `رونتيب_أساس_أنواع_فاليداتور_تيست_ينستانك` | `runtype.base_types.Validator.test_instance` | دالة |
| `رونتيب_أساس_أنواع_فاليداتور_فاليدات_ينستانك` | `runtype.base_types.Validator.validate_instance` | دالة |
| `رونتيب_أساس_أنواع_فانتوم_جينيريك_نوع` | `runtype.base_types.PhantomGenericType` | دالة |
| `رونتيب_أساس_أنواع_فانتوم_نوع` | `runtype.base_types.PhantomType` | دالة |
| `رونتيب_أساس_أنواع_كل_نوع` | `runtype.base_types.AllType` | دالة |
| `رونتيب_أساس_أنواع_كونتينير_نوع` | `runtype.base_types.ContainerType` | دالة |
| `رونتيب_أساس_أنواع_كونسترينت` | `runtype.base_types.Constraint` | دالة |
| `رونتيب_أساس_أنواع_كونسترينت_تيست_ينستانك` | `runtype.base_types.Constraint.test_instance` | دالة |
| `رونتيب_أساس_أنواع_كونسترينت_فاليدات_ينستانك` | `runtype.base_types.Constraint.validate_instance` | دالة |
| `رونتيب_أساس_أنواع_لي` | `runtype.base_types.le` | دالة |
| `رونتيب_أساس_أنواع_مجموع_نوع` | `runtype.base_types.SumType` | دالة |
| `رونتيب_أساس_أنواع_مجموع_نوع_إنشاء` | `runtype.base_types.SumType.create` | دالة |
| `رونتيب_أساس_أنواع_نوع` | `runtype.base_types.Type` | دالة |
| `رونتيب_أساس_أنواع_نوع_ميسماتش_خطأ` | `runtype.base_types.TypeMismatchError` | دالة |
| `رونتيب_أساس_أنواع_يق` | `runtype.base_types.eq` | دالة |
| `رونتيب_بيتيبيس_A_نوع_كاستير` | `runtype.pytypes.ATypeCaster` | دالة |
| `رونتيب_بيتيبيس_A_نوع_كاستير_إلى_كانون` | `runtype.pytypes.ATypeCaster.to_canon` | دالة |
| `رونتيب_بيتيبيس_أي_نوع` | `runtype.pytypes.AnyType` | دالة |
| `رونتيب_بيتيبيس_أي_نوع_تيست_ينستانك` | `runtype.pytypes.AnyType.test_instance` | دالة |
| `رونتيب_بيتيبيس_أي_نوع_كاست_فروم` | `runtype.pytypes.AnyType.cast_from` | دالة |
| `رونتيب_بيتيبيس_بيثون_بيانات_نوع` | `runtype.pytypes.PythonDataType` | دالة |
| `رونتيب_بيتيبيس_بيثون_بيانات_نوع_تيست_ينستانك` | `runtype.pytypes.PythonDataType.test_instance` | دالة |
| `رونتيب_بيتيبيس_بيثون_بيانات_نوع_كاست_فروم` | `runtype.pytypes.PythonDataType.cast_from` | دالة |
| `رونتيب_بيتيبيس_بيثون_نوع` | `runtype.pytypes.PythonType` | دالة |
| `رونتيب_بيتيبيس_بيثون_نوع_كاست_فروم` | `runtype.pytypes.PythonType.cast_from` | دالة |
| `رونتيب_بيتيبيس_تسلسل_نوع` | `runtype.pytypes.SequenceType` | دالة |
| `رونتيب_بيتيبيس_تسلسل_نوع_تيست_ينستانك_عناصر` | `runtype.pytypes.SequenceType.test_instance_items` | دالة |
| `رونتيب_بيتيبيس_تسلسل_نوع_فاليدات_ينستانك_عناصر` | `runtype.pytypes.SequenceType.validate_instance_items` | دالة |
| `رونتيب_بيتيبيس_تسلسل_نوع_كاست_فروم_عناصر` | `runtype.pytypes.SequenceType.cast_from_items` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع` | `runtype.pytypes.GenericContainerType` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_تيست_ينستانك` | `runtype.pytypes.GenericContainerType.test_instance` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_تيست_ينستانك_عناصر` | `runtype.pytypes.GenericContainerType.test_instance_items` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_فاليدات_ينستانك` | `runtype.pytypes.GenericContainerType.validate_instance` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_فاليدات_ينستانك_عناصر` | `runtype.pytypes.GenericContainerType.validate_instance_items` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_كاست_فروم` | `runtype.pytypes.GenericContainerType.cast_from` | دالة |
| `رونتيب_بيتيبيس_جينيريك_كونتينير_نوع_كاست_فروم_عناصر` | `runtype.pytypes.GenericContainerType.cast_from_items` | دالة |
| `رونتيب_بيتيبيس_جينيريك_نوع` | `runtype.pytypes.GenericType` | دالة |
| `رونتيب_بيتيبيس_صف_نوع` | `runtype.pytypes.TupleType` | دالة |
| `رونتيب_بيتيبيس_صف_نوع_تيست_ينستانك` | `runtype.pytypes.TupleType.test_instance` | دالة |
| `رونتيب_بيتيبيس_صف_يليبسيس_نوع` | `runtype.pytypes.TupleEllipsisType` | دالة |
| `رونتيب_بيتيبيس_ضرب_نوع` | `runtype.pytypes.ProductType` | دالة |
| `رونتيب_بيتيبيس_ضرب_نوع_تيست_ينستانك` | `runtype.pytypes.ProductType.test_instance` | دالة |
| `رونتيب_بيتيبيس_ضرب_نوع_فاليدات_ينستانك` | `runtype.pytypes.ProductType.validate_instance` | دالة |
| `رونتيب_بيتيبيس_طول_ميسماتش_خطأ` | `runtype.pytypes.LengthMismatchError` | دالة |
| `رونتيب_بيتيبيس_قاموس_نوع` | `runtype.pytypes.DictType` | دالة |
| `رونتيب_بيتيبيس_قاموس_نوع_تيست_ينستانك_عناصر` | `runtype.pytypes.DictType.test_instance_items` | دالة |
| `رونتيب_بيتيبيس_قاموس_نوع_فاليدات_ينستانك_عناصر` | `runtype.pytypes.DictType.validate_instance_items` | دالة |
| `رونتيب_بيتيبيس_قاموس_نوع_كاست_فروم_عناصر` | `runtype.pytypes.DictType.cast_from_items` | دالة |
| `رونتيب_بيتيبيس_كاست_فيليد` | `runtype.pytypes.CastFailed` | دالة |
| `رونتيب_بيتيبيس_كالابل_نوع` | `runtype.pytypes.CallableType` | دالة |
| `رونتيب_بيتيبيس_كل_نوع` | `runtype.pytypes.AllType` | دالة |
| `رونتيب_بيتيبيس_كل_نوع_تيست_ينستانك` | `runtype.pytypes.AllType.test_instance` | دالة |
| `رونتيب_بيتيبيس_كل_نوع_كاست_فروم` | `runtype.pytypes.AllType.cast_from` | دالة |
| `رونتيب_بيتيبيس_كونسترينت` | `runtype.pytypes.Constraint` | دالة |
| `رونتيب_بيتيبيس_كونسترينت_كاست_فروم` | `runtype.pytypes.Constraint.cast_from` | دالة |
| `رونتيب_بيتيبيس_لي` | `runtype.pytypes.le` | دالة |
| `رونتيب_بيتيبيس_مجموع_نوع` | `runtype.pytypes.SumType` | دالة |
| `رونتيب_بيتيبيس_مجموع_نوع_تيست_ينستانك` | `runtype.pytypes.SumType.test_instance` | دالة |
| `رونتيب_بيتيبيس_مجموع_نوع_فاليدات_ينستانك` | `runtype.pytypes.SumType.validate_instance` | دالة |
| `رونتيب_بيتيبيس_مجموع_نوع_كاست_فروم` | `runtype.pytypes.SumType.cast_from` | دالة |
| `رونتيب_بيتيبيس_نوع_كاستير` | `runtype.pytypes.TypeCaster` | دالة |
| `رونتيب_بيتيبيس_نوع_كاستير_إلى_كانون` | `runtype.pytypes.TypeCaster.to_canon` | دالة |
| `رونتيب_بيتيبيس_نوع_نوع` | `runtype.pytypes.TypeType` | دالة |
| `رونتيب_بيتيبيس_نوع_نوع_تيست_ينستانك` | `runtype.pytypes.TypeType.test_instance` | دالة |
| `رونتيب_بيتيبيس_واحد_من` | `runtype.pytypes.OneOf` | دالة |
| `رونتيب_بيتيبيس_واحد_من_تيست_ينستانك` | `runtype.pytypes.OneOf.test_instance` | دالة |
| `رونتيب_بيتيبيس_واحد_من_كاست_فروم` | `runtype.pytypes.OneOf.cast_from` | دالة |
| `رونتيب_بيتيبيس_يق` | `runtype.pytypes.eq` | دالة |
| `رونتيب_بيثون_ديسباتش` | `runtype.PythonDispatch` | دالة |
| `رونتيب_بيثون_ديسباتش_ديكورات` | `runtype.PythonDispatch.decorate` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_بارس_تاريخ` | `runtype.datetime_parse.parse_date` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_بارس_تاريخ_ووقت` | `runtype.datetime_parse.parse_datetime` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_بارس_دوراتيون` | `runtype.datetime_parse.parse_duration` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_بارس_وقت` | `runtype.datetime_parse.parse_time` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_تاريخ_وقت_خطأ` | `runtype.datetime_parse.DateTimeError` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_جلب_نوميريك` | `runtype.datetime_parse.get_numeric` | دالة |
| `رونتيب_تاريخ_ووقت_بارس_فروم_ونيكس_ثوانٍ` | `runtype.datetime_parse.from_unix_seconds` | دالة |
| `رونتيب_ديسباتش` | `runtype.Dispatch` | دالة |
| `رونتيب_ديسباتش_ديسباتش_خطأ` | `runtype.dispatch.DispatchError` | دالة |
| `رونتيب_ديسباتش_كل_يق` | `runtype.dispatch.all_eq` | دالة |
| `رونتيب_ديسباتش_مولتي_ديسباتش` | `runtype.dispatch.MultiDispatch` | دالة |
| `رونتيب_ديسباتش_مولتي_ديسباتش_ويث_خيارات` | `runtype.dispatch.MultiDispatchWithOptions` | دالة |
| `رونتيب_ديسباتش_نوع_تري` | `runtype.dispatch.TypeTree` | دالة |
| `رونتيب_ديسباتش_نوع_تري_تشوس_موست_سبيسيفيك_فونكتيون` | `runtype.dispatch.TypeTree.choose_most_specific_function` | دالة |
| `رونتيب_ديسباتش_نوع_تري_جد_فونكتيون` | `runtype.dispatch.TypeTree.find_function` | دالة |
| `رونتيب_ديسباتش_نوع_تري_جد_فونكتيون_مخزّن` | `runtype.dispatch.TypeTree.find_function_cached` | دالة |
| `رونتيب_ديسباتش_نوع_تري_جلب_ارج_أنواع` | `runtype.dispatch.TypeTree.get_arg_types` | دالة |
| `رونتيب_ديسباتش_نوع_تري_ديفين_فونكتيون` | `runtype.dispatch.TypeTree.define_function` | دالة |
| `رونتيب_ديسباتش_نوع_نود` | `runtype.dispatch.TypeNode` | دالة |
| `رونتيب_ديسباتش_نوع_نود_فولو_ارج` | `runtype.dispatch.TypeNode.follow_arg` | دالة |
| `رونتيب_فاليداتيون_اسيرت_يسا` | `runtype.validation.assert_isa` | دالة |
| `رونتيب_فاليداتيون_بيثون_تيبينج` | `runtype.validation.PythonTyping` | دالة |
| `رونتيب_فاليداتيون_بيثون_تيبينج_يسوبكلاس` | `runtype.validation.PythonTyping.issubclass` | دالة |
| `رونتيب_فاليداتيون_بيثون_تيبينج_يسينستانك` | `runtype.validation.PythonTyping.isinstance` | دالة |
| `رونتيب_فاليداتيون_فاليدات_فونك` | `runtype.validation.validate_func` | دالة |
| `رونتيب_فاليداتيون_هل_سوبتيب` | `runtype.validation.is_subtype` | دالة |
| `رونتيب_فاليداتيون_يسا` | `runtype.validation.isa` | دالة |
| `رونتيب_فاليداتيون_يسوبكلاس` | `runtype.validation.issubclass` | دالة |
| `رونتيب_فاليداتيون_ينسور_يسا` | `runtype.validation.ensure_isa` | دالة |
| `رونتيب_كتكس_كونتيكست_ماناجير` | `runtype.ctx.ContextManager` | دالة |
| `رونتيب_كتكس_كونتيكست_ماناجير_بوش` | `runtype.ctx.ContextManager.push` | دالة |
| `رونتيب_كتكس_يكسامبل_وساج` | `runtype.ctx.example_usage` | دالة |
| `رونتيب_وتيلس_جلب_فونك_سيجناتوريس` | `runtype.utils.get_func_signatures` | دالة |
| `رونتيب_وتيلس_كونتيكست_فار` | `runtype.utils.ContextVar` | دالة |
| `رونتيب_وتيلس_كونتيكست_فار_جلب` | `runtype.utils.ContextVar.get` | دالة |
| `رونتيب_TYPE_تشيكينج` | `runtype.TYPE_CHECKING` | ثابت |
| `رونتيب_بيتيبيس_واحد_من_ALLOW_ديسباتش` | `runtype.pytypes.OneOf.ALLOW_DISPATCH` | ثابت |
| `رونتيب_تاريخ_ووقت_بارس_MAX_رقم` | `runtype.datetime_parse.MAX_NUMBER` | ثابت |
| `رونتيب_تاريخ_ووقت_بارس_MS_واتيرشيد` | `runtype.datetime_parse.MS_WATERSHED` | ثابت |
| `رونتيب_فاليداتيون_CHECK_TYPES` | `runtype.validation.CHECK_TYPES` | ثابت |
| `رونتيب_كومون_CHECK_TYPES` | `runtype.common.CHECK_TYPES` | ثابت |
