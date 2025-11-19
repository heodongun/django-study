from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import DetailView, ListView

from .models import Enrollment, Lesson, LessonProgress, Workshop


class WorkshopListView(ListView):
    model = Workshop
    template_name = "workshops/workshop_list.html"
    context_object_name = "workshops"


class WorkshopDetailView(DetailView):
    model = Workshop
    template_name = "workshops/workshop_detail.html"
    slug_field = "slug"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        enrollment = None
        progress_map = {}
        if self.request.user.is_authenticated:
            enrollment = Enrollment.objects.filter(
                user=self.request.user, workshop=self.object
            ).first()
            if enrollment:
                progress_map = {lp.lesson_id: lp for lp in enrollment.lesson_progress.all()}

        lessons = list(self.object.lessons.all())
        context.update(
            {
                "enrollment": enrollment,
                "lesson_status": [
                    {"lesson": lesson, "progress": progress_map.get(lesson.id)} for lesson in lessons
                ],
                "progress": enrollment.progress if enrollment else 0,
            }
        )
        return context


class EnrollView(LoginRequiredMixin, View):
    def post(self, request, slug):
        workshop = get_object_or_404(Workshop, slug=slug)
        enrollment, created = Enrollment.objects.get_or_create(user=request.user, workshop=workshop)
        if created:
            LessonProgress.objects.bulk_create(
                [
                    LessonProgress(enrollment=enrollment, lesson=lesson)
                    for lesson in workshop.lessons.all()
                ]
            )
            messages.success(request, "워크숍에 등록되었습니다!")
        else:
            messages.info(request, "이미 등록된 워크숍입니다.")
        return HttpResponseRedirect(workshop.get_absolute_url())


class ToggleLessonProgressView(LoginRequiredMixin, View):
    def post(self, request, slug, lesson_id):
        workshop = get_object_or_404(Workshop, slug=slug)
        enrollment = get_object_or_404(Enrollment, user=request.user, workshop=workshop)
        lesson = get_object_or_404(Lesson, id=lesson_id, workshop=workshop)
        progress = get_object_or_404(LessonProgress, enrollment=enrollment, lesson=lesson)
        progress.is_completed = not progress.is_completed
        progress.save()
        return HttpResponseRedirect(workshop.get_absolute_url())
