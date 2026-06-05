from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class JobApplication(models.Model):
    STATUS_CHOICES = [
        ('applied','Applied'),
        ('interview','Interview'),
        ('rejected','Rejected'),
        ('offer','Offer'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    company = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    created_at = models.DateTimeField(auto_now_add=True)
