from pathlib import Path


def test_contract_bundle_files_exist() -> None:
    root = Path(__file__).resolve().parents[1]
    required = [
        root / "implementation-contract" / "fana-os-conformance-manifest.json",
        root / "implementation-contract" / "source-to-runtime-traceability.json",
        root / "implementation-contract" / "first-runtime-slice-handoff.json",
    ]
    for path in required:
        assert path.exists()
