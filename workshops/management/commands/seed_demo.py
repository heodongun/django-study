from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from blog.models import Category, Post
from core.models import StudyNote
from workshops.models import Lesson, Workshop


class Command(BaseCommand):
    help = "Demo 데이터를 생성하여 README 실습을 빠르게 따라갈 수 있게 합니다."

    def handle(self, *args, **options):
        user, _ = get_user_model().objects.get_or_create(
            username="demo",
            defaults={"email": "demo@example.com"},
        )
        user.set_password("demo1234!")
        user.save()

        category, _ = Category.objects.get_or_create(name="학습 팁")
        Post.objects.get_or_create(
            title="Django 학습 루틴",
            defaults={
                "summary": "매일 1시간씩 학습 루틴",
                "content": "1) 공식 문서 2) 실습 3) 회고",
                "status": "published",
                "author": user,
                "category": category,
            },
        )

        StudyNote.objects.get_or_create(
            title="MTV 정리",
            defaults={"level": "basic", "body": "Model, Template, View 역할", "author": user},
        )

        workshop, _ = Workshop.objects.get_or_create(
            title="프로젝트 구조 완전 정복",
            defaults={
                "description": "설정, 앱 구조, 환경 분리 등의 모범 사례.",
                "difficulty": "basic",
                "start_date": date.today() + timedelta(days=3),
            },
        )
        Lesson.objects.get_or_create(
            workshop=workshop,
            order=1,
            title="Settings 나누기",
            defaults={"objective": "환경별 설정 구성"},
        )
        Lesson.objects.get_or_create(
            workshop=workshop,
            order=2,
            title="app 모듈화",
            defaults={"objective": "앱 책임 분리"},
        )

        self.stdout.write(self.style.SUCCESS("Demo 데이터가 준비되었습니다. 로그인 정보: demo / demo1234!"))
