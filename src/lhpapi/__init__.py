"""The Länderübergreifendes Hochwasser Portal API."""

from __future__ import annotations

from datetime import datetime
from types import FunctionType
from typing import Final

from .api_utils import DynamicData, StaticData, fetch_json
from .bb_api import init_BB, update_BB
from .be_api import init_BE, update_BE
from .bw_api import init_BW, update_BW
from .by_api import init_BY, update_BY
from .hb_api import init_HB, update_HB
from .he_api import init_HE, update_HE
from .hh_api import init_HH, update_HH
from .mv_api import init_MV, update_MV
from .ni_api import init_NI, update_NI
from .nw_api import init_NW, update_NW
from .rp_api import init_RP, update_RP
from .sh_api import init_SH, update_SH
from .sl_api import init_SL, update_SL
from .sn_api import init_SN, update_SN
from .st_api import init_ST, update_ST
from .th_api import init_TH, update_TH

FUNCTION_DICT: Final[dict[str, dict[str, FunctionType]]] = {
    "BB": {"init": init_BB, "update": update_BB},
    "BE": {"init": init_BE, "update": update_BE},
    "BW": {"init": init_BW, "update": update_BW},
    "BY": {"init": init_BY, "update": update_BY},
    "HB": {"init": init_HB, "update": update_HB},
    "HE": {"init": init_HE, "update": update_HE},
    "HH": {"init": init_HH, "update": update_HH},
    "MV": {"init": init_MV, "update": update_MV},
    "NI": {"init": init_NI, "update": update_NI},
    "NW": {"init": init_NW, "update": update_NW},
    "RP": {"init": init_RP, "update": update_RP},
    "SH": {"init": init_SH, "update": update_SH},
    "SL": {"init": init_SL, "update": update_SL},
    "SN": {"init": init_SN, "update": update_SN},
    "ST": {"init": init_ST, "update": update_ST},
    "TH": {"init": init_TH, "update": update_TH},
}


def init_lhp_data(ident: str) -> StaticData:
    """Init LHP API data."""
    if len(ident) > 3:
        prefix = ident[:2]
        if prefix in FUNCTION_DICT:
            return FUNCTION_DICT[prefix]["init"](ident)
    return StaticData()


def update_lhp_data(static_data: StaticData) -> DynamicData:
    """Update data."""
    if len(static_data.ident) > 3:
        prefix = static_data.ident[:2]
        if prefix in FUNCTION_DICT:
            return FUNCTION_DICT[prefix]["update"](static_data)
    return DynamicData()


def get_all_stations() -> dict[str, str]:
    """Return all available stations."""
    return fetch_json(
        "https://raw.githubusercontent.com/stephan192/lhpapi/refs/heads/master/docs/pegel.json"
    )


class HochwasserPortalAPI:
    """API to retrieve the data."""

    def __init__(self, ident: str) -> None:
        """Initialize the API."""
        if isinstance(ident, str):
            self.static_data = init_lhp_data(ident)
        else:
            self.static_data = StaticData()
        if self.init_done:
            self.dynamic_data = update_lhp_data(self.static_data)
        else:
            self.dynamic_data = DynamicData()

    def update(self):
        """Update data."""
        if not self.static_data.init_done and isinstance(self.static_data.ident, str):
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
