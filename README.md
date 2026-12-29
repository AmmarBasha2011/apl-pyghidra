Last updated: 2026-12-08

# مكتبة pyghidra للغة APL

مكتبة pyghidra للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyghidra`.

## التثبيت

```
عمار مكتبة تحميل pyghidra
```

أو من داخل مشروعك:

```apl
استورد pyghidra
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyghidra`، فلازم تكون متسطبة:

```
pip install pyghidra
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 52، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيغيدرا_ابي_استهلك_بروجرام` | `pyghidra.api.consume_program` | دالة |
| `بيغيدرا_ابي_افتح_بروجيكت` | `pyghidra.api.open_project` | دالة |
| `بيغيدرا_ابي_افتح_فيليسيستيم` | `pyghidra.api.open_filesystem` | دالة |
| `بيغيدرا_ابي_اناليز` | `pyghidra.api.analyze` | دالة |
| `بيغيدرا_ابي_اناليسيس_بروبيرتيس` | `pyghidra.api.analysis_properties` | دالة |
| `بيغيدرا_ابي_بدء` | `pyghidra.api.start` | دالة |
| `بيغيدرا_ابي_بروجرام_كونتيكست` | `pyghidra.api.program_context` | دالة |
| `بيغيدرا_ابي_بروجرام_لودير` | `pyghidra.api.program_loader` | دالة |
| `بيغيدرا_ابي_بروجرام_معلومات` | `pyghidra.api.program_info` | دالة |
| `بيغيدرا_ابي_بروجرام_نوع_خطأ` | `pyghidra.api.ProgramTypeError` | دالة |
| `بيغيدرا_ابي_تاسك_مونيتور` | `pyghidra.api.task_monitor` | دالة |
| `بيغيدرا_ابي_ترانساكتيون` | `pyghidra.api.transaction` | دالة |
| `بيغيدرا_ابي_ستارتيد` | `pyghidra.api.started` | دالة |
| `بيغيدرا_ابي_غيدرا_سكريبت` | `pyghidra.api.ghidra_script` | دالة |
| `بيغيدرا_ابي_والك_بروجرامس` | `pyghidra.api.walk_programs` | دالة |
| `بيغيدرا_ابي_والك_بروجيكت` | `pyghidra.api.walk_project` | دالة |
| `بيغيدرا_جافاك_جافا_كومبيل` | `pyghidra.javac.java_compile` | دالة |
| `بيغيدرا_جوي_جلب_كورينت_ينتيربريتير` | `pyghidra.gui.get_current_interpreter` | دالة |
| `بيغيدرا_جوي_جوي` | `pyghidra.gui.gui` | دالة |
| `بيغيدرا_سكريبت_برينت_ستاكتراك` | `pyghidra.script.print_stacktrace` | دالة |
| `بيغيدرا_سكريبت_بي_غيدرا_سكريبت` | `pyghidra.script.PyGhidraScript` | دالة |
| `بيغيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك` | `pyghidra.script.PyGhidraScript.get_static` | دالة |
| `بيغيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك_عرض` | `pyghidra.script.PyGhidraScript.get_static_view` | دالة |
| `بيغيدرا_سكريبت_بي_غيدرا_سكريبت_شغّل` | `pyghidra.script.PyGhidraScript.run` | دالة |
| `بيغيدرا_سكريبت_بي_غيدرا_سكريبت_ضبط` | `pyghidra.script.PyGhidraScript.set` | دالة |
| `بيغيدرا_سكريبت_جلب_كورينت_ينتيربريتير` | `pyghidra.script.get_current_interpreter` | دالة |
| `بيغيدرا_غيدرا_لاونتش_بارسيد_ارجس` | `pyghidra.ghidra_launch.ParsedArgs` | دالة |
| `بيغيدرا_غيدرا_لاونتش_جلب_بارسير` | `pyghidra.ghidra_launch.get_parser` | دالة |
| `بيغيدرا_غيدرا_لاونتش_غيدرا_لاونتشير` | `pyghidra.ghidra_launch.GhidraLauncher` | دالة |
| `بيغيدرا_فيرسيون_ابليكاتيون_معلومات` | `pyghidra.version.ApplicationInfo` | دالة |
| `بيغيدرا_فيرسيون_ابليكاتيون_معلومات_فروم_ملف` | `pyghidra.version.ApplicationInfo.from_file` | دالة |
| `بيغيدرا_فيرسيون_يكستينسيون_ديتيلس` | `pyghidra.version.ExtensionDetails` | دالة |
| `بيغيدرا_فيرسيون_يكستينسيون_ديتيلس_فروم_ملف` | `pyghidra.version.ExtensionDetails.from_file` | دالة |
| `بيغيدرا_كور_افتح_بروجرام` | `pyghidra.core.open_program` | دالة |
| `بيغيدرا_كور_شغّل_سكريبت` | `pyghidra.core.run_script` | دالة |
| `بيغيدرا_كونفيرتيرس_مسار_إلى_ملف` | `pyghidra.converters.pathToFile` | دالة |
| `بيغيدرا_كونفيرتيرس_مسار_إلى_نص` | `pyghidra.converters.pathToString` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير` | `pyghidra.launcher.PyGhidraLauncher` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_أضف_فمارجس` | `pyghidra.launcher.PyGhidraLauncher.add_vmargs` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_أضف_كلاس_فيليس` | `pyghidra.launcher.PyGhidraLauncher.add_class_files` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_أضف_كلاسباثس` | `pyghidra.launcher.PyGhidraLauncher.add_classpaths` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_بدء` | `pyghidra.launcher.PyGhidraLauncher.start` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_تشيك_غيدرا_فيرسيون` | `pyghidra.launcher.PyGhidraLauncher.check_ghidra_version` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_جلب_ينستال_مسار` | `pyghidra.launcher.PyGhidraLauncher.get_install_path` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_ونينستال_بلوجين` | `pyghidra.launcher.PyGhidraLauncher.uninstall_plugin` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_يملك_لاونتشيد` | `pyghidra.launcher.PyGhidraLauncher.has_launched` | دالة |
| `بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_ينستال_بلوجين` | `pyghidra.launcher.PyGhidraLauncher.install_plugin` | دالة |
| `بيغيدرا_لاونتشير_جوي_بي_غيدرا_لاونتشير` | `pyghidra.launcher.GuiPyGhidraLauncher` | دالة |
| `بيغيدرا_لاونتشير_جوي_بي_غيدرا_لاونتشير_بوبوب_خطأ` | `pyghidra.launcher.GuiPyGhidraLauncher.popup_error` | دالة |
| `بيغيدرا_لاونتشير_ديفيريد_بي_غيدرا_لاونتشير` | `pyghidra.launcher.DeferredPyGhidraLauncher` | دالة |
| `بيغيدرا_لاونتشير_ديفيريد_بي_غيدرا_لاونتشير_ينيتياليز_غيدرا` | `pyghidra.launcher.DeferredPyGhidraLauncher.initialize_ghidra` | دالة |
| `بيغيدرا_لاونتشير_هيدليس_بي_غيدرا_لاونتشير` | `pyghidra.launcher.HeadlessPyGhidraLauncher` | دالة |
| `بيغيدرا_ابي_TYPE_تشيكينج` | `pyghidra.api.TYPE_CHECKING` | ثابت |
| `بيغيدرا_فيرسيون_مينيموم_غيدرا_فيرسيون` | `pyghidra.version.MINIMUM_GHIDRA_VERSION` | ثابت |
| `بيغيدرا_كور_TYPE_تشيكينج` | `pyghidra.core.TYPE_CHECKING` | ثابت |
| `بيغيدرا_لاونتشير_مينيموم_غيدرا_فيرسيون` | `pyghidra.launcher.MINIMUM_GHIDRA_VERSION` | ثابت |
