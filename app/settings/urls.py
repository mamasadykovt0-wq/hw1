from django.urls import path
from app.settings.views import (
    PublicSettingsListAPIView,
    PublicSettingsDetailAPIView,
    AdminSettingsListCreateAPIView,
    AdminSettingsDetailAPIView
)

urlpatterns = [

    path("api/v1/public/settings/",PublicSettingsListAPIView.as_view()),

    path("api/v1/public/settings/<slug:key>/",PublicSettingsDetailAPIView.as_view()),

    path("api/v1/admin/settings/",AdminSettingsListCreateAPIView.as_view()),

    path("api/v1/admin/settings/<int:pk>/",AdminSettingsDetailAPIView.as_view()),
]