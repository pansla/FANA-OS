# FANA-OS

## Environment Preflight

Before ingesting the rest of this repository context, read `environment-aware/README.md` and every file it lists. This is the first-read gate because it defines the local runtime, auth, ports, tools, and constraints that change the correct execution path.

FANA-OS is the subordinate runtime implementation repository for the Federal AI-Native Architecture.

This repository is not the constitutional source of truth. Constitutional authority remains in the sibling source repository at `../FANA/`. FANA-OS implements a bounded runtime slice and proves conformance back to that source through the copied implementation contract bundle under `implementation-contract/`.

## Current Scope

The current milestone is the first thin runtime slice only:

- proposal intake
- identity and boundary gating
- reconciliation and decision handling
- receipt emission
- oversight export linkage
- publication or conformance pending-state linkage

## Repository Layout

- `implementation-contract/` - copied and tailored IR-03 and IR-04 conformance artifacts pinned to the current FANA source commit.
- `fixtures/` - only the fixture packs required for the first slice.
- `src/fana_os/` - bounded runtime module skeletons for the first slice.
- `tests/` - repository-local test surface for the subordinate implementation.
- `tools/validate_contract_bundle.py` - local sanity check for the imported source contract bundle.

## Source Pin

This repository is pinned initially to:

- FANA source version: `0.10.0`
- FANA source commit: `601ca7ee6ce0fb58a27c8e121862724e31a48516`

## First Step

Before implementation expands, run:

```bash
python tools/validate_contract_bundle.py
```

Then start inside the bounded modules under `src/fana_os/` without widening the slice.
