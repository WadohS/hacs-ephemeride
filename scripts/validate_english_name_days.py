#!/usr/bin/env python3
"""Validate English name forms and their documented patron-day assignments."""
from __future__ import annotations

import calendar
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CALENDAR_PATH = ROOT / "custom_components/ephemeride/languages/en.json"
SOURCES_PATH = ROOT / "docs/english-name-days-sources.json"
EXPECTED_DAYS = {
    f"{month:02}-{day:02}"
    for month in range(1, 13)
    for day in range(1, calendar.monthrange(2028, month)[1] + 1)
}


def normalize_name(name: str) -> str:
    decomposed = unicodedata.normalize("NFD", name.casefold())
    return "".join(char for char in decomposed if char.isalnum() and not unicodedata.combining(char))


def validate_calendar(data: dict, families: list[dict]) -> list[str]:
    """Check structure and recorded choices, not a universal name-day tradition."""
    errors = []
    for day in sorted(EXPECTED_DAYS - data.keys()):
        errors.append(f"{day}: missing date")
    for day in sorted(data.keys() - EXPECTED_DAYS):
        errors.append(f"{day}: invalid date")

    names_by_day = {}
    for day, entries in data.items():
        if not isinstance(entries, list) or not entries:
            errors.append(f"{day}: empty or invalid list")
            continue
        seen = set()
        names_by_day[day] = {}
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
                errors.append(f"{day}: invalid entry")
                continue
            name = entry["name"]
            normalized = normalize_name(name)
            if not normalized or normalized in seen:
                errors.append(f"{day}: empty or duplicate name {name}")
            seen.add(normalized)
            names_by_day[day][name] = entry
            if entry.get("type") not in {"saint", "sainte", "prenom", "fete", "date_religieuse", "autre"}:
                errors.append(f"{day}: invalid category for {name}")
        visible_names = [
            entry["name"]
            for entry in entries
            if isinstance(entry, dict) and isinstance(entry.get("name"), str)
        ]
        if len(", ".join(visible_names)) > 255:
            errors.append(f"{day}: state exceeds 255 characters")

    recorded = set()
    for family in families:
        day = family["day"]
        entries = names_by_day.get(day, {})
        anchor = entries.get(family["anchor"])
        if not anchor or anchor.get("type") not in {"saint", "sainte"}:
            errors.append(f"{day}: missing patron {family['anchor']}")
        for field in ("name_source", "feast_source"):
            if not family.get(field, "").startswith("https://"):
                errors.append(f"{day}: missing {field}")
        for name in family["names"]:
            key = (day, normalize_name(name))
            if key in recorded:
                errors.append(f"{day}: duplicate reference {name}")
            recorded.add(key)
            entry = entries.get(name)
            if not entry or entry.get("type") != "prenom" or entry.get("source_type") != "prenom":
                errors.append(f"{day}: missing or misclassified given name {name}")

    for day, title in (("01-17", "Abbot"), ("12-27", "Apostle"), ("01-11", "Theodosious")):
        if title in names_by_day.get(day, {}):
            errors.append(f"{day}: obsolete entry {title}")
    if "Theodosius" not in names_by_day.get("01-11", {}):
        errors.append("01-11: missing Theodosius")
    return errors


def main() -> int:
    data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
    families = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["families"]
    errors = validate_calendar(data, families)
    if errors:
        print("\n".join(errors))
        return 1
    count = sum(len(family["names"]) for family in families)
    print(f"EN OK: {len(data)} dates, {count} documented name forms, {len(families)} patron dates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
