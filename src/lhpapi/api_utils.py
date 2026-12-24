"""The Länderübergreifendes Hochwasser Portal API - Utility functions."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import UTC, datetime
from json import JSONDecodeError
from typing import Any
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
from requests import get
from requests.exceptions import RequestException

LOGGER = logging.getLogger(__package__)


class FetchError(Exception):
    """Exception that includes structured details about a fetch failure."""

    def __init__(
        self,
        error: Exception,
        *,
        url: str | None = None,
    ) -> None:
        self.error = error
        self.url = url

        response = getattr(error, "response", None)
        self.status_code = getattr(response, "status_code", None)
        self.reason = getattr(response, "reason", None)
        self.error_type = type(error).__name__

        if url is not None:
            details = []
            if self.status_code is not None:
                http_detail = f"HTTP {self.status_code}"
                if self.reason:
                    http_detail += f" {self.reason}"
                details.append(http_detail)
            if self.error_type not in (None, "", "Exception"):
                details.append(self.error_type)

            detail_text = f" [{'; '.join(details)}]" if details else ""
            message = f"Failed to fetch {url}{detail_text}: {error}"
        else:
            message = str(error)
        super().__init__(message)


@dataclass
class StaticData:
    """Class containing the static data."""

    init_done: bool = False
    ident: str | None = None
    name: str | None = None
    internal_url: str | None = None
    url: str | None = None
    hint: str | None = None
    stage_levels: list[float] | None = None


@dataclass
class DynamicData:
    """Class containing the dynamic data."""

    data_valid: bool = False
    level: float | None = None
    stage: int | None = None
    flow: float | None = None
    last_update: datetime | None = None


def fetch_json(url: str, timeout: float = 10.0) -> Any:
    """Fetch data via json."""
    try:
        response = get(url=url, timeout=timeout)
        response.raise_for_status()
        json_data = response.json()
        return json_data
    except (RequestException, JSONDecodeError) as err:
        raise FetchError(err, url=url) from err


def fetch_text(url: str, timeout: float = 10.0, forced_encoding: str = None) -> str:
    """Fetch data via text."""
    try:
        response = get(url=url, timeout=timeout)
        if forced_encoding is not None:
            response.encoding = forced_encoding
        else:
            # Override encoding by real educated guess (required for e.g. BW)
            response.encoding = response.apparent_encoding
        response.raise_for_status()
        return response.text
    except RequestException as err:
        raise FetchError(err, url=url) from err


def fetch_soup(
    url: str, timeout: float = 10.0, forced_encoding: str = None
) -> BeautifulSoup:
    """Fetch data via soup."""
    text = fetch_text(url=url, timeout=timeout, forced_encoding=forced_encoding)
    soup = BeautifulSoup(text, "lxml")
    return soup


def calc_stage(level: float, stage_levels: list[float]) -> int:
    """Calc stage from level and stage levels."""
    if (level is None) or all(sl is None for sl in stage_levels):
        return None
    if (stage_levels[3] is not None) and (level > stage_levels[3]):
        return 4
    if (stage_levels[2] is not None) and (level > stage_levels[2]):
        return 3
    if (stage_levels[1] is not None) and (level > stage_levels[1]):
        return 2
    if (stage_levels[0] is not None) and (level > stage_levels[0]):
        return 1
    return 0


def convert_to_int(value: str) -> int:
    """Convert value to int."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def convert_to_float(value: str, _replace: bool = False) -> float:
    """Convert value to float."""
    if _replace:
        value = value.replace(",", ".")
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def convert_to_datetime(value: str, _format: str) -> datetime:
    """Convert value to datetime."""
    try:
        if _format == "iso":
            dt = datetime.fromisoformat(value)
        else:
            dt = datetime.strptime(value, _format)
        # Set timezone if not yet set
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=ZoneInfo("Europe/Berlin"))
        # Convert datetime to UTC
        dt_utc = dt.astimezone(UTC)
        return dt_utc
    except (TypeError, ValueError):
        return None
