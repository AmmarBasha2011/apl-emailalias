Last updated: 2026-12-08

# مكتبة emailalias للغة APL

مكتبة emailalias للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `emailalias`.

## التثبيت

```
عمار مكتبة تحميل emailalias
```

أو من داخل مشروعك:

```apl
استورد emailalias
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `emailalias`، فلازم تكون متسطبة:

```
pip install emailalias
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 50، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يميلالياس_كلينت_كلينت` | `emailalias.client.Client` | دالة |
| `يميلالياس_كلينت_كلينت_أضف_دومين` | `emailalias.client.Client.add_domain` | دالة |
| `يميلالياس_كلينت_كلينت_أضف_دومين_بريفيكس` | `emailalias.client.Client.add_domain_prefix` | دالة |
| `يميلالياس_كلينت_كلينت_أضف_ديستيناتيون` | `emailalias.client.Client.add_destination` | دالة |
| `يميلالياس_كلينت_كلينت_أضف_سيندير_صفّي` | `emailalias.client.Client.add_sender_filter` | دالة |
| `يميلالياس_كلينت_كلينت_إنشاء_الياس` | `emailalias.client.Client.create_alias` | دالة |
| `يميلالياس_كلينت_كلينت_إنشاء_رول` | `emailalias.client.Client.create_rule` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_الياس` | `emailalias.client.Client.delete_alias` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_الياس_فوريفير` | `emailalias.client.Client.delete_alias_forever` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_دومين` | `emailalias.client.Client.delete_domain` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_دومين_بريفيكس` | `emailalias.client.Client.delete_domain_prefix` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_ديستيناتيون` | `emailalias.client.Client.delete_destination` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_رول` | `emailalias.client.Client.delete_rule` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_سجل` | `emailalias.client.Client.delete_log` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_سيندير_صفّي` | `emailalias.client.Client.delete_sender_filter` | دالة |
| `يميلالياس_كلينت_كلينت_احذف_لوجس` | `emailalias.client.Client.delete_logs` | دالة |
| `يميلالياس_كلينت_كلينت_تيست_رول_ويبهوك` | `emailalias.client.Client.test_rule_webhook` | دالة |
| `يميلالياس_كلينت_كلينت_جلب_داشبورد_إحصاءات` | `emailalias.client.Client.get_dashboard_stats` | دالة |
| `يميلالياس_كلينت_كلينت_جلب_سجل` | `emailalias.client.Client.get_log` | دالة |
| `يميلالياس_كلينت_كلينت_حدّث_الياس` | `emailalias.client.Client.update_alias` | دالة |
| `يميلالياس_كلينت_كلينت_حدّث_الياس_ديسبلي_اسم` | `emailalias.client.Client.update_alias_display_name` | دالة |
| `يميلالياس_كلينت_كلينت_حدّث_دومين_بريفيكس` | `emailalias.client.Client.update_domain_prefix` | دالة |
| `يميلالياس_كلينت_كلينت_حدّث_رول` | `emailalias.client.Client.update_rule` | دالة |
| `يميلالياس_كلينت_كلينت_دوّر_رول_سيكريت` | `emailalias.client.Client.rotate_rule_secret` | دالة |
| `يميلالياس_كلينت_كلينت_ديسابل_كاتش_كل_الياسيس` | `emailalias.client.Client.disable_catch_all_aliases` | دالة |
| `يميلالياس_كلينت_كلينت_ريستور_الياس` | `emailalias.client.Client.restore_alias` | دالة |
| `يميلالياس_كلينت_كلينت_ريسيند_ديستيناتيون_فيريفيكاتيون` | `emailalias.client.Client.resend_destination_verification` | دالة |
| `يميلالياس_كلينت_كلينت_ريسيند_فيليد_يميل` | `emailalias.client.Client.resend_failed_email` | دالة |
| `يميلالياس_كلينت_كلينت_ريليس_هيلد_يميل` | `emailalias.client.Client.release_held_email` | دالة |
| `يميلالياس_كلينت_كلينت_ريوردير_روليس` | `emailalias.client.Client.reorder_rules` | دالة |
| `يميلالياس_كلينت_كلينت_سيند_يميل` | `emailalias.client.Client.send_email` | دالة |
| `يميلالياس_كلينت_كلينت_ضبط_كاتش_كل` | `emailalias.client.Client.set_catch_all` | دالة |
| `يميلالياس_كلينت_كلينت_فيريفي_دومين` | `emailalias.client.Client.verify_domain` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_افيلابل_دومينس` | `emailalias.client.Client.list_available_domains` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_الياس_كونتاكتس` | `emailalias.client.Client.list_alias_contacts` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_الياسيس` | `emailalias.client.Client.list_aliases` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_دومين_بريفيكسيس` | `emailalias.client.Client.list_domain_prefixes` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_دومينس` | `emailalias.client.Client.list_domains` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_ديستيناتيونس` | `emailalias.client.Client.list_destinations` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_ديليتيد_الياسيس` | `emailalias.client.Client.list_deleted_aliases` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_روليس` | `emailalias.client.Client.list_rules` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_سيندير_فيلتيرس` | `emailalias.client.Client.list_sender_filters` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_لوجس` | `emailalias.client.Client.list_logs` | دالة |
| `يميلالياس_كلينت_كلينت_قائمة_يكسبوسور_يفينتس` | `emailalias.client.Client.list_exposure_events` | دالة |
| `يميلالياس_كلينت_كلينت_يمبورت_الياسيس` | `emailalias.client.Client.import_aliases` | دالة |
| `يميلالياس_ويبهوكس_فيريفي_ويبهوك_سيجناتور` | `emailalias.webhooks.verify_webhook_signature` | دالة |
| `يميلالياس_يرورس_اوثينتيكاتيون_خطأ` | `emailalias.errors.AuthenticationError` | دالة |
| `يميلالياس_يرورس_معدل_حد_خطأ` | `emailalias.errors.RateLimitError` | دالة |
| `يميلالياس_يرورس_نوت_فاوند_خطأ` | `emailalias.errors.NotFoundError` | دالة |
| `يميلالياس_يرورس_يميل_الياس_خطأ` | `emailalias.errors.EmailAliasError` | دالة |
| `يميلالياس_كلينت_افتراضي_BASE_URL` | `emailalias.client.DEFAULT_BASE_URL` | ثابت |
