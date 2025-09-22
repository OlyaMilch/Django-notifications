from .models import Notification, Delivery
from django.utils import timezone
import random  # for tests


"""
The sequential try to use of all sending channels is moved to a separate file.
"""


# Test function
def send_via_channel(channel, notification):
    """
    Fake sending - simulates the real work of the service, since I do not have real data
    In reality, there will be logic for email/SMS/Telegram here.
    """
    # Randomly return success or failure
    success = random.choice([True, False])
    error = None if success else f"{channel.upper()} service unavailable"
    return success, error


def send_notification(notification):
    """
    Trying to send a notification in turn through: Email → SMS → Telegram.
    Logs of each attempt via DeliveryAttempt
    """
    for channel in ['email', 'sms', 'telegram']:
        success, error = send_via_channel(channel, notification)

        # Logs
        Delivery.objects.create(
            notification=notification,
            channel=channel,
            success=success,
            error_message=error,
            attempted_at=timezone.now()
        )

        if success:
            # If sent, change the notification status and exit.
            notification.status = 'sent'
            notification.save()
            return True

    #  If all methods do not work - failed
    notification.status = 'failed'
    notification.save()
    return False
