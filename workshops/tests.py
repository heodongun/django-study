from datetime import date

from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Enrollment, Lesson, LessonProgress, Workshop


class WorkshopProgressTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user("learner", password="pw12345")
        self.workshop = Workshop.objects.create(
            title="ORM 집중",
            description="QuerySet 실습",
            difficulty="intermediate",
            start_date=date.today(),
        )
        self.lesson1 = Lesson.objects.create(workshop=self.workshop, order=1, title="기초", objective="기초")
        self.lesson2 = Lesson.objects.create(workshop=self.workshop, order=2, title="심화", objective="심화")
        self.enrollment = Enrollment.objects.create(user=self.user, workshop=self.workshop)
        LessonProgress.objects.create(enrollment=self.enrollment, lesson=self.lesson1)
        LessonProgress.objects.create(enrollment=self.enrollment, lesson=self.lesson2)

    def test_progress_signal_updates_percentage(self):
        progress = self.enrollment.lesson_progress.first()
        progress.is_completed = True
        progress.save()
        self.enrollment.refresh_from_db()
        self.assertEqual(float(self.enrollment.progress), 50.0)
