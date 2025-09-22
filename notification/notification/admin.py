from django.contrib import admin
from .models import Notification, Delivery


"""
Notification tracking: who received the notification 
and from which channel, its status, failed attempts, etc.
"""


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')  # We write only the model fields
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'message')

@admin.register(Delivery)
class DeliveryAttemptAdmin(admin.ModelAdmin):
    list_display = ('id', 'notification', 'channel', 'success', 'attempted_at')
    list_filter = ('channel', 'success', 'attempted_at')
    search_fields = ('notification__message', 'error_message')
