"""Regression checks for Catholic German name-day forms and regional dates."""
import copy
import json
import unittest

from scripts.validate_german_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar


class GermanNameDaysTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["references"]

    def test_calendar_and_documented_pairs(self):
        self.assertEqual(validate_calendar(self.data, self.references), [])

    def test_missing_given_name_is_detected(self):
        self.data["03-19"] = [e for e in self.data["03-19"] if e["name"] != "Sepp"]
        self.assertIn("03-19: missing or misclassified given name Sepp", validate_calendar(self.data, self.references))

    def test_new_forms_are_not_reclassified_as_saints(self):
        for field in ("type", "source_type"):
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                next(e for e in data["01-20"] if e["name"] == "Basti")[field] = "saint"
                self.assertIn("01-20: missing or misclassified given name Basti", validate_calendar(data, self.references))

    def test_source_patron_and_explanation_are_required(self):
        for field in ("source", "patron", "basis"):
            with self.subTest(field=field):
                refs = copy.deepcopy(self.references)
                refs[0][field] = ""
                self.assertTrue(validate_calendar(self.data, refs))

    def test_source_protocol_host_and_path_are_checked(self):
        for url in (
            "http://www2.bistum-augsburg.de/heilige-des-tages/kalender/test",
            "https://example.com/heilige-des-tages/kalender/test",
            "https://www2.bistum-augsburg.de/",
        ):
            with self.subTest(url=url):
                refs = copy.deepcopy(self.references)
                refs[0]["source"] = url
                self.assertIn("01-17: missing or invalid diocesan source", validate_calendar(self.data, refs))

    def test_existing_anchor_is_required_when_recorded(self):
        self.references[0]["anchor"] = "Unknown"
        self.assertIn("01-17: missing anchor Unknown", validate_calendar(self.data, self.references))

    def test_marian_anchor_need_not_be_a_saint_entry(self):
        reference = next(r for r in self.references if r["day"] == "09-12")
        self.assertEqual(reference["anchor"], "Maria Namen")
        self.assertEqual(self.data["09-12"][0]["type"], "fete")
        self.assertEqual(validate_calendar(self.data, [reference]), [])

    def test_jonas_is_not_attached_to_the_unrelated_matthew_patron(self):
        reference = next(r for r in self.references if r["day"] == "09-21")
        self.assertEqual(reference["patron"], "Jonas, Prophet")
        self.assertNotIn("anchor", reference)
        self.assertEqual(validate_calendar(self.data, [reference]), [])

    def test_duplicate_reference_is_detected(self):
        self.references.append(copy.deepcopy(self.references[0]))
        self.assertTrue(any("duplicate reference" in error for error in validate_calendar(self.data, self.references)))

    def test_case_duplicate_is_detected(self):
        self.data["03-19"].append({"name": "SEPP", "type": "prenom", "source_type": "prenom"})
        self.assertIn("03-19: empty or duplicate name SEPP", validate_calendar(self.data, self.references))

    def test_leap_day_cannot_be_replaced_by_an_invalid_date(self):
        self.data["02-30"] = self.data.pop("02-29")
        errors = validate_calendar(self.data, self.references)
        self.assertIn("02-29: missing date", errors)
        self.assertIn("02-30: invalid date", errors)

    def test_german_matthias_and_elisabeth_dates_are_preserved(self):
        self.assertEqual(self.data["02-24"][0]["name"], "Matthias")
        for name in ("Mats", "Mattes", "Mathis", "Thies"):
            self.assertIn(name, [e["name"] for e in self.data["02-24"]])
            self.assertNotIn(name, [e["name"] for e in self.data["05-14"]])
        for name in ("Ella", "Elsa", "Bettina"):
            self.assertIn(name, [e["name"] for e in self.data["11-19"]])
            self.assertNotIn(name, [e["name"] for e in self.data["11-17"]])

    def test_other_local_or_historical_dates_are_not_deleted(self):
        for day, name in (
            ("07-02", "Mariä Heimsuchung"), ("09-25", "Klaus"),
            ("03-06", "Nicole"), ("08-16", "Stefan"), ("08-16", "Stephanie"),
        ):
            self.assertIn(name, [e["name"] for e in self.data[day]])

    def test_no_forced_harmonization_of_hanna_and_hannah(self):
        names = {e["name"] for entries in self.data.values() for e in entries}
        self.assertNotIn("Hanna", names)
        self.assertNotIn("Hannah", names)

    def test_original_first_entries_are_preserved(self):
        for day, name in {
            "01-17": "Anton", "01-20": "Fabian", "03-19": "Josef",
            "06-24": "Johannes der Täufer", "09-12": "Maria Namen",
            "11-19": "Elisabeth", "12-06": "Nikolaus", "12-26": "Stephan",
        }.items():
            self.assertEqual(self.data[day][0]["name"], name)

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
