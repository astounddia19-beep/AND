# marketplace/models.py
from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    def __str__(self): return self.name

class VendorShop(models.Model):
    owner = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="vendor_shop")
    name = models.CharField(max_length=150)
    address = models.CharField(max_length=200, blank=True)
    def __str__(self): return self.name

class Part(models.Model):
    shop = models.ForeignKey(VendorShop, on_delete=models.CASCADE, related_name="parts")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100, blank=True)
    compatibility = models.CharField(max_length=200, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="parts/", blank=True, null=True)
    def __str__(self): return self.name

class Order(models.Model):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, default="NEW")  # NEW/PAID/SHIPPED/DELIVERED/CANCELLED
    shipping_address = models.CharField(max_length=250, blank=True)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    part = models.ForeignKey(Part, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
