from django.urls import path
from .views import content_view

urlpatterns = [
    path("", content_view, name="detail"),
]
