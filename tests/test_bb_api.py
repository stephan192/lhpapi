"""Tests for Brandenburg API."""

import pytest

from lhpapi.bb_api import fix_bb_encoding


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        (
            "Boitzenburg, Wehr K\u00fc\u0081chenteich OP",
            "Boitzenburg, Wehr K\u00fcchenteich OP",
        ),
        (
            "Boitzenburg, Wehr K\u0081\u00fcchenteich UP",
            "Boitzenburg, Wehr K\u00fcchenteich UP",
        ),
    ],
)
def test_fix_bb_encoding_removes_portal_control_character(source, expected):
    """C1 control bytes in Brandenburg names must not leak into station names."""
    assert fix_bb_encoding(source) == expected


def test_fix_bb_encoding_removes_control_characters():
    """C0, DEL and C1 control characters must be removed from station names."""
    prohibited = list(range(0x00, 0x20)) + list(range(0x7F, 0xA0))
    source = "A" + "".join(chr(codepoint) for codepoint in prohibited) + "\u00fc "

    fixed = fix_bb_encoding(source)

    assert fixed == "A\u00fc "


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        (r"A\uZZZZB", r"A\uZZZZB"),
        (r"A\u12B", r"A\u12B"),
        (r"A\uD83D\uDE03B", "A\U0001f603B"),
        (r"A\uD83DB", r"A\uD83DB"),
    ],
)
def test_fix_bb_encoding_preserves_invalid_and_decodes_surrogate_pairs(
    source, expected
):
    """Invalid Unicode escapes stay intact and valid surrogate pairs are decoded."""
    assert fix_bb_encoding(source) == expected
