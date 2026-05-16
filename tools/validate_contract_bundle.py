#!/usr/bin/env python3
"""Validate the imported FANA source contract bundle."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def load_json(path: Path, errors: list[str]) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"missing file: {path.relative_to(ROOT).as_posix()}")
    except json.JSONDecodeError as exc:
        errors.append(
            f"invalid JSON in {path.relative_to(ROOT).as_posix()}: line {exc.lineno}, column {exc.colno}: {exc.msg}"
        )
    return None


def require_file(path: Path, errors: list[str]) -> None:
    if not path.exists():
        errors.append(f"missing file: {path.relative_to(ROOT).as_posix()}")


def main() -> int:
    errors: list[str] = []

    manifest_path = ROOT / "implementation-contract" / "fana-os-conformance-manifest.json"
    traceability_path = ROOT / "implementation-contract" / "source-to-runtime-traceability.json"
    handoff_path = ROOT / "implementation-contract" / "first-runtime-slice-handoff.json"

    manifest = load_json(manifest_path, errors)
    traceability = load_json(traceability_path, errors)
    handoff = load_json(handoff_path, errors)

    required_fixtures = [
        "passport-record-pack.json",
        "proposal-record-pack.json",
        "receipt-record-pack.json",
        "judicial-decision-pack.json",
        "treaty-review-pack.json",
    ]
    for fixture in required_fixtures:
        require_file(ROOT / "fixtures" / fixture, errors)

    if isinstance(manifest, dict):
        if manifest.get("schema") != "fana.implementation.conformance_manifest.v1":
            errors.append("implementation-contract/fana-os-conformance-manifest.json: invalid schema")
        if manifest.get("fana_source_commit") != "601ca7ee6ce0fb58a27c8e121862724e31a48516":
            errors.append("implementation-contract/fana-os-conformance-manifest.json: unexpected FANA source commit pin")

    if isinstance(traceability, dict):
        if traceability.get("schema") != "fana.implementation.traceability_map.v1":
            errors.append("implementation-contract/source-to-runtime-traceability.json: invalid schema")

    if isinstance(handoff, dict):
        if handoff.get("schema") != "fana.implementation.first_runtime_slice.v1":
            errors.append("implementation-contract/first-runtime-slice-handoff.json: invalid schema")
        expected = {
            "passport-record-pack",
            "proposal-record-pack",
            "receipt-record-pack",
            "judicial-decision-pack",
            "treaty-review-pack",
        }
        actual = set(handoff.get("required_fixture_packs", []))
        if actual != expected:
            errors.append("implementation-contract/first-runtime-slice-handoff.json: required_fixture_packs does not match the imported fixture bundle")

    if errors:
        print("FANA-OS contract bundle validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Validated FANA-OS contract bundle.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
