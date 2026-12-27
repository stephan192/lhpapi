"""The Länderübergreifendes Hochwasser Portal API - Functions for Schleswig-Holstein."""

from __future__ import annotations

from datetime import datetime

from .api_utils import (
    LOGGER,
    DynamicData,
    FetchError,
    StaticData,
    convert_to_datetime,
    convert_to_float,
    convert_to_int,
    fetch_soup,
)


def parse_timestamp(parts: list[str]) -> datetime:
    """Parse timestamp with optional timezone."""
    if len(parts) >= 5:
        timezone = parts[4].strip("()")
    else:
        timezone = None
    base_time = parts[2] + parts[3]

    if timezone == "MEZ":
        return convert_to_datetime(f"{base_time}+0100", "%d.%m.%Y%H:%M%z")
    if timezone == "MESZ":
        return convert_to_datetime(f"{base_time}+0200", "%d.%m.%Y%H:%M%z")
    return convert_to_datetime(base_time, "%d.%m.%Y%H:%M")


def init_SH(ident: str) -> StaticData:  # pylint: disable=invalid-name
    """Init data for Schleswig-Holstein."""
    try:
        # Get data
        soup = fetch_soup("https://hsi-sh.de")
        search_string = "dialogheader-" + ident[3:]
        heading = soup.find("h1", id=search_string)
        if heading is not None:
            # Parse data
            heading_text = heading.getText().split()
            name = " ".join(heading_text[0 : len(heading_text) - 2])
            d_list = heading.find_next()
            for element in d_list:
                if (
                    element.name == "dd"
                    and element.attrs["class"][0] == "tooltip-content__gewaesser"
                ):
                    name += " / " + element.getText()
            paragraph = heading.find_next("p", class_="tooltip-content__link")
            link = paragraph.find_next("a")
            if link["href"][0] == ".":
                url = "https://hsi-sh.de/" + link["href"][2:]
            else:
                url = link["href"]
            return StaticData(ident=ident, name=name, url=url, init_done=True)
        LOGGER.debug(
            "No matching Schleswig-Holstein station data found during initialization"
        )
        return StaticData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Schleswig-Holstein data during initialization: %s",
            err,
        )
        return StaticData(ident=ident)
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while initializing Schleswig-Holstein data",
            exc_info=True,
        )
        return StaticData()


def update_SH(static_data: StaticData) -> DynamicData:  # pylint: disable=invalid-name
    """Update data for Schleswig-Holstein."""
    level = None
    flow = None
    stage = None
    last_update = None
    try:
        # Get data
        soup = fetch_soup("https://hsi-sh.de")
        search_string = "dialogheader-" + static_data.ident[3:]
        heading = soup.find("h1", id=search_string)
        if heading is not None:
            # Parse data
            if heading.attrs["class"][1].count("_") == 3:
                stage = convert_to_int(heading.attrs["class"][1].split("_")[-1])
                if stage is not None:
                    stage = stage - 5
                    stage = max(stage, 0)
            d_list = heading.find_next()
            for element in d_list:
                if (
                    element.name == "dd"
                    and element.attrs["class"][0] == "tooltip-content__w"
                ):
                    element_text = element.getText().split()
                    if len(element_text) >= 4 and element_text[1] == "cm":
                        level = convert_to_float(element_text[0], True)
                        last_update = parse_timestamp(element_text)
                if (
                    element.name == "dd"
                    and element.attrs["class"][0] == "tooltip-content__q"
                ):
                    element_text = element.getText().split()
                    if len(element_text) >= 2 and element_text[1] == "m3/s":
                        flow = convert_to_float(element_text[0], True)
            return DynamicData(
                level=level,
                stage=stage,
                flow=flow,
                last_update=last_update,
                data_valid=True,
            )
        LOGGER.debug("No matching Schleswig-Holstein station data found during update")
        return DynamicData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Schleswig-Holstein data during update: %s",
            err,
        )
        return DynamicData()
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while updating Schleswig-Holstein data",
            exc_info=True,
        )
        return DynamicData()
