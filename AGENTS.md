# AGENTS.md

Environment awareness is the first gate. Before ingesting the rest of the repository context, read `environment-aware/README.md` and every file it lists.

## Mission

Agents working in FANA-OS must treat this repository as a subordinate implementation repository.

The constitutional source of truth is the sibling `FANA` repository, not this one.

## Required Reading Order

1. `README.md`
2. this file
3. `implementation-contract/README.md`
4. `implementation-contract/fana-os-conformance-manifest.json`
5. `implementation-contract/source-to-runtime-traceability.json`
6. `implementation-contract/first-runtime-slice-handoff.json`
7. `fixtures/README.md`

If more constitutional context is required, return to `../FANA/` and read the authoritative source there.

## Working Rules

- Do not create authority in this repository.
- Do not widen the first runtime slice without updating the implementation contract bundle first.
- Keep runtime modules aligned to the bounded module map in the handoff packet.
- Preserve receipt, boundary, passport, and publication semantics from the source repository.
- Treat copied fixture packs as conformance aids, not law.

## Environment Awareness

Environment awareness is the first gate. Before ingesting repository context or running setup, build, test, container, or GitHub commands, read:

1. `environment-aware/README.md`
2. `environment-aware/current-environment.md`
3. `environment-aware/known-constraints.md`
4. `environment-aware/tool-inventory.md`
5. `environment-aware/ports-and-services.md`
6. `environment-aware/auth-and-remotes.md`
7. `environment-aware/container-strategy.md`
8. `environment-aware/incident-log.md`
9. `environment-aware/update-protocol.md`

Development is on WSL, not Windows. GitHub is authenticated in WSL. Prefer Podman containers over host installs unless the project owner explicitly requests a host install.

If an environment-specific issue changes the execution path, update `environment-aware/incident-log.md` before finishing the task.

