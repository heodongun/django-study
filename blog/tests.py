from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Category, Post


class PostTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user("writer", "w@example.com", "pw12345")
        self.category = Category.objects.create(name="Test")
        self.post = Post.objects.create(
            title="테스트 포스트",
            summary="요약",
            content="내용",
            status="published",
            author=self.user,
            category=self.category,
        )

    def test_post_str(self):
        self.assertEqual(str(self.post), "테스트 포스트")

    def test_post_list_view(self):
        url = reverse("blog:post_list")
        response = self.client.get(url)
        self.assertContains(response, "테스트 포스트")
