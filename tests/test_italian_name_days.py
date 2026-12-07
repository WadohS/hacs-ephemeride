"""Regression checks for Italian onomastico, including Marian and local usages."""
import copy
import json
import unittest

from scripts.validate_italian_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar


class ItalianNameDaysTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["references"]

    def test_calendar_and_documented_pairs(self):
        self.assertEqual(validate_calendar(self.data, self.references), [])

    def test_missing_name_is_detected(self):
        self.data["07-16"] = [e for e in self.data["07-16"] if e["name"] != "Carmela"]
        self.assertTrue(any("Carmela" in e for e in validate_calendar(self.data, self.references)))

    def test_marian_names_are_not_new_saints(self):
        for name in ("Carmela", "Carmelo", "Carmine", "Carmen"):
            entry = next(e for e in self.data["07-16"] if e["name"] == name)
            self.assertEqual((entry["type"], entry["source_type"]), ("prenom", "prenom"))
        self.data["07-16"][-1]["type"] = "saint"
        self.assertTrue(validate_calendar(self.data, self.references))

    def test_sources_and_explanation_are_required(self):
        for field in ("sources", "basis"):
            with self.subTest(field=field):
                refs = copy.deepcopy(self.references)
                refs[0][field] = [] if field == "sources" else ""
                self.assertTrue(validate_calendar(self.data, refs))

    def test_duplicate_reference_is_detected(self):
        self.references.append(copy.deepcopy(self.references[0]))
        self.assertTrue(any("duplicate reference" in e for e in validate_calendar(self.data, self.references)))

    def test_duplicate_calendar_name_is_detected(self):
        self.data["07-16"].append({"name": "CARMELA", "source_type": "prenom", "type": "prenom"})
        self.assertTrue(any("duplicate name" in e for e in validate_calendar(self.data, self.references)))

    def test_leap_day_and_invalid_dates(self):
        self.data["02-30"] = self.data.pop("02-29")
        errors = validate_calendar(self.data, self.references)
        self.assertIn("02-29: missing date", errors)
        self.assertIn("02-30: invalid date", errors)

    def test_giulia_local_alternatives_and_salvatore_devotion(self):
        for day, name in (("05-21", "Giulia"), ("05-22", "Giulia"), ("03-18", "Salvatore"), ("08-06", "Salvatore")):
            self.assertIn(name, [e["name"] for e in self.data[day]])

    def test_existing_leading_entries_and_regional_traditions(self):
        expected = {
            "01-06": "Epifania del Signore", "07-16": "Madonna del Carmine",
            "05-22": "Rita da Cascia", "08-06": "Trasfigurazione del Signore",
            "12-26": "Santo Stefano",
        }
        for day, name in expected.items():
            self.assertEqual(self.data[day][0]["name"], name)
        self.assertIn("Efisio", [e["name"] for e in self.data["05-03"]])
        self.assertTrue(any("Rosalia" in e["name"] for e in self.data["09-04"]))

    def test_no_automatic_french_assignment_or_christmas_duplicate(self):
        self.assertNotIn("Ambra", [e["name"] for e in self.data["12-07"]])
        self.assertNotIn("Natalia", [e["name"] for e in self.data["12-25"]])
        self.assertEqual(sum(e["name"] == "Natale" for e in self.data["12-25"]), 1)

    def test_home_assistant_state_length(self):
        self.data["01-01"].append({"name": "X" * 256, "source_type": "prenom", "type": "prenom"})
        self.assertIn("01-01: state exceeds 255 characters", validate_calendar(self.data, self.references))


if __name__ == "__main__":
    unittest.main()
