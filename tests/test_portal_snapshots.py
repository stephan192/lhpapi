"""Deterministic parser tests using captured real portal responses."""

from datetime import UTC, date, datetime
from pathlib import Path

import pytest
from requests import Response

from lhpapi import HochwasserPortalAPI, api_utils, be_api

from .snapshot_urls import SNAPSHOT_URLS  # pylint: disable=relative-beyond-top-level

SNAPSHOT_DIR = Path(__file__).parent / "snapshots"
URL_FILES = {url: filename for filename, url in SNAPSHOT_URLS.items()}


def snapshot_bytes(url: str) -> bytes:
    """Return the complete captured response bytes for a URL."""
    return (SNAPSHOT_DIR / URL_FILES[url]).read_bytes()


def install_snapshot_get(monkeypatch) -> None:
    """Mock requests.get in api_utils for complete snapshot replay."""

    class SnapshotDate(date):
        """Fixed date used for date-dependent portal snapshots."""

        @classmethod
        def today(cls):
            return cls(2026, 12, 20)

    monkeypatch.setattr(be_api, "date", SnapshotDate)

    def snapshot_get(  # pylint: disable=unused-argument
        url: str,
        timeout: float = 10.0,
        **kwargs,
    ) -> Response:
        response = Response()
        response.status_code = 200
        response._content = snapshot_bytes(url)  # pylint: disable=protected-access
        return response

    monkeypatch.setattr(api_utils, "get", snapshot_get)


SNAPSHOT_CASES = (
    (
        "BB_6602200",
        {
            "init_done": True,
            "ident": "BB_6602200",
            "name": "Klein Bademeusel / Lausitzer Neiße",
            "url": "https://pegelportal.brandenburg.de/messstelle.php?fgid=8&pkz=6602200",
            "hint": None,
            "data_valid": True,
            "level": 82.0,
            "stage": 0,
            "flow": 23.5,
            "last_update": datetime(2026, 12, 20, 10, 15, tzinfo=UTC),
        },
    ),
    (
        "BE_5866301",
        {
            "init_done": True,
            "ident": "BE_5866301",
            "name": "Zoo / Landwehrkanal",
            "url": "https://wasserportal.berlin.de/station.php?anzeige=i&thema=ows&station=5866301",
            "hint": None,
            "data_valid": True,
            "level": 32.06,
            "stage": None,
            "flow": 2.01,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "BW_00102",
        {
            "init_done": True,
            "ident": "BW_00102",
            "name": "Rottenburg / Bronnbachquelle",
            "url": "https://www.hvz.baden-wuerttemberg.de/pegel.html?id=00102",
            "hint": None,
            "data_valid": True,
            "level": 18.0,
            "stage": 0,
            "flow": 0.24,
            "last_update": datetime(2026, 12, 20, 10, 15, tzinfo=UTC),
        },
    ),
    (
        "BY_16005701",
        {
            "init_done": True,
            "ident": "BY_16005701",
            "name": "München / Isar",
            "url": "https://www.hnd.bayern.de/pegel/isar/muenchen-16005701",
            "hint": None,
            "data_valid": True,
            "level": 90.0,
            "stage": 0,
            "flow": 21.3,
            "last_update": datetime(2026, 12, 20, 10, 15, tzinfo=UTC),
        },
    ),
    (
        "HB_4970010",
        {
            "init_done": True,
            "ident": "HB_4970010",
            "name": "Elsfleth / Weser",
            "url": (
                "https://pegelonline.wsv.de/webservices/zeitreihe/"
                "visualisierung?pegeluuid="
                "eba772d4-509e-4fe7-ba51-d9a29b190432"
            ),
            "hint": None,
            "data_valid": True,
            "level": 663.0,
            "stage": 0,
            "flow": None,
            "last_update": datetime(2026, 12, 20, 10, 18, tzinfo=UTC),
        },
    ),
    (
        "HE_42881552",
        {
            "init_done": True,
            "ident": "HE_42881552",
            "name": "Treysa / Schwalm",
            "url": (
                "https://www.hlnug.de/static/pegel/wiskiweb3/webpublic/"
                "#/overview/Wasserstand/station/43195/Treysa/Wasserstand"
            ),
            "hint": None,
            "data_valid": True,
            "level": 78.0,
            "stage": 0,
            "flow": 2.33,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "HH_99023",
        {
            "init_done": True,
            "ident": "HH_99023",
            "name": "Teetzparkweg / Susebek",
            "url": "https://www.wabiha.de/grafik-99023.html",
            "hint": None,
            "data_valid": True,
            "level": 730.0,
            "stage": 0,
            "flow": None,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "MV_04443.1",
        {
            "init_done": True,
            "ident": "MV_04443.1",
            "name": "Dobbin / Nebel",
            "url": "https://pegelportal-mv.de/04443.1.html",
            "hint": None,
            "data_valid": True,
            "level": 61.0,
            "stage": 0,
            "flow": 0.358,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "NI_4885154",
        {
            "init_done": True,
            "ident": "NI_4885154",
            "name": "Poppenburg / Leine",
            "url": "https://www.pegelonline.nlwkn.niedersachsen.de/Pegel/Karte/Binnenpegel/ID/486",
            "hint": None,
            "data_valid": True,
            "level": 144.0,
            "stage": 0,
            "flow": None,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "NW_4433000000100",
        {
            "init_done": True,
            "ident": "NW_4433000000100",
            "name": "Westheim / Diemel",
            "url": (
                "https://hochwasserportal.nrw/lanuv/webpublic/index.html"
                "#/overview/Wasserstand/station/28770/Westheim"
            ),
            "hint": None,
            "data_valid": True,
            "level": 55.6,
            "stage": 0,
            "flow": None,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "RP_26900400",
        {
            "init_done": True,
            "ident": "RP_26900400",
            "name": "Cochem / Mosel",
            "url": "https://www.hochwasser.rlp.de/flussgebiet/mosel/cochem",
            "hint": None,
            "data_valid": True,
            "level": 243.0,
            "stage": 0,
            "flow": 191.0,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "SH_114038",
        {
            "init_done": True,
            "ident": "SH_114038",
            "name": "Jägerkrug / Arlau",
            "url": "https://hsi-sh.de/pegel/pegel.html?mstnr=114038",
            "hint": None,
            "data_valid": True,
            "level": 537.0,
            "stage": 0,
            "flow": 2.13,
            "last_update": datetime(2026, 12, 20, 10, 0, tzinfo=UTC),
        },
    ),
    (
        "SL_1014120",
        {
            "init_done": True,
            "ident": "SL_1014120",
            "name": "Urweiler / Todbach",
            "url": (
                "https://hmz.saarland.de/FewsWebServices/rest/fewspiservice/"
                "v1/locations/tooltip?locationId=P.LUA.1014120&filterId=P.INTERN"
            ),
            "hint": None,
            "data_valid": True,
            "level": 18.0,
            "stage": 0,
            "flow": None,
            "last_update": datetime(2026, 12, 20, 10, 15, tzinfo=UTC),
        },
    ),
    (
        "SN_550810",
        {
            "init_done": True,
            "ident": "SN_550810",
            "name": "Elbersdorf / Wesenitz",
            "url": (
                "https://www.umwelt.sachsen.de/umwelt/infosysteme/hwims/"
                "portal/web/wasserstand-pegel-550810"
            ),
            "hint": None,
            "data_valid": True,
            "level": 44.0,
            "stage": 0,
            "flow": 1.56,
            "last_update": datetime(2026, 12, 20, 10, 15, tzinfo=UTC),
        },
    ),
    (
        "ST_591070",
        {
            "init_done": True,
            "ident": "ST_591070",
            "name": "Wolmirstedt / Ohre",
            "url": "https://hvz.lsaurl.de/#591070",
            "hint": None,
            "data_valid": True,
            "level": 138.0,
            "stage": 0,
            "flow": 4.13,
            "last_update": datetime(2026, 12, 20, 9, 30, tzinfo=UTC),
        },
    ),
    (
        "TH_57430.0",
        {
            "init_done": True,
            "ident": "TH_57430.0",
            "name": "Gehlberg / Wilde Gera",
            "url": "https://hnz.thueringen.de/hw-portal/pegel/574300_stamm.html",
            "hint": None,
            "data_valid": True,
            "level": 37.0,
            "stage": 0,
            "flow": 0.56,
            "last_update": datetime(2026, 12, 20, 9, 45, tzinfo=UTC),
        },
    ),
)


@pytest.mark.parametrize(
    ("ident", "expected"),
    SNAPSHOT_CASES,
)
def test_portal_snapshot(
    monkeypatch,
    ident,
    expected,
):
    """Parse every provider using a complete real portal response."""
    install_snapshot_get(monkeypatch)

    api = HochwasserPortalAPI(ident)

    assert api.init_done == expected["init_done"]
    assert api.ident == expected["ident"]
    assert api.name == expected["name"]
    assert api.url == expected["url"]
    assert api.hint == expected["hint"]
    assert api.data_valid == expected["data_valid"]
    assert api.level == expected["level"]
    assert api.stage == expected["stage"]
    assert api.flow == expected["flow"]
    assert api.last_update == expected["last_update"]
