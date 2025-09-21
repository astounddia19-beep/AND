# mechanics/models.py
from django.db import models
from django.conf import settings

class Speciality(models.Model):
    name = models.CharField(max_length=80, unique=True)
    def __str__(self): return self.name

class MechanicProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="mechanic_profile")
    certifications = models.TextField(blank=True)
    bio = models.TextField(blank=True)
    specialities = models.ManyToManyField(Speciality, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    def __str__(self): return self.user.username
