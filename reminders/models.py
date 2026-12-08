from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User
from documents.models import Document


class Reminder(models.Model):

    REMINDER_TYPES = [
        ('30_days', '30 Days Before'),
        ('15_days', '15 Days Before'),
        ('7_days', '7 Days Before'),
        ('on_date', 'On Expiry Date'),
        ('custom', 'Custom'),
    ]

    document = models.ForeignKey(
        Document,
        on_delete=models.CASCADE,
        related_name='reminders'
    )

    reminder_date = models.DateField()
    reminder_type = models.CharField(
        max_length=20,
        choices=REMINDER_TYPES
    )

    is_sent = models.BooleanField(default=False)

    def __str__(self):
        return self.document.title


class Notification(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message[:50]
