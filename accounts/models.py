from django.db import models
from django.contrib.auth.models import AbstractUser



class User(AbstractUser):
    USER_TYPES = [
        ('customer', 'customer'),
        ('provider', 'Service-Provider')
    ]
    user_type = models.CharField(max_length=20, choices=USER_TYPES, default='customer')
    phone = models.CharField(max_length=15, blank=True, null=True)
    location = models.CharField(max_length=255, blank=True, null=True)  # later GeoDjango
    profile_image = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return self.username
    

