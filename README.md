Last updated: 2026-12-06

# مكتبة yawsso للغة APL

مكتبة yawsso للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yawsso`.

## التثبيت

```
عمار مكتبة تحميل yawsso
```

أو من داخل مشروعك:

```apl
استورد yawsso
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yawsso`، فلازم تكون متسطبة:

```
pip install yawsso
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 75، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ياوسو_كلي_بارسير` | `yawsso.cli.parser` | دالة |
| `ياوسو_كلي_بارسير_اوتو` | `yawsso.cli.parser_auto` | دالة |
| `ياوسو_كلي_بارسير_شو_اكاونت_يد` | `yawsso.cli.parser_show_account_id` | دالة |
| `ياوسو_كلي_بارسير_ضبط_افتراضي` | `yawsso.cli.parser_set_default` | دالة |
| `ياوسو_كلي_بارسير_لوجين` | `yawsso.cli.parser_login` | دالة |
| `ياوسو_كلي_بوت` | `yawsso.cli.boot` | دالة |
| `ياوسو_كلي_تزامن_افتراضي` | `yawsso.cli.sync_default` | دالة |
| `ياوسو_كلي_فيريفي_اوس_بين` | `yawsso.cli.verify_aws_bin` | دالة |
| `ياوسو_كلي_فيريفي_فيليس_يكسيست` | `yawsso.cli.verify_files_exist` | دالة |
| `ياوسو_كلي_مين` | `yawsso.cli.main` | دالة |
| `ياوسو_كلي_هاندل_بروفيل_بريفيكس` | `yawsso.cli.handle_profile_prefix` | دالة |
| `ياوسو_كلي_هاندل_بروفيل_رينام_عند_تزامن` | `yawsso.cli.handle_profile_rename_on_sync` | دالة |
| `ياوسو_كلي_هاندل_بروفيل_نورمال_كاس` | `yawsso.cli.handle_profile_normal_case` | دالة |
| `ياوسو_كلي_هاندل_حدّث_بروفيل_كاسيس` | `yawsso.cli.handle_update_profile_cases` | دالة |
| `ياوسو_كلي_هاندل_علم_افتراضي` | `yawsso.cli.handle_flag_default` | دالة |
| `ياوسو_كلي_هاندل_علم_ب` | `yawsso.cli.handle_flag_p` | دالة |
| `ياوسو_كلي_هاندل_علم_ي` | `yawsso.cli.handle_flag_e` | دالة |
| `ياوسو_كلي_يكسبورت_توكينس` | `yawsso.cli.export_tokens` | دالة |
| `ياوسو_كمد_اوتو_كوماند` | `yawsso.cmd.AutoCommand` | دالة |
| `ياوسو_كمد_اوتو_كوماند_بيرفورم` | `yawsso.cmd.AutoCommand.perform` | دالة |
| `ياوسو_كمد_اوتو_كوماند_جلب_اوس_كلي_ف_2_سو_مخزّن_لوجين` | `yawsso.cmd.AutoCommand.get_aws_cli_v2_sso_cached_login` | دالة |
| `ياوسو_كمد_اوتو_كوماند_سيسيون_ريفريش` | `yawsso.cmd.AutoCommand.session_refresh` | دالة |
| `ياوسو_كمد_اوتو_كوماند_سيسيون_مخزّن` | `yawsso.cmd.AutoCommand.session_cached` | دالة |
| `ياوسو_كمد_اوتو_كوماند_هاندل` | `yawsso.cmd.AutoCommand.handle` | دالة |
| `ياوسو_كمد_ديكريبت_كوماند` | `yawsso.cmd.DecryptCommand` | دالة |
| `ياوسو_كمد_ديكريبت_كوماند_بيرفورم` | `yawsso.cmd.DecryptCommand.perform` | دالة |
| `ياوسو_كمد_شو_اكاونت_يد_كوماند` | `yawsso.cmd.ShowAccountIdCommand` | دالة |
| `ياوسو_كمد_شو_اكاونت_يد_كوماند_بيرفورم` | `yawsso.cmd.ShowAccountIdCommand.perform` | دالة |
| `ياوسو_كمد_ضبط_افتراضي_كوماند` | `yawsso.cmd.SetDefaultCommand` | دالة |
| `ياوسو_كمد_ضبط_افتراضي_كوماند_بيرفورم` | `yawsso.cmd.SetDefaultCommand.perform` | دالة |
| `ياوسو_كمد_كوماند` | `yawsso.cmd.Command` | دالة |
| `ياوسو_كمد_كوماند_اكتيون` | `yawsso.cmd.CommandAction` | دالة |
| `ياوسو_كمد_كوماند_اكتيون_بيرفورم` | `yawsso.cmd.CommandAction.perform` | دالة |
| `ياوسو_كمد_كوماند_ديسباتش` | `yawsso.cmd.Command.dispatch` | دالة |
| `ياوسو_كمد_لوجين_كوماند` | `yawsso.cmd.LoginCommand` | دالة |
| `ياوسو_كمد_لوجين_كوماند_بيرفورم` | `yawsso.cmd.LoginCommand.perform` | دالة |
| `ياوسو_كمد_لوجين_كوماند_هاندل` | `yawsso.cmd.LoginCommand.handle` | دالة |
| `ياوسو_كمد_ينكريبت_كوماند` | `yawsso.cmd.EncryptCommand` | دالة |
| `ياوسو_كمد_ينكريبت_كوماند_بيرفورم` | `yawsso.cmd.EncryptCommand.perform` | دالة |
| `ياوسو_كور_ألحق_كلي_جلوبال_خيارات` | `yawsso.core.append_cli_global_options` | دالة |
| `ياوسو_كور_إنشاء_اكسيس_توكين` | `yawsso.core.create_access_token` | دالة |
| `ياوسو_كور_بارس_اسوم_رول_كريدينتيالس_يكسبيري` | `yawsso.core.parse_assume_role_credentials_expiry` | دالة |
| `ياوسو_كور_بارس_رول_اسم_فروم_رول_ارن` | `yawsso.core.parse_role_name_from_role_arn` | دالة |
| `ياوسو_كور_بارس_كريدينتيالس_ملف_سيسيون_يكسبيري` | `yawsso.core.parse_credentials_file_session_expiry` | دالة |
| `ياوسو_كور_جلب_اوس_كلي_ف_2_سو_مخزّن_لوجين` | `yawsso.core.get_aws_cli_v2_sso_cached_login` | دالة |
| `ياوسو_كور_جلب_رول_أقصى_سيسيون_دوراتيون` | `yawsso.core.get_role_max_session_duration` | دالة |
| `ياوسو_كور_جلب_رول_كريدينتيالس` | `yawsso.core.get_role_credentials` | دالة |
| `ياوسو_كور_حدّث_اوس_كلي_ف_1_كريدينتيالس` | `yawsso.core.update_aws_cli_v1_credentials` | دالة |
| `ياوسو_كور_حدّث_بروفيل` | `yawsso.core.update_profile` | دالة |
| `ياوسو_كور_حمّل_بروفيل_فروم_إعداد` | `yawsso.core.load_profile_from_config` | دالة |
| `ياوسو_كور_سيسيون_ريفريش` | `yawsso.core.session_refresh` | دالة |
| `ياوسو_كور_سيسيون_مخزّن` | `yawsso.core.session_cached` | دالة |
| `ياوسو_كور_فيتش_كريدينتيالس` | `yawsso.core.fetch_credentials` | دالة |
| `ياوسو_كور_فيتش_كريدينتيالس_ويث_اسوم_رول` | `yawsso.core.fetch_credentials_with_assume_role` | دالة |
| `ياوسو_كور_هل_ساورك_بروفيل` | `yawsso.core.is_source_profile` | دالة |
| `ياوسو_كور_هل_سو_بروفيل` | `yawsso.core.is_sso_profile` | دالة |
| `ياوسو_كور_هل_سو_سيسيون_بروفيل` | `yawsso.core.is_sso_session_profile` | دالة |
| `ياوسو_كور_هل_سو_ليجاسي_بروفيل` | `yawsso.core.is_sso_legacy_profile` | دالة |
| `ياوسو_كور_يجير_تزامن_ساورك_بروفيل` | `yawsso.core.eager_sync_source_profile` | دالة |
| `ياوسو_كونستانت` | `yawsso.Constant` | دالة |
| `ياوسو_وتيلس_اقرأ_إعداد` | `yawsso.utils.read_config` | دالة |
| `ياوسو_وتيلس_اكتب_إعداد` | `yawsso.utils.write_config` | دالة |
| `ياوسو_وتيلس_بول` | `yawsso.utils.Poll` | دالة |
| `ياوسو_وتيلس_بول_بدء` | `yawsso.utils.Poll.start` | دالة |
| `ياوسو_وتيلس_بول_ريسولف` | `yawsso.utils.Poll.resolve` | دالة |
| `ياوسو_وتيلس_جلب_يكسبورت_فارس` | `yawsso.utils.get_export_vars` | دالة |
| `ياوسو_وتيلس_حمّل_جسون` | `yawsso.utils.load_json` | دالة |
| `ياوسو_وتيلس_ديكريبت` | `yawsso.utils.decrypt` | دالة |
| `ياوسو_وتيلس_قائمة_ديريكتوري` | `yawsso.utils.list_directory` | دالة |
| `ياوسو_وتيلس_كسو` | `yawsso.utils.xu` | دالة |
| `ياوسو_وتيلس_هالت` | `yawsso.utils.halt` | دالة |
| `ياوسو_وتيلس_يكسبورتير` | `yawsso.utils.Exporter` | دالة |
| `ياوسو_وتيلس_يكسبورتير_جلب_يكسبورت_كمد` | `yawsso.utils.Exporter.get_export_cmd` | دالة |
| `ياوسو_وتيلس_ينفوك` | `yawsso.utils.invoke` | دالة |
| `ياوسو_وتيلس_ينكريبت` | `yawsso.utils.encrypt` | دالة |
| `ياوسو_TRACE` | `yawsso.TRACE` | ثابت |
| `ياوسو_بروجرام` | `yawsso.PROGRAM` | ثابت |
| `ياوسو_فيرسيون` | `yawsso.VERSION` | ثابت |
| `ياوسو_كلي_TRACE` | `yawsso.cli.TRACE` | ثابت |
| `ياوسو_كلي_بروجرام` | `yawsso.cli.PROGRAM` | ثابت |
| `ياوسو_كمد_TRACE` | `yawsso.cmd.TRACE` | ثابت |
| `ياوسو_كور_TRACE` | `yawsso.core.TRACE` | ثابت |
| `ياوسو_وتيلس_TRACE` | `yawsso.utils.TRACE` | ثابت |
