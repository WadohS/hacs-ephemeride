"""Romanian Orthodox calendar, localization, and integration wiring offline."""
import copy
from datetime import date, datetime, timedelta, timezone
import json
import sys
import types
import unittest
from unittest.mock import patch

import test_polish_support as support
from scripts.validate_romanian_name_days import (
    CALENDAR_PATH, SOURCES_PATH, expected_calendar, validate_calendar,
)

const = support.const
liturgical = support.liturgical


class RomanianCalendarTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))

    def test_calendar_and_provenance(self):
        self.assertEqual(validate_calendar(self.data, self.sources), [])
        self.assertEqual(self.data, expected_calendar(self.sources))
        self.assertEqual(len(self.data), 366)

    def test_exact_json_serialization(self):
        self.assertEqual(CALENDAR_PATH.read_text(encoding="utf-8"),
                         json.dumps(self.data, ensure_ascii=False, indent=2) + "\n")

    def test_invalid_date_missing_source_wrong_category_and_duplicate(self):
        for mutate in (
            lambda d: d.pop("02-29"),
            lambda d: d.update({"02-30": d["02-29"]}),
            lambda d: d["01-01"][0].update(type="saint"),
            lambda d: d["01-01"].append(copy.deepcopy(d["01-01"][0])),
        ):
            data = copy.deepcopy(self.data)
            mutate(data)
            self.assertTrue(validate_calendar(data, self.sources))
        for field in ("source", "calendar_sources"):
            sources = copy.deepcopy(self.sources)
            ref = next(r for r in sources["references"] if r["type"] != "prenom")
            ref.pop(field)
            self.assertTrue(validate_calendar(self.data, sources))

    def test_local_names_and_types(self):
        for day, name, category in (
            ("01-07", "Ionuț", "prenom"), ("05-21", "Elena", "prenom"),
            ("06-29", "Petru", "prenom"), ("08-15", "Maria", "prenom"),
            ("11-30", "Andreea", "prenom"), ("12-06", "Nicolae", "prenom"),
            ("12-27", "Ștefan", "prenom"),
            ("10-14", "Sfânta Cuvioasă Parascheva de la Iași", "sainte"),
        ):
            self.assertIn({"name": name, "source_type": category, "type": category}, self.data[day])

    def test_all_days_build_payload_with_five_entry_limit(self):
        for entries in self.data.values():
            payload = support.data_helpers.build_day_payload(entries, "ro")
            self.assertEqual(payload["names"], [e["name"] for e in entries[:5]])
            self.assertLessEqual(len(", ".join(payload["names"])), 255)
        payload = support.data_helpers.build_day_payload([], "ro")
        self.assertEqual(payload["first"], "Necunoscut")
        self.assertTrue(all(c["first"] == "Necunoscut" for c in payload["by_category"].values()))
        self.assertEqual(support.data_helpers.normalize_entry({}, "ro")["name"], "Necunoscut")

    def test_registration_translation_and_titles(self):
        self.assertIn("ro", const.SUPPORTED_LANGUAGES)
        self.assertEqual(const.LANGUAGE_OPTIONS["ro"], "Română")
        self.assertEqual(set(const.ENTITY_TITLES["ro"]), {"general", *const.CATEGORY_SENSOR_KEYS})
        def keys(obj):
            return {k: keys(v) if isinstance(v, dict) else "string" for k, v in obj.items()}
        ro = json.loads((support.COMPONENT / "translations/ro.json").read_text())
        en = json.loads((support.COMPONENT / "translations/en.json").read_text())
        self.assertEqual(keys(ro), keys(en))

    def test_orthodox_easter_known_dates(self):
        for year, month, day in (
            (2024, 5, 5), (2025, 4, 20), (2026, 4, 12), (2027, 5, 2),
            (2028, 4, 16), (2030, 4, 28), (2100, 5, 2),
        ):
            self.assertEqual(liturgical.compute_orthodox_easter_sunday(year), date(year, month, day))
        for year in range(1900, 2201):
            self.assertEqual(liturgical.compute_orthodox_easter_sunday(year).weekday(), 6)

    def test_documented_movable_dates(self):
        for ref in self.sources["movable_date_checks"]:
            days = liturgical.get_movable_liturgical_days(ref["year"], "ro")
            for key in ("easter", "ascension", "pentecost"):
                self.assertIn(liturgical.LITURGICAL_LABELS["ro"][key][0],
                              [e["name"] for e in days[ref[key]]])

    def test_offsets_and_no_catholic_observances(self):
        for year in range(2024, 2036):
            days = liturgical.get_movable_liturgical_days(year, "ro")
            easter = liturgical.compute_orthodox_easter_sunday(year)
            for key, offset in (("lent_start", -48), ("palm_sunday", -7),
                                ("ascension", 39), ("pentecost", 49), ("all_saints", 56)):
                self.assertIn(liturgical.LITURGICAL_LABELS["ro"][key][0],
                              [e["name"] for e in days[(easter + timedelta(days=offset)).strftime("%m-%d")]])
        self.assertFalse({"ash_wednesday", "corpus_christi", "sacred_heart", "advent_1"}
                         & liturgical.LITURGICAL_LABELS["ro"].keys())

    def test_florii_names_move_and_never_appear_as_fixed_entries(self):
        expected = self.sources["movable_names"]["names"]
        self.assertEqual(list(liturgical.ROMANIAN_FLORII_NAMES), expected)
        for year, day in ((2026, "04-05"), (2028, "04-09"), (2024, "04-28")):
            entries = liturgical.get_movable_liturgical_days(year, "ro")[day]
            self.assertEqual([e["name"] for e in entries if e["type"] == "prenom"], expected)
        self.assertFalse(set(expected) & {e["name"] for es in self.data.values() for e in es})

    def test_leap_day_transfer_only_in_common_years(self):
        names = self.sources["common_year_transfer"]["names"]
        self.assertEqual([e["name"] for e in self.data["02-29"]], names)
        self.assertEqual(list(liturgical.ROMANIAN_LEAP_DAY_SAINTS), names)
        for year in (2025, 2026, 2100):
            self.assertEqual([e["name"] for e in liturgical.get_movable_liturgical_days(year, "ro")["02-28"]], names)
        for year in (2024, 2028):
            entries = liturgical.get_movable_liturgical_days(year, "ro").get("02-28", [])
            self.assertFalse(set(names) & {e["name"] for e in entries})


class RomanianIntegrationTests(unittest.IsolatedAsyncioTestCase):
    ha_modules = support.PolishIntegrationWiringTests.ha_modules

    async def coordinator(self, now):
        class Hass:
            async def async_add_executor_job(self, fn, *args):
                return fn(*args)
        with patch.dict(sys.modules, self.ha_modules(now)):
            runtime = support.load("runtime_ro", "__init__.py")
            entry = types.SimpleNamespace(options={"language": "ro"}, data={"language": "pl"})
            coordinator = runtime.EphemerideDataUpdateCoordinator(Hass(), entry)
            return await coordinator._async_update_data()

    async def test_config_and_options(self):
        with patch.dict(sys.modules, self.ha_modules(datetime(2026, 12, 7))):
            module = support.load("config_flow_ro", "config_flow.py")
            flow = module.EphemerideConfigFlow()
            self.assertEqual((await flow.async_step_user())["data_schema"]["language"]["ro"], "Română")
            self.assertEqual((await flow.async_step_user({"language": "ro"}))["data"], {"language": "ro"})
            options = module.OptionsFlowHandler(types.SimpleNamespace(options={}, data={"language": "pl"}))
            self.assertEqual((await options.async_step_init())["data_schema"]["language"]["ro"], "Română")
            self.assertEqual((await options.async_step_init({"language": "ro"}))["data"]["language"], "ro")

    async def test_coordinator_options_priority_and_florii(self):
        payload = await self.coordinator(datetime(2026, 4, 5, 12, tzinfo=timezone.utc))
        self.assertEqual(payload["langue"], "ro")
        self.assertIn("Florin", payload["details_aujourdhui"]["by_category"]["prenom"]["names"])
        self.assertIn("Floriile", payload["details_aujourdhui"]["by_category"]["fete"]["first"])

    async def test_year_rollover_and_leap_day(self):
        payload = await self.coordinator(datetime(2026, 12, 31, 12, tzinfo=timezone.utc))
        self.assertIn("Vasile", payload["details_demain"]["by_category"]["prenom"]["names"])
        payload = await self.coordinator(datetime(2028, 2, 28, 12, tzinfo=timezone.utc))
        self.assertIn("Sfântul Cuvios Gherman din Dobrogea", payload["details_demain"]["by_category"]["saint"]["names"])
        payload = await self.coordinator(datetime(2026, 2, 28, 12, tzinfo=timezone.utc))
        self.assertIn("Sfântul Cuvios Gherman din Dobrogea", payload["details_aujourdhui"]["by_category"]["saint"]["names"])

    async def test_sensors_preserve_identifiers_and_use_romanian_titles(self):
        payload = await self.coordinator(datetime(2026, 1, 7, 12, tzinfo=timezone.utc))
        with patch.dict(sys.modules, self.ha_modules(datetime(2026, 1, 7))):
            sensors = support.load("sensor_ro", "sensor.py")
            for definition in sensors.SENSOR_DEFINITIONS:
                args = (types.SimpleNamespace(data=payload), types.SimpleNamespace(entry_id="existing"))
                tail = (definition["category"], definition["unique"], definition["key"])
                ro = sensors.EphemerideSensor(*args, "ro", *tail)
                pl = sensors.EphemerideSensor(*args, "pl", *tail)
                self.assertEqual(ro._attr_unique_id, pl._attr_unique_id)
                self.assertEqual(ro._attr_suggested_object_id, pl._attr_suggested_object_id)
                self.assertEqual(ro._attr_name, const.ENTITY_TITLES["ro"][definition["key"]])
                self.assertEqual(ro.extra_state_attributes["langue"], "ro")
                if definition["key"] == "prenom":
                    self.assertEqual(ro.state, "Ioan, Ioana, Ion, Ionuț, Ionela")
