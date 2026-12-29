Last updated: 2026-12-04

# مكتبة python_subunit للغة APL

مكتبة subunit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `subunit`.

## التثبيت

```
عمار مكتبة تحميل python_subunit
```

أو من داخل مشروعك:

```apl
استورد subunit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `subunit`، فلازم تكون متسطبة:

```
pip install python-subunit
```

## الكلمات اللي بتضيفها

**204 عنصراً عربياً** (الدوال: 180، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبونيت_J_ونيت_XML_2_سوب_ونيت` | `subunit.JUnitXML2SubUnit` | دالة |
| `سوبونيت_TAP_2_سوب_ونيت` | `subunit.TAP2SubUnit` | دالة |
| `سوبونيت_اربط_دير` | `subunit.join_dir` | دالة |
| `سوبونيت_اقرأ_تيست_قائمة` | `subunit.read_test_list` | دالة |
| `سوبونيت_بروتوكول_تيست_كاس` | `subunit.ProtocolTestCase` | دالة |
| `سوبونيت_بروتوكول_تيست_كاس_شغّل` | `subunit.ProtocolTestCase.run` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل` | `subunit.progress_model.ProgressModel` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_ادجوست_ويدث` | `subunit.progress_model.ProgressModel.adjust_width` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_ادفانك` | `subunit.progress_model.ProgressModel.advance` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_اسحب` | `subunit.progress_model.ProgressModel.pop` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_بوس` | `subunit.progress_model.ProgressModel.pos` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_بوش` | `subunit.progress_model.ProgressModel.push` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_ضبط_ويدث` | `subunit.progress_model.ProgressModel.set_width` | دالة |
| `سوبونيت_بروجريس_موديل_بروجريس_موديل_ويدث` | `subunit.progress_model.ProgressModel.width` | دالة |
| `سوبونيت_تاج_تدفق` | `subunit.tag_stream` | دالة |
| `سوبونيت_تاجس_إلى_جديد_جون` | `subunit.tags_to_new_gone` | دالة |
| `سوبونيت_تجاهل_تدفق` | `subunit.DiscardStream` | دالة |
| `سوبونيت_تجاهل_تدفق_اقرأ` | `subunit.DiscardStream.read` | دالة |
| `سوبونيت_تجاهل_تدفق_اكتب` | `subunit.DiscardStream.write` | دالة |
| `سوبونيت_تجاهل_تدفق_فيلينو` | `subunit.DiscardStream.fileno` | دالة |
| `سوبونيت_تيست_بروتوكول_سيرفير` | `subunit.TestProtocolServer` | دالة |
| `سوبونيت_تيست_بروتوكول_سيرفير_اقرأ_فروم` | `subunit.TestProtocolServer.readFrom` | دالة |
| `سوبونيت_تيست_بروتوكول_سيرفير_ستد_اوت_سطر_ريسيفيد` | `subunit.TestProtocolServer.stdOutLineReceived` | دالة |
| `سوبونيت_تيست_بروتوكول_سيرفير_سطر_ريسيفيد` | `subunit.TestProtocolServer.lineReceived` | دالة |
| `سوبونيت_تيست_بروتوكول_سيرفير_سوبونيت_سطر_ريسيفيد` | `subunit.TestProtocolServer.subunitLineReceived` | دالة |
| `سوبونيت_تيست_بروتوكول_سيرفير_لوست_كونيكتيون` | `subunit.TestProtocolServer.lostConnection` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت` | `subunit.TestProtocolClient` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_خطأ` | `subunit.TestProtocolClient.addError` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_دوراتيون` | `subunit.TestProtocolClient.addDuration` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_سكيب` | `subunit.TestProtocolClient.addSkip` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_سوكسيس` | `subunit.TestProtocolClient.addSuccess` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_فيلور` | `subunit.TestProtocolClient.addFailure` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_ونيكسبيكتيد_سوكسيس` | `subunit.TestProtocolClient.addUnexpectedSuccess` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_أضف_يكسبيكتيد_فيلور` | `subunit.TestProtocolClient.addExpectedFailure` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_إيقاف_تيست` | `subunit.TestProtocolClient.stopTest` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_بدء_تيست` | `subunit.TestProtocolClient.startTest` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_بروجريس` | `subunit.TestProtocolClient.progress` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_تاجس` | `subunit.TestProtocolClient.tags` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_دون` | `subunit.TestProtocolClient.done` | دالة |
| `سوبونيت_تيست_بروتوكول_كلينت_وقت` | `subunit.TestProtocolClient.time` | دالة |
| `سوبونيت_تيست_ريسولتس_اند_بريديكاتيس` | `subunit.test_results.and_predicates` | دالة |
| `سوبونيت_تيست_ريسولتس_اوتو_تيمينج_تيست_نتيجة_مزخرف` | `subunit.test_results.AutoTimingTestResultDecorator` | دالة |
| `سوبونيت_تيست_ريسولتس_اوتو_تيمينج_تيست_نتيجة_مزخرف_بروجريس` | `subunit.test_results.AutoTimingTestResultDecorator.progress` | دالة |
| `سوبونيت_تيست_ريسولتس_اوتو_تيمينج_تيست_نتيجة_مزخرف_وقت` | `subunit.test_results.AutoTimingTestResultDecorator.time` | دالة |
| `سوبونيت_تيست_ريسولتس_تاج_كولابسينج_مزخرف` | `subunit.test_results.TagCollapsingDecorator` | دالة |
| `سوبونيت_تيست_ريسولتس_تاج_كولابسينج_مزخرف_تاجس` | `subunit.test_results.TagCollapsingDecorator.tags` | دالة |
| `سوبونيت_تيست_ريسولتس_تاجس_ميكسين` | `subunit.test_results.TagsMixin` | دالة |
| `سوبونيت_تيست_ريسولتس_تاجس_ميكسين_إيقاف_تيست` | `subunit.test_results.TagsMixin.stopTest` | دالة |
| `سوبونيت_تيست_ريسولتس_تاجس_ميكسين_بدء_تيست` | `subunit.test_results.TagsMixin.startTest` | دالة |
| `سوبونيت_تيست_ريسولتس_تاجس_ميكسين_بدء_تيست_شغّل` | `subunit.test_results.TagsMixin.startTestRun` | دالة |
| `سوبونيت_تيست_ريسولتس_تاجس_ميكسين_تاجس` | `subunit.test_results.TagsMixin.tags` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي` | `subunit.test_results.TestResultFilter` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي_أضف_خطأ` | `subunit.test_results.TestResultFilter.addError` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي_أضف_سوكسيس` | `subunit.test_results.TestResultFilter.addSuccess` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي_أضف_فيلور` | `subunit.test_results.TestResultFilter.addFailure` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة` | `subunit.test_results.TestIdPrintingResult` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_خطأ` | `subunit.test_results.TestIdPrintingResult.addError` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_دوراتيون` | `subunit.test_results.TestIdPrintingResult.addDuration` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_سكيب` | `subunit.test_results.TestIdPrintingResult.addSkip` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_سوكسيس` | `subunit.test_results.TestIdPrintingResult.addSuccess` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_فيلور` | `subunit.test_results.TestIdPrintingResult.addFailure` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_ونيكسبيكتيد_سوكسيس` | `subunit.test_results.TestIdPrintingResult.addUnexpectedSuccess` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_يكسبيكتيد_فيلور` | `subunit.test_results.TestIdPrintingResult.addExpectedFailure` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_إيقاف_تيست` | `subunit.test_results.TestIdPrintingResult.stopTest` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_إيقاف_تيست_شغّل` | `subunit.test_results.TestIdPrintingResult.stopTestRun` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_بدء_تيست` | `subunit.test_results.TestIdPrintingResult.startTest` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_بدء_تيست_شغّل` | `subunit.test_results.TestIdPrintingResult.startTestRun` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_ريبورت_تيست` | `subunit.test_results.TestIdPrintingResult.reportTest` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_ستاتوس` | `subunit.test_results.TestIdPrintingResult.status` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_واس_سوكسيسفول` | `subunit.test_results.TestIdPrintingResult.wasSuccessful` | دالة |
| `سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_وقت` | `subunit.test_results.TestIdPrintingResult.time` | دالة |
| `سوبونيت_تيست_ريسولتس_كات_فيليس` | `subunit.test_results.CatFiles` | دالة |
| `سوبونيت_تيست_ريسولتس_كات_فيليس_ستاتوس` | `subunit.test_results.CatFiles.status` | دالة |
| `سوبونيت_تيست_ريسولتس_كسف_نتيجة` | `subunit.test_results.CsvResult` | دالة |
| `سوبونيت_تيست_ريسولتس_كسف_نتيجة_بدء_تيست_شغّل` | `subunit.test_results.CsvResult.startTestRun` | دالة |
| `سوبونيت_تيست_ريسولتس_ماك_تاج_صفّي` | `subunit.test_results.make_tag_filter` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف` | `subunit.test_results.HookedTestResultDecorator` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_خطأ` | `subunit.test_results.HookedTestResultDecorator.addError` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_دوراتيون` | `subunit.test_results.HookedTestResultDecorator.addDuration` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_سكيب` | `subunit.test_results.HookedTestResultDecorator.addSkip` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_سوكسيس` | `subunit.test_results.HookedTestResultDecorator.addSuccess` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_فيلور` | `subunit.test_results.HookedTestResultDecorator.addFailure` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_ونيكسبيكتيد_سوكسيس` | `subunit.test_results.HookedTestResultDecorator.addUnexpectedSuccess` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_يكسبيكتيد_فيلور` | `subunit.test_results.HookedTestResultDecorator.addExpectedFailure` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_إيقاف` | `subunit.test_results.HookedTestResultDecorator.stop` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_إيقاف_تيست` | `subunit.test_results.HookedTestResultDecorator.stopTest` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_إيقاف_تيست_شغّل` | `subunit.test_results.HookedTestResultDecorator.stopTestRun` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_بدء_تيست` | `subunit.test_results.HookedTestResultDecorator.startTest` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_بدء_تيست_شغّل` | `subunit.test_results.HookedTestResultDecorator.startTestRun` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_بروجريس` | `subunit.test_results.HookedTestResultDecorator.progress` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_واس_سوكسيسفول` | `subunit.test_results.HookedTestResultDecorator.wasSuccessful` | دالة |
| `سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_وقت` | `subunit.test_results.HookedTestResultDecorator.time` | دالة |
| `سوبونيت_تيست_ريسولتس_وقت_كولابسينج_مزخرف` | `subunit.test_results.TimeCollapsingDecorator` | دالة |
| `سوبونيت_تيست_ريسولتس_وقت_كولابسينج_مزخرف_وقت` | `subunit.test_results.TimeCollapsingDecorator.time` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات` | `subunit.TestResultStats` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_أضف_خطأ` | `subunit.TestResultStats.addError` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_أضف_دوراتيون` | `subunit.TestResultStats.addDuration` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_أضف_سكيب` | `subunit.TestResultStats.addSkip` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_أضف_فيلور` | `subunit.TestResultStats.addFailure` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_تاجس` | `subunit.TestResultStats.tags` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_فورمات_إحصاءات` | `subunit.TestResultStats.formatStats` | دالة |
| `سوبونيت_تيست_نتيجة_إحصاءات_واس_سوكسيسفول` | `subunit.TestResultStats.wasSuccessful` | دالة |
| `سوبونيت_جو_JSON_2_سوب_ونيت` | `subunit.GoJSON2SubUnit` | دالة |
| `سوبونيت_ديتيلس_ديتيلس_بارسير` | `subunit.details.DetailsParser` | دالة |
| `سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير` | `subunit.details.SimpleDetailsParser` | دالة |
| `سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير_جلب_ديتيلس` | `subunit.details.SimpleDetailsParser.get_details` | دالة |
| `سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير_جلب_ميساج` | `subunit.details.SimpleDetailsParser.get_message` | دالة |
| `سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير_سطر_ريسيفيد` | `subunit.details.SimpleDetailsParser.lineReceived` | دالة |
| `سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير` | `subunit.details.MultipartDetailsParser` | دالة |
| `سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير_جلب_ديتيلس` | `subunit.details.MultipartDetailsParser.get_details` | دالة |
| `سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير_جلب_ميساج` | `subunit.details.MultipartDetailsParser.get_message` | دالة |
| `سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير_سطر_ريسيفيد` | `subunit.details.MultipartDetailsParser.lineReceived` | دالة |
| `سوبونيت_ريموت_خطأ` | `subunit.RemoteError` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس` | `subunit.RemotedTestCase` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس_تير_دون` | `subunit.RemotedTestCase.tearDown` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس_خطأ` | `subunit.RemotedTestCase.error` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس_شغّل` | `subunit.RemotedTestCase.run` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس_شورت_ديسكريبتيون` | `subunit.RemotedTestCase.shortDescription` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس_ضبط_وب` | `subunit.RemotedTestCase.setUp` | دالة |
| `سوبونيت_ريموتيد_تيست_كاس_يد` | `subunit.RemotedTestCase.id` | دالة |
| `سوبونيت_شغّل_سوبونيت_تيست_بروجرام` | `subunit.run.SubunitTestProgram` | دالة |
| `سوبونيت_شغّل_سوبونيت_تيست_بروجرام_وساج_يكسيت` | `subunit.run.SubunitTestProgram.usageExit` | دالة |
| `سوبونيت_شغّل_سوبونيت_تيست_رونير` | `subunit.run.SubunitTestRunner` | دالة |
| `سوبونيت_شغّل_سوبونيت_تيست_رونير_شغّل` | `subunit.run.SubunitTestRunner.run` | دالة |
| `سوبونيت_شغّل_سوبونيت_تيست_رونير_قائمة` | `subunit.run.SubunitTestRunner.list` | دالة |
| `سوبونيت_شغّل_مين` | `subunit.run.main` | دالة |
| `سوبونيت_شغّل_يسولاتيد` | `subunit.run_isolated` | دالة |
| `سوبونيت_صفّي_سكريبتس_تاب_2_سوبونيت_مين` | `subunit.filter_scripts.tap2subunit.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_جوجسون_2_سوبونيت_مين` | `subunit.filter_scripts.gojson2subunit.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_جونيتكسمل_2_سوبونيت_بارس_ارجس` | `subunit.filter_scripts.junitxml2subunit.parse_args` | دالة |
| `سوبونيت_صفّي_سكريبتس_جونيتكسمل_2_سوبونيت_كوليكت_فيليس` | `subunit.filter_scripts.junitxml2subunit.collect_files` | دالة |
| `سوبونيت_صفّي_سكريبتس_جونيتكسمل_2_سوبونيت_مين` | `subunit.filter_scripts.junitxml2subunit.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_1_إلى_2_ماك_خيارات` | `subunit.filter_scripts.subunit_1to2.make_options` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_1_إلى_2_مين` | `subunit.filter_scripts.subunit_1to2.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_2_إلى_1_ماك_خيارات` | `subunit.filter_scripts.subunit_2to1.make_options` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_2_إلى_1_مين` | `subunit.filter_scripts.subunit_2to1.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_2_بيونيت_مين` | `subunit.filter_scripts.subunit2pyunit.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_2_ديسك_مين` | `subunit.filter_scripts.subunit2disk.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_2_كسف_مين` | `subunit.filter_scripts.subunit2csv.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_إحصاءات_مين` | `subunit.filter_scripts.subunit_stats.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_اوتبوت_مين` | `subunit.filter_scripts.subunit_output.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_تاجس_مين` | `subunit.filter_scripts.subunit_tags.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_صفّي_فقط_جينوين_فيلوريس_رد_نداء` | `subunit.filter_scripts.subunit_filter.only_genuine_failures_callback` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_صفّي_ماك_خيارات` | `subunit.filter_scripts.subunit_filter.make_options` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_صفّي_مين` | `subunit.filter_scripts.subunit_filter.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_حمّل_إعداد` | `subunit.filter_scripts.subunit_combine.load_config` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_شغّل_كوماند` | `subunit.filter_scripts.subunit_combine.run_command` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_كومبين` | `subunit.filter_scripts.subunit_combine.combine` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_ماك_بارسير` | `subunit.filter_scripts.subunit_combine.make_parser` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_مين` | `subunit.filter_scripts.subunit_combine.main` | دالة |
| `سوبونيت_صفّي_سكريبتس_سوبونيت_لس_مين` | `subunit.filter_scripts.subunit_ls.main` | دالة |
| `سوبونيت_ف_2_اقرأ_بالضبط` | `subunit.v2.read_exactly` | دالة |
| `سوبونيت_ف_2_بارس_خطأ` | `subunit.v2.ParseError` | دالة |
| `سوبونيت_ف_2_بيت_تدفق_إلى_تدفق_نتيجة` | `subunit.v2.ByteStreamToStreamResult` | دالة |
| `سوبونيت_ف_2_بيت_تدفق_إلى_تدفق_نتيجة_شغّل` | `subunit.v2.ByteStreamToStreamResult.run` | دالة |
| `سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات` | `subunit.v2.StreamResultToBytes` | دالة |
| `سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات_إيقاف_تيست_شغّل` | `subunit.v2.StreamResultToBytes.stopTestRun` | دالة |
| `سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات_بدء_تيست_شغّل` | `subunit.v2.StreamResultToBytes.startTestRun` | دالة |
| `سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات_ستاتوس` | `subunit.v2.StreamResultToBytes.status` | دالة |
| `سوبونيت_فيلتيرس_جد_تدفق` | `subunit.filters.find_stream` | دالة |
| `سوبونيت_فيلتيرس_شغّل_تيستس_فروم_تدفق` | `subunit.filters.run_tests_from_stream` | دالة |
| `سوبونيت_فيلتيرس_شغّل_صفّي_سكريبت` | `subunit.filters.run_filter_script` | دالة |
| `سوبونيت_فيلتيرس_صفّي_حسب_نتيجة` | `subunit.filters.filter_by_result` | دالة |
| `سوبونيت_فيلتيرس_ماك_خيارات` | `subunit.filters.make_options` | دالة |
| `سوبونيت_ماك_تدفق_بيناري` | `subunit.make_stream_binary` | دالة |
| `سوبونيت_مقطّع_ديكودير` | `subunit.chunked.Decoder` | دالة |
| `سوبونيت_مقطّع_ديكودير_أغلق` | `subunit.chunked.Decoder.close` | دالة |
| `سوبونيت_مقطّع_ديكودير_اكتب` | `subunit.chunked.Decoder.write` | دالة |
| `سوبونيت_مقطّع_ينكودير` | `subunit.chunked.Encoder` | دالة |
| `سوبونيت_مقطّع_ينكودير_أغلق` | `subunit.chunked.Encoder.close` | دالة |
| `سوبونيت_مقطّع_ينكودير_اكتب` | `subunit.chunked.Encoder.write` | دالة |
| `سوبونيت_مقطّع_ينكودير_فلوش` | `subunit.chunked.Encoder.flush` | دالة |
| `سوبونيت_يسولاتيد_تيست_سويت` | `subunit.IsolatedTestSuite` | دالة |
| `سوبونيت_يسولاتيد_تيست_سويت_شغّل` | `subunit.IsolatedTestSuite.run` | دالة |
| `سوبونيت_يسولاتيد_تيست_كاس` | `subunit.IsolatedTestCase` | دالة |
| `سوبونيت_يسولاتيد_تيست_كاس_شغّل` | `subunit.IsolatedTestCase.run` | دالة |
| `سوبونيت_يكسيك_تيست_كاس` | `subunit.ExecTestCase` | دالة |
| `سوبونيت_يكسيك_تيست_كاس_ديبوج` | `subunit.ExecTestCase.debug` | دالة |
| `سوبونيت_يكسيك_تيست_كاس_شغّل` | `subunit.ExecTestCase.run` | دالة |
| `سوبونيت_يكسيك_تيست_كاس_عدد_تيست_كاسيس` | `subunit.ExecTestCase.countTestCases` | دالة |
| `سوبونيت_بروجريس_CUR` | `subunit.PROGRESS_CUR` | ثابت |
| `سوبونيت_بروجريس_POP` | `subunit.PROGRESS_POP` | ثابت |
| `سوبونيت_بروجريس_PUSH` | `subunit.PROGRESS_PUSH` | ثابت |
| `سوبونيت_بروجريس_SET` | `subunit.PROGRESS_SET` | ثابت |
| `سوبونيت_شغّل_USAGE_AS_MAIN` | `subunit.run.USAGE_AS_MAIN` | ثابت |
| `سوبونيت_شغّل_بوفيراوتبوت` | `subunit.run.BUFFEROUTPUT` | ثابت |
| `سوبونيت_شغّل_سوبونيت_تيست_بروجرام_USAGE` | `subunit.run.SubunitTestProgram.USAGE` | ثابت |
| `سوبونيت_شغّل_فيلفاست` | `subunit.run.FAILFAST` | ثابت |
| `سوبونيت_شغّل_كاتشبريك` | `subunit.run.CATCHBREAK` | ثابت |
| `سوبونيت_ف_2_FLAG_EOF` | `subunit.v2.FLAG_EOF` | ثابت |
| `سوبونيت_ف_2_FLAG_FILE_كونتينت` | `subunit.v2.FLAG_FILE_CONTENT` | ثابت |
| `سوبونيت_ف_2_FLAG_MIME_TYPE` | `subunit.v2.FLAG_MIME_TYPE` | ثابت |
| `سوبونيت_ف_2_FLAG_ROUTE_CODE` | `subunit.v2.FLAG_ROUTE_CODE` | ثابت |
| `سوبونيت_ف_2_FLAG_TAGS` | `subunit.v2.FLAG_TAGS` | ثابت |
| `سوبونيت_ف_2_FLAG_TEST_ID` | `subunit.v2.FLAG_TEST_ID` | ثابت |
| `سوبونيت_ف_2_FLAG_تيميستامب` | `subunit.v2.FLAG_TIMESTAMP` | ثابت |
| `سوبونيت_ف_2_FLAG_رونابل` | `subunit.v2.FLAG_RUNNABLE` | ثابت |
| `سوبونيت_ف_2_FMT_16` | `subunit.v2.FMT_16` | ثابت |
| `سوبونيت_ف_2_FMT_24` | `subunit.v2.FMT_24` | ثابت |
| `سوبونيت_ف_2_FMT_32` | `subunit.v2.FMT_32` | ثابت |
| `سوبونيت_ف_2_FMT_8` | `subunit.v2.FMT_8` | ثابت |
| `سوبونيت_ف_2_FMT_تيميستامب` | `subunit.v2.FMT_TIMESTAMP` | ثابت |
| `سوبونيت_ف_2_NUL_يليمينت` | `subunit.v2.NUL_ELEMENT` | ثابت |
| `سوبونيت_ف_2_سيجناتور` | `subunit.v2.SIGNATURE` | ثابت |
