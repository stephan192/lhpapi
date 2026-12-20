"""Shared pytest configuration."""

import pytest


def pytest_addoption(parser):
    """Add the opt-in live portal test option."""
    parser.addoption(
        "--live",
        action="store_true",
        default=False,
        help="run tests marked as live portal integration tests",
    )


def pytest_collection_modifyitems(config, items):
    """Skip live portal tests unless explicitly enabled."""
    if config.getoption("--live"):
        return

    skip_live = pytest.mark.skip(reason="live portal test; run with --live")
    for item in items:
        if "live" in item.keywords:
            item.add_marker(skip_live)
