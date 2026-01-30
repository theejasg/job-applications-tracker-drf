from django.db import transaction
from django.core.exceptions import ValidationError

from .models import JobApplication


ALIVE_STATUSES = {
    JobApplication.Status.APPLIED,
    JobApplication.Status.INTERVIEW,
    JobApplication.Status.OFFER,
}


def get_alive_applications_count(user):
    return JobApplication.objects.filter(
        user=user,
        status__in=ALIVE_STATUSES,
    ).count()


@transaction.atomic
def create_job_application(
    *,
    user,
    company_name,
    job_title,
    applied_date,
    status=JobApplication.Status.APPLIED,
):
    alive_count = get_alive_applications_count(user)

    if alive_count >= 10:
        raise ValidationError(
            "You can only have up to 10 active job applications."
        )

    return JobApplication.objects.create(
        user=user,
        company_name=company_name,
        job_title=job_title,
        applied_date=applied_date,
        status=status,
    )


@transaction.atomic
def update_job_application_status(
    *,
    job_application,
    new_status,
):
    job_application.status = new_status
    job_application.save(update_fields=["status", "updated_at"])
    return job_application


@transaction.atomic
def admin_override_status(
    *,
    job_application,
    new_status,
):
    # Admin override — bypasses alive limit
    job_application.status = new_status
    job_application.save(update_fields=["status", "updated_at"])
    return job_application
@transaction.atomic
def delete_job_application(*, job_application):
    job_application.delete()