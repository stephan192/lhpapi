"""Tests for initialization and update state handling."""

from datetime import UTC, datetime

import pytest

import lhpapi
from lhpapi.api_utils import DynamicData, FetchError, StaticData


@pytest.mark.parametrize(
    ("ident", "expected_log_message"),
    [
        ("X", "Invalid station identifier 'X' during initialization"),
        (
            "XX_invalid",
            "Unsupported station identifier prefix XX during initialization",
        ),
        (
            "BY_invalid",
            "No matching Bayern station data found during initialization",
        ),
        (None, "Invalid station identifier None during initialization"),
    ],
)
def test_invalid_identifiers_create_inactive_api(
    monkeypatch, caplog, ident, expected_log_message
):
    """Invalid identifiers should produce an API with inactive initialization."""
    monkeypatch.setattr(
        lhpapi,
        "update_lhp_data",
        lambda static_data: pytest.fail("update must not run for invalid identifiers"),
    )

    with caplog.at_level("DEBUG", logger="lhpapi"):
        api = lhpapi.HochwasserPortalAPI(ident)

    assert api.static_data == StaticData()
    assert api.dynamic_data == DynamicData()
    assert any(record.getMessage() == expected_log_message for record in caplog.records)


@pytest.mark.parametrize(
    ("ident", "expected_log_message"),
    [
        ("X", "Invalid station identifier 'X' during update"),
        (
            "XX_invalid",
            "Unsupported station identifier prefix XX during update",
        ),
        (
            "BY_invalid",
            "No matching Bayern station data found during update",
        ),
        (None, "Invalid station identifier None during update"),
    ],
)
def test_invalid_identifiers_create_inactive_update(
    caplog, ident, expected_log_message
):
    """Invalid identifiers should produce inactive update data and debug logging."""
    with caplog.at_level("DEBUG", logger="lhpapi"):
        dynamic_data = lhpapi.update_lhp_data(StaticData(ident=ident))

    assert dynamic_data == DynamicData()
    assert any(record.getMessage() == expected_log_message for record in caplog.records)


def test_network_error_during_init_is_retried_by_update(monkeypatch):
    """A temporary fetch error should leave the identifier available for retry."""
    ident = "BY_16005701"
    init_calls = []

    def init_lhp_data(provided_ident):
        init_calls.append(provided_ident)
        if len(init_calls) == 1:
            return StaticData(ident=provided_ident)
        return StaticData(
            ident=provided_ident,
            name="München / Isar",
            url="https://example.org/isar",
            init_done=True,
        )

    monkeypatch.setattr(lhpapi, "init_lhp_data", init_lhp_data)
    monkeypatch.setattr(
        lhpapi,
        "update_lhp_data",
        lambda static_data: DynamicData(
            level=123.0,
            stage=1,
            flow=45.6,
            last_update=datetime(2026, 12, 20, 8, 0, tzinfo=UTC),
            data_valid=True,
        ),
    )

    api = lhpapi.HochwasserPortalAPI(ident)

    assert api.init_done is False
    assert api.data_valid is False
    assert api.ident == ident
    assert api.name is None
    assert api.url is None
    assert api.hint is None
    assert api.level is None
    assert api.stage is None
    assert api.flow is None
    assert api.last_update is None

    api.update()

    assert init_calls == [ident, ident]
    assert api.init_done is True
    assert api.data_valid is True
    assert api.ident == ident
    assert api.name == "München / Isar"
    assert api.url == "https://example.org/isar"
    assert api.hint is None
    assert api.level == 123.0
    assert api.stage == 1
    assert api.flow == 45.6
    assert api.last_update == datetime(2026, 12, 20, 8, 0, tzinfo=UTC)


def test_failed_update_marks_dynamic_data_invalid(monkeypatch):
    """A failed dynamic update should clear stale values and set data_valid False."""
    ident = "BY_16005701"

    monkeypatch.setattr(
        lhpapi,
        "init_lhp_data",
        lambda provided_ident: StaticData(
            ident=provided_ident,
            name="München / Isar",
            init_done=True,
        ),
    )
    monkeypatch.setattr(lhpapi, "update_lhp_data", lambda static_data: DynamicData())

    api = lhpapi.HochwasserPortalAPI(ident)

    assert api.init_done is True
    assert api.ident == ident
    assert api.name == "München / Isar"
    assert api.url is None
    assert api.hint is None
    assert api.data_valid is False
    assert api.level is None
    assert api.stage is None
    assert api.flow is None
    assert api.last_update is None


def test_initial_update_can_be_disabled(monkeypatch):
    """The initial dynamic update can be disabled explicitly."""
    ident = "BY_16005701"
    static_data = StaticData(
        ident=ident,
        name="München / Isar",
        init_done=True,
    )

    monkeypatch.setattr(lhpapi, "init_lhp_data", lambda provided_ident: static_data)
    monkeypatch.setattr(
        lhpapi,
        "update_lhp_data",
        lambda static_data: pytest.fail("initial update must not run"),
    )

    api = lhpapi.HochwasserPortalAPI(ident, perform_initial_update=False)

    assert api.init_done is True
    assert api.dynamic_data == DynamicData()


@pytest.mark.parametrize(
    ("fetch_result", "expected"),
    [
        (
            {
                "BY_16005701": "München / Isar",
                "RP_25900700": "Koblenz / Rhein",
            },
            {
                "BY_16005701": "München / Isar",
                "RP_25900700": "Koblenz / Rhein",
            },
        ),
        ("invalid content", None),
    ],
)
def test_get_all_stations_validates_response(monkeypatch, fetch_result, expected):
    """get_all_stations should return only dictionaries and otherwise None."""
    monkeypatch.setattr(lhpapi, "fetch_json", lambda url: fetch_result)

    assert lhpapi.get_all_stations() == expected


def test_get_all_stations_returns_none_on_fetch_error(monkeypatch, caplog):
    """A station-list fetch failure should be logged and return None."""

    def fail_fetch(url):
        raise FetchError(Exception("station list unavailable"), url=url)

    monkeypatch.setattr(lhpapi, "fetch_json", fail_fetch)

    with caplog.at_level("DEBUG", logger="lhpapi"):
        result = lhpapi.get_all_stations()

    assert result is None
    assert any(
        record.getMessage().startswith(
            "Error occurred while fetching the station list:"
        )
        for record in caplog.records
    )
