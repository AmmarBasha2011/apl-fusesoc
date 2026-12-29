Last updated: 2026-12-05

# مكتبة fusesoc للغة APL

مكتبة fusesoc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fusesoc`.

## التثبيت

```
عمار مكتبة تحميل fusesoc
```

أو من داخل مشروعك:

```apl
استورد fusesoc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fusesoc`، فلازم تكون متسطبة:

```
pip install fusesoc
```

## الكلمات اللي بتضيفها

**126 عنصراً عربياً** (الدوال: 113، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فوسيسوك_إعداد_إعداد` | `fusesoc.config.Config` | دالة |
| `فوسيسوك_إعداد_إعداد_أضف_ليبراري` | `fusesoc.config.Config.add_library` | دالة |
| `فوسيسوك_إعداد_إعداد_اكتب` | `fusesoc.config.Config.write` | دالة |
| `فوسيسوك_سيجناتور_سيجن` | `fusesoc.signature.sign` | دالة |
| `فوسيسوك_سيجناتور_فيريفي` | `fusesoc.signature.verify` | دالة |
| `فوسيسوك_سيجناتور_مين` | `fusesoc.signature.main` | دالة |
| `فوسيسوك_فلنف_فلنف` | `fusesoc.vlnv.Vlnv` | دالة |
| `فوسيسوك_فلنف_فلنف_ديبستر` | `fusesoc.vlnv.Vlnv.depstr` | دالة |
| `فوسيسوك_فلنف_فلنف_سيمبل_VLN_فس` | `fusesoc.vlnv.Vlnv.simpleVLNVs` | دالة |
| `فوسيسوك_فلنف_فلنف_فلن_نص` | `fusesoc.vlnv.Vlnv.vln_str` | دالة |
| `فوسيسوك_فلنف_كومبار_ريلاتيون` | `fusesoc.vlnv.compare_relation` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك` | `fusesoc.fusesoc.Fusesoc` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_أضف_ليبراري` | `fusesoc.fusesoc.Fusesoc.add_library` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جد_كوريس` | `fusesoc.fusesoc.Fusesoc.find_cores` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_باكيند` | `fusesoc.fusesoc.Fusesoc.get_backend` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_جينيراتورس` | `fusesoc.fusesoc.Fusesoc.get_generators` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_كور` | `fusesoc.fusesoc.Fusesoc.get_core` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_كوريس` | `fusesoc.fusesoc.Fusesoc.get_cores` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_ليبراري` | `fusesoc.fusesoc.Fusesoc.get_library` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_ليبراريس` | `fusesoc.fusesoc.Fusesoc.get_libraries` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_جلب_ورك_روت` | `fusesoc.fusesoc.Fusesoc.get_work_root` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_حدّث_ليبراريس` | `fusesoc.fusesoc.Fusesoc.update_libraries` | دالة |
| `فوسيسوك_فوسيسوك_فوسيسوك_ينيت_تسجيل` | `fusesoc.fusesoc.Fusesoc.init_logging` | دالة |
| `فوسيسوك_كور_كور` | `fusesoc.core.Core` | دالة |
| `فوسيسوك_كوريماناجير_ديبيندينسي_خطأ` | `fusesoc.coremanager.DependencyError` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB` | `fusesoc.coremanager.CoreDB` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB_أضف` | `fusesoc.coremanager.CoreDB.add` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB_جد` | `fusesoc.coremanager.CoreDB.find` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB_حمّل_لوكفيل` | `fusesoc.coremanager.CoreDB.load_lockfile` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB_ستور_لوكفيل` | `fusesoc.coremanager.CoreDB.store_lockfile` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB_سولف` | `fusesoc.coremanager.CoreDB.solve` | دالة |
| `فوسيسوك_كوريماناجير_كور_DB_مابينج_ضبط` | `fusesoc.coremanager.CoreDB.mapping_set` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير` | `fusesoc.coremanager.CoreManager` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_أضف_ليبراري` | `fusesoc.coremanager.CoreManager.add_library` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_جد_كوريس` | `fusesoc.coremanager.CoreManager.find_cores` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_جلب_جينيراتورس` | `fusesoc.coremanager.CoreManager.get_generators` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_جلب_ديبيندس` | `fusesoc.coremanager.CoreManager.get_depends` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_جلب_كور` | `fusesoc.coremanager.CoreManager.get_core` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_جلب_كوريس` | `fusesoc.coremanager.CoreManager.get_cores` | دالة |
| `فوسيسوك_كوريماناجير_كور_ماناجير_جلب_ليبراريس` | `fusesoc.coremanager.CoreManager.get_libraries` | دالة |
| `فوسيسوك_لوكفيل_حمّل_لوكفيل` | `fusesoc.lockfile.load_lockfile` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف` | `fusesoc.lockfile.LockFile` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_حدّث` | `fusesoc.lockfile.LockFile.update` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_حمّل` | `fusesoc.lockfile.LockFile.load` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_ستور` | `fusesoc.lockfile.LockFile.store` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_كور_فلنف_يكسيستس` | `fusesoc.lockfile.LockFile.core_vlnv_exists` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_كوريس` | `fusesoc.lockfile.LockFile.cores` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_كوريس_فلنف` | `fusesoc.lockfile.LockFile.cores_vlnv` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_نمط` | `fusesoc.lockfile.LockFileMode` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_نو_كوريس` | `fusesoc.lockfile.LockFile.no_cores` | دالة |
| `فوسيسوك_ليبراري_ليبراري` | `fusesoc.library.Library` | دالة |
| `فوسيسوك_ليبراريماناجير_ليبراري_ماناجير` | `fusesoc.librarymanager.LibraryManager` | دالة |
| `فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_أضف_ليبراري` | `fusesoc.librarymanager.LibraryManager.add_library` | دالة |
| `فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_جلب_ليبراري` | `fusesoc.librarymanager.LibraryManager.get_library` | دالة |
| `فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_جلب_ليبراريس` | `fusesoc.librarymanager.LibraryManager.get_libraries` | دالة |
| `فوسيسوك_ليبراريماناجير_ليبراري_ماناجير_حدّث` | `fusesoc.librarymanager.LibraryManager.update` | دالة |
| `فوسيسوك_مين_أضف_ليبراري` | `fusesoc.main.add_library` | دالة |
| `فوسيسوك_مين_إعداد` | `fusesoc.main.config` | دالة |
| `فوسيسوك_مين_ابورت_هاندلير` | `fusesoc.main.abort_handler` | دالة |
| `فوسيسوك_مين_ارجس_إلى_إعداد` | `fusesoc.main.args_to_config` | دالة |
| `فوسيسوك_مين_بارس_ارجس` | `fusesoc.main.parse_args` | دالة |
| `فوسيسوك_مين_بجم` | `fusesoc.main.pgm` | دالة |
| `فوسيسوك_مين_بريبار_ورك_روت` | `fusesoc.main.prepare_work_root` | دالة |
| `فوسيسوك_مين_تول_كومبليتير` | `fusesoc.main.ToolCompleter` | دالة |
| `فوسيسوك_مين_جلب_بارسير` | `fusesoc.main.get_parser` | دالة |
| `فوسيسوك_مين_جين_شو` | `fusesoc.main.gen_show` | دالة |
| `فوسيسوك_مين_جين_قائمة` | `fusesoc.main.gen_list` | دالة |
| `فوسيسوك_مين_جين_كلين` | `fusesoc.main.gen_clean` | دالة |
| `فوسيسوك_مين_جين_كومبليتير` | `fusesoc.main.GenCompleter` | دالة |
| `فوسيسوك_مين_حدّث` | `fusesoc.main.update` | دالة |
| `فوسيسوك_مين_شغّل` | `fusesoc.main.run` | دالة |
| `فوسيسوك_مين_فوسيسوك` | `fusesoc.main.fusesoc` | دالة |
| `فوسيسوك_مين_فيتش` | `fusesoc.main.fetch` | دالة |
| `فوسيسوك_مين_قائمة_باثس` | `fusesoc.main.list_paths` | دالة |
| `فوسيسوك_مين_قائمة_تولس` | `fusesoc.main.list_tools` | دالة |
| `فوسيسوك_مين_قائمة_كوريس` | `fusesoc.main.list_cores` | دالة |
| `فوسيسوك_مين_كور_سيجن` | `fusesoc.main.core_sign` | دالة |
| `فوسيسوك_مين_كور_كومبليتير` | `fusesoc.main.CoreCompleter` | دالة |
| `فوسيسوك_مين_كور_معلومات` | `fusesoc.main.core_info` | دالة |
| `فوسيسوك_مين_ليبراري_قائمة` | `fusesoc.main.library_list` | دالة |
| `فوسيسوك_مين_مين` | `fusesoc.main.main` | دالة |
| `فوسيسوك_وتيلس_سيتوب_تسجيل` | `fusesoc.utils.setup_logging` | دالة |
| `فوسيسوك_وتيلس_سيجباث` | `fusesoc.utils.cygpath` | دالة |
| `فوسيسوك_وتيلس_فريد_ديرس` | `fusesoc.utils.unique_dirs` | دالة |
| `فوسيسوك_وتيلس_كولوريد_فورماتير` | `fusesoc.utils.ColoredFormatter` | دالة |
| `فوسيسوك_وتيلس_كولوريد_فورماتير_فورمات` | `fusesoc.utils.ColoredFormatter.format` | دالة |
| `فوسيسوك_وتيلس_لاونتشير` | `fusesoc.utils.Launcher` | دالة |
| `فوسيسوك_وتيلس_لاونتشير_شغّل` | `fusesoc.utils.Launcher.run` | دالة |
| `فوسيسوك_وتيلس_ميرج_قاموس` | `fusesoc.utils.merge_dict` | دالة |
| `فوسيسوك_وتيلس_هل_مينجو` | `fusesoc.utils.is_mingw` | دالة |
| `فوسيسوك_وتيلس_يامل_اقرأ` | `fusesoc.utils.yaml_read` | دالة |
| `فوسيسوك_وتيلس_يامل_فريد` | `fusesoc.utils.yaml_fread` | دالة |
| `فوسيسوك_وتيلس_يامل_فرّغ` | `fusesoc.utils.yaml_dump` | دالة |
| `فوسيسوك_وتيلس_يامل_فوريت` | `fusesoc.utils.yaml_fwrite` | دالة |
| `فوسيسوك_يداليزير_تبتج` | `fusesoc.edalizer.Ttptttg` | دالة |
| `فوسيسوك_يداليزير_تبتج_اكوير_ذاكرة_مؤقتة_قفل` | `fusesoc.edalizer.Ttptttg.acquire_cache_lock` | دالة |
| `فوسيسوك_يداليزير_تبتج_جينيرات` | `fusesoc.edalizer.Ttptttg.generate` | دالة |
| `فوسيسوك_يداليزير_تبتج_هل_جينيراتور_كاتشيبل` | `fusesoc.edalizer.Ttptttg.is_generator_cacheable` | دالة |
| `فوسيسوك_يداليزير_تبتج_هل_كاتشيبل` | `fusesoc.edalizer.Ttptttg.is_cacheable` | دالة |
| `فوسيسوك_يداليزير_تبتج_هل_ينبوت_كاتشيبل` | `fusesoc.edalizer.Ttptttg.is_input_cacheable` | دالة |
| `فوسيسوك_يداليزير_ملف_اكتيون` | `fusesoc.edalizer.FileAction` | دالة |
| `فوسيسوك_يداليزير_نص_2_منطقي` | `fusesoc.edalizer.str2bool` | دالة |
| `فوسيسوك_يداليزير_يداليزير` | `fusesoc.edalizer.Edalizer` | دالة |
| `فوسيسوك_يداليزير_يداليزير_أضف_بارسيد_ارجس` | `fusesoc.edalizer.Edalizer.add_parsed_args` | دالة |
| `فوسيسوك_يداليزير_يداليزير_إلى_يامل` | `fusesoc.edalizer.Edalizer.to_yaml` | دالة |
| `فوسيسوك_يداليزير_يداليزير_إنشاء_يدام` | `fusesoc.edalizer.Edalizer.create_edam` | دالة |
| `فوسيسوك_يداليزير_يداليزير_ابلي_فيلتيرس` | `fusesoc.edalizer.Edalizer.apply_filters` | دالة |
| `فوسيسوك_يداليزير_يداليزير_بارس_ارجس` | `fusesoc.edalizer.Edalizer.parse_args` | دالة |
| `فوسيسوك_يداليزير_يداليزير_سيتوب_كوريس` | `fusesoc.edalizer.Edalizer.setup_cores` | دالة |
| `فوسيسوك_يداليزير_يداليزير_شغّل` | `fusesoc.edalizer.Edalizer.run` | دالة |
| `فوسيسوك_يداليزير_يداليزير_شغّل_جينيراتورس` | `fusesoc.edalizer.Edalizer.run_generators` | دالة |
| `فوسيسوك_يداليزير_يداليزير_يكسبورت` | `fusesoc.edalizer.Edalizer.export` | دالة |
| `فوسيسوك_يداليزير_يداليزير_يكستراكت_جينيراتورس` | `fusesoc.edalizer.Edalizer.extract_generators` | دالة |
| `فوسيسوك_لوكفيل_قفل_ملف_نمط_LOAD` | `fusesoc.lockfile.LockFileMode.LOAD` | ثابت |
| `فوسيسوك_لوكفيل_قفل_ملف_نمط_STORE` | `fusesoc.lockfile.LockFileMode.STORE` | ثابت |
| `فوسيسوك_لوكفيل_قفل_ملف_نمط_ديسابليد` | `fusesoc.lockfile.LockFileMode.DISABLED` | ثابت |
| `فوسيسوك_وتيلس_BLACK` | `fusesoc.utils.BLACK` | ثابت |
| `فوسيسوك_وتيلس_BLUE` | `fusesoc.utils.BLUE` | ثابت |
| `فوسيسوك_وتيلس_COLOR_SEQ` | `fusesoc.utils.COLOR_SEQ` | ثابت |
| `فوسيسوك_وتيلس_CYAN` | `fusesoc.utils.CYAN` | ثابت |
| `فوسيسوك_وتيلس_GREEN` | `fusesoc.utils.GREEN` | ثابت |
| `فوسيسوك_وتيلس_RED` | `fusesoc.utils.RED` | ثابت |
| `فوسيسوك_وتيلس_RESET_SEQ` | `fusesoc.utils.RESET_SEQ` | ثابت |
| `فوسيسوك_وتيلس_WHITE` | `fusesoc.utils.WHITE` | ثابت |
| `فوسيسوك_وتيلس_ماجينتا` | `fusesoc.utils.MAGENTA` | ثابت |
| `فوسيسوك_وتيلس_يلو` | `fusesoc.utils.YELLOW` | ثابت |
