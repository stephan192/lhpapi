"""Internal provider registry and dispatch functions."""

from __future__ import annotations

from types import FunctionType
from typing import Final

from .api_utils import LOGGER, DynamicData, StaticData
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


def init_lhp_data(ident: str | None) -> StaticData:
    """Initialize data using the matching provider."""
    if not isinstance(ident, str) or len(ident) <= 3:
        LOGGER.debug("Invalid station identifier %r during initialization", ident)
        return StaticData()

    prefix = ident[:2]
    provider = FUNCTION_DICT.get(prefix)
    if provider is not None:
        return provider["init"](ident)

    LOGGER.debug(
        "Unsupported station identifier prefix %s during initialization",
        prefix,
    )
    return StaticData()


def update_lhp_data(static_data: StaticData) -> DynamicData:
    """Update data using the matching provider."""
    if not isinstance(static_data.ident, str) or len(static_data.ident) <= 3:
        LOGGER.debug("Invalid station identifier %r during update", static_data.ident)
        return DynamicData()

    prefix = static_data.ident[:2]
    provider = FUNCTION_DICT.get(prefix)
    if provider is not None:
        return provider["update"](static_data)

    LOGGER.debug(
        "Unsupported station identifier prefix %s during update",
        prefix,
    )
    return DynamicData()
