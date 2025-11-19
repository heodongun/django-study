from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse


class User(AbstractUser):
    """Custom user that carries a mini learning profile."""

    display_name = models.CharField(max_length=50, blank=True)
    bio = models.TextField(blank=True)
    mentorship_level = models.CharField(
        max_length=20,
        choices=(
            ("beginner", "Beginner"),
            ("intermediate", "Intermediate"),
            ("advanced", "Advanced"),
        ),
        default="beginner",
    )

    def __str__(self) -> str:
        return self.display_name or self.username

    def get_absolute_url(self):
        return reverse("accounts:profile")

# Create your models here.
