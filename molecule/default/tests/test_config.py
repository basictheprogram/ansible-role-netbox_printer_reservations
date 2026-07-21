"""Config-file tests for the netbox_printer_reservations Molecule scenario.

Parametrized existence check over CONFIG_FILES, plus single-purpose
permission/ownership/content assertion functions for the deployed
reservations JSON -- never combine an existence check and a content check
in one test function.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from ._data import (
    CONFIG_FILES,
    EXPECTED_RESERVATIONS,
    README_FILE,
    README_FILE_MODE,
    RESERVATIONS_DIR,
    RESERVATIONS_DIR_MODE,
    RESERVATIONS_FILE,
    RESERVATIONS_FILE_GROUP,
    RESERVATIONS_FILE_MODE,
    RESERVATIONS_FILE_OWNER,
    RESERVATIONS_FILENAME,
)

if TYPE_CHECKING:
    from testinfra.host import Host


@pytest.mark.parametrize("filename", CONFIG_FILES)
def test_config_file_exists(host: Host, filename: str) -> None:
    f = host.file(f"{RESERVATIONS_DIR}/{filename}")
    assert f.exists
    assert f.is_file


def test_reservations_dir_mode(host: Host) -> None:
    d = host.file(RESERVATIONS_DIR)
    assert d.mode == RESERVATIONS_DIR_MODE


def test_reservations_file_mode(host: Host) -> None:
    f = host.file(RESERVATIONS_FILE)
    assert f.mode == RESERVATIONS_FILE_MODE


def test_reservations_file_owner(host: Host) -> None:
    f = host.file(RESERVATIONS_FILE)
    assert f.user == RESERVATIONS_FILE_OWNER


def test_reservations_file_group(host: Host) -> None:
    f = host.file(RESERVATIONS_FILE)
    assert f.group == RESERVATIONS_FILE_GROUP


def test_reservations_content_is_a_list(reservations_content: list[dict[str, str]]) -> None:
    assert isinstance(reservations_content, list)


def test_reservations_content_matches_fixture_count(reservations_content: list[dict[str, str]]) -> None:
    assert len(reservations_content) == len(EXPECTED_RESERVATIONS)


def test_reservations_content_matches_fixture_entries(reservations_content: list[dict[str, str]]) -> None:
    assert reservations_content == EXPECTED_RESERVATIONS


def test_readme_mode(host: Host) -> None:
    f = host.file(README_FILE)
    assert f.mode == README_FILE_MODE


def test_readme_mentions_reservations_filename(host: Host) -> None:
    """The README must name the actual data file so a reader can tell which file it's documenting."""
    content = host.file(README_FILE).content_string
    assert RESERVATIONS_FILENAME in content


def test_readme_documents_no_include_directive(host: Host) -> None:
    """The README must say plainly that kea-dhcp4 does not load this file."""
    content = host.file(README_FILE).content_string
    assert "does not read this file" in content
