#!/usr/bin/env python3
"""Check French calendar structure and reviewed name-day records, offline."""
from __future__ import annotations

import calendar
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CALENDAR_PATH = ROOT / "custom_components/ephemeride/languages/fr.json"
SOURCES_PATH = ROOT / "docs/french-name-days-sources.json"
EXPECTED_DAYS = {
    f"{month:02}-{day:02}"
    for month in range(1, 13)
    for day in range(1, calendar.monthrange(2028, month)[1] + 1)
}
ALLOWED_TYPES = {"saint", "sainte", "prenom", "fete", "date_religieuse", "autre"}


def normalize_name(name: str) -> str:
    """Compare names without case, accent, hyphen or spacing differences."""
    decomposed = unicodedata.normalize("NFD", name.casefold())
    return "".join(char for char in decomposed if char.isalnum() and not unicodedata.combining(char))


def validate_calendar(data: dict, references: list[dict]) -> list[str]:
    """Return structural errors and regressions, without asserting exhaustivity."""
    errors = []
    for day in sorted(EXPECTED_DAYS - data.keys()):
        errors.append(f"{day}: date manquante")
    for day in sorted(data.keys() - EXPECTED_DAYS):
        errors.append(f"{day}: date invalide")

    names_by_day = {}
    for day, entries in data.items():
        if not isinstance(entries, list) or not entries:
            errors.append(f"{day}: liste vide ou invalide")
            continue
        seen = set()
        names_by_day[day] = {}
        for entry in entries:
            if not isinstance(entry, dict) or not isinstance(entry.get("name"), str):
                errors.append(f"{day}: entree invalide")
                continue
            name = entry["name"]
            normalized = normalize_name(name)
            if not normalized:
                errors.append(f"{day}: nom vide")
            if normalized in seen:
                errors.append(f"{day}: doublon {name}")
            seen.add(normalized)
            names_by_day[day][name] = entry
            if entry.get("type") not in ALLOWED_TYPES:
                errors.append(f"{day}: categorie invalide pour {name}")

    reviewed = set()
    for reference in references:
        day, name = reference["day"], reference["name"]
        key = (day, normalize_name(name))
        if key in reviewed:
            errors.append(f"{day}: reference en double pour {name}")
        reviewed.add(key)
        if not reference.get("source", "").startswith("https://"):
            errors.append(f"{day}: source manquante pour {name}")
        entry = names_by_day.get(day, {}).get(name)
        if not entry or entry.get("type") != "prenom" or entry.get("source_type") != "prenom":
            errors.append(f"{day}: prenom reference absent ou mal classe: {name}")

    for day, name in (("12-07", "Ambre"), ("09-15", "Lola"), ("11-10", "Noa")):
        entry = names_by_day.get(day, {}).get(name)
        if not entry or entry.get("type") != "prenom":
            errors.append(f"{day}: regression pour {name}")
    for name in ("Benoît-Joseph", "Bernadette", "Druon"):
        if name in names_by_day.get("02-29", {}):
            errors.append(f"02-29: date erronee pour {name}")
        if name not in names_by_day.get("04-16", {}):
            errors.append(f"04-16: date attestee manquante pour {name}")
    return errors


def main() -> int:
    data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
    references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["entries"]
    errors = validate_calendar(data, references)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"FR OK: {len(data)} dates, {len(references)} ajouts sources, aucun doublon par date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
