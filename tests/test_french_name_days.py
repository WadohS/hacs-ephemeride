"""Offline regression checks for the French calendar audit."""
import copy
import json
import unittest

from scripts.validate_french_name_days import (
    CALENDAR_PATH,
    SOURCES_PATH,
    normalize_name,
    validate_calendar,
)


class FrenchNameDaysTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["entries"]

    def test_calendar_and_sourced_additions(self):
        self.assertEqual(validate_calendar(self.data, self.references), [])

    def test_all_real_dates_not_just_a_count(self):
        self.data["02-30"] = self.data.pop("02-29")
        errors = validate_calendar(self.data, self.references)
        self.assertIn("02-29: date manquante", errors)
        self.assertIn("02-30: date invalide", errors)

    def test_missing_sourced_name_is_detected(self):
        self.data["07-26"] = [entry for entry in self.data["07-26"] if entry["name"] != "Anna"]
        self.assertTrue(any("Anna" in error for error in validate_calendar(self.data, self.references)))

    def test_given_name_must_not_be_reclassified_as_saint(self):
        entry = next(entry for entry in self.data["11-10"] if entry["name"] == "Noah")
        entry["type"] = "saint"
        self.assertTrue(any("Noah" in error for error in validate_calendar(self.data, self.references)))

    def test_duplicate_with_different_accent_and_case_is_detected(self):
        self.data["12-07"].append({"name": "AMBRÉ", "type": "prenom"})
        self.assertTrue(any("doublon" in error for error in validate_calendar(self.data, self.references)))

    def test_same_name_on_different_dates_is_allowed(self):
        self.data["01-01"].append(copy.deepcopy(self.data["12-07"][0]))
        self.assertEqual(validate_calendar(self.data, self.references), [])

    def test_previous_omissions_are_protected(self):
        self.data["12-07"] = [entry for entry in self.data["12-07"] if entry["name"] != "Ambre"]
        self.assertIn("12-07: regression pour Ambre", validate_calendar(self.data, self.references))

    def test_leap_day_copy_error_is_detected(self):
        self.data["02-29"].append({"name": "Druon", "type": "prenom"})
        self.assertIn("02-29: date erronee pour Druon", validate_calendar(self.data, self.references))

    def test_missing_source_is_detected(self):
        self.references[0]["source"] = ""
        self.assertTrue(any("source manquante" in error for error in validate_calendar(self.data, self.references)))

    def test_unicode_and_hyphen_normalization(self):
        self.assertEqual(normalize_name("Jean-Baptiste"), normalize_name("JEAN BAPTISTE"))
        self.assertEqual(normalize_name("Léo"), normalize_name("Le\u0301o"))


if __name__ == "__main__":
    unittest.main()
