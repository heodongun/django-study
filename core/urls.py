from django.urls import path

from .views import HomeView, RoadmapView, StudyNoteCreateView, StudyNoteListView

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("roadmap/", RoadmapView.as_view(), name="roadmap"),
    path("notes/", StudyNoteListView.as_view(), name="notes"),
    path("notes/new/", StudyNoteCreateView.as_view(), name="note_create"),
]
