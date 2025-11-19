from django.http import JsonResponse
from django.views import View

from blog.models import Post
from core.models import StudyNote
from workshops.models import Workshop


class WorkshopListAPI(View):
    def get(self, request):
        workshops = [
            {
                "title": workshop.title,
                "difficulty": workshop.difficulty,
                "lessons": workshop.lessons.count(),
                "start_date": workshop.start_date.isoformat(),
            }
            for workshop in Workshop.objects.prefetch_related("lessons")
        ]
        return JsonResponse({"workshops": workshops})


class LearningStatsAPI(View):
    def get(self, request):
        data = {
            "published_posts": Post.objects.filter(status="published").count(),
            "study_notes": StudyNote.objects.count(),
            "active_workshops": Workshop.objects.filter(is_active=True).count(),
        }
        return JsonResponse(data)
