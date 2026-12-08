"""Tests for the process liveness endpoint."""

from django.test import override_settings


def test_health_endpoint_returns_ok(client):
    response = client.get("/health/")

    assert response.status_code == 200
    assert response.content == b"ok"
    assert response["Content-Type"].startswith("text/plain")


def test_health_endpoint_is_http_reachable_without_database(
    client, django_assert_num_queries
):
    """The container probe must remain HTTP-accessible and database-free."""
    with override_settings(
        SECURE_SSL_REDIRECT=True,
        SECURE_REDIRECT_EXEMPT=[r"^health/$"],
        ALLOWED_HOSTS=["localhost"],
    ):
        with django_assert_num_queries(0):
            response = client.get("/health/", HTTP_HOST="localhost")

    assert response.status_code == 200
    assert response.content == b"ok"
