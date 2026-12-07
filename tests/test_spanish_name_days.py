"""Regression checks for Spain-oriented name days and documented regional usages."""
import copy
import json
import unittest

from scripts.validate_spanish_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar


class SpanishNameDaysTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["references"]

    def test_calendar_and_documented_pairs(self):
        self.assertEqual(validate_calendar(self.data, self.references), [])

    def test_missing_name_is_detected(self):
        self.data["09-15"] = [e for e in self.data["09-15"] if e["name"] != "Lola"]
        self.assertTrue(any("Lola" in error for error in validate_calendar(self.data, self.references)))

    def test_variants_are_given_names_not_new_saints(self):
        for field in ("type", "source_type"):
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                next(e for e in data["12-08"] if e["name"] == "Concha")[field] = "sainte"
                self.assertIn("12-08: missing or misclassified given name Concha", validate_calendar(data, self.references))

    def test_source_explanation_and_method_are_required(self):
        for field, value in (("sources", []), ("basis", ""), ("method", "")):
            with self.subTest(field=field):
                refs = copy.deepcopy(self.references)
                refs[0][field] = value
                self.assertTrue(validate_calendar(self.data, refs))

    def test_invalid_source_host_or_protocol_is_detected(self):
        for url in ("http://www.guiainfantil.com/test", "https://example.com/test"):
            with self.subTest(url=url):
                refs = copy.deepcopy(self.references)
                refs[0]["sources"] = [url]
                self.assertIn("01-01: missing or invalid sources", validate_calendar(self.data, refs))

    def test_documented_variant_requires_its_anchor(self):
        ref = next(r for r in self.references if r["names"] == ["Pepa"])
        ref["anchor"] = "Unknown"
        self.assertIn("03-19: missing variant anchor Unknown", validate_calendar(self.data, self.references))

    def test_duplicate_reference_is_detected(self):
        self.references.append(copy.deepcopy(self.references[0]))
        self.assertTrue(any("duplicate reference" in error for error in validate_calendar(self.data, self.references)))

    def test_case_and_accent_duplicates_are_detected(self):
        self.data["01-17"].append({"name": "ANTON", "type": "prenom", "source_type": "prenom"})
        self.assertIn("01-17: empty or duplicate name ANTON", validate_calendar(self.data, self.references))

    def test_leap_day_cannot_be_replaced_by_an_invalid_date(self):
        self.data["02-30"] = self.data.pop("02-29")
        errors = validate_calendar(self.data, self.references)
        self.assertIn("02-29: missing date", errors)
        self.assertIn("02-30: invalid date", errors)

    def test_regional_forms_and_alternative_dates(self):
        expected = {
            "02-12": ["Laia"], "12-10": ["Laia"], "04-23": ["Jordi", "Gorka"],
            "12-03": ["Xabier", "Xavier", "Javi"], "02-14": ["Valentina"],
            "07-25": ["Valentina"],
        }
        for day, names in expected.items():
            with self.subTest(day=day):
                self.assertTrue(set(names) <= {e["name"] for e in self.data[day]})

    def test_marian_traditions_are_not_mechanical_translations(self):
        self.assertIn("Macarena", [e["name"] for e in self.data["12-18"]])
        self.assertNotIn("Macarena", [e["name"] for e in self.data["04-01"]])
        self.assertIn("Carmela", [e["name"] for e in self.data["07-16"]])
        self.assertNotIn("Carmine", [e["name"] for e in self.data["07-16"]])
        self.assertFalse(any(e["name"] == "Rocío" for entries in self.data.values() for e in entries))

    def test_existing_leading_entries_and_local_patron_dates(self):
        for day, name in {
            "01-01": "María", "07-16": "Carmen", "09-15": "Dolores de María",
            "12-08": "Inmaculada Concepción", "12-18": "Esperanza",
        }.items():
            self.assertEqual(self.data[day][0]["name"], name)
        self.assertIn("Rafael", [e["name"] for e in self.data["09-29"]])
        self.assertIn("Rafael", [e["name"] for e in self.data["10-24"]])
        self.assertIn("Covadonga", [e["name"] for e in self.data["09-08"]])
        self.assertIn("Almudena", [e["name"] for e in self.data["11-09"]])

    def test_state_length_is_checked_even_beyond_the_display_limit(self):
        self.data["01-01"].append({"name": "X" * 256, "type": "prenom", "source_type": "prenom"})
        self.assertIn("01-01: state exceeds 255 characters", validate_calendar(self.data, self.references))

    def test_empty_day_and_invalid_entry_are_detected(self):
        self.data["01-02"] = []
        self.data["01-03"].append({"type": "prenom"})
        errors = validate_calendar(self.data, self.references)
        self.assertIn("01-02: empty or invalid list", errors)
        self.assertIn("01-03: invalid entry", errors)


if __name__ == "__main__":
    unittest.main()
