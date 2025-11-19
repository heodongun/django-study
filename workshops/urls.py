from django.urls import path

from .views import EnrollView, ToggleLessonProgressView, WorkshopDetailView, WorkshopListView

app_name = "workshops"

urlpatterns = [
    path("", WorkshopListView.as_view(), name="list"),
    path("<u-slug:slug>/", WorkshopDetailView.as_view(), name="detail"),
    path("<u-slug:slug>/enroll/", EnrollView.as_view(), name="enroll"),
    path("<u-slug:slug>/lessons/<int:lesson_id>/toggle/", ToggleLessonProgressView.as_view(), name="toggle"),
]
