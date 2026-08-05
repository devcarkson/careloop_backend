from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from accounts.models import User, PasswordResetToken, VerificationToken


@admin.register(User)
class UserAdmin(UserAdmin):
    list_display = ['email', 'first_name', 'last_name', 'is_staff', 'is_superuser', 'email_verified', 'is_verified']
    list_filter = ['is_staff', 'is_superuser', 'email_verified', 'is_verified']
    search_fields = ['email', 'first_name', 'last_name']
    ordering = ['email']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('phone', 'date_of_birth', 'email_verified', 'is_verified')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('phone', 'date_of_birth')}),
    )


@admin.register(PasswordResetToken)
class PasswordResetTokenAdmin(admin.ModelAdmin):
    list_display = ['user', 'token', 'created_at', 'expires_at', 'is_used']
    list_filter = ['is_used', 'created_at']
    search_fields = ['user__email']


@admin.register(VerificationToken)
class VerificationTokenAdmin(admin.ModelAdmin):
    list_display = ['user', 'token', 'created_at', 'expires_at', 'is_used']
    list_filter = ['is_used', 'created_at']
    search_fields = ['user__email']