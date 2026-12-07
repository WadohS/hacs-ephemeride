"""Portuguese devotional names and provenance regression checks."""
import copy
import json
import unittest

from scripts.validate_portuguese_name_days import CALENDAR_PATH, SOURCES_PATH, validate_calendar


class PortugueseNameDaysTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CALENDAR_PATH.read_text(encoding="utf-8"))
        self.references = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["references"]

    def test_calendar_and_documented_pairs(self):
        self.assertEqual(validate_calendar(self.data, self.references), [])

    def test_missing_given_name_is_detected(self):
        self.data["07-16"] = self.data["07-16"][:1]
        self.assertIn("07-16: missing or misclassified given name Carmo", validate_calendar(self.data, self.references))

    def test_both_categories_must_be_given_names(self):
        for field in ("type", "source_type"):
            with self.subTest(field=field):
                data = copy.deepcopy(self.data)
                data["07-16"][-1][field] = "sainte"
                self.assertTrue(validate_calendar(data, self.references))

    def test_devotion_requires_name_and_feast_sources(self):
        for source in (
            "https://www.infopedia.pt/dicionarios/antroponimia/Maria",
            "https://liturgia.pt/santos",
        ):
            with self.subTest(source=source):
                refs = copy.deepcopy(self.references)
                refs[3]["sources"] = [source]
                self.assertIn("07-16: devotion needs name and feast sources", validate_calendar(self.data, refs))

    def test_devotion_requires_existing_anchor(self):
        self.references[3]["anchor"] = "Unknown"
        self.assertIn("07-16: missing devotion anchor Unknown", validate_calendar(self.data, self.references))

    def test_missing_explanation_or_method_is_detected(self):
        for field in ("basis", "method"):
            with self.subTest(field=field):
                refs = copy.deepcopy(self.references)
                refs[0][field] = ""
                self.assertTrue(validate_calendar(self.data, refs))

    def test_invalid_source_protocol_and_host(self):
        for source in ("http://www.infopedia.pt/test", "https://example.com/test", ""):
            with self.subTest(source=source):
                refs = copy.deepcopy(self.references)
                refs[0]["sources"] = [source]
                self.assertIn("02-11: missing or invalid sources", validate_calendar(self.data, refs))

    def test_duplicate_reference_is_detected(self):
        self.references.append(copy.deepcopy(self.references[0]))
        self.assertTrue(any("duplicate reference" in e for e in validate_calendar(self.data, self.references)))

    def test_case_and_accent_duplicates_are_detected(self):
        self.data["12-08"].append({"name": "CONCEICAO", "type": "prenom", "source_type": "prenom"})
        self.assertIn("12-08: empty or duplicate name CONCEICAO", validate_calendar(self.data, self.references))

    def test_leap_day_is_required(self):
        self.data["02-30"] = self.data.pop("02-29")
        errors = validate_calendar(self.data, self.references)
        self.assertIn("02-29: missing date", errors)
        self.assertIn("02-30: invalid date", errors)

    def test_existing_feasts_and_names_are_preserved(self):
        for day, name, category in (
            ("07-16", "Nossa Senhora do Carmo", "fete"),
            ("12-08", "Imaculada Conceição", "fete"),
            ("02-11", "Lourdes", "saint"),
            ("07-06", "Maria Goretti", "sainte"),
            ("05-13", "Fátima", "sainte"),
        ):
            self.assertEqual(self.data[day][0], {"name": name, "type": category, "source_type": category})

    def test_portuguese_compounds_are_not_split(self):
        for day, name in (
            ("02-11", "Maria de Lurdes"), ("05-13", "Maria de Fátima"),
            ("08-15", "Maria da Assunção"), ("12-08", "Maria da Conceição"),
        ):
            self.assertIn(name, [e["name"] for e in self.data[day] if e["type"] == "prenom"])

    def test_deferred_names_are_not_among_additions(self):
        names = {n for r in self.references for n in r["names"]}
        self.assertTrue(names.isdisjoint({"Socorro", "Bibiana", "Leonor"}))

    def test_state_limit_and_malformed_entries(self):
        self.data["01-01"].append({"name": "X" * 256, "type": "prenom", "source_type": "prenom"})
        self.data["01-02"] = []
        self.data["01-03"].append({})
        errors = validate_calendar(self.data, self.references)
        self.assertIn("01-01: state exceeds 255 characters", errors)
        self.assertIn("01-02: empty or invalid list", errors)
        self.assertIn("01-03: invalid entry", errors)


if __name__ == "__main__":
    unittest.main()
