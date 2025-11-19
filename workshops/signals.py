from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .models import LessonProgress
from .services import calculate_progress


@receiver([post_save, post_delete], sender=LessonProgress)
def update_enrollment_progress(sender, instance, **kwargs):
    enrollment = instance.enrollment
    enrollment.progress = calculate_progress(enrollment)
    enrollment.save(update_fields=["progress"])
