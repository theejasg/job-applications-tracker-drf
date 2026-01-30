import pytest
from django.contrib.auth import get_user_model
from apps.applications.models import JobApplication
from apps.applications.services import create_job_application

User = get_user_model()


@pytest.mark.django_db
def test_max_10_alive_applications_rule():
    user = User.objects.create_user(
        username="limituser",
        password="testpass"
    )

    # Create 10 alive applications
    for i in range(10):
        create_job_application(
            user=user,
            company_name=f"Company {i}",
            job_title="Backend",
            status=JobApplication.Status.APPLIED,
            applied_date="2026-01-28",
        )

    # 11th should fail
    with pytest.raises(Exception):
        create_job_application(
            user=user,
            company_name="Overflow Company",
            job_title="Backend",
            status=JobApplication.Status.APPLIED,
            applied_date="2026-01-28",
        )
from apps.applications.services import update_job_application_status


@pytest.mark.django_db
def test_update_job_application_status():
    user = User.objects.create_user(
        username="statususer",
        password="testpass"
    )

    job = create_job_application(
        user=user,
        company_name="Google",
        job_title="Backend",
        status=JobApplication.Status.APPLIED,
        applied_date="2026-01-28",
    )

    update_job_application_status(
        job_application=job,
        new_status=JobApplication.Status.INTERVIEW
    )

    job.refresh_from_db()
    assert job.status == JobApplication.Status.INTERVIEW
from apps.applications.services import delete_job_application


@pytest.mark.django_db
def test_delete_job_application():
    user = User.objects.create_user(
        username="deleteuser",
        password="testpass"
    )

    job = create_job_application(
        user=user,
        company_name="Google",
        job_title="Backend",
        status=JobApplication.Status.APPLIED,
        applied_date="2026-01-28",
    )

    delete_job_application(job_application=job)

    assert JobApplication.objects.count() == 0
