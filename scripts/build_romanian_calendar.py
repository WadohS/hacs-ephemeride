#!/usr/bin/env python3
"""Rebuild the Romanian runtime calendar from its offline provenance."""
import json

from validate_romanian_name_days import CALENDAR_PATH, SOURCES_PATH, expected_calendar, validate_calendar


def main() -> int:
    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))
    data = expected_calendar(sources)
    errors = validate_calendar(data, sources)
    if errors:
        raise ValueError("\n".join(errors))
    CALENDAR_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Built {CALENDAR_PATH.name}: {len(data)} dates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
