from rest_framework.views import APIView
from rest_framework.response import Response

from .services import (
    status_summary,
    active_vs_closed_summary,
    applications_per_day,
)


class StatusSummaryView(APIView):
    def get(self, request):
        data = status_summary()
        return Response(data)


class ActiveClosedSummaryView(APIView):
    def get(self, request):
        data = active_vs_closed_summary()
        return Response(data)


class ApplicationsPerDayView(APIView):
    def get(self, request):
        data = applications_per_day()
        return Response(data)
