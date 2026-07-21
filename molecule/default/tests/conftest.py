"""Session-scoped pytest fixtures for the netbox_printer_reservations Molecule scenario.

This role has no OS-family variation to fixture around. The one shared
fixture here parses the deployed reservations JSON file once so multiple
test functions in test_config.py can assert against its content without
each re-reading and re-parsing it.
"""
from __future__ import annotations

import json
from typing import TYPE_CHECKING

import pytest

from ._data import RESERVATIONS_FILE

if TYPE_CHECKING:
    from testinfra.host import Host


@pytest.fixture(scope="module")
def reservations_content(host: Host) -> list[dict[str, str]]:
    raw: str = host.file(RESERVATIONS_FILE).content_string
    result: list[dict[str, str]] = json.loads(raw)
    return result
