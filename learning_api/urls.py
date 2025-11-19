from django.urls import path

from .views import LearningStatsAPI, WorkshopListAPI

app_name = "learning_api"

urlpatterns = [
    path("workshops/", WorkshopListAPI.as_view(), name="workshop_list"),
    path("stats/", LearningStatsAPI.as_view(), name="stats"),
]
