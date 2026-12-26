from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("services/", include("services.urls")),
    path("resources/", include("blog.urls")),
    path("consultations/", include("consultations.urls")),
]
