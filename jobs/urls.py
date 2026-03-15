from django.urls import path
from .views import JobListCreateView, JobDetailVew

urlpatterns = [
    path("", JobListCreateView.as_view()),
    path("<int:pk>", JobDetailVew.as_view()),
]