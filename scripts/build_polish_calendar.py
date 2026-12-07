#!/usr/bin/env python3
"""Build the Polish runtime JSON from the reviewed offline provenance record."""
from __future__ import annotations

import json

from validate_polish_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar


def main() -> int:
    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    data = {
        ref["day"]: [
            {"name": name, "source_type": "prenom", "type": "prenom"}
            for name in ref["names"]
        ]
        for ref in sources["references"]
    }
    for feast in sources["fixed_feasts"]:
        data[feast["day"]].append(
            {"name": feast["name"], "source_type": "fete", "type": "fete"}
        )
    errors = validate_calendar(data, sources)
    if errors:
        raise ValueError("\n".join(errors))
    CALENDAR_PATH.write_text(
        json.dumps(dict(sorted(data.items())), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Built {CALENDAR_PATH.name}: {len(data)} dates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
