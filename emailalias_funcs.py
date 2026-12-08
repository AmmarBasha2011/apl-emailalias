"""مولّد تلقائياً — مكتبة emailalias لـ APL.

مكتبة emailalias للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية emailalias، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMAILALIAS_FUNCS = {
    "يميلالياس_كلينت_كلينت": "emailalias.client.Client",
    "يميلالياس_كلينت_كلينت_أضف_دومين": "emailalias.client.Client.add_domain",
    "يميلالياس_كلينت_كلينت_أضف_دومين_بريفيكس": "emailalias.client.Client.add_domain_prefix",
    "يميلالياس_كلينت_كلينت_أضف_ديستيناتيون": "emailalias.client.Client.add_destination",
    "يميلالياس_كلينت_كلينت_أضف_سيندير_صفّي": "emailalias.client.Client.add_sender_filter",
    "يميلالياس_كلينت_كلينت_إنشاء_الياس": "emailalias.client.Client.create_alias",
    "يميلالياس_كلينت_كلينت_إنشاء_رول": "emailalias.client.Client.create_rule",
    "يميلالياس_كلينت_كلينت_احذف_الياس": "emailalias.client.Client.delete_alias",
    "يميلالياس_كلينت_كلينت_احذف_الياس_فوريفير": "emailalias.client.Client.delete_alias_forever",
    "يميلالياس_كلينت_كلينت_احذف_دومين": "emailalias.client.Client.delete_domain",
    "يميلالياس_كلينت_كلينت_احذف_دومين_بريفيكس": "emailalias.client.Client.delete_domain_prefix",
    "يميلالياس_كلينت_كلينت_احذف_ديستيناتيون": "emailalias.client.Client.delete_destination",
    "يميلالياس_كلينت_كلينت_احذف_رول": "emailalias.client.Client.delete_rule",
    "يميلالياس_كلينت_كلينت_احذف_سجل": "emailalias.client.Client.delete_log",
    "يميلالياس_كلينت_كلينت_احذف_سيندير_صفّي": "emailalias.client.Client.delete_sender_filter",
    "يميلالياس_كلينت_كلينت_احذف_لوجس": "emailalias.client.Client.delete_logs",
    "يميلالياس_كلينت_كلينت_تيست_رول_ويبهوك": "emailalias.client.Client.test_rule_webhook",
    "يميلالياس_كلينت_كلينت_جلب_داشبورد_إحصاءات": "emailalias.client.Client.get_dashboard_stats",
    "يميلالياس_كلينت_كلينت_جلب_سجل": "emailalias.client.Client.get_log",
    "يميلالياس_كلينت_كلينت_حدّث_الياس": "emailalias.client.Client.update_alias",
    "يميلالياس_كلينت_كلينت_حدّث_الياس_ديسبلي_اسم": "emailalias.client.Client.update_alias_display_name",
    "يميلالياس_كلينت_كلينت_حدّث_دومين_بريفيكس": "emailalias.client.Client.update_domain_prefix",
    "يميلالياس_كلينت_كلينت_حدّث_رول": "emailalias.client.Client.update_rule",
    "يميلالياس_كلينت_كلينت_دوّر_رول_سيكريت": "emailalias.client.Client.rotate_rule_secret",
    "يميلالياس_كلينت_كلينت_ديسابل_كاتش_كل_الياسيس": "emailalias.client.Client.disable_catch_all_aliases",
    "يميلالياس_كلينت_كلينت_ريستور_الياس": "emailalias.client.Client.restore_alias",
    "يميلالياس_كلينت_كلينت_ريسيند_ديستيناتيون_فيريفيكاتيون": "emailalias.client.Client.resend_destination_verification",
    "يميلالياس_كلينت_كلينت_ريسيند_فيليد_يميل": "emailalias.client.Client.resend_failed_email",
    "يميلالياس_كلينت_كلينت_ريليس_هيلد_يميل": "emailalias.client.Client.release_held_email",
    "يميلالياس_كلينت_كلينت_ريوردير_روليس": "emailalias.client.Client.reorder_rules",
    "يميلالياس_كلينت_كلينت_سيند_يميل": "emailalias.client.Client.send_email",
    "يميلالياس_كلينت_كلينت_ضبط_كاتش_كل": "emailalias.client.Client.set_catch_all",
    "يميلالياس_كلينت_كلينت_فيريفي_دومين": "emailalias.client.Client.verify_domain",
    "يميلالياس_كلينت_كلينت_قائمة_افيلابل_دومينس": "emailalias.client.Client.list_available_domains",
    "يميلالياس_كلينت_كلينت_قائمة_الياس_كونتاكتس": "emailalias.client.Client.list_alias_contacts",
    "يميلالياس_كلينت_كلينت_قائمة_الياسيس": "emailalias.client.Client.list_aliases",
    "يميلالياس_كلينت_كلينت_قائمة_دومين_بريفيكسيس": "emailalias.client.Client.list_domain_prefixes",
    "يميلالياس_كلينت_كلينت_قائمة_دومينس": "emailalias.client.Client.list_domains",
    "يميلالياس_كلينت_كلينت_قائمة_ديستيناتيونس": "emailalias.client.Client.list_destinations",
    "يميلالياس_كلينت_كلينت_قائمة_ديليتيد_الياسيس": "emailalias.client.Client.list_deleted_aliases",
    "يميلالياس_كلينت_كلينت_قائمة_روليس": "emailalias.client.Client.list_rules",
    "يميلالياس_كلينت_كلينت_قائمة_سيندير_فيلتيرس": "emailalias.client.Client.list_sender_filters",
    "يميلالياس_كلينت_كلينت_قائمة_لوجس": "emailalias.client.Client.list_logs",
    "يميلالياس_كلينت_كلينت_قائمة_يكسبوسور_يفينتس": "emailalias.client.Client.list_exposure_events",
    "يميلالياس_كلينت_كلينت_يمبورت_الياسيس": "emailalias.client.Client.import_aliases",
    "يميلالياس_ويبهوكس_فيريفي_ويبهوك_سيجناتور": "emailalias.webhooks.verify_webhook_signature",
    "يميلالياس_يرورس_اوثينتيكاتيون_خطأ": "emailalias.errors.AuthenticationError",
    "يميلالياس_يرورس_معدل_حد_خطأ": "emailalias.errors.RateLimitError",
    "يميلالياس_يرورس_نوت_فاوند_خطأ": "emailalias.errors.NotFoundError",
    "يميلالياس_يرورس_يميل_الياس_خطأ": "emailalias.errors.EmailAliasError",
}

EMAILALIAS_CONSTS = {
    "يميلالياس_كلينت_افتراضي_BASE_URL": "emailalias.client.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['emailalias', 'emailalias.client', 'emailalias.errors', 'emailalias.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:emailalias)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMAILALIAS_HELP = [
    "# emailalias - مكتبة emailalias للغة APL",
]

_EMAILALIAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _emailalias_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMAILALIAS_CONSTS:
        return EMAILALIAS_CONSTS[word]
    if word in EMAILALIAS_FUNCS:
        return EMAILALIAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMAILALIAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMAILALIAS_TOKEN.sub(_emailalias_replace, text)
