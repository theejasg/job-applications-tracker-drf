from django.urls import path
from .views import (
    JobApplicationListCreateView,
    JobApplicationDetailView,
    JobApplicationStatusUpdateView,
)

urlpatterns = [
    # List + Create
    path(
        "applications/",
        JobApplicationListCreateView.as_view(),
        name="job-application-list-create",
    ),

    # Retrieve + Delete
    path(
        "applications/<int:pk>/",
        JobApplicationDetailView.as_view(),
        name="job-application-detail",
    ),

    # Status update
    path(
        "applications/<int:pk>/status/",
        JobApplicationStatusUpdateView.as_view(),
        name="job-application-status-update",
    ),
]
