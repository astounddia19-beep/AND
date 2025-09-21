from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        CLIENT="CLIENT","Client"
        MECHANIC="MECHANIC","Mécanicien"
        VENDOR="VENDOR","Vendeur"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CLIENT)
    phone = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=60, blank=True)
    city = models.CharField(max_length=60, blank=True)

class Vehicle(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="vehicles")
    brand = models.CharField(max_length=80)
    model = models.CharField(max_length=80)
    year = models.PositiveIntegerField(null=True, blank=True)
    plate = models.CharField(max_length=30, blank=True)

    def __str__(self): return f"{self.brand} {self.model} ({self.owner.username})"
