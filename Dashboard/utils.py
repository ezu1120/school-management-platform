from .models import Notification


def create_notification(user, message):
    """Helper function to create notifications for users"""
    Notification.objects.create(user=user, message=message)
