import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


@pytest.mark.django_db
def test_applications_api_requires_auth():
    client = APIClient()
    response = client.get("/api/v1/applications/")
    assert response.status_code == 401


@pytest.mark.django_db
def test_applications_api_list_paginated():
    user = User.objects.create_user(
        username="apiuser",
        password="testpass"
    )

    client = APIClient()
    client.force_authenticate(user=user)

    response = client.get("/api/v1/applications/")

    assert response.status_code == 200
    assert "count" in response.data
    assert "results" in response.data
