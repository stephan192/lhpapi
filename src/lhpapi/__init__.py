"""The Länderübergreifendes Hochwasser Portal API."""

from __future__ import annotations

from datetime import datetime

from .api_providers import init_lhp_data, update_lhp_data
from .api_utils import LOGGER, DynamicData, FetchError, StaticData, fetch_json

__all__ = ["HochwasserPortalAPI", "get_all_stations"]


def get_all_stations() -> dict[str, str] | None:
    """Return all available stations, or None if they cannot be fetched."""
    try:
        stations = fetch_json(
            "https://raw.githubusercontent.com/stephan192/lhpapi/refs/heads/master/docs/pegel.json"
        )
    except FetchError as err:
        LOGGER.debug("Error occurred while fetching the station list: %s", err)
        return None
    return stations if isinstance(stations, dict) else None


class HochwasserPortalAPI:
    """API to retrieve the data."""

    def __init__(self, ident: str, perform_initial_update: bool = True) -> None:
        """Initialize the API."""
        self.static_data = init_lhp_data(ident)
        if self.init_done and perform_initial_update:
            self.dynamic_data = update_lhp_data(self.static_data)
        else:
            self.dynamic_data = DynamicData()

    def update(self):
        """Update data."""
        if not self.static_data.init_done:
            self.static_data = init_lhp_data(self.static_data.ident)
        if self.static_data.init_done:
            self.dynamic_data = update_lhp_data(self.static_data)

    def __repr__(self) -> str:
        """Return representation."""
        data_dict = {
            "static_data": vars(self.static_data),
            "dynamic_data": vars(self.dynamic_data),
        }
        return str(data_dict)

    @property
    def init_done(self) -> bool:
        """Return init done flag."""
        return self.static_data.init_done

    @property
    def ident(self) -> None | str:
        """Return ident."""
        return self.static_data.ident

    @property
    def name(self) -> None | str:
        """Return name."""
        return self.static_data.name

    @property
    def url(self) -> None | str:
        """Return url."""
        return self.static_data.url

    @property
    def hint(self) -> None | str:
        """Return hint."""
        return self.static_data.hint

    @property
    def data_valid(self) -> bool:
        """Return data valid flag."""
        return self.dynamic_data.data_valid

    @property
    def level(self) -> None | float:
        """Return level."""
        return self.dynamic_data.level

    @property
    def stage(self) -> None | int:
        """Return stage."""
        return self.dynamic_data.stage

    @property
    def flow(self) -> None | float:
        """Return flow."""
        return self.dynamic_data.flow

    @property
    def last_update(self) -> None | datetime:
        """Return last_update."""
        return self.dynamic_data.last_update
