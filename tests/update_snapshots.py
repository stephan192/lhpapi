"""Refresh complete real portal snapshots."""

from pathlib import Path

import requests

if __package__:
    # pylint: disable-next=relative-beyond-top-level
    from .snapshot_urls import SNAPSHOT_URLS
else:
    from snapshot_urls import SNAPSHOT_URLS

SNAPSHOT_DIR = Path(__file__).parent / "snapshots"


def refresh() -> None:
    """Refresh fixed complete real portal snapshots."""
    SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

    for filename, url in SNAPSHOT_URLS.items():
        (SNAPSHOT_DIR / filename).write_bytes(requests.get(url, timeout=30).content)


if __name__ == "__main__":
    refresh()
