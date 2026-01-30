from django.db.models import Count
from django.db.models import Count, F

from apps.applications.models import JobApplication


ALIVE_STATUSES = [
    JobApplication.Status.APPLIED,
    JobApplication.Status.INTERVIEW,
    JobApplication.Status.OFFER,
]


def status_summary():
    return (
        JobApplication.objects
        .values("status")
        .annotate(count=Count("id"))
    )


def active_vs_closed_summary():
    active_count = JobApplication.objects.filter(
        status__in=ALIVE_STATUSES
    ).count()

    closed_count = JobApplication.objects.exclude(
        status__in=ALIVE_STATUSES
    ).count()

    return {
        "active": active_count,
        "closed": closed_count,
    }


def applications_per_day():
    return (
        JobApplication.objects
        .values(day=F("applied_date"))
        .annotate(count=Count("id"))
        .order_by("day")
    )
   