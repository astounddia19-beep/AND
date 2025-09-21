# services/models.py
from django.db import models
from django.conf import settings
from mechanics.models import MechanicProfile
from accounts.models import Vehicle

class ServiceType(models.Model):
    name = models.CharField(max_length=120, unique=True)
    def __str__(self): return self.name
    is_active = models.BooleanField(default=True)

class ServiceRequest(models.Model):
    class Status(models.TextChoices):
        PENDING="PENDING","En attente"
        QUOTED="QUOTED","Devis envoyé"
        CONFIRMED="CONFIRMED","Confirmée"
        IN_PROGRESS="IN_PROGRESS","En cours"
        DONE="DONE","Terminée"
        CANCELLED="CANCELLED","Annulée"

    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="service_requests")
    vehicle = models.ForeignKey(Vehicle, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=150)
    description = models.TextField()
    urgency = models.BooleanField(default=False)
    service_type = models.ForeignKey(ServiceType, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    preferred_datetime = models.DateTimeField(null=True, blank=True)

class Quote(models.Model):
    request = models.ForeignKey(ServiceRequest, on_delete=models.CASCADE, related_name="quotes")
    mechanic = models.ForeignKey(MechanicProfile, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_accepted = models.BooleanField(default=False)

class Booking(models.Model):
    request = models.OneToOneField(ServiceRequest, on_delete=models.CASCADE, related_name="booking")
    mechanic = models.ForeignKey(MechanicProfile, on_delete=models.CASCADE)
    scheduled_for = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
