#!/usr/bin/env python3
"""Offline structure and provenance checks for German Namenstage additions."""
from __future__ import annotations

import calendar
import json
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CALENDAR_PATH = ROOT / "custom_components/ephemeride/languages/de.json"
SOURCES_PATH = ROOT / "docs/german-name-days-sources.json"
EXPECTED_DAYS = {
    f"{month:02}-{day:02}"
    for month in range(1, 13)
    for day in range(1, calendar.monthrange(2028, month)[1] + 1)
}
CATEGORIES = {"prenom", "saint", "sainte", "fete", "date_religieuse", "autre"}


def normalize_name(name: str) -> str:
    return "".join(
        char for char in unicodedata.normalize("NFD", name.casefold())
        if char.isalnum() and not unicodedata.combining(char)
    )


def validate_calendar(data: dict, references: list[dict]) -> list[str]:
    """Verify recorded choices, not historical truth or live website content."""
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
        visible_names = []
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
            visible_names.append(name)
            if entry.get("type") not in CATEGORIES or entry.get("source_type") not in CATEGORIES:
                errors.append(f"{day}: invalid category for {name}")
        if len(", ".join(visible_names)) > 255:
            errors.append(f"{day}: state exceeds 255 characters")

    recorded = set()
    for reference in references:
        day = reference["day"]
        if day not in EXPECTED_DAYS:
            errors.append(f"{day}: invalid reference date")
        source = urlparse(reference.get("source", ""))
        if (
            source.scheme != "https"
            or source.hostname != "www2.bistum-augsburg.de"
            or not source.path.startswith("/heilige-des-tages/kalender/")
        ):
            errors.append(f"{day}: missing or invalid diocesan source")
        for field in ("patron", "basis"):
            if not reference.get(field, "").strip():
                errors.append(f"{day}: missing {field}")
        entries = names_by_day.get(day, {})
        if "anchor" in reference and reference["anchor"] not in entries:
            errors.append(f"{day}: missing anchor {reference['anchor']}")
        if not reference.get("names"):
            errors.append(f"{day}: empty reference names")
        for name in reference.get("names", []):
            key = (day, normalize_name(name))
            if key in recorded:
                errors.append(f"{day}: duplicate reference {name}")
            recorded.add(key)
            entry = entries.get(name)
            if not entry or entry.get("type") != "prenom" or entry.get("source_type") != "prenom":
                errors.append(f"{day}: missing or misclassified given name {name}")
    return errors


def main() -> int:
    data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
    references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["references"]
    errors = validate_calendar(data, references)
    if errors:
        print("\n".join(errors))
        return 1
    count = sum(len(reference["names"]) for reference in references)
    print(f"DE OK: {len(data)} dates, {count} documented name/date pairs, {len(references)} dates enriched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
