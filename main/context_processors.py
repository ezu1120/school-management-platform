from Dashboard.models import Notification


def notifications(request):
    """Add notification context to all templates"""
    if request.user.is_authenticated:
        unread_notification = Notification.objects.filter(user=request.user, is_read=False)
        unread_notification_count = unread_notification.count()
        return {
            'unread_notification': unread_notification,
            'unread_notification_count': unread_notification_count,
        }
    return {
        'unread_notification': [],
        'unread_notification_count': 0,
    }