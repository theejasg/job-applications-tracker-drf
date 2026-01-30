from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.pagination import PageNumberPagination

from .models import JobApplication
from .serializers import (
    JobApplicationCreateSerializer,
    JobApplicationListSerializer,
    JobApplicationDetailSerializer,
    JobApplicationStatusUpdateSerializer,
)
from .services import (
    create_job_application,
    update_job_application_status,
    delete_job_application,
)
from core.permissions import IsOwnerOrAdmin
class JobApplicationListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    from rest_framework.pagination import PageNumberPagination

    def get(self, request):
        applications = JobApplication.objects.filter(user=request.user)

        paginator = PageNumberPagination()
        page = paginator.paginate_queryset(applications, request)

        serializer = JobApplicationListSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)


    def post(self, request):
        serializer = JobApplicationCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        job = create_job_application(
              user=request.user,
              **serializer.validated_data
)


        return Response(
            JobApplicationDetailSerializer(job).data,
            status=status.HTTP_201_CREATED,
        )
class JobApplicationDetailView(APIView):
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def get_object(self, pk):
        job = get_object_or_404(JobApplication, pk=pk)
        self.check_object_permissions(self.request, job)
        return job

    def get(self, request, pk):
        job = self.get_object(pk)
        serializer = JobApplicationDetailSerializer(job)
        return Response(serializer.data)

    def delete(self, request, pk):
        job = self.get_object(pk)
        delete_job_application(job_application=job)
        return Response(status=status.HTTP_204_NO_CONTENT)
class JobApplicationStatusUpdateView(APIView):
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def patch(self, request, pk):
        job = get_object_or_404(JobApplication, pk=pk)
        self.check_object_permissions(request, job)

        serializer = JobApplicationStatusUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        update_job_application_status(
            job_application=job,
            new_status=serializer.validated_data["status"],
        )

        return Response(
            JobApplicationDetailSerializer(job).data,
            status=status.HTTP_200_OK,
        )
