from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class StudyNote(models.Model):
    LEVEL_CHOICES = [
        ("basic", "기초"),
        ("intermediate", "중급"),
        ("advanced", "심화"),
    ]

    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name="study_notes",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title

    def get_absolute_url(self):
        return reverse("core:notes")

# Create your models here.
