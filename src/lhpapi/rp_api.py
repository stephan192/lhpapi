"""The Länderübergreifendes Hochwasser Portal API - Functions for Rheinland-Pfalz."""

from __future__ import annotations

from .api_utils import (
    LOGGER,
    DynamicData,
    FetchError,
    StaticData,
    calc_stage,
    convert_to_datetime,
    convert_to_float,
    fetch_json,
)


def init_RP(ident: str) -> StaticData:  # pylint: disable=invalid-name
    """Init data for Rheinland-Pfalz."""
    try:
        # Get data
        data = fetch_json("https://hochwasser.rlp.de/api/v1/config")
        measurementsites = data["measurementsite"]
        rivers = data["rivers"]
        riverareas = data["riverareas"]
        thresholds = data["legends"]["thresholds"]
        # Parse data
        for key in measurementsites:
            site = measurementsites[key]
            if site["number"] == ident[3:]:
                url = "https://www.hochwasser.rlp.de/"
                if site["type"] == "default":
                    name = site["name"] + " / " + rivers[site["rivers"][0]]["name"]
                    url = url + "flussgebiet/"
                elif site["type"] == "municipal":
                    if site["riverMunicipalName"] is not None:
                        name = site["name"] + " / " + site["riverMunicipalName"]
                    else:
                        name = site["name"]
                else:
                    continue
                url = (
                    url
                    + riverareas[str(site["riverAreas"][0])]["slug"]
                    + "/"
                    + site["slug"]
                )
                try:
                    stage_levels = [None] * 4
                    stage_levels[0] = convert_to_float(thresholds[key]["W"]["22"])
                    stage_levels[1] = convert_to_float(thresholds[key]["W"]["21"])
                    stage_levels[2] = convert_to_float(thresholds[key]["W"]["20"])
                    stage_levels[3] = convert_to_float(thresholds[key]["W"]["19"])
                except (IndexError, KeyError):
                    stage_levels = [None] * 4
                return StaticData(
                    ident=ident,
                    name=name,
                    url=url,
                    stage_levels=stage_levels,
                    init_done=True,
                )
        LOGGER.debug(
            "No matching Rheinland-Pfalz station data found during initialization"
        )
        return StaticData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Rheinland-Pfalz data during initialization: %s",
            err,
        )
        return StaticData(ident=ident)
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while initializing Rheinland-Pfalz data",
            exc_info=True,
        )
        return StaticData()


def update_RP(static_data: StaticData) -> DynamicData:  # pylint: disable=invalid-name
    """Update data for Rheinland-Pfalz."""
    try:
        # Get data
        data = fetch_json(
            "https://hochwasser.rlp.de/api/v1/measurement-site/" + static_data.ident[3:]
        )
        # Parse data
        last_update_str = None
        try:
            level = convert_to_float(data["W"]["yLast"])
            stage = calc_stage(level, static_data.stage_levels)
            last_update_str = data["W"]["xLast"][:-1] + "+00:00"
        except (IndexError, KeyError):
            level = None
            stage = None
        try:
            flow = convert_to_float(data["Q"]["yLast"])
            if last_update_str is None:
                last_update_str = data["Q"]["xLast"][:-1] + "+00:00"
        except (IndexError, KeyError):
            flow = None
        if last_update_str is not None:
            last_update = convert_to_datetime(last_update_str, "iso")
        else:
            last_update = None
        if last_update is not None:
            return DynamicData(
                level=level,
                stage=stage,
                flow=flow,
                last_update=last_update,
                data_valid=True,
            )
        LOGGER.debug("No matching Rheinland-Pfalz station data found during update")
        return DynamicData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Rheinland-Pfalz data during update: %s",
            err,
        )
        return DynamicData()
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while updating Rheinland-Pfalz data",
            exc_info=True,
        )
        return DynamicData()
