from django.urls import path
from .views import (
    StatusSummaryView,
    ActiveClosedSummaryView,
    ApplicationsPerDayView,
)

urlpatterns = [
    path("dashboard/status-summary/", StatusSummaryView.as_view()),
    path("dashboard/active-closed-summary/", ActiveClosedSummaryView.as_view()),
    path("dashboard/applications-per-day/", ApplicationsPerDayView.as_view()),
]
