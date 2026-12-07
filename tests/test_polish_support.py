"""Polish data, localization and integration wiring (HA API doubles, offline)."""
import copy
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import patch

from scripts.validate_polish_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components/ephemeride"
PACKAGE = "_ephemeride_polish_tests"
package = types.ModuleType(PACKAGE)
package.__path__ = [str(COMPONENT)]
sys.modules[PACKAGE] = package


def load(name, filename):
    spec = importlib.util.spec_from_file_location(f"{PACKAGE}.{name}", COMPONENT / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


const = load("const", "const.py")
data_helpers = load("data", "data.py")
liturgical = load("liturgical", "liturgical.py")


class PolishCalendarTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))

    def test_calendar_and_provenance(self):
        self.assertEqual(validate_calendar(self.data, self.sources), [])

    def test_all_entries_have_exact_runtime_format(self):
        for entries in self.data.values():
            for entry in entries:
                self.assertEqual(set(entry), {"name", "source_type", "type"})
                self.assertEqual(entry["source_type"], entry["type"])

    def test_all_366_dates_have_given_names_not_invented_saints(self):
        for entries in self.data.values():
            self.assertTrue(any(e["type"] == "prenom" for e in entries))
            self.assertFalse(any(e["type"] in {"saint", "sainte"} for e in entries))

    def test_nominative_names_and_polish_characters(self):
        for day, name in (
            ("01-01", "Mieczysław"), ("03-19", "Józef"), ("04-23", "Wojciech"),
            ("05-08", "Stanisław"), ("10-18", "Łukasz"), ("12-24", "Ewa"),
        ):
            self.assertIn(name, [e["name"] for e in self.data[day]])
        self.assertNotIn("Mieczysława", [e["name"] for e in self.data["01-01"]])

    def test_leap_day_uses_cross_checked_names(self):
        self.assertEqual([e["name"] for e in self.data["02-29"]], ["Oswald", "Antonia", "August"])
        ref = next(r for r in self.sources["references"] if r["day"] == "02-29")
        self.assertEqual(len(ref["cross_checks"]), 2)

    def test_invalid_calendar_date(self):
        self.data["02-30"] = self.data.pop("02-29")
        self.assertIn("PL: missing or invalid calendar dates", validate_calendar(self.data, self.sources))

    def test_missing_provenance_date(self):
        self.sources["references"].pop()
        self.assertIn("PL: provenance must cover all 366 dates", validate_calendar(self.data, self.sources))

    def test_source_url_and_hash_are_required(self):
        for field in ("source", "source_sha256"):
            sources = copy.deepcopy(self.sources)
            sources["references"][0][field] = ""
            self.assertTrue(validate_calendar(self.data, sources))

    def test_missing_name_or_wrong_type(self):
        self.data["01-01"][0]["type"] = "saint"
        self.assertTrue(validate_calendar(self.data, self.sources))

    def test_duplicate_is_detected(self):
        self.data["01-01"].append(copy.deepcopy(self.data["01-01"][0]))
        self.assertIn("01-01: empty or duplicate name", validate_calendar(self.data, self.sources))

    def test_every_day_runs_through_real_payload_builder(self):
        for entries in self.data.values():
            payload = data_helpers.build_day_payload(entries, "pl")
            self.assertEqual(payload["names"], [e["name"] for e in entries[:5]])
            self.assertEqual(payload["by_category"]["prenom"]["count"], sum(e["type"] == "prenom" for e in entries))
            self.assertLessEqual(len(", ".join(payload["names"])), 255)

    def test_polish_unknown_states(self):
        payload = data_helpers.build_day_payload([], "pl")
        self.assertEqual(payload["first"], "Nieznane")
        self.assertTrue(all(c["first"] == "Nieznane" for c in payload["by_category"].values()))
        self.assertEqual(data_helpers.normalize_entry({}, "pl")["name"], "Nieznane")

    def test_existing_locale_empty_payloads_unchanged(self):
        for lang in ("fr", "en", "de", "es", "it", "pt"):
            self.assertEqual(data_helpers.build_day_payload([], lang)["first"], "Inconnu")

    def test_translation_has_same_keys_as_english(self):
        def keys(value, prefix=""):
            result = set()
            for key, child in value.items():
                path = prefix + "." + key
                result.add(path)
                if isinstance(child, dict):
                    result.update(keys(child, path))
                else:
                    self.assertIsInstance(child, str)
                    self.assertTrue(child.strip())
            return result
        pl = json.loads((COMPONENT / "translations/pl.json").read_text())
        en = json.loads((COMPONENT / "translations/en.json").read_text())
        self.assertEqual(keys(pl), keys(en))

    def test_language_registration_and_sensor_titles(self):
        self.assertIn("pl", const.SUPPORTED_LANGUAGES)
        self.assertEqual(const.LANGUAGE_OPTIONS["pl"], "Polski")
        self.assertEqual(set(const.ENTITY_TITLES["pl"]), {"general", *const.CATEGORY_SENSOR_KEYS})
        self.assertEqual(const.ENTITY_TITLES["pl"]["prenom"], "Imieniny")

    def test_registered_languages_have_calendar_and_translation_files(self):
        from scripts.validate_languages import SUPPORTED_LANGUAGES
        self.assertEqual(const.SUPPORTED_LANGUAGES, SUPPORTED_LANGUAGES)
        self.assertEqual(set(const.SUPPORTED_LANGUAGES), set(const.LANGUAGE_OPTIONS))
        for language in const.SUPPORTED_LANGUAGES:
            self.assertTrue((COMPONENT / f"languages/{language}.json").is_file())
            self.assertTrue((COMPONENT / f"translations/{language}.json").is_file())
            self.assertIn(language, const.ENTITY_TITLES)
            self.assertIn(language, const.UNKNOWN_STATE)
            self.assertIn(language, liturgical.LITURGICAL_LABELS)

    def test_all_movable_events_have_polish_labels(self):
        self.assertEqual(set(liturgical.LITURGICAL_LABELS["pl"]), set(liturgical.LITURGICAL_LABELS["fr"]))
        self.assertEqual(sum(map(len, liturgical.get_movable_liturgical_days(2026, "pl").values())), 16)

    def test_polish_movable_dates_2026(self):
        days = liturgical.get_movable_liturgical_days(2026, "pl")
        for day, name in {
            "02-18": "Środa Popielcowa", "04-05": "Wielkanoc",
            "05-17": "Wniebowstąpienie Pańskie", "05-24": "Zesłanie Ducha Świętego",
            "06-04": "Boże Ciało", "11-22": "Jezusa Chrystusa, Króla Wszechświata",
            "11-29": "I Niedziela Adwentu",
        }.items():
            self.assertIn(name, [e["name"] for e in days[day]])

    def test_polish_ascension_does_not_change_other_locales(self):
        for lang in ("fr", "en", "de", "es", "it", "pt"):
            self.assertIn("05-14", liturgical.get_movable_liturgical_days(2026, lang))
        self.assertNotIn("05-14", liturgical.get_movable_liturgical_days(2026, "pl"))

    def test_polish_christ_king_is_sunday_before_advent(self):
        for year in range(2024, 2036):
            days = liturgical.get_movable_liturgical_days(year, "pl")
            event_dates = {
                entry["name"]: datetime.strptime(f"{year}-{day}", "%Y-%m-%d")
                for day, entries in days.items() for entry in entries
            }
            advent = event_dates["I Niedziela Adwentu"]
            king = event_dates["Jezusa Chrystusa, Króla Wszechświata"]
            self.assertEqual((advent - king).days, 7)
            self.assertEqual(king.weekday(), 6)


def fake_module(name, **values):
    module = types.ModuleType(name)
    module.__dict__.update(values)
    return module


class PolishIntegrationWiringTests(unittest.IsolatedAsyncioTestCase):
    """Exercise actual integration methods without claiming a live HA test."""

    def ha_modules(self, now):
        class Coordinator:
            def __init__(self, hass, *args, **kwargs):
                self.hass = hass

        class Flow:
            def __init_subclass__(cls, **kwargs):
                super().__init_subclass__()

            def _async_current_entries(self):
                return []

            def async_show_form(self, **kwargs):
                return kwargs

            def async_create_entry(self, **kwargs):
                return kwargs

        class CoordinatorEntity:
            def __init__(self, coordinator):
                self.coordinator = coordinator

        class SensorEntity:
            pass

        class RestoreEntity:
            pass

        return {
            "homeassistant": fake_module("homeassistant"),
            "homeassistant.config_entries": fake_module("config_entries", ConfigEntry=object, ConfigFlow=Flow, OptionsFlow=Flow),
            "homeassistant.const": fake_module("const", Platform=types.SimpleNamespace(SENSOR="sensor")),
            "homeassistant.core": fake_module("core", HomeAssistant=object, callback=lambda f: f),
            "homeassistant.helpers": fake_module("helpers", entity_registry=types.SimpleNamespace()),
            "homeassistant.helpers.update_coordinator": fake_module("update_coordinator", DataUpdateCoordinator=Coordinator, CoordinatorEntity=CoordinatorEntity, UpdateFailed=RuntimeError),
            "homeassistant.components": fake_module("components"),
            "homeassistant.components.sensor": fake_module("sensor", SensorEntity=SensorEntity),
            "homeassistant.helpers.entity": fake_module("entity", DeviceInfo=lambda **kwargs: kwargs),
            "homeassistant.helpers.entity_platform": fake_module("entity_platform", AddEntitiesCallback=object),
            "homeassistant.helpers.restore_state": fake_module("restore_state", RestoreEntity=RestoreEntity),
            "homeassistant.util": fake_module("util", dt=types.SimpleNamespace(now=lambda: now)),
            "voluptuous": fake_module("voluptuous", Schema=lambda schema: schema, Required=lambda key, **kw: key, In=lambda values: values),
        }

    async def test_config_and_options_offer_and_store_polish(self):
        with patch.dict(sys.modules, self.ha_modules(datetime(2026, 12, 7))):
            flow_module = load("config_flow", "config_flow.py")
            flow = flow_module.EphemerideConfigFlow()
            form = await flow.async_step_user()
            self.assertEqual(form["data_schema"]["language"]["pl"], "Polski")
            self.assertEqual((await flow.async_step_user({"language": "pl"}))["data"], {"language": "pl"})
            entry = types.SimpleNamespace(options={}, data={"language": "fr"})
            options = flow_module.OptionsFlowHandler(entry)
            self.assertEqual((await options.async_step_init())["data_schema"]["language"]["pl"], "Polski")
            self.assertEqual((await options.async_step_init({"language": "pl"}))["data"]["language"], "pl")

    async def coordinator_payload(self, now):
        class Hass:
            async def async_add_executor_job(self, fn, *args):
                return fn(*args)

        with patch.dict(sys.modules, self.ha_modules(now)):
            runtime = load("runtime", "__init__.py")
            entry = types.SimpleNamespace(options={"language": "pl"}, data={"language": "fr"})
            coordinator = runtime.EphemerideDataUpdateCoordinator(Hass(), entry)
            payload = await coordinator._async_update_data()
            self.assertEqual(payload["langue"], "pl")
            return payload

    async def test_real_coordinator_reads_polish_file_and_leap_day(self):
        payload = await self.coordinator_payload(datetime(2028, 2, 28, 12, tzinfo=timezone.utc))
        self.assertEqual(payload["details_demain"]["by_category"]["prenom"]["names"], ["Oswald", "Antonia", "August"])

    async def test_real_coordinator_handles_year_rollover(self):
        payload = await self.coordinator_payload(datetime(2026, 12, 31, 12, tzinfo=timezone.utc))
        self.assertIn("Mieczysław", payload["details_demain"]["by_category"]["prenom"]["names"])

    async def test_real_coordinator_merges_polish_movable_feasts(self):
        payload = await self.coordinator_payload(datetime(2026, 5, 17, 12, tzinfo=timezone.utc))
        self.assertIn("Wniebowstąpienie Pańskie", payload["details_aujourdhui"]["by_category"]["fete"]["names"])
        self.assertNotIn("Ascension", payload["tous_saints_aujourdhui"])

    async def test_real_sensor_states_and_language_independent_identifiers(self):
        payload = await self.coordinator_payload(datetime(2026, 3, 19, 12, tzinfo=timezone.utc))
        with patch.dict(sys.modules, self.ha_modules(datetime(2026, 3, 19))):
            sensors = load("sensor", "sensor.py")
            entry = types.SimpleNamespace(entry_id="existing-entry")
            coordinator = types.SimpleNamespace(data=payload)
            by_key = {}
            for definition in sensors.SENSOR_DEFINITIONS:
                args = (coordinator, entry)
                tail = (definition["category"], definition["unique"], definition["key"])
                pl = sensors.EphemerideSensor(*args, "pl", *tail)
                fr = sensors.EphemerideSensor(*args, "fr", *tail)
                self.assertEqual(pl._attr_unique_id, fr._attr_unique_id)
                self.assertEqual(pl._attr_suggested_object_id, fr._attr_suggested_object_id)
                self.assertEqual(pl._attr_name, const.ENTITY_TITLES["pl"][definition["key"]])
                by_key[definition["key"]] = pl
            self.assertEqual(len(by_key), 7)
            self.assertEqual(by_key["prenom"].state, "Józef, Bogdan")
            self.assertEqual(by_key["saint"].state, "Nieznane")
            self.assertEqual(by_key["prenom"].extra_state_attributes["langue"], "pl")


if __name__ == "__main__":
    unittest.main()
