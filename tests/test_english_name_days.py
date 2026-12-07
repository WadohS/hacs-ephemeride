"""Offline checks for English name forms and patron assignments."""
import copy
import json
import unittest

from scripts.validate_english_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar


class EnglishNameDaysTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.families = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["families"]

    def test_calendar_and_documented_name_forms(self):
        self.assertEqual(validate_calendar(self.data, self.families), [])

    def test_missing_variant_is_detected(self):
        self.data["07-03"] = [entry for entry in self.data["07-03"] if entry["name"] != "Tom"]
        self.assertTrue(any("Tom" in error for error in validate_calendar(self.data, self.families)))

    def test_given_name_is_not_a_new_saint(self):
        entry = next(entry for entry in self.data["07-03"] if entry["name"] == "Tom")
        entry["type"] = "saint"
        self.assertTrue(any("Tom" in error for error in validate_calendar(self.data, self.families)))

    def test_missing_patron_is_detected(self):
        self.data["06-24"] = [entry for entry in self.data["06-24"] if entry["name"] != "John the Baptist"]
        self.assertTrue(any("missing patron" in error for error in validate_calendar(self.data, self.families)))

    def test_both_source_types_are_required(self):
        for field in ("name_source", "feast_source"):
            with self.subTest(field=field):
                families = copy.deepcopy(self.families)
                families[0][field] = ""
                self.assertTrue(any(field in error for error in validate_calendar(self.data, families)))

    def test_duplicate_name_is_detected(self):
        self.data["07-03"].append({"name": "TOM", "type": "prenom"})
        self.assertTrue(any("duplicate" in error for error in validate_calendar(self.data, self.families)))

    def test_leap_day_cannot_be_replaced_by_an_invalid_date(self):
        self.data["02-30"] = self.data.pop("02-29")
        errors = validate_calendar(self.data, self.families)
        self.assertIn("02-29: missing date", errors)
        self.assertIn("02-30: invalid date", errors)

    def test_titles_are_not_names(self):
        self.data["01-17"].append({"name": "Abbot", "type": "saint"})
        self.assertIn("01-17: obsolete entry Abbot", validate_calendar(self.data, self.families))

    def test_regional_and_historical_dates_are_preserved(self):
        self.assertEqual(self.data["03-01"][0]["name"], "David")
        self.assertEqual(self.data["06-14"][0]["name"], "Basil the Great")
        self.assertEqual(self.data["03-12"][0]["name"], "Gregory the Great")
        self.assertEqual(self.data["09-03"][0]["name"], "Gregory the Great")

    def test_french_ambre_does_not_automatically_become_english_amber(self):
        self.assertEqual(self.data["12-07"][0]["name"], "Ambrose")
        self.assertNotIn("Amber", [entry["name"] for entry in self.data["12-07"]])


if __name__ == "__main__":
    unittest.main()
