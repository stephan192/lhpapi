"""The Länderübergreifendes Hochwasser Portal API - Functions for Thüringen."""

from __future__ import annotations

from .api_utils import (
    LOGGER,
    DynamicData,
    FetchError,
    StaticData,
    convert_to_datetime,
    convert_to_float,
    fetch_soup,
)


def init_TH(ident: str) -> StaticData:  # pylint: disable=invalid-name
    """Init data for Thüringen."""
    try:
        # Get data
        soup = fetch_soup("https://hnz.thueringen.de/hw-portal/thueringen.html")
        table = soup.find_all("table", id="pegelTabelle")[0]
        tbody = table.find_all("tbody")[0]
        trs = tbody.find_all("tr")
        # Parse data
        for row in trs:
            tds = row.find_all("td")
            if len(tds) > 3:
                if tds[1].getText().strip() != ident[3:]:
                    continue
                links = tds[1].find_all("a")
                url = "https://hnz.thueringen.de" + links[0]["href"]
                name = tds[2].getText().strip() + " / " + tds[3].getText().strip()
                return StaticData(ident=ident, name=name, url=url, init_done=True)
        LOGGER.debug("No matching Thüringen station data found during initialization")
        return StaticData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Thüringen data during initialization: %s",
            err,
        )
        return StaticData(ident=ident)
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while initializing Thüringen data",
            exc_info=True,
        )
        return StaticData()


def update_TH(static_data: StaticData) -> DynamicData:  # pylint: disable=invalid-name
    """Update data for Thüringen."""
    level = None
    stage = None
    flow = None
    try:
        # Get data
        soup = fetch_soup("https://hnz.thueringen.de/hw-portal/thueringen.html")
        table = soup.find_all("table", id="pegelTabelle")[0]
        tbody = table.find_all("tbody")[0]
        trs = tbody.find_all("tr")
        # Parse data
        for row in trs:
            tds = row.find_all("td")
            if len(tds) > 11:
                if tds[1].getText().strip() != static_data.ident[3:]:
                    continue
                if str(tds[7]).find("Hochwassermeldepegel") != -1:
                    if "w3-purple" in row["class"]:
                        stage = 4
                    elif "w3-red" in row["class"]:
                        stage = 3
                    elif "w3-orange" in row["class"]:
                        stage = 2
                    elif "w3-yellow" in row["class"]:
                        stage = 1
                    else:
                        stage = 0
                else:
                    stage = None
                last_update = convert_to_datetime(
                    tds[8].getText().strip(), "%d.%m.%Y %H:%M"
                )
                level = convert_to_float(tds[9].getText().strip(), True)
                flow = convert_to_float(tds[11].getText().strip(), True)
                return DynamicData(
                    level=level,
                    stage=stage,
                    flow=flow,
                    last_update=last_update,
                    data_valid=True,
                )
        LOGGER.debug("No matching Thüringen station data found during update")
        return DynamicData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Thüringen data during update: %s",
            err,
        )
        return DynamicData()
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while updating Thüringen data",
            exc_info=True,
        )
        return DynamicData()
