"""The Länderübergreifendes Hochwasser Portal API - Functions for Brandenburg."""

from __future__ import annotations

import re
from html import unescape

from .api_utils import (
    LOGGER,
    DynamicData,
    FetchError,
    StaticData,
    convert_to_datetime,
    convert_to_float,
    convert_to_int,
    fetch_text,
)


def fix_bb_encoding(string_in: str) -> str:
    """Fix utf-8 encoding for BB."""
    escape_pattern = re.compile(r"\\u([0-9a-fA-F]{4})")
    string_out = ""
    position = 0

    while position < len(string_in):
        match = escape_pattern.match(string_in, position)
        if match is None:
            string_out += string_in[position]
            position += 1
            continue

        codepoint = int(match.group(1), 16)
        if 0xD800 <= codepoint <= 0xDBFF:
            next_match = escape_pattern.match(string_in, match.end())
            if next_match is not None:
                low_codepoint = int(next_match.group(1), 16)
                if 0xDC00 <= low_codepoint <= 0xDFFF:
                    combined = (
                        0x10000
                        + ((codepoint - 0xD800) << 10)
                        + (low_codepoint - 0xDC00)
                    )
                    string_out += chr(combined)
                    position = next_match.end()
                    continue

        if 0xD800 <= codepoint <= 0xDFFF:
            string_out += match.group(0)
        else:
            string_out += chr(codepoint)
        position = match.end()

    string_out = unescape(string_out)
    return "".join(
        char
        for char in string_out
        if ord(char) >= 0x20 and not 0x7F <= ord(char) <= 0x9F
    )


def init_BB(ident: str) -> StaticData:  # pylint: disable=invalid-name
    """Init data for Brandenburg."""
    try:
        # Get data
        page = fetch_text(
            "https://pegelportal.brandenburg.de/start.php",
            forced_encoding="ISO-8859-15",
        )
        lines = page.split("\n")
        # Parse data
        start_found = False
        for line in lines:
            line = line.strip()
            if line == "pkz: '" + ident[3:] + "',":
                start_found = True
                continue
            if start_found and (line == "}),"):
                break
            if start_found and (line.count("'") == 2):
                key = line[: line.find(":")]
                value = line.split("'")[1]
                if key == "name":
                    name = fix_bb_encoding(str(value))
                elif key == "gewaesser":
                    name = name + " / " + fix_bb_encoding(str(value))
                elif key == "fgid":
                    url = (
                        "https://pegelportal.brandenburg.de/messstelle.php?fgid="
                        + str(value)
                        + "&pkz="
                        + ident[3:]
                    )
                    return StaticData(ident=ident, name=name, url=url, init_done=True)
        LOGGER.debug(
            "No matching Brandenburg station data found during initialization",
        )
        return StaticData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Brandenburg data during initialization: %s",
            err,
        )
        return StaticData(ident=ident)
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while initializing Brandenburg data",
            exc_info=True,
        )
        return StaticData()


# pylint: disable=invalid-name, too-many-branches
def update_BB(
    static_data: StaticData,
) -> DynamicData:
    """Update data for Brandenburg."""
    try:
        # Get data
        page = fetch_text(
            "https://pegelportal.brandenburg.de/start.php",
            forced_encoding="ISO-8859-15",
        )
        lines = page.split("\n")
        # Parse data
        start_found = False
        stage_valid = False
        prev_line = None
        for line in lines:
            line = line.strip()
            if line == "pkz: '" + static_data.ident[3:] + "',":
                start_found = True
                stage_valid = bool(prev_line == "pegel: 'bbalarm',")
                continue
            if start_found and (line == "}),"):
                break
            if start_found and (line.count("'") == 2):
                key = line[: line.find(":")]
                value = line.split("'")[1]
                if key == "alarmklasse":
                    # key is always available but content is not always valid
                    if stage_valid:
                        stage = convert_to_int(value)
                    else:
                        stage = None
                elif key == "datum":
                    timestamp = str(value)
                elif key == "zeit":
                    timestamp = timestamp + " " + str(value)
                    last_update = convert_to_datetime(timestamp, "%d.%m.%Y %H:%M")
                elif key == "wert":
                    level = convert_to_float(value, True)
                elif key == "qwert":
                    flow = convert_to_float(value, True)
                    return DynamicData(
                        level=level,
                        stage=stage,
                        flow=flow,
                        last_update=last_update,
                        data_valid=True,
                    )
            prev_line = line
        LOGGER.debug(
            "No matching Brandenburg station data found during update",
        )
        return DynamicData()
    except FetchError as err:
        LOGGER.debug(
            "Error occurred while fetching Brandenburg data during update: %s",
            err,
        )
        return DynamicData()
    except Exception:  # pylint: disable=broad-exception-caught
        LOGGER.debug(
            "Unexpected error occurred while updating Brandenburg data",
            exc_info=True,
        )
        return DynamicData()
