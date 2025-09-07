from django.contrib import admin

# Register your models here.








from django.contrib import admin
from .models import Business, Branch, User
from django.contrib.auth.admin import UserAdmin

@admin.register(Business)
class BusinessAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "created_at")

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name", "business", "location")

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Tenant info", {"fields": ("business","branch","role")}),
    )
