"""مولّد تلقائياً — مكتبة yawsso لـ APL.

مكتبة yawsso للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yawsso، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAWSSO_FUNCS = {
    "ياوسو_كلي_بارسير": "yawsso.cli.parser",
    "ياوسو_كلي_بارسير_اوتو": "yawsso.cli.parser_auto",
    "ياوسو_كلي_بارسير_شو_اكاونت_يد": "yawsso.cli.parser_show_account_id",
    "ياوسو_كلي_بارسير_ضبط_افتراضي": "yawsso.cli.parser_set_default",
    "ياوسو_كلي_بارسير_لوجين": "yawsso.cli.parser_login",
    "ياوسو_كلي_بوت": "yawsso.cli.boot",
    "ياوسو_كلي_تزامن_افتراضي": "yawsso.cli.sync_default",
    "ياوسو_كلي_فيريفي_اوس_بين": "yawsso.cli.verify_aws_bin",
    "ياوسو_كلي_فيريفي_فيليس_يكسيست": "yawsso.cli.verify_files_exist",
    "ياوسو_كلي_مين": "yawsso.cli.main",
    "ياوسو_كلي_هاندل_بروفيل_بريفيكس": "yawsso.cli.handle_profile_prefix",
    "ياوسو_كلي_هاندل_بروفيل_رينام_عند_تزامن": "yawsso.cli.handle_profile_rename_on_sync",
    "ياوسو_كلي_هاندل_بروفيل_نورمال_كاس": "yawsso.cli.handle_profile_normal_case",
    "ياوسو_كلي_هاندل_حدّث_بروفيل_كاسيس": "yawsso.cli.handle_update_profile_cases",
    "ياوسو_كلي_هاندل_علم_افتراضي": "yawsso.cli.handle_flag_default",
    "ياوسو_كلي_هاندل_علم_ب": "yawsso.cli.handle_flag_p",
    "ياوسو_كلي_هاندل_علم_ي": "yawsso.cli.handle_flag_e",
    "ياوسو_كلي_يكسبورت_توكينس": "yawsso.cli.export_tokens",
    "ياوسو_كمد_اوتو_كوماند": "yawsso.cmd.AutoCommand",
    "ياوسو_كمد_اوتو_كوماند_بيرفورم": "yawsso.cmd.AutoCommand.perform",
    "ياوسو_كمد_اوتو_كوماند_جلب_اوس_كلي_ف_2_سو_مخزّن_لوجين": "yawsso.cmd.AutoCommand.get_aws_cli_v2_sso_cached_login",
    "ياوسو_كمد_اوتو_كوماند_سيسيون_ريفريش": "yawsso.cmd.AutoCommand.session_refresh",
    "ياوسو_كمد_اوتو_كوماند_سيسيون_مخزّن": "yawsso.cmd.AutoCommand.session_cached",
    "ياوسو_كمد_اوتو_كوماند_هاندل": "yawsso.cmd.AutoCommand.handle",
    "ياوسو_كمد_ديكريبت_كوماند": "yawsso.cmd.DecryptCommand",
    "ياوسو_كمد_ديكريبت_كوماند_بيرفورم": "yawsso.cmd.DecryptCommand.perform",
    "ياوسو_كمد_شو_اكاونت_يد_كوماند": "yawsso.cmd.ShowAccountIdCommand",
    "ياوسو_كمد_شو_اكاونت_يد_كوماند_بيرفورم": "yawsso.cmd.ShowAccountIdCommand.perform",
    "ياوسو_كمد_ضبط_افتراضي_كوماند": "yawsso.cmd.SetDefaultCommand",
    "ياوسو_كمد_ضبط_افتراضي_كوماند_بيرفورم": "yawsso.cmd.SetDefaultCommand.perform",
    "ياوسو_كمد_كوماند": "yawsso.cmd.Command",
    "ياوسو_كمد_كوماند_اكتيون": "yawsso.cmd.CommandAction",
    "ياوسو_كمد_كوماند_اكتيون_بيرفورم": "yawsso.cmd.CommandAction.perform",
    "ياوسو_كمد_كوماند_ديسباتش": "yawsso.cmd.Command.dispatch",
    "ياوسو_كمد_لوجين_كوماند": "yawsso.cmd.LoginCommand",
    "ياوسو_كمد_لوجين_كوماند_بيرفورم": "yawsso.cmd.LoginCommand.perform",
    "ياوسو_كمد_لوجين_كوماند_هاندل": "yawsso.cmd.LoginCommand.handle",
    "ياوسو_كمد_ينكريبت_كوماند": "yawsso.cmd.EncryptCommand",
    "ياوسو_كمد_ينكريبت_كوماند_بيرفورم": "yawsso.cmd.EncryptCommand.perform",
    "ياوسو_كور_ألحق_كلي_جلوبال_خيارات": "yawsso.core.append_cli_global_options",
    "ياوسو_كور_إنشاء_اكسيس_توكين": "yawsso.core.create_access_token",
    "ياوسو_كور_بارس_اسوم_رول_كريدينتيالس_يكسبيري": "yawsso.core.parse_assume_role_credentials_expiry",
    "ياوسو_كور_بارس_رول_اسم_فروم_رول_ارن": "yawsso.core.parse_role_name_from_role_arn",
    "ياوسو_كور_بارس_كريدينتيالس_ملف_سيسيون_يكسبيري": "yawsso.core.parse_credentials_file_session_expiry",
    "ياوسو_كور_جلب_اوس_كلي_ف_2_سو_مخزّن_لوجين": "yawsso.core.get_aws_cli_v2_sso_cached_login",
    "ياوسو_كور_جلب_رول_أقصى_سيسيون_دوراتيون": "yawsso.core.get_role_max_session_duration",
    "ياوسو_كور_جلب_رول_كريدينتيالس": "yawsso.core.get_role_credentials",
    "ياوسو_كور_حدّث_اوس_كلي_ف_1_كريدينتيالس": "yawsso.core.update_aws_cli_v1_credentials",
    "ياوسو_كور_حدّث_بروفيل": "yawsso.core.update_profile",
    "ياوسو_كور_حمّل_بروفيل_فروم_إعداد": "yawsso.core.load_profile_from_config",
    "ياوسو_كور_سيسيون_ريفريش": "yawsso.core.session_refresh",
    "ياوسو_كور_سيسيون_مخزّن": "yawsso.core.session_cached",
    "ياوسو_كور_فيتش_كريدينتيالس": "yawsso.core.fetch_credentials",
    "ياوسو_كور_فيتش_كريدينتيالس_ويث_اسوم_رول": "yawsso.core.fetch_credentials_with_assume_role",
    "ياوسو_كور_هل_ساورك_بروفيل": "yawsso.core.is_source_profile",
    "ياوسو_كور_هل_سو_بروفيل": "yawsso.core.is_sso_profile",
    "ياوسو_كور_هل_سو_سيسيون_بروفيل": "yawsso.core.is_sso_session_profile",
    "ياوسو_كور_هل_سو_ليجاسي_بروفيل": "yawsso.core.is_sso_legacy_profile",
    "ياوسو_كور_يجير_تزامن_ساورك_بروفيل": "yawsso.core.eager_sync_source_profile",
    "ياوسو_كونستانت": "yawsso.Constant",
    "ياوسو_وتيلس_اقرأ_إعداد": "yawsso.utils.read_config",
    "ياوسو_وتيلس_اكتب_إعداد": "yawsso.utils.write_config",
    "ياوسو_وتيلس_بول": "yawsso.utils.Poll",
    "ياوسو_وتيلس_بول_بدء": "yawsso.utils.Poll.start",
    "ياوسو_وتيلس_بول_ريسولف": "yawsso.utils.Poll.resolve",
    "ياوسو_وتيلس_جلب_يكسبورت_فارس": "yawsso.utils.get_export_vars",
    "ياوسو_وتيلس_حمّل_جسون": "yawsso.utils.load_json",
    "ياوسو_وتيلس_ديكريبت": "yawsso.utils.decrypt",
    "ياوسو_وتيلس_قائمة_ديريكتوري": "yawsso.utils.list_directory",
    "ياوسو_وتيلس_كسو": "yawsso.utils.xu",
    "ياوسو_وتيلس_هالت": "yawsso.utils.halt",
    "ياوسو_وتيلس_يكسبورتير": "yawsso.utils.Exporter",
    "ياوسو_وتيلس_يكسبورتير_جلب_يكسبورت_كمد": "yawsso.utils.Exporter.get_export_cmd",
    "ياوسو_وتيلس_ينفوك": "yawsso.utils.invoke",
    "ياوسو_وتيلس_ينكريبت": "yawsso.utils.encrypt",
}

YAWSSO_CONSTS = {
    "ياوسو_TRACE": "yawsso.TRACE",
    "ياوسو_بروجرام": "yawsso.PROGRAM",
    "ياوسو_فيرسيون": "yawsso.VERSION",
    "ياوسو_كلي_TRACE": "yawsso.cli.TRACE",
    "ياوسو_كلي_بروجرام": "yawsso.cli.PROGRAM",
    "ياوسو_كمد_TRACE": "yawsso.cmd.TRACE",
    "ياوسو_كور_TRACE": "yawsso.core.TRACE",
    "ياوسو_وتيلس_TRACE": "yawsso.utils.TRACE",
}

IMPORT_MODULES = ['yawsso', 'yawsso.cli', 'yawsso.cmd', 'yawsso.core', 'yawsso.utils']
IMPORT_CHECK = r"(?<![\w.])(?:yawsso)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAWSSO_HELP = [
    "# yawsso - مكتبة yawsso للغة APL",
]

_YAWSSO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yawsso_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAWSSO_CONSTS:
        return YAWSSO_CONSTS[word]
    if word in YAWSSO_FUNCS:
        return YAWSSO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAWSSO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAWSSO_TOKEN.sub(_yawsso_replace, text)
