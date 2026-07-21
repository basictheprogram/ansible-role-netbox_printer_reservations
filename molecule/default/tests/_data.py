"""Shared test constants for the netbox_printer_reservations Molecule scenario.

This role targets a single OS family (Ubuntu, resolute) and writes to one
fixed config path regardless of OS, so there is no OS-family detection or
per-family package/config-dir split here (unlike the general skeleton this
role's suite started from). The role also installs no packages of its own
-- it only renders and deploys a JSON reservations file -- so this suite
has no test_packages.py.
"""
from __future__ import annotations

# Kea reservations file this role deploys. Must match converge.yml's
# kea_reservations_dir / kea_reservations_filename / owner / group exactly.
RESERVATIONS_DIR: str = "/etc/kea/reservations"
RESERVATIONS_FILENAME: str = "printers.json"
RESERVATIONS_FILE: str = f"{RESERVATIONS_DIR}/{RESERVATIONS_FILENAME}"
RESERVATIONS_FILE_OWNER: str = "root"
RESERVATIONS_FILE_GROUP: str = "root"
RESERVATIONS_FILE_MODE: int = 0o640
RESERVATIONS_DIR_MODE: int = 0o750

# README explaining the reservations directory to a future reader.
README_FILE: str = f"{RESERVATIONS_DIR}/README.md"
README_FILE_MODE: int = 0o644

# Config files this role renders, for existence/permission checks.
CONFIG_FILES: list[str] = [RESERVATIONS_FILENAME, "README.md"]

# Fixture reservation data from converge.yml's kea_printer_reservations var
# -- stands in for what tasks/query_netbox.yml would normally build from a
# live NetBox API response. Must match converge.yml exactly.
EXPECTED_RESERVATIONS: list[dict[str, str]] = [
    {
        "hw-address": "aa:bb:cc:dd:ee:01",
        "ip-address": "192.0.2.101",
        "hostname": "test-printer-01",
    },
    {
        "hw-address": "aa:bb:cc:dd:ee:02",
        "ip-address": "192.0.2.102",
        "hostname": "test-printer-02",
    },
]
