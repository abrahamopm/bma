from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from datetime import timedelta
import random
import string

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('host', 'Host'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    phone = models.CharField(max_length=20, blank=True)
    face_embedding = models.BinaryField(null=True, blank=True, help_text="Numpy array bytes")
    is_email_verified = models.BooleanField(default=False)
    two_factor_secret = models.CharField(max_length=32, blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.role})"

class Event(models.Model):
    host = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hosted_events')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField()
    time = models.TimeField()
    duration = models.DurationField(help_text="Duration of the session")
    grace_period = models.IntegerField(default=15, help_text="Minutes allowed for late entry")
    join_code = models.CharField(max_length=6, unique=True, editable=False)
    
    def save(self, *args, **kwargs):
        if not self.join_code:
            self.join_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.join_code})"

class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('student', 'event')
