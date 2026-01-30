from rest_framework import serializers
from .models import JobApplication


class JobApplicationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = [
            "company_name",
            "job_title",
            "applied_date",
            "status",
        ]


class JobApplicationListSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = [
            "id",
            "company_name",
            "job_title",
            "status",
            "applied_date",
        ]


class JobApplicationDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = [
            "id",
            "company_name",
            "job_title",
            "status",
            "applied_date",
            "created_at",
            "updated_at",
        ]


class JobApplicationStatusUpdateSerializer(serializers.Serializer):
    status = serializers.ChoiceField(
        choices=JobApplication.Status.choices
    )
