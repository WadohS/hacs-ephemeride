#!/usr/bin/env python3
"""Validate the complete Polish calendar and its recorded provenance offline."""
from __future__ import annotations

import calendar
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CALENDAR_PATH = ROOT / "custom_components/ephemeride/languages/pl.json"
SOURCES_PATH = ROOT / "docs/polish-name-days-sources.json"
EXPECTED_DAYS = {
    f"{month:02}-{day:02}"
    for month in range(1, 13)
    for day in range(1, calendar.monthrange(2028, month)[1] + 1)
}


def validate_calendar(data: dict, sources: dict) -> list[str]:
    """Check all stored pairs against the reviewed record, not live websites."""
    errors = []
    if set(data) != EXPECTED_DAYS:
        errors.append("PL: missing or invalid calendar dates")
    references = sources.get("references", [])
    by_day = {}
    for ref in references:
        day = ref.get("day")
        if day not in EXPECTED_DAYS or day in by_day:
            errors.append(f"{day}: invalid or duplicate source date")
        by_day[day] = ref
        url = urlparse(ref.get("source", ""))
        if url.scheme != "https" or url.hostname != "www.kalendarzswiat.pl":
            errors.append(f"{day}: invalid name-day source")
        if not re.fullmatch(r"[a-f0-9]{64}", ref.get("source_sha256", "")):
            errors.append(f"{day}: missing source snapshot hash")
        names = ref.get("names", [])
        if not names or any(not isinstance(n, str) or not n.strip() for n in names):
            errors.append(f"{day}: missing source names")
    if set(by_day) != EXPECTED_DAYS:
        errors.append("PL: provenance must cover all 366 dates")

    feasts = {}
    for ref in sources.get("fixed_feasts", []):
        day = ref.get("day")
        url = urlparse(ref.get("source", ""))
        if day not in EXPECTED_DAYS or not ref.get("name"):
            errors.append(f"{day}: invalid fixed feast")
        if url.scheme != "https" or url.hostname != "www.kalendarzswiat.pl":
            errors.append(f"{day}: invalid feast source")
        feasts.setdefault(day, []).append(ref.get("name"))

    for day, entries in data.items():
        if not isinstance(entries, list) or not entries:
            errors.append(f"{day}: empty or invalid list")
            continue
        expected = [
            {"name": name, "source_type": "prenom", "type": "prenom"}
            for name in by_day.get(day, {}).get("names", [])
        ] + [
            {"name": name, "source_type": "fete", "type": "fete"}
            for name in feasts.get(day, [])
        ]
        if entries != expected:
            errors.append(f"{day}: entries differ from documented names/feasts or order")
        seen = set()
        names = []
        for entry in entries:
            if (
                not isinstance(entry, dict)
                or set(entry) != {"name", "source_type", "type"}
                or not isinstance(entry.get("name"), str)
            ):
                errors.append(f"{day}: invalid entry format")
                continue
            name = entry["name"]
            normalized = unicodedata.normalize("NFC", name).casefold()
            if not name.strip() or name != name.strip() or normalized in seen:
                errors.append(f"{day}: empty or duplicate name")
            if unicodedata.normalize("NFC", name) != name:
                errors.append(f"{day}: name is not NFC")
            seen.add(normalized)
            names.append(name)
            if entry["type"] not in {"prenom", "fete"} or entry["source_type"] != entry["type"]:
                errors.append(f"{day}: invalid category")
        if len(", ".join(names[:5])) > 255:
            errors.append(f"{day}: displayed state exceeds 255 characters")
    return errors


def main() -> int:
    data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    errors = validate_calendar(data, sources)
    if errors:
        print("\n".join(errors))
        return 1
    names = sum(len(r["names"]) for r in sources["references"])
    print(f"PL OK: {len(data)} dates, {names} documented name/date pairs, {len(sources['fixed_feasts'])} fixed feasts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
