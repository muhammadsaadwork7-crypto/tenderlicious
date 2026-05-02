from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        (('Additional Info'), {'fields': ('phone', 'address', 'role', 'profile_picture', 'is_verified')}),
    )
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_verified', 'created_at')
    list_filter = ('role', 'is_verified', 'created_at')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone')

admin.site.register(CustomUser, CustomUserAdmin)
