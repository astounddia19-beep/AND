from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Vehicle

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Infos", {"fields": ("role","phone","country","city")}),)
    list_display = ("username","email","role","is_active","is_staff")

admin.site.register(Vehicle)
