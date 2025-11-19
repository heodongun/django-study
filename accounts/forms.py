from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from .models import User


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "display_name", "mentorship_level")


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = User
        fields = ("display_name", "bio", "mentorship_level", "email")
