from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, TemplateView

from .forms import StudyNoteForm
from .models import StudyNote


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["modules"] = [
            {
                "title": "기초 다지기",
                "topics": ["프로젝트 구조", "URL & View", "템플릿 상속", "ORM 기초"],
            },
            {
                "title": "중급 실전",
                "topics": ["CBV", "Form/Validation", "Custom User", "관리자 커스터마이징"],
            },
            {
                "title": "심화 확장",
                "topics": ["시그널", "서비스 레이어", "간단한 API", "테스트 & 시딩"],
            },
        ]
        return context


class RoadmapView(TemplateView):
    template_name = "core/roadmap.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["steps"] = [
            ("Week 1", "Django 철학 & MTV 패턴 이해"),
            ("Week 2", "모델/폼/관리자 실습"),
            ("Week 3", "인증/권한, 중급 기능"),
            ("Week 4", "API, 테스트, 배포 고려"),
        ]
        return context


class StudyNoteListView(LoginRequiredMixin, ListView):
    model = StudyNote
    template_name = "core/study_notes.html"
    context_object_name = "notes"

    def get_queryset(self):
        return StudyNote.objects.filter(author=self.request.user)


class StudyNoteCreateView(LoginRequiredMixin, CreateView):
    form_class = StudyNoteForm
    template_name = "core/study_note_form.html"
    success_url = reverse_lazy("core:notes")

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
