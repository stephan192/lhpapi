"""Tests for Hessen API."""

import pytest

import lhpapi.he_api
from lhpapi.api_utils import DynamicData, FetchError, StaticData
from lhpapi.he_api import update_HE


@pytest.mark.parametrize(
    ("failed_urls", "expected_log_count"),
    [
        ({"W/week.json", "Q/week.json"}, 1),
        ({"W/week.json"}, 0),
        ({"Q/week.json"}, 0),
    ],
)
def test_hessen_update_fetch_error_logging(
    monkeypatch, caplog, failed_urls, expected_log_count
):
    """Only a combined Hessen W/Q fetch failure should be logged."""
    requested_urls = []

    def fetch_result(url):
        requested_urls.append(url)
        if any(failed_url in url for failed_url in failed_urls):
            raise FetchError(Exception("provider unavailable"))
        return []

    monkeypatch.setattr(lhpapi.he_api, "fetch_json", fetch_result)

    with caplog.at_level("DEBUG", logger="lhpapi"):
        dynamic_data = update_HE(StaticData(internal_url="https://example.org/station"))

    messages = [
        record
        for record in caplog.records
        if record.getMessage().startswith(
            "Error occurred while fetching Hessen data during update:"
        )
    ]
    assert len(requested_urls) == 2
    assert len(messages) == expected_log_count
    assert dynamic_data == DynamicData()
