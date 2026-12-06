# مكتبة darkgraylib للغة APL

مكتبة darkgraylib للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `darkgraylib`.

## التثبيت

```
عمار مكتبة تحميل darkgraylib
```

أو من داخل مشروعك:

```apl
استورد darkgraylib
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `darkgraylib`، فلازم تكون متسطبة:

```
pip install darkgraylib
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 82، الثوابت: 39).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داركجريليب_إعداد_أساس_إعداد` | `darkgraylib.config.BaseConfig` | دالة |
| `داركجريليب_إعداد_تومل_اري_أسطر_ينكودير` | `darkgraylib.config.TomlArrayLinesEncoder` | دالة |
| `داركجريليب_إعداد_تومل_اري_أسطر_ينكودير_فرّغ_قائمة` | `darkgraylib.config.TomlArrayLinesEncoder.dump_list` | دالة |
| `داركجريليب_إعداد_جلب_موديفيد_إعداد` | `darkgraylib.config.get_modified_config` | دالة |
| `داركجريليب_إعداد_جلب_يفيكتيف_إعداد` | `darkgraylib.config.get_effective_config` | دالة |
| `داركجريليب_إعداد_حمّل_إعداد` | `darkgraylib.config.load_config` | دالة |
| `داركجريليب_إعداد_ريبلاك_سجل_ليفيل_اسم` | `darkgraylib.config.replace_log_level_name` | دالة |
| `داركجريليب_إعداد_شو_إعداد_يف_ديبوج` | `darkgraylib.config.show_config_if_debug` | دالة |
| `داركجريليب_إعداد_فاليدات_إعداد_مفاتيح` | `darkgraylib.config.validate_config_keys` | دالة |
| `داركجريليب_إعداد_فاليدات_ستدين_سرك` | `darkgraylib.config.validate_stdin_src` | دالة |
| `داركجريليب_إعداد_فرّغ_إعداد` | `darkgraylib.config.dump_config` | دالة |
| `داركجريليب_إعداد_كونفيجوراتيون_خطأ` | `darkgraylib.config.ConfigurationError` | دالة |
| `داركجريليب_إعداد_كونفيرت_إعداد_تشاراكتيرس` | `darkgraylib.config.convert_config_characters` | دالة |
| `داركجريليب_إعداد_كونفيرت_هيفينس_إلى_ونديرسكوريس` | `darkgraylib.config.convert_hyphens_to_underscores` | دالة |
| `داركجريليب_إعداد_كونفيرت_ونديرسكوريس_إلى_هيفينس` | `darkgraylib.config.convert_underscores_to_hyphens` | دالة |
| `داركجريليب_إعداد_وفيريد_كولور_ويث_ينفيرونمينت` | `darkgraylib.config.override_color_with_environment` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_جلب_ريدم_سيكتيونس` | `darkgraylib.argparse_helpers.get_readme_sections` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_جينيرات_خيارات_فور_ريدم` | `darkgraylib.argparse_helpers.generate_options_for_readme` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_حدّث_ريدم_اكتيون` | `darkgraylib.argparse_helpers.UpdateReadmeAction` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_خيارات_فور_ريدم_اكتيون` | `darkgraylib.argparse_helpers.OptionsForReadmeAction` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_سجل_ليفيل_اكتيون` | `darkgraylib.argparse_helpers.LogLevelAction` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_سوبريسيد_علم_اكتيون` | `darkgraylib.argparse_helpers.SuppressedFlagAction` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_فيريفي_ريدم_اكتيون` | `darkgraylib.argparse_helpers.VerifyReadmeAction` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_نيولين_بريسيرفينج_فورماتير` | `darkgraylib.argparse_helpers.NewlinePreservingFormatter` | دالة |
| `داركجريليب_ارجبارس_هيلبيرس_هل_هيلب_سيكتيون` | `darkgraylib.argparse_helpers.is_help_section` | دالة |
| `داركجريليب_بلوجينس_إنشاء_بلوجين` | `darkgraylib.plugins.create_plugin` | دالة |
| `داركجريليب_بلوجينس_جلب_بلوجين_كلاس` | `darkgraylib.plugins.get_plugin_class` | دالة |
| `داركجريليب_بلوجينس_جلب_ينتري_بوينت_ناميس` | `darkgraylib.plugins.get_entry_point_names` | دالة |
| `داركجريليب_بلوجينس_جلب_ينتري_بوينتس_فور_جمّع` | `darkgraylib.plugins.get_entry_points_for_group` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_برانتشيد_ريبو` | `darkgraylib.testtools.git_repo_plugin.branched_repo` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_أضف` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.add` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_إنشاء_برانتش` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.create_branch` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_إنشاء_تاج` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.create_tag` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_إنشاء_ريبوسيتوري` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.create_repository` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_تمب_ريبو` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.tmp_repo` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_جلب_برانتش` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.get_branch` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_جلب_هاش` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.get_hash` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_رينام` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.rename` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_كونتيكست` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.context` | دالة |
| `داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_يكسباند_روت` | `darkgraylib.testtools.git_repo_plugin.GitRepoFixture.expand_root` | دالة |
| `داركجريليب_تيستولس_موك_ارجومينت_بارسير_ماك_تيست_ارجومينت_بارسير` | `darkgraylib.testtools.mock_argument_parser.make_test_argument_parser` | دالة |
| `داركجريليب_تيستولس_هيلبيرس_ريسيس_ور_مطابقات` | `darkgraylib.testtools.helpers.raises_or_matches` | دالة |
| `داركجريليب_تيستولس_هيلبيرس_ريسيس_يف_استثناء` | `darkgraylib.testtools.helpers.raises_if_exception` | دالة |
| `داركجريليب_تيستولس_هيلبيرس_صفّي_قاموس` | `darkgraylib.testtools.helpers.filter_dict` | دالة |
| `داركجريليب_تيستولس_هيلبيرس_ماتشينج_اترس` | `darkgraylib.testtools.helpers.matching_attrs` | دالة |
| `داركجريليب_جيت_جيت_تشيك_اوتبوت_أسطر` | `darkgraylib.git.git_check_output_lines` | دالة |
| `داركجريليب_جيت_جيت_جلب_روت` | `darkgraylib.git.git_get_root` | دالة |
| `داركجريليب_جيت_جيت_جلب_فيرسيون` | `darkgraylib.git.git_get_version` | دالة |
| `داركجريليب_جيت_جيت_جلب_كونتينت_عند_ريفيسيون` | `darkgraylib.git.git_get_content_at_revision` | دالة |
| `داركجريليب_جيت_جيت_جلب_متيم_عند_كوميت` | `darkgraylib.git.git_get_mtime_at_commit` | دالة |
| `داركجريليب_جيت_جيت_ريف_بارس` | `darkgraylib.git.git_rev_parse` | دالة |
| `داركجريليب_جيت_جيت_كلون_لوكال` | `darkgraylib.git.git_clone_local` | دالة |
| `داركجريليب_جيت_ريفيسيون_مدى` | `darkgraylib.git.RevisionRange` | دالة |
| `داركجريليب_جيت_ريفيسيون_مدى_بارس_ويث_كومون_انسيستور` | `darkgraylib.git.RevisionRange.parse_with_common_ancestor` | دالة |
| `داركجريليب_ديف_ديف_اند_جلب_وبكوديس` | `darkgraylib.diff.diff_and_get_opcodes` | دالة |
| `داركجريليب_ديف_طبّق_ونموديفيد_أسطر` | `darkgraylib.diff.map_unmodified_lines` | دالة |
| `داركجريليب_ديف_فاليدات_وبكوديس` | `darkgraylib.diff.validate_opcodes` | دالة |
| `داركجريليب_سجل_سيتوب_تسجيل` | `darkgraylib.log.setup_logging` | دالة |
| `داركجريليب_كوماند_سطر_أضف_بارسير_ارجومينت` | `darkgraylib.command_line.add_parser_argument` | دالة |
| `داركجريليب_كوماند_سطر_ارجومينت_بارسير_فاكتوري` | `darkgraylib.command_line.ArgumentParserFactory` | دالة |
| `داركجريليب_كوماند_سطر_بارس_ارجس` | `darkgraylib.command_line.parse_args` | دالة |
| `داركجريليب_كوماند_سطر_بارس_كوماند_سطر` | `darkgraylib.command_line.parse_command_line` | دالة |
| `داركجريليب_كوماند_سطر_ماك_ارجومينت_بارسير` | `darkgraylib.command_line.make_argument_parser` | دالة |
| `داركجريليب_مين_ريسولف_باثس` | `darkgraylib.main.resolve_paths` | دالة |
| `داركجريليب_هيغليغتينج_شاولد_وس_كولور` | `darkgraylib.highlighting.should_use_color` | دالة |
| `داركجريليب_هيغليغتينج_كولوريز` | `darkgraylib.highlighting.colorize` | دالة |
| `داركجريليب_هيغليغتينج_ليكسيرس_ديسكريبتيون_ليكسير` | `darkgraylib.highlighting.lexers.DescriptionLexer` | دالة |
| `داركجريليب_هيغليغتينج_ليكسيرس_لوكاتيون_ليكسير` | `darkgraylib.highlighting.lexers.LocationLexer` | دالة |
| `داركجريليب_هيغليغتينج_ليكسيرس_لوكاتيون_ليكسير_جلب_توكينس_ونبروسيسيد` | `darkgraylib.highlighting.lexers.LocationLexer.get_tokens_unprocessed` | دالة |
| `داركجريليب_وتيلس_جلب_كومون_روت` | `darkgraylib.utils.get_common_root` | دالة |
| `داركجريليب_وتيلس_جلب_مسار_انسيستري` | `darkgraylib.utils.get_path_ancestry` | دالة |
| `داركجريليب_وتيلس_جوينلينيس` | `darkgraylib.utils.joinlines` | دالة |
| `داركجريليب_وتيلس_ديتيكت_نيولين` | `darkgraylib.utils.detect_newline` | دالة |
| `داركجريليب_وتيلس_سبليتلينيس` | `darkgraylib.utils.splitlines` | دالة |
| `داركجريليب_وتيلس_نص_دوكومينت` | `darkgraylib.utils.TextDocument` | دالة |
| `داركجريليب_وتيلس_نص_دوكومينت_فروم_أسطر` | `darkgraylib.utils.TextDocument.from_lines` | دالة |
| `داركجريليب_وتيلس_نص_دوكومينت_فروم_بايتات` | `darkgraylib.utils.TextDocument.from_bytes` | دالة |
| `داركجريليب_وتيلس_نص_دوكومينت_فروم_ملف` | `darkgraylib.utils.TextDocument.from_file` | دالة |
| `داركجريليب_وتيلس_نص_دوكومينت_فروم_نص` | `darkgraylib.utils.TextDocument.from_str` | دالة |
| `داركجريليب_وتيلس_نص_دوكومينت_نص_ويث_نيولين` | `darkgraylib.utils.TextDocument.string_with_newline` | دالة |
| `داركجريليب_وتيلس_نورماليز_نيولينيس` | `darkgraylib.utils.normalize_newlines` | دالة |
| `داركجريليب_إعداد_TYPE_تشيكينج` | `darkgraylib.config.TYPE_CHECKING` | ثابت |
| `داركجريليب_ارجبارس_هيلبيرس_سوبريس` | `darkgraylib.argparse_helpers.SUPPRESS` | ثابت |
| `داركجريليب_تيستولس_باتشينج_TYPE_تشيكينج` | `darkgraylib.testtools.patching.TYPE_CHECKING` | ثابت |
| `داركجريليب_تيستولس_تيمب_انسخ_TYPE_تشيكينج` | `darkgraylib.testtools.temp_copy.TYPE_CHECKING` | ثابت |
| `داركجريليب_تيستولس_ديف_هيلبيرس_فونكتيونس2_PY` | `darkgraylib.testtools.diff_helpers.FUNCTIONS2_PY` | ثابت |
| `داركجريليب_تيستولس_ديف_هيلبيرس_فونكتيونس2_PY_ريفورماتيد` | `darkgraylib.testtools.diff_helpers.FUNCTIONS2_PY_REFORMATTED` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_BLUE` | `darkgraylib.testtools.highlighting_helpers.BLUE` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_BR_RED` | `darkgraylib.testtools.highlighting_helpers.BR_RED` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_CYAN` | `darkgraylib.testtools.highlighting_helpers.CYAN` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_GREEN` | `darkgraylib.testtools.highlighting_helpers.GREEN` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_RED` | `darkgraylib.testtools.highlighting_helpers.RED` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_RESET` | `darkgraylib.testtools.highlighting_helpers.RESET` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_WHITE` | `darkgraylib.testtools.highlighting_helpers.WHITE` | ثابت |
| `داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_يلو` | `darkgraylib.testtools.highlighting_helpers.YELLOW` | ثابت |
| `داركجريليب_تيستولس_هيلبيرس_TYPE_تشيكينج` | `darkgraylib.testtools.helpers.TYPE_CHECKING` | ثابت |
| `داركجريليب_جيت_EXIT_CODE_ونكنون` | `darkgraylib.git.EXIT_CODE_UNKNOWN` | ثابت |
| `داركجريليب_جيت_GIT_داتيفورمات` | `darkgraylib.git.GIT_DATEFORMAT` | ثابت |
| `داركجريليب_جيت_PIPE` | `darkgraylib.git.PIPE` | ثابت |
| `داركجريليب_جيت_PRE_كوميت_FROM_TO_REFS` | `darkgraylib.git.PRE_COMMIT_FROM_TO_REFS` | ثابت |
| `داركجريليب_جيت_STDIN` | `darkgraylib.git.STDIN` | ثابت |
| `داركجريليب_جيت_وركتري` | `darkgraylib.git.WORKTREE` | ثابت |
| `داركجريليب_كوماند_سطر_EXIT_CODE_FILE_NOT_FOUND` | `darkgraylib.command_line.EXIT_CODE_FILE_NOT_FOUND` | ثابت |
| `داركجريليب_كوماند_سطر_EXIT_CODE_ديبيندينسي` | `darkgraylib.command_line.EXIT_CODE_DEPENDENCY` | ثابت |
| `داركجريليب_كوماند_سطر_EXIT_CODE_كمدلين_ERROR` | `darkgraylib.command_line.EXIT_CODE_CMDLINE_ERROR` | ثابت |
| `داركجريليب_كوماند_سطر_EXIT_CODE_ونكنون` | `darkgraylib.command_line.EXIT_CODE_UNKNOWN` | ثابت |
| `داركجريليب_كوماند_سطر_سوبريس` | `darkgraylib.command_line.SUPPRESS` | ثابت |
| `داركجريليب_هيلب_COLOR` | `darkgraylib.help.COLOR` | ثابت |
| `داركجريليب_هيلب_NO_COLOR` | `darkgraylib.help.NO_COLOR` | ثابت |
| `داركجريليب_هيلب_QUIET` | `darkgraylib.help.QUIET` | ثابت |
| `داركجريليب_هيلب_SRC` | `darkgraylib.help.SRC` | ثابت |
| `داركجريليب_هيلب_STDIN_فيلينام` | `darkgraylib.help.STDIN_FILENAME` | ثابت |
| `داركجريليب_هيلب_ريفيسيون` | `darkgraylib.help.REVISION` | ثابت |
| `داركجريليب_هيلب_فيربوس` | `darkgraylib.help.VERBOSE` | ثابت |
| `داركجريليب_هيلب_فيرسيون` | `darkgraylib.help.VERSION` | ثابت |
| `داركجريليب_هيلب_وركيرس` | `darkgraylib.help.WORKERS` | ثابت |
| `داركجريليب_وتيلس_GIT_داتيفورمات` | `darkgraylib.utils.GIT_DATEFORMAT` | ثابت |
| `داركجريليب_وتيلس_نص_دوكومينت_افتراضي_نيولين` | `darkgraylib.utils.TextDocument.DEFAULT_NEWLINE` | ثابت |
| `داركجريليب_وتيلس_نص_دوكومينت_افتراضي_ينكودينج` | `darkgraylib.utils.TextDocument.DEFAULT_ENCODING` | ثابت |
| `داركجريليب_وتيلس_نوافذ` | `darkgraylib.utils.WINDOWS` | ثابت |
