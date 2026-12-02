#!/usr/bin/env python3
"""Lightweight validator and quality gate for Cyber Mad Director.

Zero mandatory third-party dependencies:
- Always validates JSON syntax, required Draft 2020-12 metadata, and local $ref targets.
- Always runs quality gates on sample payloads:
  1. Forbidden empty buzzword scan on image-prompt.json and video-prompt.json positive prompts.
  2. Visual QA honesty check: review_mode == "prompt_precheck_only" cannot emit verdict == "pass".
  3. haukuen-CANVAS single-file character budget gate (< 20,000 Unicode characters).
- If `jsonschema` is installed, also runs Draft202012Validator meta-schema checks and
  validates all JSON sample files under `evaluation/samples/`.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = ROOT / "schemas"
SAMPLES_DIR = ROOT / "evaluation" / "samples"
CANVAS_SKILL_PATH = ROOT / "integrations" / "canvas" / "SKILL.md"
CANVAS_CHAR_LIMIT = 20000

FORBIDDEN_BUZZWORDS_EN = (
    "cinematic",
    "masterpiece",
    "ultra realistic",
    "ultra-realistic",
    "stunning",
    "8k",
    "4k",
)
FORBIDDEN_BUZZWORDS_ZH = (
    "电影感",
    "超写实",
    "唯美光影",
    "大师杰作",
)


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


def find_forbidden_buzzwords(text: str) -> list[str]:
    hits: list[str] = []
    lowered = text.lower()
    for word in FORBIDDEN_BUZZWORDS_EN:
        if re.search(rf"(?<![a-z0-9]){re.escape(word)}(?![a-z0-9])", lowered):
            hits.append(word)
    for word in FORBIDDEN_BUZZWORDS_ZH:
        if word in text:
            hits.append(word)
    return hits


def run_quality_gates(sample_path: Path, payload: dict, errors: list[str]) -> None:
    rel = sample_path.relative_to(ROOT)
    stem = sample_path.stem

    if stem == "image-prompt":
        for item in payload.get("items", []):
            if isinstance(item, dict) and isinstance(item.get("prompt"), str):
                hits = find_forbidden_buzzwords(item["prompt"])
                if hits:
                    errors.append(f"{rel} [{item.get('id', '?')}]: forbidden buzzwords in prompt: {', '.join(hits)}")

    elif stem == "video-prompt":
        for clip in payload.get("clips", []):
            if isinstance(clip, dict) and isinstance(clip.get("prompt"), str):
                hits = find_forbidden_buzzwords(clip["prompt"])
                if hits:
                    errors.append(f"{rel} [{clip.get('id', '?')}]: forbidden buzzwords in prompt: {', '.join(hits)}")

    elif stem == "visual-qa":
        if payload.get("review_mode") == "prompt_precheck_only" and payload.get("verdict") == "pass":
            errors.append(
                f"{rel}: review_mode 'prompt_precheck_only' must not emit final verdict 'pass' "
                "(use 'precheck_passed_pending_visual' instead)"
            )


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

    canvas_chars = None
    if CANVAS_SKILL_PATH.exists():
        canvas_chars = len(CANVAS_SKILL_PATH.read_text(encoding="utf-8"))
        if canvas_chars > CANVAS_CHAR_LIMIT:
            errors.append(
                f"integrations/canvas/SKILL.md: {canvas_chars} chars exceeds CANVAS limit ({CANVAS_CHAR_LIMIT})"
            )

    sample_paths = sorted(SAMPLES_DIR.rglob("*.json")) if SAMPLES_DIR.exists() else []
    parsed_samples: list[tuple[Path, dict]] = []
    for sample_path in sample_paths:
        try:
            payload = json.loads(sample_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{sample_path.relative_to(ROOT)}: invalid JSON ({exc})")
            continue
        if not isinstance(payload, dict):
            errors.append(f"{sample_path.relative_to(ROOT)}: top-level JSON must be an object")
            continue
        parsed_samples.append((sample_path, payload))
        run_quality_gates(sample_path, payload, errors)

    jsonschema_checked = False
    try:
        from jsonschema import Draft202012Validator  # type: ignore
        from referencing import Registry, Resource  # type: ignore
        from referencing.jsonschema import DRAFT202012  # type: ignore

        for name, data in loaded.items():
            try:
                Draft202012Validator.check_schema(data)
            except Exception as exc:
                errors.append(f"{name}: Draft202012 meta-schema error ({exc})")

        resources = []
        for name, data in loaded.items():
            res = Resource.from_contents(data, default_specification=DRAFT202012)
            resources.append((name, res))
            if "$id" in data:
                resources.append((data["$id"], res))
        registry = Registry().with_resources(resources)

        for sample_path, payload in parsed_samples:
            schema_name = f"{sample_path.stem}.schema.json"
            if schema_name not in loaded:
                errors.append(f"{sample_path.relative_to(ROOT)}: no matching schema '{schema_name}'")
                continue
            validator = Draft202012Validator(loaded[schema_name], registry=registry)
            sample_errors = sorted(validator.iter_errors(payload), key=lambda e: list(e.path))
            for err in sample_errors:
                loc = ".".join(str(p) for p in err.path) or "<root>"
                errors.append(f"{sample_path.relative_to(ROOT)} [{loc}]: {err.message}")

        jsonschema_checked = True
    except ImportError:
        pass

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    mode = "syntax + $ref + Draft202012Validator + quality-gates" if jsonschema_checked else "syntax + $ref + quality-gates (jsonschema not installed)"
    canvas_note = f", canvas/SKILL.md={canvas_chars}/{CANVAS_CHAR_LIMIT} chars" if canvas_chars is not None else ""
    print(f"OK: {len(loaded)} schemas validated ({mode}), {len(parsed_samples)} sample payloads validated{canvas_note}")
    for name in sorted(loaded):
        print(f"  - schemas/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
