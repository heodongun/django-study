from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User
    list_display = ("username", "display_name", "mentorship_level", "is_staff")
    fieldsets = UserAdmin.fieldsets + (
        ("학습 정보", {"fields": ("display_name", "bio", "mentorship_level")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("display_name", "mentorship_level")}),
    )
