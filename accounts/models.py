from django.db import models

# Create your models here.



from django.db import models
from django.contrib.auth.models import AbstractUser

ROLE_CHOICES = [
    ("boss","Boss"),
    ("manager","Manager"),
    ("sales","Salesperson"),
    ("hr","HR"),
]

class Business(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField(blank=True)
    location = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name

class Branch(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="branches")
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} ({self.business.name})"

class User(AbstractUser):
    business = models.ForeignKey(Business, on_delete=models.SET_NULL, null=True, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default="sales")
    def __str__(self):
        return self.username
