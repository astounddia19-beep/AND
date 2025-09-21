# payments/models.py
from django.db import models
from django.conf import settings
from services.models import ServiceRequest
from marketplace.models import Order

class Invoice(models.Model):
    number = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="payments", null=True, blank=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="payments", null=True, blank=True)
    provider = models.CharField(max_length=50, default="MANUAL")  # STRIPE, ORANGE_MONEY, etc.
    reference = models.CharField(max_length=100, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="PENDING")  # PENDING/PAID/FAILED
    created_at = models.DateTimeField(auto_now_add=True)
