#!/usr/bin/env python3
"""Validate Romanian data and provenance without requiring network or HA."""
import calendar
import json
from pathlib import Path
import re
import unicodedata
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CALENDAR_PATH = ROOT / "custom_components/ephemeride/languages/ro.json"
SOURCES_PATH = ROOT / "docs/romanian-name-days-sources.json"
EXPECTED_DAYS = {
    f"{month:02}-{day:02}"
    for month in range(1, 13)
    for day in range(1, calendar.monthrange(2028, month)[1] + 1)
}


def expected_calendar(sources: dict) -> dict:
    result = {}
    for ref in sources.get("references", []):
        result.setdefault(ref["day"], []).append({
            "name": ref["name"], "source_type": ref["type"], "type": ref["type"]
        })
    return dict(sorted(result.items()))


def validate_calendar(data: dict, sources: dict) -> list[str]:
    errors = []
    if set(data) != EXPECTED_DAYS:
        errors.append("RO: missing or invalid calendar dates")
    if data != expected_calendar(sources):
        errors.append("RO: calendar differs from documented entries/order")
    covered = set()
    for ref in sources.get("references", []):
        day = ref.get("day")
        covered.add(day)
        url = urlparse(ref.get("source", ""))
        allowed = {"www.mai.gov.ro", "dgep.mai.gov.ro"} if ref.get("type") == "prenom" else {"doxologia.ro"}
        if url.scheme != "https" or url.hostname not in allowed:
            errors.append(f"{day}: invalid source")
        if ref.get("type") != "prenom":
            pages = ref.get("calendar_sources", [])
            if len(pages) != (1 if day == "02-29" else 2):
                errors.append(f"{day}: missing annual cross-check")
            for page in pages:
                if not re.fullmatch(r"[a-f0-9]{64}", page.get("source_sha256", "")):
                    errors.append(f"{day}: missing snapshot hash")
                if not re.fullmatch(r"https://doxologia\.ro/calendar-ortodox/(2024|2026)\d{2}", page.get("source", "")):
                    errors.append(f"{day}: invalid annual source")
    if covered != EXPECTED_DAYS:
        errors.append("RO: provenance must cover all 366 dates")
    for day, entries in data.items():
        seen = set()
        if not isinstance(entries, list) or not entries:
            errors.append(f"{day}: empty or invalid list")
            continue
        for entry in entries:
            if not isinstance(entry, dict) or set(entry) != {"name", "source_type", "type"}:
                errors.append(f"{day}: invalid entry format")
                continue
            name = entry["name"]
            if not isinstance(name, str) or not name.strip():
                errors.append(f"{day}: invalid name")
                continue
            if name != name.strip() or name.casefold() in seen:
                errors.append(f"{day}: empty or duplicate name")
            seen.add(name.casefold())
            if unicodedata.normalize("NFC", name) != name or any(c in name for c in "şţŞŢ"):
                errors.append(f"{day}: invalid Romanian Unicode")
            if entry["type"] not in {"prenom", "saint", "sainte", "fete"} or entry["source_type"] != entry["type"]:
                errors.append(f"{day}: invalid category")
        if len(", ".join(e["name"] for e in entries[:5])) > 255:
            errors.append(f"{day}: displayed state exceeds 255 characters")
    return errors


def main() -> int:
    data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    errors = validate_calendar(data, sources)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"RO OK: {len(data)} dates, {sum(map(len, data.values()))} documented entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
