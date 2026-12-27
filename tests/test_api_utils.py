"""Tests for API utility functions."""

import pytest
from requests import HTTPError, Response

from lhpapi.api_utils import FetchError, fetch_json


def test_fetch_error_contains_structured_http_details(monkeypatch):
    """Fetch failures should expose the URL, status code and underlying error."""
    response = Response()
    response.status_code = 503
    response.reason = "Service Unavailable"

    http_error = HTTPError("503 Server Error", response=response)

    def fail_get(**kwargs):
        raise http_error

    monkeypatch.setattr("lhpapi.api_utils.get", fail_get)

    with pytest.raises(FetchError) as exc_info:
        fetch_json("https://example.org/stations")

    error = exc_info.value
    assert error.url == "https://example.org/stations"
    assert error.error is http_error
    assert error.status_code == 503
    assert error.reason == "Service Unavailable"
    assert error.error_type == "HTTPError"
    assert str(error) == (
        "Failed to fetch https://example.org/stations "
        "[HTTP 503 Service Unavailable; HTTPError]: 503 Server Error"
    )
