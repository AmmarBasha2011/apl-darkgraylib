"""مولّد تلقائياً — مكتبة darkgraylib لـ APL.

مكتبة darkgraylib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية darkgraylib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DARKGRAYLIB_FUNCS = {
    "داركجريليب_إعداد_أساس_إعداد": "darkgraylib.config.BaseConfig",
    "داركجريليب_إعداد_تومل_اري_أسطر_ينكودير": "darkgraylib.config.TomlArrayLinesEncoder",
    "داركجريليب_إعداد_تومل_اري_أسطر_ينكودير_فرّغ_قائمة": "darkgraylib.config.TomlArrayLinesEncoder.dump_list",
    "داركجريليب_إعداد_جلب_موديفيد_إعداد": "darkgraylib.config.get_modified_config",
    "داركجريليب_إعداد_جلب_يفيكتيف_إعداد": "darkgraylib.config.get_effective_config",
    "داركجريليب_إعداد_حمّل_إعداد": "darkgraylib.config.load_config",
    "داركجريليب_إعداد_ريبلاك_سجل_ليفيل_اسم": "darkgraylib.config.replace_log_level_name",
    "داركجريليب_إعداد_شو_إعداد_يف_ديبوج": "darkgraylib.config.show_config_if_debug",
    "داركجريليب_إعداد_فاليدات_إعداد_مفاتيح": "darkgraylib.config.validate_config_keys",
    "داركجريليب_إعداد_فاليدات_ستدين_سرك": "darkgraylib.config.validate_stdin_src",
    "داركجريليب_إعداد_فرّغ_إعداد": "darkgraylib.config.dump_config",
    "داركجريليب_إعداد_كونفيجوراتيون_خطأ": "darkgraylib.config.ConfigurationError",
    "داركجريليب_إعداد_كونفيرت_إعداد_تشاراكتيرس": "darkgraylib.config.convert_config_characters",
    "داركجريليب_إعداد_كونفيرت_هيفينس_إلى_ونديرسكوريس": "darkgraylib.config.convert_hyphens_to_underscores",
    "داركجريليب_إعداد_كونفيرت_ونديرسكوريس_إلى_هيفينس": "darkgraylib.config.convert_underscores_to_hyphens",
    "داركجريليب_إعداد_وفيريد_كولور_ويث_ينفيرونمينت": "darkgraylib.config.override_color_with_environment",
    "داركجريليب_ارجبارس_هيلبيرس_جلب_ريدم_سيكتيونس": "darkgraylib.argparse_helpers.get_readme_sections",
    "داركجريليب_ارجبارس_هيلبيرس_جينيرات_خيارات_فور_ريدم": "darkgraylib.argparse_helpers.generate_options_for_readme",
    "داركجريليب_ارجبارس_هيلبيرس_حدّث_ريدم_اكتيون": "darkgraylib.argparse_helpers.UpdateReadmeAction",
    "داركجريليب_ارجبارس_هيلبيرس_خيارات_فور_ريدم_اكتيون": "darkgraylib.argparse_helpers.OptionsForReadmeAction",
    "داركجريليب_ارجبارس_هيلبيرس_سجل_ليفيل_اكتيون": "darkgraylib.argparse_helpers.LogLevelAction",
    "داركجريليب_ارجبارس_هيلبيرس_سوبريسيد_علم_اكتيون": "darkgraylib.argparse_helpers.SuppressedFlagAction",
    "داركجريليب_ارجبارس_هيلبيرس_فيريفي_ريدم_اكتيون": "darkgraylib.argparse_helpers.VerifyReadmeAction",
    "داركجريليب_ارجبارس_هيلبيرس_نيولين_بريسيرفينج_فورماتير": "darkgraylib.argparse_helpers.NewlinePreservingFormatter",
    "داركجريليب_ارجبارس_هيلبيرس_هل_هيلب_سيكتيون": "darkgraylib.argparse_helpers.is_help_section",
    "داركجريليب_بلوجينس_إنشاء_بلوجين": "darkgraylib.plugins.create_plugin",
    "داركجريليب_بلوجينس_جلب_بلوجين_كلاس": "darkgraylib.plugins.get_plugin_class",
    "داركجريليب_بلوجينس_جلب_ينتري_بوينت_ناميس": "darkgraylib.plugins.get_entry_point_names",
    "داركجريليب_بلوجينس_جلب_ينتري_بوينتس_فور_جمّع": "darkgraylib.plugins.get_entry_points_for_group",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_برانتشيد_ريبو": "darkgraylib.testtools.git_repo_plugin.branched_repo",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_أضف": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.add",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_إنشاء_برانتش": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.create_branch",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_إنشاء_تاج": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.create_tag",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_إنشاء_ريبوسيتوري": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.create_repository",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_تمب_ريبو": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.tmp_repo",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_جلب_برانتش": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.get_branch",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_جلب_هاش": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.get_hash",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_رينام": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.rename",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_كونتيكست": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.context",
    "داركجريليب_تيستولس_جيت_ريبو_بلوجين_جيت_ريبو_فيكستور_يكسباند_روت": "darkgraylib.testtools.git_repo_plugin.GitRepoFixture.expand_root",
    "داركجريليب_تيستولس_موك_ارجومينت_بارسير_ماك_تيست_ارجومينت_بارسير": "darkgraylib.testtools.mock_argument_parser.make_test_argument_parser",
    "داركجريليب_تيستولس_هيلبيرس_ريسيس_ور_مطابقات": "darkgraylib.testtools.helpers.raises_or_matches",
    "داركجريليب_تيستولس_هيلبيرس_ريسيس_يف_استثناء": "darkgraylib.testtools.helpers.raises_if_exception",
    "داركجريليب_تيستولس_هيلبيرس_صفّي_قاموس": "darkgraylib.testtools.helpers.filter_dict",
    "داركجريليب_تيستولس_هيلبيرس_ماتشينج_اترس": "darkgraylib.testtools.helpers.matching_attrs",
    "داركجريليب_جيت_جيت_تشيك_اوتبوت_أسطر": "darkgraylib.git.git_check_output_lines",
    "داركجريليب_جيت_جيت_جلب_روت": "darkgraylib.git.git_get_root",
    "داركجريليب_جيت_جيت_جلب_فيرسيون": "darkgraylib.git.git_get_version",
    "داركجريليب_جيت_جيت_جلب_كونتينت_عند_ريفيسيون": "darkgraylib.git.git_get_content_at_revision",
    "داركجريليب_جيت_جيت_جلب_متيم_عند_كوميت": "darkgraylib.git.git_get_mtime_at_commit",
    "داركجريليب_جيت_جيت_ريف_بارس": "darkgraylib.git.git_rev_parse",
    "داركجريليب_جيت_جيت_كلون_لوكال": "darkgraylib.git.git_clone_local",
    "داركجريليب_جيت_ريفيسيون_مدى": "darkgraylib.git.RevisionRange",
    "داركجريليب_جيت_ريفيسيون_مدى_بارس_ويث_كومون_انسيستور": "darkgraylib.git.RevisionRange.parse_with_common_ancestor",
    "داركجريليب_ديف_ديف_اند_جلب_وبكوديس": "darkgraylib.diff.diff_and_get_opcodes",
    "داركجريليب_ديف_طبّق_ونموديفيد_أسطر": "darkgraylib.diff.map_unmodified_lines",
    "داركجريليب_ديف_فاليدات_وبكوديس": "darkgraylib.diff.validate_opcodes",
    "داركجريليب_سجل_سيتوب_تسجيل": "darkgraylib.log.setup_logging",
    "داركجريليب_كوماند_سطر_أضف_بارسير_ارجومينت": "darkgraylib.command_line.add_parser_argument",
    "داركجريليب_كوماند_سطر_ارجومينت_بارسير_فاكتوري": "darkgraylib.command_line.ArgumentParserFactory",
    "داركجريليب_كوماند_سطر_بارس_ارجس": "darkgraylib.command_line.parse_args",
    "داركجريليب_كوماند_سطر_بارس_كوماند_سطر": "darkgraylib.command_line.parse_command_line",
    "داركجريليب_كوماند_سطر_ماك_ارجومينت_بارسير": "darkgraylib.command_line.make_argument_parser",
    "داركجريليب_مين_ريسولف_باثس": "darkgraylib.main.resolve_paths",
    "داركجريليب_هيغليغتينج_شاولد_وس_كولور": "darkgraylib.highlighting.should_use_color",
    "داركجريليب_هيغليغتينج_كولوريز": "darkgraylib.highlighting.colorize",
    "داركجريليب_هيغليغتينج_ليكسيرس_ديسكريبتيون_ليكسير": "darkgraylib.highlighting.lexers.DescriptionLexer",
    "داركجريليب_هيغليغتينج_ليكسيرس_لوكاتيون_ليكسير": "darkgraylib.highlighting.lexers.LocationLexer",
    "داركجريليب_هيغليغتينج_ليكسيرس_لوكاتيون_ليكسير_جلب_توكينس_ونبروسيسيد": "darkgraylib.highlighting.lexers.LocationLexer.get_tokens_unprocessed",
    "داركجريليب_وتيلس_جلب_كومون_روت": "darkgraylib.utils.get_common_root",
    "داركجريليب_وتيلس_جلب_مسار_انسيستري": "darkgraylib.utils.get_path_ancestry",
    "داركجريليب_وتيلس_جوينلينيس": "darkgraylib.utils.joinlines",
    "داركجريليب_وتيلس_ديتيكت_نيولين": "darkgraylib.utils.detect_newline",
    "داركجريليب_وتيلس_سبليتلينيس": "darkgraylib.utils.splitlines",
    "داركجريليب_وتيلس_نص_دوكومينت": "darkgraylib.utils.TextDocument",
    "داركجريليب_وتيلس_نص_دوكومينت_فروم_أسطر": "darkgraylib.utils.TextDocument.from_lines",
    "داركجريليب_وتيلس_نص_دوكومينت_فروم_بايتات": "darkgraylib.utils.TextDocument.from_bytes",
    "داركجريليب_وتيلس_نص_دوكومينت_فروم_ملف": "darkgraylib.utils.TextDocument.from_file",
    "داركجريليب_وتيلس_نص_دوكومينت_فروم_نص": "darkgraylib.utils.TextDocument.from_str",
    "داركجريليب_وتيلس_نص_دوكومينت_نص_ويث_نيولين": "darkgraylib.utils.TextDocument.string_with_newline",
    "داركجريليب_وتيلس_نورماليز_نيولينيس": "darkgraylib.utils.normalize_newlines",
}

DARKGRAYLIB_CONSTS = {
    "داركجريليب_إعداد_TYPE_تشيكينج": "darkgraylib.config.TYPE_CHECKING",
    "داركجريليب_ارجبارس_هيلبيرس_سوبريس": "darkgraylib.argparse_helpers.SUPPRESS",
    "داركجريليب_تيستولس_باتشينج_TYPE_تشيكينج": "darkgraylib.testtools.patching.TYPE_CHECKING",
    "داركجريليب_تيستولس_تيمب_انسخ_TYPE_تشيكينج": "darkgraylib.testtools.temp_copy.TYPE_CHECKING",
    "داركجريليب_تيستولس_ديف_هيلبيرس_فونكتيونس2_PY": "darkgraylib.testtools.diff_helpers.FUNCTIONS2_PY",
    "داركجريليب_تيستولس_ديف_هيلبيرس_فونكتيونس2_PY_ريفورماتيد": "darkgraylib.testtools.diff_helpers.FUNCTIONS2_PY_REFORMATTED",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_BLUE": "darkgraylib.testtools.highlighting_helpers.BLUE",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_BR_RED": "darkgraylib.testtools.highlighting_helpers.BR_RED",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_CYAN": "darkgraylib.testtools.highlighting_helpers.CYAN",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_GREEN": "darkgraylib.testtools.highlighting_helpers.GREEN",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_RED": "darkgraylib.testtools.highlighting_helpers.RED",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_RESET": "darkgraylib.testtools.highlighting_helpers.RESET",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_WHITE": "darkgraylib.testtools.highlighting_helpers.WHITE",
    "داركجريليب_تيستولس_هيغليغتينج_هيلبيرس_يلو": "darkgraylib.testtools.highlighting_helpers.YELLOW",
    "داركجريليب_تيستولس_هيلبيرس_TYPE_تشيكينج": "darkgraylib.testtools.helpers.TYPE_CHECKING",
    "داركجريليب_جيت_EXIT_CODE_ونكنون": "darkgraylib.git.EXIT_CODE_UNKNOWN",
    "داركجريليب_جيت_GIT_داتيفورمات": "darkgraylib.git.GIT_DATEFORMAT",
    "داركجريليب_جيت_PIPE": "darkgraylib.git.PIPE",
    "داركجريليب_جيت_PRE_كوميت_FROM_TO_REFS": "darkgraylib.git.PRE_COMMIT_FROM_TO_REFS",
    "داركجريليب_جيت_STDIN": "darkgraylib.git.STDIN",
    "داركجريليب_جيت_وركتري": "darkgraylib.git.WORKTREE",
    "داركجريليب_كوماند_سطر_EXIT_CODE_FILE_NOT_FOUND": "darkgraylib.command_line.EXIT_CODE_FILE_NOT_FOUND",
    "داركجريليب_كوماند_سطر_EXIT_CODE_ديبيندينسي": "darkgraylib.command_line.EXIT_CODE_DEPENDENCY",
    "داركجريليب_كوماند_سطر_EXIT_CODE_كمدلين_ERROR": "darkgraylib.command_line.EXIT_CODE_CMDLINE_ERROR",
    "داركجريليب_كوماند_سطر_EXIT_CODE_ونكنون": "darkgraylib.command_line.EXIT_CODE_UNKNOWN",
    "داركجريليب_كوماند_سطر_سوبريس": "darkgraylib.command_line.SUPPRESS",
    "داركجريليب_هيلب_COLOR": "darkgraylib.help.COLOR",
    "داركجريليب_هيلب_NO_COLOR": "darkgraylib.help.NO_COLOR",
    "داركجريليب_هيلب_QUIET": "darkgraylib.help.QUIET",
    "داركجريليب_هيلب_SRC": "darkgraylib.help.SRC",
    "داركجريليب_هيلب_STDIN_فيلينام": "darkgraylib.help.STDIN_FILENAME",
    "داركجريليب_هيلب_ريفيسيون": "darkgraylib.help.REVISION",
    "داركجريليب_هيلب_فيربوس": "darkgraylib.help.VERBOSE",
    "داركجريليب_هيلب_فيرسيون": "darkgraylib.help.VERSION",
    "داركجريليب_هيلب_وركيرس": "darkgraylib.help.WORKERS",
    "داركجريليب_وتيلس_GIT_داتيفورمات": "darkgraylib.utils.GIT_DATEFORMAT",
    "داركجريليب_وتيلس_نص_دوكومينت_افتراضي_نيولين": "darkgraylib.utils.TextDocument.DEFAULT_NEWLINE",
    "داركجريليب_وتيلس_نص_دوكومينت_افتراضي_ينكودينج": "darkgraylib.utils.TextDocument.DEFAULT_ENCODING",
    "داركجريليب_وتيلس_نوافذ": "darkgraylib.utils.WINDOWS",
}

IMPORT_MODULES = ['darkgraylib', 'darkgraylib.argparse_helpers', 'darkgraylib.command_line', 'darkgraylib.config', 'darkgraylib.diff', 'darkgraylib.git', 'darkgraylib.help', 'darkgraylib.highlighting', 'darkgraylib.highlighting.lexers', 'darkgraylib.log', 'darkgraylib.main', 'darkgraylib.plugins', 'darkgraylib.testtools.diff_helpers', 'darkgraylib.testtools.git_repo_plugin', 'darkgraylib.testtools.helpers', 'darkgraylib.testtools.highlighting_helpers', 'darkgraylib.testtools.mock_argument_parser', 'darkgraylib.testtools.patching', 'darkgraylib.testtools.temp_copy', 'darkgraylib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:darkgraylib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DARKGRAYLIB_HELP = [
    "# darkgraylib - مكتبة darkgraylib للغة APL",
]

_DARKGRAYLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _darkgraylib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DARKGRAYLIB_CONSTS:
        return DARKGRAYLIB_CONSTS[word]
    if word in DARKGRAYLIB_FUNCS:
        return DARKGRAYLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DARKGRAYLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DARKGRAYLIB_TOKEN.sub(_darkgraylib_replace, text)
