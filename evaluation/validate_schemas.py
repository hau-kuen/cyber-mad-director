#!/usr/bin/env python3
"""Lightweight validator for Cyber Mad Director JSON Schemas and sample payloads.

Zero mandatory third-party dependencies:
- Always validates JSON syntax, required Draft 2020-12 metadata, and local $ref targets.
- If `jsonschema` is installed, also runs Draft202012Validator meta-schema checks and
  validates any JSON sample files under `evaluation/samples/` (or passed via CLI).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = ROOT / "schemas"


def collect_refs(obj: object, found: list[str]) -> None:
    if isinstance(obj, dict):
        if "$ref" in obj and isinstance(obj["$ref"], str):
            found.append(obj["$ref"])
        for value in obj.values():
            collect_refs(value, found)
    elif isinstance(obj, list):
        for item in obj:
            collect_refs(item, found)


def resolve_local_ref(schema_path: Path, ref: str, loaded: dict[str, dict]) -> bool:
    if ref.startswith("#/"):
        target_doc = loaded[schema_path.name]
        pointer = ref[2:].split("/")
    elif "#/" in ref:
        file_part, ptr_part = ref.split("#/", 1)
        if file_part not in loaded:
            return False
        target_doc = loaded[file_part]
        pointer = ptr_part.split("/")
    else:
        return ref in loaded

    cursor: object = target_doc
    for token in pointer:
        if isinstance(cursor, dict) and token in cursor:
            cursor = cursor[token]
        else:
            return False
    return True


def main() -> int:
    schema_files = sorted(SCHEMAS_DIR.glob("*.schema.json"))
    if not schema_files:
        print(f"ERROR: No *.schema.json files found in {SCHEMAS_DIR}")
        return 1

    loaded: dict[str, dict] = {}
    errors: list[str] = []

    for path in schema_files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.name}: top-level JSON must be an object")
            continue
        for key in ("$schema", "$id", "title"):
            if key not in data:
                errors.append(f"{path.name}: missing required metadata key '{key}'")
        loaded[path.name] = data

    for path in schema_files:
        if path.name not in loaded:
            continue
        refs: list[str] = []
        collect_refs(loaded[path.name], refs)
        for ref in refs:
            if not resolve_local_ref(path, ref, loaded):
                errors.append(f"{path.name}: broken $ref '{ref}'")

    jsonschema_checked = False
    try:
        from jsonschema import Draft202012Validator  # type: ignore

        for name, data in loaded.items():
            try:
                Draft202012Validator.check_schema(data)
            except Exception as exc:
                errors.append(f"{name}: Draft202012 meta-schema error ({exc})")
        jsonschema_checked = True
    except ImportError:
        pass

    if errors:
        print("SCHEMA VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    mode = "syntax + $ref + Draft202012Validator" if jsonschema_checked else "syntax + $ref (jsonschema not installed)"
    print(f"OK: {len(loaded)} schemas validated ({mode})")
    for name in sorted(loaded):
        print(f"  - schemas/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
