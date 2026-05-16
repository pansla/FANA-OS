# AGENTS.md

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
