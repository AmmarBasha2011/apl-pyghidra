"""مولّد تلقائياً — مكتبة pyghidra لـ APL.

مكتبة pyghidra للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyghidra، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGHIDRA_FUNCS = {
    "بيغيدرا_ابي_استهلك_بروجرام": "pyghidra.api.consume_program",
    "بيغيدرا_ابي_افتح_بروجيكت": "pyghidra.api.open_project",
    "بيغيدرا_ابي_افتح_فيليسيستيم": "pyghidra.api.open_filesystem",
    "بيغيدرا_ابي_اناليز": "pyghidra.api.analyze",
    "بيغيدرا_ابي_اناليسيس_بروبيرتيس": "pyghidra.api.analysis_properties",
    "بيغيدرا_ابي_بدء": "pyghidra.api.start",
    "بيغيدرا_ابي_بروجرام_كونتيكست": "pyghidra.api.program_context",
    "بيغيدرا_ابي_بروجرام_لودير": "pyghidra.api.program_loader",
    "بيغيدرا_ابي_بروجرام_معلومات": "pyghidra.api.program_info",
    "بيغيدرا_ابي_بروجرام_نوع_خطأ": "pyghidra.api.ProgramTypeError",
    "بيغيدرا_ابي_تاسك_مونيتور": "pyghidra.api.task_monitor",
    "بيغيدرا_ابي_ترانساكتيون": "pyghidra.api.transaction",
    "بيغيدرا_ابي_ستارتيد": "pyghidra.api.started",
    "بيغيدرا_ابي_غيدرا_سكريبت": "pyghidra.api.ghidra_script",
    "بيغيدرا_ابي_والك_بروجرامس": "pyghidra.api.walk_programs",
    "بيغيدرا_ابي_والك_بروجيكت": "pyghidra.api.walk_project",
    "بيغيدرا_جافاك_جافا_كومبيل": "pyghidra.javac.java_compile",
    "بيغيدرا_جوي_جلب_كورينت_ينتيربريتير": "pyghidra.gui.get_current_interpreter",
    "بيغيدرا_جوي_جوي": "pyghidra.gui.gui",
    "بيغيدرا_سكريبت_برينت_ستاكتراك": "pyghidra.script.print_stacktrace",
    "بيغيدرا_سكريبت_بي_غيدرا_سكريبت": "pyghidra.script.PyGhidraScript",
    "بيغيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك": "pyghidra.script.PyGhidraScript.get_static",
    "بيغيدرا_سكريبت_بي_غيدرا_سكريبت_جلب_ستاتيك_عرض": "pyghidra.script.PyGhidraScript.get_static_view",
    "بيغيدرا_سكريبت_بي_غيدرا_سكريبت_شغّل": "pyghidra.script.PyGhidraScript.run",
    "بيغيدرا_سكريبت_بي_غيدرا_سكريبت_ضبط": "pyghidra.script.PyGhidraScript.set",
    "بيغيدرا_سكريبت_جلب_كورينت_ينتيربريتير": "pyghidra.script.get_current_interpreter",
    "بيغيدرا_غيدرا_لاونتش_بارسيد_ارجس": "pyghidra.ghidra_launch.ParsedArgs",
    "بيغيدرا_غيدرا_لاونتش_جلب_بارسير": "pyghidra.ghidra_launch.get_parser",
    "بيغيدرا_غيدرا_لاونتش_غيدرا_لاونتشير": "pyghidra.ghidra_launch.GhidraLauncher",
    "بيغيدرا_فيرسيون_ابليكاتيون_معلومات": "pyghidra.version.ApplicationInfo",
    "بيغيدرا_فيرسيون_ابليكاتيون_معلومات_فروم_ملف": "pyghidra.version.ApplicationInfo.from_file",
    "بيغيدرا_فيرسيون_يكستينسيون_ديتيلس": "pyghidra.version.ExtensionDetails",
    "بيغيدرا_فيرسيون_يكستينسيون_ديتيلس_فروم_ملف": "pyghidra.version.ExtensionDetails.from_file",
    "بيغيدرا_كور_افتح_بروجرام": "pyghidra.core.open_program",
    "بيغيدرا_كور_شغّل_سكريبت": "pyghidra.core.run_script",
    "بيغيدرا_كونفيرتيرس_مسار_إلى_ملف": "pyghidra.converters.pathToFile",
    "بيغيدرا_كونفيرتيرس_مسار_إلى_نص": "pyghidra.converters.pathToString",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير": "pyghidra.launcher.PyGhidraLauncher",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_أضف_فمارجس": "pyghidra.launcher.PyGhidraLauncher.add_vmargs",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_أضف_كلاس_فيليس": "pyghidra.launcher.PyGhidraLauncher.add_class_files",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_أضف_كلاسباثس": "pyghidra.launcher.PyGhidraLauncher.add_classpaths",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_بدء": "pyghidra.launcher.PyGhidraLauncher.start",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_تشيك_غيدرا_فيرسيون": "pyghidra.launcher.PyGhidraLauncher.check_ghidra_version",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_جلب_ينستال_مسار": "pyghidra.launcher.PyGhidraLauncher.get_install_path",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_ونينستال_بلوجين": "pyghidra.launcher.PyGhidraLauncher.uninstall_plugin",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_يملك_لاونتشيد": "pyghidra.launcher.PyGhidraLauncher.has_launched",
    "بيغيدرا_لاونتشير_بي_غيدرا_لاونتشير_ينستال_بلوجين": "pyghidra.launcher.PyGhidraLauncher.install_plugin",
    "بيغيدرا_لاونتشير_جوي_بي_غيدرا_لاونتشير": "pyghidra.launcher.GuiPyGhidraLauncher",
    "بيغيدرا_لاونتشير_جوي_بي_غيدرا_لاونتشير_بوبوب_خطأ": "pyghidra.launcher.GuiPyGhidraLauncher.popup_error",
    "بيغيدرا_لاونتشير_ديفيريد_بي_غيدرا_لاونتشير": "pyghidra.launcher.DeferredPyGhidraLauncher",
    "بيغيدرا_لاونتشير_ديفيريد_بي_غيدرا_لاونتشير_ينيتياليز_غيدرا": "pyghidra.launcher.DeferredPyGhidraLauncher.initialize_ghidra",
    "بيغيدرا_لاونتشير_هيدليس_بي_غيدرا_لاونتشير": "pyghidra.launcher.HeadlessPyGhidraLauncher",
}

PYGHIDRA_CONSTS = {
    "بيغيدرا_ابي_TYPE_تشيكينج": "pyghidra.api.TYPE_CHECKING",
    "بيغيدرا_فيرسيون_مينيموم_غيدرا_فيرسيون": "pyghidra.version.MINIMUM_GHIDRA_VERSION",
    "بيغيدرا_كور_TYPE_تشيكينج": "pyghidra.core.TYPE_CHECKING",
    "بيغيدرا_لاونتشير_مينيموم_غيدرا_فيرسيون": "pyghidra.launcher.MINIMUM_GHIDRA_VERSION",
}

IMPORT_MODULES = ['pyghidra', 'pyghidra.api', 'pyghidra.converters', 'pyghidra.core', 'pyghidra.ghidra_launch', 'pyghidra.gui', 'pyghidra.javac', 'pyghidra.launcher', 'pyghidra.script', 'pyghidra.version']
IMPORT_CHECK = r"(?<![\w.])(?:pyghidra)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGHIDRA_HELP = [
    "# pyghidra - مكتبة pyghidra للغة APL",
]

_PYGHIDRA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyghidra_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGHIDRA_CONSTS:
        return PYGHIDRA_CONSTS[word]
    if word in PYGHIDRA_FUNCS:
        return PYGHIDRA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGHIDRA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGHIDRA_TOKEN.sub(_pyghidra_replace, text)
