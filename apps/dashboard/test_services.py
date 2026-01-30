import pytest
from django.contrib.auth import get_user_model
from apps.applications.models import JobApplication
from apps.applications.services import create_job_application
from apps.dashboard.services import (
    status_summary,
    active_vs_closed_summary,
    applications_per_day,
)

User = get_user_model()


@pytest.mark.django_db
def test_dashboard_analytics():
    user = User.objects.create_user(
        username="dashuser",
        password="testpass"
    )

    create_job_application(
        user=user,
        company_name="Google",
        job_title="Backend",
        status=JobApplication.Status.APPLIED,
        applied_date="2026-01-28",
    )

    create_job_application(
        user=user,
        company_name="Meta",
        job_title="Backend",
        status=JobApplication.Status.INTERVIEW,
        applied_date="2026-01-28",
    )

    summary = status_summary()
    assert len(summary) == 2

    active_closed = active_vs_closed_summary()
    assert active_closed["active"] == 2

    per_day = applications_per_day()
    assert len(per_day) == 1
