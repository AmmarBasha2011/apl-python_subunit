"""مولّد تلقائياً — مكتبة python_subunit لـ APL.

مكتبة subunit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية subunit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_SUBUNIT_FUNCS = {
    "سوبونيت_J_ونيت_XML_2_سوب_ونيت": "subunit.JUnitXML2SubUnit",
    "سوبونيت_TAP_2_سوب_ونيت": "subunit.TAP2SubUnit",
    "سوبونيت_اربط_دير": "subunit.join_dir",
    "سوبونيت_اقرأ_تيست_قائمة": "subunit.read_test_list",
    "سوبونيت_بروتوكول_تيست_كاس": "subunit.ProtocolTestCase",
    "سوبونيت_بروتوكول_تيست_كاس_شغّل": "subunit.ProtocolTestCase.run",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل": "subunit.progress_model.ProgressModel",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_ادجوست_ويدث": "subunit.progress_model.ProgressModel.adjust_width",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_ادفانك": "subunit.progress_model.ProgressModel.advance",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_اسحب": "subunit.progress_model.ProgressModel.pop",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_بوس": "subunit.progress_model.ProgressModel.pos",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_بوش": "subunit.progress_model.ProgressModel.push",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_ضبط_ويدث": "subunit.progress_model.ProgressModel.set_width",
    "سوبونيت_بروجريس_موديل_بروجريس_موديل_ويدث": "subunit.progress_model.ProgressModel.width",
    "سوبونيت_تاج_تدفق": "subunit.tag_stream",
    "سوبونيت_تاجس_إلى_جديد_جون": "subunit.tags_to_new_gone",
    "سوبونيت_تجاهل_تدفق": "subunit.DiscardStream",
    "سوبونيت_تجاهل_تدفق_اقرأ": "subunit.DiscardStream.read",
    "سوبونيت_تجاهل_تدفق_اكتب": "subunit.DiscardStream.write",
    "سوبونيت_تجاهل_تدفق_فيلينو": "subunit.DiscardStream.fileno",
    "سوبونيت_تيست_بروتوكول_سيرفير": "subunit.TestProtocolServer",
    "سوبونيت_تيست_بروتوكول_سيرفير_اقرأ_فروم": "subunit.TestProtocolServer.readFrom",
    "سوبونيت_تيست_بروتوكول_سيرفير_ستد_اوت_سطر_ريسيفيد": "subunit.TestProtocolServer.stdOutLineReceived",
    "سوبونيت_تيست_بروتوكول_سيرفير_سطر_ريسيفيد": "subunit.TestProtocolServer.lineReceived",
    "سوبونيت_تيست_بروتوكول_سيرفير_سوبونيت_سطر_ريسيفيد": "subunit.TestProtocolServer.subunitLineReceived",
    "سوبونيت_تيست_بروتوكول_سيرفير_لوست_كونيكتيون": "subunit.TestProtocolServer.lostConnection",
    "سوبونيت_تيست_بروتوكول_كلينت": "subunit.TestProtocolClient",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_خطأ": "subunit.TestProtocolClient.addError",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_دوراتيون": "subunit.TestProtocolClient.addDuration",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_سكيب": "subunit.TestProtocolClient.addSkip",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_سوكسيس": "subunit.TestProtocolClient.addSuccess",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_فيلور": "subunit.TestProtocolClient.addFailure",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_ونيكسبيكتيد_سوكسيس": "subunit.TestProtocolClient.addUnexpectedSuccess",
    "سوبونيت_تيست_بروتوكول_كلينت_أضف_يكسبيكتيد_فيلور": "subunit.TestProtocolClient.addExpectedFailure",
    "سوبونيت_تيست_بروتوكول_كلينت_إيقاف_تيست": "subunit.TestProtocolClient.stopTest",
    "سوبونيت_تيست_بروتوكول_كلينت_بدء_تيست": "subunit.TestProtocolClient.startTest",
    "سوبونيت_تيست_بروتوكول_كلينت_بروجريس": "subunit.TestProtocolClient.progress",
    "سوبونيت_تيست_بروتوكول_كلينت_تاجس": "subunit.TestProtocolClient.tags",
    "سوبونيت_تيست_بروتوكول_كلينت_دون": "subunit.TestProtocolClient.done",
    "سوبونيت_تيست_بروتوكول_كلينت_وقت": "subunit.TestProtocolClient.time",
    "سوبونيت_تيست_ريسولتس_اند_بريديكاتيس": "subunit.test_results.and_predicates",
    "سوبونيت_تيست_ريسولتس_اوتو_تيمينج_تيست_نتيجة_مزخرف": "subunit.test_results.AutoTimingTestResultDecorator",
    "سوبونيت_تيست_ريسولتس_اوتو_تيمينج_تيست_نتيجة_مزخرف_بروجريس": "subunit.test_results.AutoTimingTestResultDecorator.progress",
    "سوبونيت_تيست_ريسولتس_اوتو_تيمينج_تيست_نتيجة_مزخرف_وقت": "subunit.test_results.AutoTimingTestResultDecorator.time",
    "سوبونيت_تيست_ريسولتس_تاج_كولابسينج_مزخرف": "subunit.test_results.TagCollapsingDecorator",
    "سوبونيت_تيست_ريسولتس_تاج_كولابسينج_مزخرف_تاجس": "subunit.test_results.TagCollapsingDecorator.tags",
    "سوبونيت_تيست_ريسولتس_تاجس_ميكسين": "subunit.test_results.TagsMixin",
    "سوبونيت_تيست_ريسولتس_تاجس_ميكسين_إيقاف_تيست": "subunit.test_results.TagsMixin.stopTest",
    "سوبونيت_تيست_ريسولتس_تاجس_ميكسين_بدء_تيست": "subunit.test_results.TagsMixin.startTest",
    "سوبونيت_تيست_ريسولتس_تاجس_ميكسين_بدء_تيست_شغّل": "subunit.test_results.TagsMixin.startTestRun",
    "سوبونيت_تيست_ريسولتس_تاجس_ميكسين_تاجس": "subunit.test_results.TagsMixin.tags",
    "سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي": "subunit.test_results.TestResultFilter",
    "سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي_أضف_خطأ": "subunit.test_results.TestResultFilter.addError",
    "سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي_أضف_سوكسيس": "subunit.test_results.TestResultFilter.addSuccess",
    "سوبونيت_تيست_ريسولتس_تيست_نتيجة_صفّي_أضف_فيلور": "subunit.test_results.TestResultFilter.addFailure",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة": "subunit.test_results.TestIdPrintingResult",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_خطأ": "subunit.test_results.TestIdPrintingResult.addError",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_دوراتيون": "subunit.test_results.TestIdPrintingResult.addDuration",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_سكيب": "subunit.test_results.TestIdPrintingResult.addSkip",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_سوكسيس": "subunit.test_results.TestIdPrintingResult.addSuccess",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_فيلور": "subunit.test_results.TestIdPrintingResult.addFailure",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_ونيكسبيكتيد_سوكسيس": "subunit.test_results.TestIdPrintingResult.addUnexpectedSuccess",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_أضف_يكسبيكتيد_فيلور": "subunit.test_results.TestIdPrintingResult.addExpectedFailure",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_إيقاف_تيست": "subunit.test_results.TestIdPrintingResult.stopTest",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_إيقاف_تيست_شغّل": "subunit.test_results.TestIdPrintingResult.stopTestRun",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_بدء_تيست": "subunit.test_results.TestIdPrintingResult.startTest",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_بدء_تيست_شغّل": "subunit.test_results.TestIdPrintingResult.startTestRun",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_ريبورت_تيست": "subunit.test_results.TestIdPrintingResult.reportTest",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_ستاتوس": "subunit.test_results.TestIdPrintingResult.status",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_واس_سوكسيسفول": "subunit.test_results.TestIdPrintingResult.wasSuccessful",
    "سوبونيت_تيست_ريسولتس_تيست_يد_برينتينج_نتيجة_وقت": "subunit.test_results.TestIdPrintingResult.time",
    "سوبونيت_تيست_ريسولتس_كات_فيليس": "subunit.test_results.CatFiles",
    "سوبونيت_تيست_ريسولتس_كات_فيليس_ستاتوس": "subunit.test_results.CatFiles.status",
    "سوبونيت_تيست_ريسولتس_كسف_نتيجة": "subunit.test_results.CsvResult",
    "سوبونيت_تيست_ريسولتس_كسف_نتيجة_بدء_تيست_شغّل": "subunit.test_results.CsvResult.startTestRun",
    "سوبونيت_تيست_ريسولتس_ماك_تاج_صفّي": "subunit.test_results.make_tag_filter",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف": "subunit.test_results.HookedTestResultDecorator",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_خطأ": "subunit.test_results.HookedTestResultDecorator.addError",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_دوراتيون": "subunit.test_results.HookedTestResultDecorator.addDuration",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_سكيب": "subunit.test_results.HookedTestResultDecorator.addSkip",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_سوكسيس": "subunit.test_results.HookedTestResultDecorator.addSuccess",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_فيلور": "subunit.test_results.HookedTestResultDecorator.addFailure",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_ونيكسبيكتيد_سوكسيس": "subunit.test_results.HookedTestResultDecorator.addUnexpectedSuccess",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_أضف_يكسبيكتيد_فيلور": "subunit.test_results.HookedTestResultDecorator.addExpectedFailure",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_إيقاف": "subunit.test_results.HookedTestResultDecorator.stop",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_إيقاف_تيست": "subunit.test_results.HookedTestResultDecorator.stopTest",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_إيقاف_تيست_شغّل": "subunit.test_results.HookedTestResultDecorator.stopTestRun",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_بدء_تيست": "subunit.test_results.HookedTestResultDecorator.startTest",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_بدء_تيست_شغّل": "subunit.test_results.HookedTestResultDecorator.startTestRun",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_بروجريس": "subunit.test_results.HookedTestResultDecorator.progress",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_واس_سوكسيسفول": "subunit.test_results.HookedTestResultDecorator.wasSuccessful",
    "سوبونيت_تيست_ريسولتس_هوكيد_تيست_نتيجة_مزخرف_وقت": "subunit.test_results.HookedTestResultDecorator.time",
    "سوبونيت_تيست_ريسولتس_وقت_كولابسينج_مزخرف": "subunit.test_results.TimeCollapsingDecorator",
    "سوبونيت_تيست_ريسولتس_وقت_كولابسينج_مزخرف_وقت": "subunit.test_results.TimeCollapsingDecorator.time",
    "سوبونيت_تيست_نتيجة_إحصاءات": "subunit.TestResultStats",
    "سوبونيت_تيست_نتيجة_إحصاءات_أضف_خطأ": "subunit.TestResultStats.addError",
    "سوبونيت_تيست_نتيجة_إحصاءات_أضف_دوراتيون": "subunit.TestResultStats.addDuration",
    "سوبونيت_تيست_نتيجة_إحصاءات_أضف_سكيب": "subunit.TestResultStats.addSkip",
    "سوبونيت_تيست_نتيجة_إحصاءات_أضف_فيلور": "subunit.TestResultStats.addFailure",
    "سوبونيت_تيست_نتيجة_إحصاءات_تاجس": "subunit.TestResultStats.tags",
    "سوبونيت_تيست_نتيجة_إحصاءات_فورمات_إحصاءات": "subunit.TestResultStats.formatStats",
    "سوبونيت_تيست_نتيجة_إحصاءات_واس_سوكسيسفول": "subunit.TestResultStats.wasSuccessful",
    "سوبونيت_جو_JSON_2_سوب_ونيت": "subunit.GoJSON2SubUnit",
    "سوبونيت_ديتيلس_ديتيلس_بارسير": "subunit.details.DetailsParser",
    "سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير": "subunit.details.SimpleDetailsParser",
    "سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير_جلب_ديتيلس": "subunit.details.SimpleDetailsParser.get_details",
    "سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير_جلب_ميساج": "subunit.details.SimpleDetailsParser.get_message",
    "سوبونيت_ديتيلس_سيمبل_ديتيلس_بارسير_سطر_ريسيفيد": "subunit.details.SimpleDetailsParser.lineReceived",
    "سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير": "subunit.details.MultipartDetailsParser",
    "سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير_جلب_ديتيلس": "subunit.details.MultipartDetailsParser.get_details",
    "سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير_جلب_ميساج": "subunit.details.MultipartDetailsParser.get_message",
    "سوبونيت_ديتيلس_مولتيبارت_ديتيلس_بارسير_سطر_ريسيفيد": "subunit.details.MultipartDetailsParser.lineReceived",
    "سوبونيت_ريموت_خطأ": "subunit.RemoteError",
    "سوبونيت_ريموتيد_تيست_كاس": "subunit.RemotedTestCase",
    "سوبونيت_ريموتيد_تيست_كاس_تير_دون": "subunit.RemotedTestCase.tearDown",
    "سوبونيت_ريموتيد_تيست_كاس_خطأ": "subunit.RemotedTestCase.error",
    "سوبونيت_ريموتيد_تيست_كاس_شغّل": "subunit.RemotedTestCase.run",
    "سوبونيت_ريموتيد_تيست_كاس_شورت_ديسكريبتيون": "subunit.RemotedTestCase.shortDescription",
    "سوبونيت_ريموتيد_تيست_كاس_ضبط_وب": "subunit.RemotedTestCase.setUp",
    "سوبونيت_ريموتيد_تيست_كاس_يد": "subunit.RemotedTestCase.id",
    "سوبونيت_شغّل_سوبونيت_تيست_بروجرام": "subunit.run.SubunitTestProgram",
    "سوبونيت_شغّل_سوبونيت_تيست_بروجرام_وساج_يكسيت": "subunit.run.SubunitTestProgram.usageExit",
    "سوبونيت_شغّل_سوبونيت_تيست_رونير": "subunit.run.SubunitTestRunner",
    "سوبونيت_شغّل_سوبونيت_تيست_رونير_شغّل": "subunit.run.SubunitTestRunner.run",
    "سوبونيت_شغّل_سوبونيت_تيست_رونير_قائمة": "subunit.run.SubunitTestRunner.list",
    "سوبونيت_شغّل_مين": "subunit.run.main",
    "سوبونيت_شغّل_يسولاتيد": "subunit.run_isolated",
    "سوبونيت_صفّي_سكريبتس_تاب_2_سوبونيت_مين": "subunit.filter_scripts.tap2subunit.main",
    "سوبونيت_صفّي_سكريبتس_جوجسون_2_سوبونيت_مين": "subunit.filter_scripts.gojson2subunit.main",
    "سوبونيت_صفّي_سكريبتس_جونيتكسمل_2_سوبونيت_بارس_ارجس": "subunit.filter_scripts.junitxml2subunit.parse_args",
    "سوبونيت_صفّي_سكريبتس_جونيتكسمل_2_سوبونيت_كوليكت_فيليس": "subunit.filter_scripts.junitxml2subunit.collect_files",
    "سوبونيت_صفّي_سكريبتس_جونيتكسمل_2_سوبونيت_مين": "subunit.filter_scripts.junitxml2subunit.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_1_إلى_2_ماك_خيارات": "subunit.filter_scripts.subunit_1to2.make_options",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_1_إلى_2_مين": "subunit.filter_scripts.subunit_1to2.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_2_إلى_1_ماك_خيارات": "subunit.filter_scripts.subunit_2to1.make_options",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_2_إلى_1_مين": "subunit.filter_scripts.subunit_2to1.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_2_بيونيت_مين": "subunit.filter_scripts.subunit2pyunit.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_2_ديسك_مين": "subunit.filter_scripts.subunit2disk.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_2_كسف_مين": "subunit.filter_scripts.subunit2csv.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_إحصاءات_مين": "subunit.filter_scripts.subunit_stats.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_اوتبوت_مين": "subunit.filter_scripts.subunit_output.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_تاجس_مين": "subunit.filter_scripts.subunit_tags.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_صفّي_فقط_جينوين_فيلوريس_رد_نداء": "subunit.filter_scripts.subunit_filter.only_genuine_failures_callback",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_صفّي_ماك_خيارات": "subunit.filter_scripts.subunit_filter.make_options",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_صفّي_مين": "subunit.filter_scripts.subunit_filter.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_حمّل_إعداد": "subunit.filter_scripts.subunit_combine.load_config",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_شغّل_كوماند": "subunit.filter_scripts.subunit_combine.run_command",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_كومبين": "subunit.filter_scripts.subunit_combine.combine",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_ماك_بارسير": "subunit.filter_scripts.subunit_combine.make_parser",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_كومبين_مين": "subunit.filter_scripts.subunit_combine.main",
    "سوبونيت_صفّي_سكريبتس_سوبونيت_لس_مين": "subunit.filter_scripts.subunit_ls.main",
    "سوبونيت_ف_2_اقرأ_بالضبط": "subunit.v2.read_exactly",
    "سوبونيت_ف_2_بارس_خطأ": "subunit.v2.ParseError",
    "سوبونيت_ف_2_بيت_تدفق_إلى_تدفق_نتيجة": "subunit.v2.ByteStreamToStreamResult",
    "سوبونيت_ف_2_بيت_تدفق_إلى_تدفق_نتيجة_شغّل": "subunit.v2.ByteStreamToStreamResult.run",
    "سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات": "subunit.v2.StreamResultToBytes",
    "سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات_إيقاف_تيست_شغّل": "subunit.v2.StreamResultToBytes.stopTestRun",
    "سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات_بدء_تيست_شغّل": "subunit.v2.StreamResultToBytes.startTestRun",
    "سوبونيت_ف_2_تدفق_نتيجة_إلى_بايتات_ستاتوس": "subunit.v2.StreamResultToBytes.status",
    "سوبونيت_فيلتيرس_جد_تدفق": "subunit.filters.find_stream",
    "سوبونيت_فيلتيرس_شغّل_تيستس_فروم_تدفق": "subunit.filters.run_tests_from_stream",
    "سوبونيت_فيلتيرس_شغّل_صفّي_سكريبت": "subunit.filters.run_filter_script",
    "سوبونيت_فيلتيرس_صفّي_حسب_نتيجة": "subunit.filters.filter_by_result",
    "سوبونيت_فيلتيرس_ماك_خيارات": "subunit.filters.make_options",
    "سوبونيت_ماك_تدفق_بيناري": "subunit.make_stream_binary",
    "سوبونيت_مقطّع_ديكودير": "subunit.chunked.Decoder",
    "سوبونيت_مقطّع_ديكودير_أغلق": "subunit.chunked.Decoder.close",
    "سوبونيت_مقطّع_ديكودير_اكتب": "subunit.chunked.Decoder.write",
    "سوبونيت_مقطّع_ينكودير": "subunit.chunked.Encoder",
    "سوبونيت_مقطّع_ينكودير_أغلق": "subunit.chunked.Encoder.close",
    "سوبونيت_مقطّع_ينكودير_اكتب": "subunit.chunked.Encoder.write",
    "سوبونيت_مقطّع_ينكودير_فلوش": "subunit.chunked.Encoder.flush",
    "سوبونيت_يسولاتيد_تيست_سويت": "subunit.IsolatedTestSuite",
    "سوبونيت_يسولاتيد_تيست_سويت_شغّل": "subunit.IsolatedTestSuite.run",
    "سوبونيت_يسولاتيد_تيست_كاس": "subunit.IsolatedTestCase",
    "سوبونيت_يسولاتيد_تيست_كاس_شغّل": "subunit.IsolatedTestCase.run",
    "سوبونيت_يكسيك_تيست_كاس": "subunit.ExecTestCase",
    "سوبونيت_يكسيك_تيست_كاس_ديبوج": "subunit.ExecTestCase.debug",
    "سوبونيت_يكسيك_تيست_كاس_شغّل": "subunit.ExecTestCase.run",
    "سوبونيت_يكسيك_تيست_كاس_عدد_تيست_كاسيس": "subunit.ExecTestCase.countTestCases",
}

PYTHON_SUBUNIT_CONSTS = {
    "سوبونيت_بروجريس_CUR": "subunit.PROGRESS_CUR",
    "سوبونيت_بروجريس_POP": "subunit.PROGRESS_POP",
    "سوبونيت_بروجريس_PUSH": "subunit.PROGRESS_PUSH",
    "سوبونيت_بروجريس_SET": "subunit.PROGRESS_SET",
    "سوبونيت_شغّل_USAGE_AS_MAIN": "subunit.run.USAGE_AS_MAIN",
    "سوبونيت_شغّل_بوفيراوتبوت": "subunit.run.BUFFEROUTPUT",
    "سوبونيت_شغّل_سوبونيت_تيست_بروجرام_USAGE": "subunit.run.SubunitTestProgram.USAGE",
    "سوبونيت_شغّل_فيلفاست": "subunit.run.FAILFAST",
    "سوبونيت_شغّل_كاتشبريك": "subunit.run.CATCHBREAK",
    "سوبونيت_ف_2_FLAG_EOF": "subunit.v2.FLAG_EOF",
    "سوبونيت_ف_2_FLAG_FILE_كونتينت": "subunit.v2.FLAG_FILE_CONTENT",
    "سوبونيت_ف_2_FLAG_MIME_TYPE": "subunit.v2.FLAG_MIME_TYPE",
    "سوبونيت_ف_2_FLAG_ROUTE_CODE": "subunit.v2.FLAG_ROUTE_CODE",
    "سوبونيت_ف_2_FLAG_TAGS": "subunit.v2.FLAG_TAGS",
    "سوبونيت_ف_2_FLAG_TEST_ID": "subunit.v2.FLAG_TEST_ID",
    "سوبونيت_ف_2_FLAG_تيميستامب": "subunit.v2.FLAG_TIMESTAMP",
    "سوبونيت_ف_2_FLAG_رونابل": "subunit.v2.FLAG_RUNNABLE",
    "سوبونيت_ف_2_FMT_16": "subunit.v2.FMT_16",
    "سوبونيت_ف_2_FMT_24": "subunit.v2.FMT_24",
    "سوبونيت_ف_2_FMT_32": "subunit.v2.FMT_32",
    "سوبونيت_ف_2_FMT_8": "subunit.v2.FMT_8",
    "سوبونيت_ف_2_FMT_تيميستامب": "subunit.v2.FMT_TIMESTAMP",
    "سوبونيت_ف_2_NUL_يليمينت": "subunit.v2.NUL_ELEMENT",
    "سوبونيت_ف_2_سيجناتور": "subunit.v2.SIGNATURE",
}

IMPORT_MODULES = ['subunit', 'subunit.chunked', 'subunit.details', 'subunit.filter_scripts.gojson2subunit', 'subunit.filter_scripts.junitxml2subunit', 'subunit.filter_scripts.subunit2csv', 'subunit.filter_scripts.subunit2disk', 'subunit.filter_scripts.subunit2pyunit', 'subunit.filter_scripts.subunit_1to2', 'subunit.filter_scripts.subunit_2to1', 'subunit.filter_scripts.subunit_combine', 'subunit.filter_scripts.subunit_filter', 'subunit.filter_scripts.subunit_ls', 'subunit.filter_scripts.subunit_output', 'subunit.filter_scripts.subunit_stats', 'subunit.filter_scripts.subunit_tags', 'subunit.filter_scripts.tap2subunit', 'subunit.filters', 'subunit.progress_model', 'subunit.run', 'subunit.test_results', 'subunit.v2']
IMPORT_CHECK = r"(?<![\w.])(?:subunit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_SUBUNIT_HELP = [
    "# python_subunit - مكتبة subunit للغة APL",
]

_PYTHON_SUBUNIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_subunit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_SUBUNIT_CONSTS:
        return PYTHON_SUBUNIT_CONSTS[word]
    if word in PYTHON_SUBUNIT_FUNCS:
        return PYTHON_SUBUNIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_SUBUNIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_SUBUNIT_TOKEN.sub(_python_subunit_replace, text)
