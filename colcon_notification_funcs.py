"""مولّد تلقائياً — مكتبة colcon_notification لـ APL.

مكتبة colcon_notification للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية colcon_notification، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COLCON_NOTIFICATION_FUNCS = {
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_تيرمينال_نوتيفير_تيرمينال_نوتيفير_ديسكتوب_نوتيفيكاتيون": "colcon_notification.desktop_notification.terminal_notifier.TerminalNotifierDesktopNotification",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_تيرمينال_نوتيفير_تيرمينال_نوتيفير_ديسكتوب_نوتيفيكاتيون_نوتيفي": "colcon_notification.desktop_notification.terminal_notifier.TerminalNotifierDesktopNotification.notify",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_جلب_ديسكتوب_نوتيفيكاتيون_يكستينسيونس": "colcon_notification.desktop_notification.get_desktop_notification_extensions",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_يكستينسيون_بوينت": "colcon_notification.desktop_notification.DesktopNotificationExtensionPoint",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_يكستينسيون_بوينت_نوتيفي": "colcon_notification.desktop_notification.DesktopNotificationExtensionPoint.notify",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نتيجة": "colcon_notification.desktop_notification.Result",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نتيجة_جلب_يكون_مسار": "colcon_notification.desktop_notification.Result.get_icon_path",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نوتيفي": "colcon_notification.desktop_notification.notify",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نوتيفي_2_نوتيفي_2_ديسكتوب_نوتيفيكاتيون": "colcon_notification.desktop_notification.notify2.Notify2DesktopNotification",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نوتيفي_2_نوتيفي_2_ديسكتوب_نوتيفيكاتيون_نوتيفي": "colcon_notification.desktop_notification.notify2.Notify2DesktopNotification.notify",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نوتيفي_سيند_نوتيفي_سيند_ديسكتوب_نوتيفيكاتيون": "colcon_notification.desktop_notification.notify_send.NotifySendDesktopNotification",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نوتيفي_سيند_نوتيفي_سيند_ديسكتوب_نوتيفيكاتيون_نوتيفي": "colcon_notification.desktop_notification.notify_send.NotifySendDesktopNotification.notify",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_وين_32_نوتيفيكاتيون_نافذة": "colcon_notification.desktop_notification.win32.NotificationWindow",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_وين_32_وين_32_ديسكتوب_نوتيفيكاتيون": "colcon_notification.desktop_notification.win32.Win32DesktopNotification",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_وين_32_وين_32_ديسكتوب_نوتيفيكاتيون_نوتيفي": "colcon_notification.desktop_notification.win32.Win32DesktopNotification.notify",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_تيرمينال_تيتل_تيرمينال_تيتل_يفينت_هاندلير": "colcon_notification.event_handler.terminal_title.TerminalTitleEventHandler",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_ديسكتوب_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_يفينت_هاندلير": "colcon_notification.event_handler.desktop_notification.DesktopNotificationEventHandler",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_ستاتوس_ستاتوس_يفينت_هاندلير": "colcon_notification.event_handler.status.StatusEventHandler",
}

COLCON_NOTIFICATION_CONSTS = {
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_يكستينسيون_بوينت_بريوريتي": "colcon_notification.desktop_notification.DesktopNotificationExtensionPoint.PRIORITY",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_يكستينسيون_بوينت_يكستينسيون_POINT_فيرسيون": "colcon_notification.desktop_notification.DesktopNotificationExtensionPoint.EXTENSION_POINT_VERSION",
    "كولكون_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_نوتيفي_2_نوتيفي_2_ديسكتوب_نوتيفيكاتيون_بريوريتي": "colcon_notification.desktop_notification.notify2.Notify2DesktopNotification.PRIORITY",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_تيرمينال_تيتل_تيرمينال_تيتل_يفينت_هاندلير_بريوريتي": "colcon_notification.event_handler.terminal_title.TerminalTitleEventHandler.PRIORITY",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_ديسكتوب_نوتيفيكاتيون_ديسكتوب_نوتيفيكاتيون_يفينت_هاندلير_بريوريتي": "colcon_notification.event_handler.desktop_notification.DesktopNotificationEventHandler.PRIORITY",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_ديسكتوب_نوتيفيكاتيون_سيجينت_نتيجة": "colcon_notification.event_handler.desktop_notification.SIGINT_RESULT",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_ستاتوس_ستاتوس_يفينت_هاندلير_بريوريتي": "colcon_notification.event_handler.status.StatusEventHandler.PRIORITY",
    "كولكون_نوتيفيكاتيون_يفينت_هاندلير_ستاتوس_سيجينت_نتيجة": "colcon_notification.event_handler.status.SIGINT_RESULT",
}

IMPORT_MODULES = ['colcon_notification', 'colcon_notification.desktop_notification', 'colcon_notification.desktop_notification.notify2', 'colcon_notification.desktop_notification.notify_send', 'colcon_notification.desktop_notification.terminal_notifier', 'colcon_notification.desktop_notification.win32', 'colcon_notification.event_handler.desktop_notification', 'colcon_notification.event_handler.status', 'colcon_notification.event_handler.terminal_title']
IMPORT_CHECK = r"(?<![\w.])(?:colcon_notification)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLCON_NOTIFICATION_HELP = [
    "# colcon_notification - مكتبة colcon_notification للغة APL",
]

_COLCON_NOTIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _colcon_notification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COLCON_NOTIFICATION_CONSTS:
        return COLCON_NOTIFICATION_CONSTS[word]
    if word in COLCON_NOTIFICATION_FUNCS:
        return COLCON_NOTIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COLCON_NOTIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COLCON_NOTIFICATION_TOKEN.sub(_colcon_notification_replace, text)
