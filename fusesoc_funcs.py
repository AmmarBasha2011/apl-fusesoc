"""مولّد تلقائياً — مكتبة fusesoc لـ APL.

مكتبة fusesoc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fusesoc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUSESOC_FUNCS = {
    "فوسيسوك_إعداد_إعداد": "fusesoc.config.Config",
    "فوسيسوك_إعداد_إعداد_أضف_ليبراري": "fusesoc.config.Config.add_library",
    "فوسيسوك_إعداد_إعداد_اكتب": "fusesoc.config.Config.write",
    "فوسيسوك_سيجناتور_سيجن": "fusesoc.signature.sign",
    "فوسيسوك_سيجناتور_فيريفي": "fusesoc.signature.verify",
    "فوسيسوك_سيجناتور_مين": "fusesoc.signature.main",
    "فوسيسوك_فلنف_فلنف": "fusesoc.vlnv.Vlnv",
    "فوسيسوك_فلنف_فلنف_ديبستر": "fusesoc.vlnv.Vlnv.depstr",
    "فوسيسوك_فلنف_فلنف_سيمبل_VLN_فس": "fusesoc.vlnv.Vlnv.simpleVLNVs",
    "فوسيسوك_فلنف_فلنف_فلن_نص": "fusesoc.vlnv.Vlnv.vln_str",
    "فوسيسوك_فلنف_كومبار_ريلاتيون": "fusesoc.vlnv.compare_relation",
    "فوسيسوك_فوسيسوك_فوسيسوك": "fusesoc.fusesoc.Fusesoc",
    "فوسيسوك_فوسيسوك_فوسيسوك_أضف_ليبراري": "fusesoc.fusesoc.Fusesoc.add_library",
    "فوسيسوك_فوسيسوك_فوسيسوك_جد_كوريس": "fusesoc.fusesoc.Fusesoc.find_cores",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_باكيند": "fusesoc.fusesoc.Fusesoc.get_backend",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_جينيراتورس": "fusesoc.fusesoc.Fusesoc.get_generators",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_كور": "fusesoc.fusesoc.Fusesoc.get_core",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_كوريس": "fusesoc.fusesoc.Fusesoc.get_cores",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_ليبراري": "fusesoc.fusesoc.Fusesoc.get_library",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_ليبراريس": "fusesoc.fusesoc.Fusesoc.get_libraries",
    "فوسيسوك_فوسيسوك_فوسيسوك_جلب_ورك_روت": "fusesoc.fusesoc.Fusesoc.get_work_root",
    "فوسيسوك_فوسيسوك_فوسيسوك_حدّث_ليبراريس": "fusesoc.fusesoc.Fusesoc.update_libraries",
    "فوسيسوك_فوسيسوك_فوسيسوك_ينيت_تسجيل": "fusesoc.fusesoc.Fusesoc.init_logging",
    "فوسيسوك_كور_كور": "fusesoc.core.Core",
    "فوسيسوك_كوريماناجير_ديبيندينسي_خطأ": "fusesoc.coremanager.DependencyError",
    "فوسيسوك_كوريماناجير_كور_DB": "fusesoc.coremanager.CoreDB",
    "فوسيسوك_كوريماناجير_كور_DB_أضف": "fusesoc.coremanager.CoreDB.add",
    "فوسيسوك_كوريماناجير_كور_DB_جد": "fusesoc.coremanager.CoreDB.find",
    "فوسيسوك_كوريماناجير_كور_DB_حمّل_لوكفيل": "fusesoc.coremanager.CoreDB.load_lockfile",
    "فوسيسوك_كوريماناجير_كور_DB_ستور_لوكفيل": "fusesoc.coremanager.CoreDB.store_lockfile",
    "فوسيسوك_كوريماناجير_كور_DB_سولف": "fusesoc.coremanager.CoreDB.solve",
    "فوسيسوك_كوريماناجير_كور_DB_مابينج_ضبط": "fusesoc.coremanager.CoreDB.mapping_set",
    "فوسيسوك_كوريماناجير_كور_ماناجير": "fusesoc.coremanager.CoreManager",
    "فوسيسوك_كوريماناجير_كور_ماناجير_أضف_ليبراري": "fusesoc.coremanager.CoreManager.add_library",
    "فوسيسوك_كوريماناجير_كور_ماناجير_جد_كوريس": "fusesoc.coremanager.CoreManager.find_cores",
    "فوسيسوك_كوريماناجير_كور_ماناجير_جلب_جينيراتورس": "fusesoc.coremanager.CoreManager.get_generators",
    "فوسيسوك_كوريماناجير_كور_ماناجير_جلب_ديبيندس": "fusesoc.coremanager.CoreManager.get_depends",
    "فوسيسوك_كوريماناجير_كور_ماناجير_جلب_كور": "fusesoc.coremanager.CoreManager.get_core",
    "فوسيسوك_كوريماناجير_كور_ماناجير_جلب_كوريس": "fusesoc.coremanager.CoreManager.get_cores",
    "فوسيسوك_كوريماناجير_كور_ماناجير_جلب_ليبراريس": "fusesoc.coremanager.CoreManager.get_libraries",
    "فوسيسوك_لوكفيل_حمّل_لوكفيل": "fusesoc.lockfile.load_lockfile",
    "فوسيسوك_لوكفيل_قفل_ملف": "fusesoc.lockfile.LockFile",
    "فوسيسوك_لوكفيل_قفل_ملف_حدّث": "fusesoc.lockfile.LockFile.update",
    "فوسيسوك_لوكفيل_قفل_ملف_حمّل": "fusesoc.lockfile.LockFile.load",
    "فوسيسوك_لوكفيل_قفل_ملف_ستور": "fusesoc.lockfile.LockFile.store",
    "فوسيسوك_لوكفيل_قفل_ملف_كور_فلنف_يكسيستس": "fusesoc.lockfile.LockFile.core_vlnv_exists",
    "فوسيسوك_لوكفيل_قفل_ملف_كوريس": "fusesoc.lockfile.LockFile.cores",
    "فوسيسوك_لوكفيل_قفل_ملف_كوريس_فلنف": "fusesoc.lockfile.LockFile.cores_vlnv",
    "فوسيسوك_لوكفيل_قفل_ملف_نمط": "fusesoc.lockfile.LockFileMode",
    "فوسيسوك_لوكفيل_قفل_ملف_نو_كوريس": "fusesoc.lockfile.LockFile.no_cores",
    "فوسيسوك_ليبراري_ليبراري": "fusesoc.library.Library",
    "فوسيسوك_ليبراريماناجير_ليبراري_ماناجير": "fusesoc.librarymanager.LibraryManager",
    "فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_أضف_ليبراري": "fusesoc.librarymanager.LibraryManager.add_library",
    "فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_جلب_ليبراري": "fusesoc.librarymanager.LibraryManager.get_library",
    "فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_جلب_ليبراريس": "fusesoc.librarymanager.LibraryManager.get_libraries",
    "فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_حدّث": "fusesoc.librarymanager.LibraryManager.update",
    "فوسيسوك_مين_أضف_ليبراري": "fusesoc.main.add_library",
    "فوسيسوك_مين_إعداد": "fusesoc.main.config",
    "فوسيسوك_مين_ابورت_هاندلير": "fusesoc.main.abort_handler",
    "فوسيسوك_مين_ارجس_إلى_إعداد": "fusesoc.main.args_to_config",
    "فوسيسوك_مين_بارس_ارجس": "fusesoc.main.parse_args",
    "فوسيسوك_مين_بجم": "fusesoc.main.pgm",
    "فوسيسوك_مين_بريبار_ورك_روت": "fusesoc.main.prepare_work_root",
    "فوسيسوك_مين_تول_كومبليتير": "fusesoc.main.ToolCompleter",
    "فوسيسوك_مين_جلب_بارسير": "fusesoc.main.get_parser",
    "فوسيسوك_مين_جين_شو": "fusesoc.main.gen_show",
    "فوسيسوك_مين_جين_قائمة": "fusesoc.main.gen_list",
    "فوسيسوك_مين_جين_كلين": "fusesoc.main.gen_clean",
    "فوسيسوك_مين_جين_كومبليتير": "fusesoc.main.GenCompleter",
    "فوسيسوك_مين_حدّث": "fusesoc.main.update",
    "فوسيسوك_مين_شغّل": "fusesoc.main.run",
    "فوسيسوك_مين_فوسيسوك": "fusesoc.main.fusesoc",
    "فوسيسوك_مين_فيتش": "fusesoc.main.fetch",
    "فوسيسوك_مين_قائمة_باثس": "fusesoc.main.list_paths",
    "فوسيسوك_مين_قائمة_تولس": "fusesoc.main.list_tools",
    "فوسيسوك_مين_قائمة_كوريس": "fusesoc.main.list_cores",
    "فوسيسوك_مين_كور_سيجن": "fusesoc.main.core_sign",
    "فوسيسوك_مين_كور_كومبليتير": "fusesoc.main.CoreCompleter",
    "فوسيسوك_مين_كور_معلومات": "fusesoc.main.core_info",
    "فوسيسوك_مين_ليبراري_قائمة": "fusesoc.main.library_list",
    "فوسيسوك_مين_مين": "fusesoc.main.main",
    "فوسيسوك_وتيلس_سيتوب_تسجيل": "fusesoc.utils.setup_logging",
    "فوسيسوك_وتيلس_سيجباث": "fusesoc.utils.cygpath",
    "فوسيسوك_وتيلس_فريد_ديرس": "fusesoc.utils.unique_dirs",
    "فوسيسوك_وتيلس_كولوريد_فورماتير": "fusesoc.utils.ColoredFormatter",
    "فوسيسوك_وتيلس_كولوريد_فورماتير_فورمات": "fusesoc.utils.ColoredFormatter.format",
    "فوسيسوك_وتيلس_لاونتشير": "fusesoc.utils.Launcher",
    "فوسيسوك_وتيلس_لاونتشير_شغّل": "fusesoc.utils.Launcher.run",
    "فوسيسوك_وتيلس_ميرج_قاموس": "fusesoc.utils.merge_dict",
    "فوسيسوك_وتيلس_هل_مينجو": "fusesoc.utils.is_mingw",
    "فوسيسوك_وتيلس_يامل_اقرأ": "fusesoc.utils.yaml_read",
    "فوسيسوك_وتيلس_يامل_فريد": "fusesoc.utils.yaml_fread",
    "فوسيسوك_وتيلس_يامل_فرّغ": "fusesoc.utils.yaml_dump",
    "فوسيسوك_وتيلس_يامل_فوريت": "fusesoc.utils.yaml_fwrite",
    "فوسيسوك_يداليزير_تبتج": "fusesoc.edalizer.Ttptttg",
    "فوسيسوك_يداليزير_تبتج_اكوير_ذاكرة_مؤقتة_قفل": "fusesoc.edalizer.Ttptttg.acquire_cache_lock",
    "فوسيسوك_يداليزير_تبتج_جينيرات": "fusesoc.edalizer.Ttptttg.generate",
    "فوسيسوك_يداليزير_تبتج_هل_جينيراتور_كاتشيبل": "fusesoc.edalizer.Ttptttg.is_generator_cacheable",
    "فوسيسوك_يداليزير_تبتج_هل_كاتشيبل": "fusesoc.edalizer.Ttptttg.is_cacheable",
    "فوسيسوك_يداليزير_تبتج_هل_ينبوت_كاتشيبل": "fusesoc.edalizer.Ttptttg.is_input_cacheable",
    "فوسيسوك_يداليزير_ملف_اكتيون": "fusesoc.edalizer.FileAction",
    "فوسيسوك_يداليزير_نص_2_منطقي": "fusesoc.edalizer.str2bool",
    "فوسيسوك_يداليزير_يداليزير": "fusesoc.edalizer.Edalizer",
    "فوسيسوك_يداليزير_يداليزير_أضف_بارسيد_ارجس": "fusesoc.edalizer.Edalizer.add_parsed_args",
    "فوسيسوك_يداليزير_يداليزير_إلى_يامل": "fusesoc.edalizer.Edalizer.to_yaml",
    "فوسيسوك_يداليزير_يداليزير_إنشاء_يدام": "fusesoc.edalizer.Edalizer.create_edam",
    "فوسيسوك_يداليزير_يداليزير_ابلي_فيلتيرس": "fusesoc.edalizer.Edalizer.apply_filters",
    "فوسيسوك_يداليزير_يداليزير_بارس_ارجس": "fusesoc.edalizer.Edalizer.parse_args",
    "فوسيسوك_يداليزير_يداليزير_سيتوب_كوريس": "fusesoc.edalizer.Edalizer.setup_cores",
    "فوسيسوك_يداليزير_يداليزير_شغّل": "fusesoc.edalizer.Edalizer.run",
    "فوسيسوك_يداليزير_يداليزير_شغّل_جينيراتورس": "fusesoc.edalizer.Edalizer.run_generators",
    "فوسيسوك_يداليزير_يداليزير_يكسبورت": "fusesoc.edalizer.Edalizer.export",
    "فوسيسوك_يداليزير_يداليزير_يكستراكت_جينيراتورس": "fusesoc.edalizer.Edalizer.extract_generators",
}

FUSESOC_CONSTS = {
    "فوسيسوك_لوكفيل_قفل_ملف_نمط_LOAD": "fusesoc.lockfile.LockFileMode.LOAD",
    "فوسيسوك_لوكفيل_قفل_ملف_نمط_STORE": "fusesoc.lockfile.LockFileMode.STORE",
    "فوسيسوك_لوكفيل_قفل_ملف_نمط_ديسابليد": "fusesoc.lockfile.LockFileMode.DISABLED",
    "فوسيسوك_وتيلس_BLACK": "fusesoc.utils.BLACK",
    "فوسيسوك_وتيلس_BLUE": "fusesoc.utils.BLUE",
    "فوسيسوك_وتيلس_COLOR_SEQ": "fusesoc.utils.COLOR_SEQ",
    "فوسيسوك_وتيلس_CYAN": "fusesoc.utils.CYAN",
    "فوسيسوك_وتيلس_GREEN": "fusesoc.utils.GREEN",
    "فوسيسوك_وتيلس_RED": "fusesoc.utils.RED",
    "فوسيسوك_وتيلس_RESET_SEQ": "fusesoc.utils.RESET_SEQ",
    "فوسيسوك_وتيلس_WHITE": "fusesoc.utils.WHITE",
    "فوسيسوك_وتيلس_ماجينتا": "fusesoc.utils.MAGENTA",
    "فوسيسوك_وتيلس_يلو": "fusesoc.utils.YELLOW",
}

IMPORT_MODULES = ['fusesoc', 'fusesoc.config', 'fusesoc.core', 'fusesoc.coremanager', 'fusesoc.edalizer', 'fusesoc.fusesoc', 'fusesoc.library', 'fusesoc.librarymanager', 'fusesoc.lockfile', 'fusesoc.main', 'fusesoc.signature', 'fusesoc.utils', 'fusesoc.vlnv']
IMPORT_CHECK = r"(?<![\w.])(?:fusesoc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUSESOC_HELP = [
    "# fusesoc - مكتبة fusesoc للغة APL",
]

_FUSESOC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fusesoc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUSESOC_CONSTS:
        return FUSESOC_CONSTS[word]
    if word in FUSESOC_FUNCS:
        return FUSESOC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUSESOC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUSESOC_TOKEN.sub(_fusesoc_replace, text)
