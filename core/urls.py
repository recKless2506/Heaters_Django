from django.urls import path

from .views import ProcessRequestView

urlpatterns = [
    path("process/", ProcessRequestView.as_view(), name="process_request"),
]


