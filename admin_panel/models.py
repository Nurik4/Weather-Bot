from django.db import models
from django.utils import timezone


class TelegramUser(models.Model):
    """Model for Telegram users"""
    telegram_id = models.BigIntegerField(unique=True, db_index=True)
    username = models.CharField(max_length=255, null=True, blank=True)
    first_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'users'
        ordering = ['-last_activity']
        verbose_name = 'Telegram User'
        verbose_name_plural = 'Telegram Users'

    def __str__(self):
        return f"{self.first_name or 'Unknown'} (@{self.username or 'no_username'}) - {self.telegram_id}"


class RequestHistory(models.Model):
    """Model for request history"""
    user = models.ForeignKey(TelegramUser, on_delete=models.CASCADE, related_name='requests')
    user_id = models.BigIntegerField(db_index=True)  # Keep for compatibility
    username = models.CharField(max_length=255, null=True, blank=True)
    first_name = models.CharField(max_length=255, null=True, blank=True)
    command = models.CharField(max_length=100)
    city = models.CharField(max_length=255, null=True, blank=True)
    response = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        db_table = 'request_history'
        ordering = ['-created_at']
        verbose_name = 'Request History'
        verbose_name_plural = 'Request Histories'

    def __str__(self):
        return f"{self.command} - {self.city or 'N/A'} - {self.created_at}"

