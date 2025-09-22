from django.db import models
from django.contrib.auth.models import User


# What and to whom we send
class Notification(models.Model):
    CHANNEL_CHOICES = [
        ('email', 'Email'),
        ('sms', 'SMS'),
        ('telegram', 'Telegram'),  # List of possible delivery methods
    ]

    # The user to whom the notification was sent
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()  # Without restriction
    created_at = models.DateTimeField(auto_now_add=True)  # Actual time when creating notification

    # notification status
    status = models.CharField(
        max_length=20,
        choices=[
            ('pending', 'Pending'),
            ('sent', 'Sent'),
            ('failed', 'Failed'),
        ],
        default='pending',
    )

    # Just for easy reading
    def __str__(self):
        return f"Notification to {self.user.username} - {self.status}"


# For storage and notification, how the notification was delivered
class Delivery(models.Model):
    notification = models.ForeignKey(Notification, on_delete=models.CASCADE, related_name='attempts')
    channel = models.CharField(max_length=20, choices=Notification.CHANNEL_CHOICES)  # Delivery channel. Select 1 of 3 channels
    success = models.BooleanField(default=False)  # Successful attempt
    attempted_at = models.DateTimeField(auto_now_add=True)
    error_message = models.TextField(null=True, blank=True)  # NULL if successful submission

    def __str__(self):
        return f"{self.notification.id} via {self.channel} - {'OK' if self.success else 'FAILED'}"


'''
I don't  not create a model for the user manually.
Here I use the built-in Django 'User' module.
'''
