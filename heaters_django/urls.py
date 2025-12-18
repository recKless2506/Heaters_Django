from django.urls import include, path

urlpatterns = [
    path("async/", include("core.urls")),
]


