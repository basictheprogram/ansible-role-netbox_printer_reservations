# TODO — netbox_printer_reservations

Flagged during the `ansible-sync-role` pass on 2026-07-10, updated
2026-07-21. Nothing below blocks a commit; these are decide-later items.

## Update — 2026-07-21 verification pass

This session had `ansible-lint`, `yamllint`, and `ruff` available (unlike
2026-07-10) and ran all three against the full role — all now pass clean
(`ansible-lint` at the `production` profile). Three issues were found and
fixed:

* `tasks/query_netbox.yml` — a task name had two separate `{{ }}` Jinja
  expressions with literal text between/after them, violating
  `name[template]`. Combined into a single trailing expression.
* `netbox_printer_reservations.yml` (the example deploy playbook at the
  role root) — referenced `role: netbox_printer_reservations`, which
  doesn't resolve under this project's `roles/` alias convention (every
  other role uses a `realtime.<name>` symlink, and this role already has
  `realtime.netbox_printer_reservations`). Fixed the reference; confirmed
  with the user before changing it since it touches an example playbook
  rather than role-internal logic.
* `molecule/default/tests/test_config.py` — two docstrings violated
  `ruff`'s `D205`/`I001`; fixed via `ruff check --fix` plus a manual
  docstring reformat.

`molecule`/Docker are still not available in this environment, so the
"Not verified end-to-end" item below still stands — `molecule converge`
and `molecule verify` have never actually been run for this role.

## Molecule coverage gap: `tasks/query_netbox.yml` is not exercised

`tasks/query_netbox.yml` (Step 1) calls the live NetBox API via
`ansible.builtin.uri`, `delegate_to: localhost`. There is no NetBox
instance available inside the molecule scenario, and `tasks/deploy_reservations.yml`
(Step 2) depends entirely on the `kea_printer_reservations` fact that only
Step 1 builds.

Per your choice during this sync, `molecule/default/converge.yml` calls
`tasks/preflight.yml` and `tasks/deploy_reservations.yml` directly via
`include_role: tasks_from:`, bypassing `tasks/main.yml` and Step 1 entirely,
with `kea_printer_reservations` supplied as inline fixture data. This means:

* Preflight variable validation — tested.
* Reservations file templating, directory creation, file permissions,
  content — tested.
* `tasks/query_netbox.yml` itself — the NetBox querying, MAC/IP mapping
  logic, multi-role-slug URL construction, and the "skip devices missing
  IP/MAC" logic — **not exercised by molecule at all.**

If this NetBox-querying logic needs real test coverage, the two options
raised but not chosen were: (a) stub the NetBox API in the container with
a lightweight HTTP server, or (b) point the scenario at a real/containerized
NetBox instance via `group_vars`. Revisit if this gap becomes a problem.

## No DESIGN.md

`CLAUDE.md`'s "Settled decisions" and "Open questions" sections are left as
`<!-- TODO: fill in -->` placeholders because no `DESIGN.md` exists for this
role yet. Create one if/when this role's design decisions need to be
captured formally.

## Not verified end-to-end

This sync session had no Docker daemon or `ansible-lint`/`molecule`
binaries available to actually run `pre-commit run --all-files`,
`molecule converge`, or `molecule verify` against the new scenario. All
YAML was validated for syntax (`yaml.safe_load`) and all new Python test
files were validated for syntax (`py_compile`), but the molecule scenario
itself has not been run. Run `molecule test` locally before merging to
confirm the new scenario actually converges and passes verification.

## `test_packages.py` intentionally omitted

The standard testinfra skeleton includes a `test_packages.py`, but this
role installs no packages of its own (it only renders and deploys a JSON
file — Kea itself is installed by a separate role). Omitted rather than
adding a file with an empty package list.
