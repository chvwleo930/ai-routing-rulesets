#!/usr/bin/env python3
"""Validate Surge/Shadowrocket .list rulesets and compile Clash/Mihomo YAML payloads."""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SURGE_DIR = ROOT / "rules" / "surge"
CLASH_DIR = ROOT / "rules" / "clash"

VALID_TYPES = {
    "DOMAIN",
    "DOMAIN-SUFFIX",
    "DOMAIN-KEYWORD",
    "IP-CIDR",
    "IP-CIDR6",
    "PROCESS-NAME",
    "PROTOCOL",
    "USER-AGENT",
    "URL-REGEX",
    "AND",
    "OR",
    "NOT",
}


def build_all() -> int:
    CLASH_DIR.mkdir(parents=True, exist_ok=True)
    list_files = sorted(SURGE_DIR.glob("*.list"))
    if not list_files:
        print("ERROR: No .list files found in rules/surge/", file=sys.stderr)
        return 1

    total = 0
    for lf in list_files:
        rules: list[str] = []
        for idx, raw in enumerate(lf.read_text(encoding="utf-8").splitlines(), 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip() for p in line.split(",")]
            if len(parts) < 2 or parts[0] not in VALID_TYPES:
                print(f"ERROR: {lf.name}:{idx} invalid rule: {line}", file=sys.stderr)
                return 1
            rules.append(line)

        clash_path = CLASH_DIR / f"{lf.stem}.yaml"
        lines = [
            f"# {lf.stem} ({len(rules)} rules)",
            "# Generated from rules/surge/ for Clash / Mihomo (classical behavior)",
            "payload:",
        ] + [f"  - {r}" for r in rules]
        clash_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        total += len(rules)
        print(f"Compiled {lf.name} -> {clash_path.name} ({len(rules)} rules)")

    print(f"Done: {len(list_files)} rulesets, {total} total rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(build_all())
