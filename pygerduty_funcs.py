"""مولّد تلقائياً — مكتبة pygerduty لـ APL.

مكتبة pygerduty للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygerduty، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGERDUTY_FUNCS = {
    "بيجيردوتي_اليرت": "pygerduty.Alert",
    "بيجيردوتي_اليرتس": "pygerduty.Alerts",
    "بيجيردوتي_باجير_دوتي": "pygerduty.PagerDuty",
    "بيجيردوتي_باجير_دوتي_إنشاء_يفينت": "pygerduty.PagerDuty.create_event",
    "بيجيردوتي_باجير_دوتي_اكنوليدج_ينسيدينت": "pygerduty.PagerDuty.acknowledge_incident",
    "بيجيردوتي_باجير_دوتي_تريجير_ينسيدينت": "pygerduty.PagerDuty.trigger_incident",
    "بيجيردوتي_باجير_دوتي_ريسولف_ينسيدينت": "pygerduty.PagerDuty.resolve_incident",
    "بيجيردوتي_باجير_دوتي_ريكويست": "pygerduty.PagerDuty.request",
    "بيجيردوتي_باجير_دوتي_يكسيكوت_ريكويست": "pygerduty.PagerDuty.execute_request",
    "بيجيردوتي_تيم": "pygerduty.Team",
    "بيجيردوتي_تيمس": "pygerduty.Teams",
    "بيجيردوتي_رول_وبجيكت": "pygerduty.RuleObject",
    "بيجيردوتي_ريستريكتيون": "pygerduty.Restriction",
    "بيجيردوتي_ريستريكتيونس": "pygerduty.Restrictions",
    "بيجيردوتي_ستشيدول": "pygerduty.Schedule",
    "بيجيردوتي_ستشيدول_لير": "pygerduty.ScheduleLayer",
    "بيجيردوتي_ستشيدول_وسير": "pygerduty.ScheduleUser",
    "بيجيردوتي_ستشيدول_وسيرس": "pygerduty.ScheduleUsers",
    "بيجيردوتي_ستشيدوليس": "pygerduty.Schedules",
    "بيجيردوتي_ستشيدوليس_حدّث": "pygerduty.Schedules.update",
    "بيجيردوتي_سجل_ينتري": "pygerduty.LogEntry",
    "بيجيردوتي_سجل_ينتريس": "pygerduty.LogEntries",
    "بيجيردوتي_سيرفيسيس": "pygerduty.Services",
    "بيجيردوتي_سيرفيسيس_ديسابل": "pygerduty.Services.disable",
    "بيجيردوتي_سيرفيسيس_ريجينيرات_مفتاح": "pygerduty.Services.regenerate_key",
    "بيجيردوتي_سيرفيسيس_ينابل": "pygerduty.Services.enable",
    "بيجيردوتي_سيرفيك": "pygerduty.Service",
    "بيجيردوتي_ف_2_اليرت": "pygerduty.v2.Alert",
    "بيجيردوتي_ف_2_اليرتس": "pygerduty.v2.Alerts",
    "بيجيردوتي_ف_2_باجير_دوتي": "pygerduty.v2.PagerDuty",
    "بيجيردوتي_ف_2_باجير_دوتي_ريكويست": "pygerduty.v2.PagerDuty.request",
    "بيجيردوتي_ف_2_تيم": "pygerduty.v2.Team",
    "بيجيردوتي_ف_2_تيمس": "pygerduty.v2.Teams",
    "بيجيردوتي_ف_2_رول_وبجيكت": "pygerduty.v2.RuleObject",
    "بيجيردوتي_ف_2_ريستريكتيون": "pygerduty.v2.Restriction",
    "بيجيردوتي_ف_2_ريستريكتيونس": "pygerduty.v2.Restrictions",
    "بيجيردوتي_ف_2_ريندير_ستشيدول": "pygerduty.v2.RenderSchedule",
    "بيجيردوتي_ف_2_ستشيدول": "pygerduty.v2.Schedule",
    "بيجيردوتي_ف_2_ستشيدول_لير": "pygerduty.v2.ScheduleLayer",
    "بيجيردوتي_ف_2_ستشيدول_وسير": "pygerduty.v2.ScheduleUser",
    "بيجيردوتي_ف_2_ستشيدول_وسيرس": "pygerduty.v2.ScheduleUsers",
    "بيجيردوتي_ف_2_ستشيدوليس": "pygerduty.v2.Schedules",
    "بيجيردوتي_ف_2_ستشيدوليس_حدّث": "pygerduty.v2.Schedules.update",
    "بيجيردوتي_ف_2_سجل_ينتري": "pygerduty.v2.LogEntry",
    "بيجيردوتي_ف_2_سجل_ينتريس": "pygerduty.v2.LogEntries",
    "بيجيردوتي_ف_2_سيرفيسيس": "pygerduty.v2.Services",
    "بيجيردوتي_ف_2_سيرفيسيس_ديسابل": "pygerduty.v2.Services.disable",
    "بيجيردوتي_ف_2_سيرفيسيس_ريجينيرات_مفتاح": "pygerduty.v2.Services.regenerate_key",
    "بيجيردوتي_ف_2_سيرفيسيس_ينابل": "pygerduty.v2.Services.enable",
    "بيجيردوتي_ف_2_سيرفيك": "pygerduty.v2.Service",
    "بيجيردوتي_ف_2_فينال_ستشيدول": "pygerduty.v2.FinalSchedule",
    "بيجيردوتي_ف_2_كوليكتيون": "pygerduty.v2.Collection",
    "بيجيردوتي_ف_2_كوليكتيون_إنشاء": "pygerduty.v2.Collection.create",
    "بيجيردوتي_ف_2_كوليكتيون_احذف": "pygerduty.v2.Collection.delete",
    "بيجيردوتي_ف_2_كوليكتيون_بروسيس_كوارجس": "pygerduty.v2.Collection.process_kwargs",
    "بيجيردوتي_ف_2_كوليكتيون_حدّث": "pygerduty.v2.Collection.update",
    "بيجيردوتي_ف_2_كوليكتيون_شو": "pygerduty.v2.Collection.show",
    "بيجيردوتي_ف_2_كوليكتيون_عدد": "pygerduty.v2.Collection.count",
    "بيجيردوتي_ف_2_كوليكتيون_قائمة": "pygerduty.v2.Collection.list",
    "بيجيردوتي_ف_2_كوليكتيون_كوت_سوفيكس": "pygerduty.v2.Collection.cut_suffix",
    "بيجيردوتي_ف_2_كوليكتيون_يد_إلى_وبج": "pygerduty.v2.Collection.id_to_obj",
    "بيجيردوتي_ف_2_كوليكتيون_يدس_إلى_وبجس": "pygerduty.v2.Collection.ids_to_objs",
    "بيجيردوتي_ف_2_كونتاكت_ميثود": "pygerduty.v2.ContactMethod",
    "بيجيردوتي_ف_2_كونتاكت_ميثودس": "pygerduty.v2.ContactMethods",
    "بيجيردوتي_ف_2_كونتينير": "pygerduty.v2.Container",
    "بيجيردوتي_ف_2_كونتينير_إلى_جسون": "pygerduty.v2.Container.to_json",
    "بيجيردوتي_ف_2_مينتينانك_نافذة": "pygerduty.v2.MaintenanceWindow",
    "بيجيردوتي_ف_2_مينتينانك_نوافذ": "pygerduty.v2.MaintenanceWindows",
    "بيجيردوتي_ف_2_مينتينانك_نوافذ_حدّث": "pygerduty.v2.MaintenanceWindows.update",
    "بيجيردوتي_ف_2_مينتينانك_نوافذ_قائمة": "pygerduty.v2.MaintenanceWindows.list",
    "بيجيردوتي_ف_2_نوت": "pygerduty.v2.Note",
    "بيجيردوتي_ف_2_نوتيس": "pygerduty.v2.Notes",
    "بيجيردوتي_ف_2_نوتيس_احذف": "pygerduty.v2.Notes.delete",
    "بيجيردوتي_ف_2_نوتيس_حدّث": "pygerduty.v2.Notes.update",
    "بيجيردوتي_ف_2_نوتيس_شو": "pygerduty.v2.Notes.show",
    "بيجيردوتي_ف_2_نوتيس_عدد": "pygerduty.v2.Notes.count",
    "بيجيردوتي_ف_2_نوتيفيكاتيون_رول": "pygerduty.v2.NotificationRule",
    "بيجيردوتي_ف_2_نوتيفيكاتيون_روليس": "pygerduty.v2.NotificationRules",
    "بيجيردوتي_ف_2_وسير": "pygerduty.v2.User",
    "بيجيردوتي_ف_2_وسيرس": "pygerduty.v2.Users",
    "بيجيردوتي_ف_2_وفيريد": "pygerduty.v2.Override",
    "بيجيردوتي_ف_2_وفيريديس": "pygerduty.v2.Overrides",
    "بيجيردوتي_ف_2_ونكال": "pygerduty.v2.Oncall",
    "بيجيردوتي_ف_2_ونكالس": "pygerduty.v2.Oncalls",
    "بيجيردوتي_ف_2_يسكالاتيون_بوليسي": "pygerduty.v2.EscalationPolicy",
    "بيجيردوتي_ف_2_يسكالاتيون_بوليسيس": "pygerduty.v2.EscalationPolicies",
    "بيجيردوتي_ف_2_يسكالاتيون_رول": "pygerduty.v2.EscalationRule",
    "بيجيردوتي_ف_2_يسكالاتيون_روليس": "pygerduty.v2.EscalationRules",
    "بيجيردوتي_ف_2_يسكالاتيون_روليس_حدّث": "pygerduty.v2.EscalationRules.update",
    "بيجيردوتي_ف_2_يكستينسيون": "pygerduty.v2.Extension",
    "بيجيردوتي_ف_2_يكستينسيونس": "pygerduty.v2.Extensions",
    "بيجيردوتي_ف_2_يميل_صفّي": "pygerduty.v2.EmailFilter",
    "بيجيردوتي_ف_2_يميل_فيلتيرس": "pygerduty.v2.EmailFilters",
    "بيجيردوتي_ف_2_ينتري": "pygerduty.v2.Entry",
    "بيجيردوتي_ف_2_ينسيدينت": "pygerduty.v2.Incident",
    "بيجيردوتي_ف_2_ينسيدينت_اكنوليدج": "pygerduty.v2.Incident.acknowledge",
    "بيجيردوتي_ف_2_ينسيدينت_جلب_تريجير_سجل_ينتري": "pygerduty.v2.Incident.get_trigger_log_entry",
    "بيجيردوتي_ف_2_ينسيدينت_ريسولف": "pygerduty.v2.Incident.resolve",
    "بيجيردوتي_ف_2_ينسيدينت_ريسيجن": "pygerduty.v2.Incident.reassign",
    "بيجيردوتي_ف_2_ينسيدينت_سنوز": "pygerduty.v2.Incident.snooze",
    "بيجيردوتي_ف_2_ينسيدينتس": "pygerduty.v2.Incidents",
    "بيجيردوتي_ف_2_ينسيدينتس_حدّث": "pygerduty.v2.Incidents.update",
    "بيجيردوتي_كوليكتيون": "pygerduty.Collection",
    "بيجيردوتي_كوليكتيون_إنشاء": "pygerduty.Collection.create",
    "بيجيردوتي_كوليكتيون_احذف": "pygerduty.Collection.delete",
    "بيجيردوتي_كوليكتيون_حدّث": "pygerduty.Collection.update",
    "بيجيردوتي_كوليكتيون_شو": "pygerduty.Collection.show",
    "بيجيردوتي_كوليكتيون_عدد": "pygerduty.Collection.count",
    "بيجيردوتي_كوليكتيون_قائمة": "pygerduty.Collection.list",
    "بيجيردوتي_كومون_ريكويستير": "pygerduty.common.Requester",
    "بيجيردوتي_كومون_ريكويستير_يكسيكوت_ريكويست": "pygerduty.common.Requester.execute_request",
    "بيجيردوتي_كومون_كلين_ريسبونس": "pygerduty.common.clean_response",
    "بيجيردوتي_كونتاكت_ميثود": "pygerduty.ContactMethod",
    "بيجيردوتي_كونتاكت_ميثودس": "pygerduty.ContactMethods",
    "بيجيردوتي_كونتينير": "pygerduty.Container",
    "بيجيردوتي_كونتينير_إلى_جسون": "pygerduty.Container.to_json",
    "بيجيردوتي_مينتينانك_نافذة": "pygerduty.MaintenanceWindow",
    "بيجيردوتي_مينتينانك_نوافذ": "pygerduty.MaintenanceWindows",
    "بيجيردوتي_مينتينانك_نوافذ_حدّث": "pygerduty.MaintenanceWindows.update",
    "بيجيردوتي_مينتينانك_نوافذ_قائمة": "pygerduty.MaintenanceWindows.list",
    "بيجيردوتي_نوت": "pygerduty.Note",
    "بيجيردوتي_نوتيس": "pygerduty.Notes",
    "بيجيردوتي_نوتيس_احذف": "pygerduty.Notes.delete",
    "بيجيردوتي_نوتيس_حدّث": "pygerduty.Notes.update",
    "بيجيردوتي_نوتيس_شو": "pygerduty.Notes.show",
    "بيجيردوتي_نوتيس_عدد": "pygerduty.Notes.count",
    "بيجيردوتي_نوتيفيكاتيون_رول": "pygerduty.NotificationRule",
    "بيجيردوتي_نوتيفيكاتيون_روليس": "pygerduty.NotificationRules",
    "بيجيردوتي_وسير": "pygerduty.User",
    "بيجيردوتي_وسيرس": "pygerduty.Users",
    "بيجيردوتي_وسيرس_عند_استدعاء": "pygerduty.Users.on_call",
    "بيجيردوتي_وفيريد": "pygerduty.Override",
    "بيجيردوتي_وفيريديس": "pygerduty.Overrides",
    "بيجيردوتي_يسكالاتيون_بوليسي": "pygerduty.EscalationPolicy",
    "بيجيردوتي_يسكالاتيون_بوليسيس": "pygerduty.EscalationPolicies",
    "بيجيردوتي_يسكالاتيون_بوليسيس_عند_استدعاء": "pygerduty.EscalationPolicies.on_call",
    "بيجيردوتي_يسكالاتيون_رول": "pygerduty.EscalationRule",
    "بيجيردوتي_يسكالاتيون_روليس": "pygerduty.EscalationRules",
    "بيجيردوتي_يسكالاتيون_روليس_حدّث": "pygerduty.EscalationRules.update",
    "بيجيردوتي_يفينتس_يفينتس": "pygerduty.events.Events",
    "بيجيردوتي_يفينتس_يفينتس_إنشاء_يفينت": "pygerduty.events.Events.create_event",
    "بيجيردوتي_يفينتس_يفينتس_اكنوليدج_ينسيدينت": "pygerduty.events.Events.acknowledge_incident",
    "بيجيردوتي_يفينتس_يفينتس_تريجير_ينسيدينت": "pygerduty.events.Events.trigger_incident",
    "بيجيردوتي_يفينتس_يفينتس_ريسولف_ينسيدينت": "pygerduty.events.Events.resolve_incident",
    "بيجيردوتي_يكسيبتيونس_باد_ريكويست": "pygerduty.exceptions.BadRequest",
    "بيجيردوتي_يكسيبتيونس_خطأ": "pygerduty.exceptions.Error",
    "بيجيردوتي_يكسيبتيونس_نوت_فاوند": "pygerduty.exceptions.NotFound",
    "بيجيردوتي_يكسيبتيونس_ينتيجراتيون_API_خطأ": "pygerduty.exceptions.IntegrationAPIError",
    "بيجيردوتي_يميل_صفّي": "pygerduty.EmailFilter",
    "بيجيردوتي_يميل_فيلتيرس": "pygerduty.EmailFilters",
    "بيجيردوتي_ينتري": "pygerduty.Entry",
    "بيجيردوتي_ينتريس": "pygerduty.Entries",
    "بيجيردوتي_ينسيدينت": "pygerduty.Incident",
    "بيجيردوتي_ينسيدينت_اكنوليدج": "pygerduty.Incident.acknowledge",
    "بيجيردوتي_ينسيدينت_جلب_تريجير_سجل_ينتري": "pygerduty.Incident.get_trigger_log_entry",
    "بيجيردوتي_ينسيدينت_ريسولف": "pygerduty.Incident.resolve",
    "بيجيردوتي_ينسيدينت_ريسيجن": "pygerduty.Incident.reassign",
    "بيجيردوتي_ينسيدينت_سنوز": "pygerduty.Incident.snooze",
    "بيجيردوتي_ينسيدينت_يملك_سوبجيكت": "pygerduty.Incident.has_subject",
    "بيجيردوتي_ينسيدينتس": "pygerduty.Incidents",
    "بيجيردوتي_ينسيدينتس_حدّث": "pygerduty.Incidents.update",
}

PYGERDUTY_CONSTS = {
    "بيجيردوتي_باجير_دوتي_ينتيجراتيون_API_URL": "pygerduty.PagerDuty.INTEGRATION_API_URL",
    "بيجيردوتي_ف_2_كونتينير_ATTR_NAME_وفيريد_KEY": "pygerduty.v2.Container.ATTR_NAME_OVERRIDE_KEY",
    "بيجيردوتي_كومون_يسو8601_فورمات": "pygerduty.common.ISO8601_FORMAT",
    "بيجيردوتي_كونتينير_ATTR_NAME_وفيريد_KEY": "pygerduty.Container.ATTR_NAME_OVERRIDE_KEY",
    "بيجيردوتي_يسو8601_فورمات": "pygerduty.ISO8601_FORMAT",
    "بيجيردوتي_يفينتس_ينتيجراتيون_API_URL": "pygerduty.events.INTEGRATION_API_URL",
}

IMPORT_MODULES = ['pygerduty', 'pygerduty.common', 'pygerduty.events', 'pygerduty.exceptions', 'pygerduty.v2']
IMPORT_CHECK = r"(?<![\w.])(?:pygerduty)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGERDUTY_HELP = [
    "# pygerduty - مكتبة pygerduty للغة APL",
]

_PYGERDUTY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygerduty_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGERDUTY_CONSTS:
        return PYGERDUTY_CONSTS[word]
    if word in PYGERDUTY_FUNCS:
        return PYGERDUTY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGERDUTY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGERDUTY_TOKEN.sub(_pygerduty_replace, text)
