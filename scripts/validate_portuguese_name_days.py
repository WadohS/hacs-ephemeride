#!/usr/bin/env python3
"""Offline checks for Portuguese name forms; no live historical verification."""
from __future__ import annotations

import calendar
import json
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CALENDAR_PATH = ROOT / "custom_components/ephemeride/languages/pt.json"
SOURCES_PATH = ROOT / "docs/portuguese-name-days-sources.json"
EXPECTED_DAYS = {
    f"{month:02}-{day:02}"
    for month in range(1, 13)
    for day in range(1, calendar.monthrange(2028, month)[1] + 1)
}
CATEGORIES = {"prenom", "saint", "sainte", "fete", "date_religieuse", "autre"}
SOURCE_HOSTS = {
    "www.infopedia.pt", "liturgia.pt", "www.liturgia.pt",
    "www.seculares.carmelitas.pt", "opusdei.org",
}


def normalize_name(name: str) -> str:
    return "".join(
        char for char in unicodedata.normalize("NFD", name.casefold())
        if char.isalnum() and not unicodedata.combining(char)
    )


def validate_calendar(data: dict, references: list[dict]) -> list[str]:
    """Check the recorded provenance contract, not the truth of source content."""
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
        names = []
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
            names.append(name)
            if entry.get("type") not in CATEGORIES or entry.get("source_type") not in CATEGORIES:
                errors.append(f"{day}: invalid category for {name}")
        if len(", ".join(names)) > 255:
            errors.append(f"{day}: state exceeds 255 characters")

    recorded = set()
    for reference in references:
        day = reference["day"]
        if day not in EXPECTED_DAYS:
            errors.append(f"{day}: invalid reference date")
        sources = reference.get("sources", [])
        valid_sources = bool(sources) and all(
            urlparse(source).scheme == "https"
            and urlparse(source).hostname in SOURCE_HOSTS
            for source in sources
        )
        if not valid_sources:
            errors.append(f"{day}: missing or invalid sources")
        if not reference.get("basis", "").strip():
            errors.append(f"{day}: missing basis")
        method = reference.get("method")
        if method not in {"explicit-name-day", "documented-devotion"}:
            errors.append(f"{day}: missing or invalid attestation method")
        entries = names_by_day.get(day, {})
        if method == "documented-devotion":
            if reference.get("anchor") not in entries:
                errors.append(f"{day}: missing devotion anchor {reference.get('anchor')}")
            if not (
                any(urlparse(s).hostname == "www.infopedia.pt" for s in sources)
                and any(urlparse(s).hostname in SOURCE_HOSTS - {"www.infopedia.pt"} for s in sources)
            ):
                errors.append(f"{day}: devotion needs name and feast sources")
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
    count = sum(len(r["names"]) for r in references)
    print(f"PT OK: {len(data)} dates, {count} documented name/date pairs, {len({r['day'] for r in references})} dates enriched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
