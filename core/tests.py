from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils.text import slugify

from .models import StudyNote


class StudyNoteTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="tester", password="password123")

    def test_create_note_generates_slug(self):
        note = StudyNote.objects.create(
            title="쿼리셋 이해하기",
            level="basic",
            body="filter, exclude 등을 연습",
            author=self.user,
        )
        self.assertEqual(note.slug, slugify("쿼리셋 이해하기", allow_unicode=True))

    def test_note_list_requires_login(self):
        response = self.client.get(reverse("core:notes"))
        self.assertEqual(response.status_code, 302)
        self.client.login(username="tester", password="password123")
        response = self.client.get(reverse("core:notes"))
        self.assertEqual(response.status_code, 200)
