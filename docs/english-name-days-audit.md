# English name-day review — 7 December 2026

## Scope and calendar convention

The existing English dataset follows a predominantly Western Catholic calendar,
with British saints and some historical feast dates. It is not a national civil
name-day calendar for all English-speaking countries.

This pass inventories all **366 stored dates**, consults the twelve Catholic
Online monthly calendars for 2026, the Catholic Church in England and Wales'
national calendar, and **30 Behind the Name entries** for name relationships.
The monthly source covers 365 dates; it does not validate the leap-day entry.
This is not a full historical verification of every existing commemoration.

Unlike the French review, this pass does **not** claim that a reference explicitly
lists every added diminutive on a particular date. Two facts are documented:

1. The spelling/diminutive belongs to an established name family.
2. The selected saint's feast falls on a date already present in this dataset.

Assigning these forms to that patron's date is an explicit **project convention**,
not evidence of a universal English name-day custom. One date is selected per
new form, without spreading it over every saint who bears the original name.
Unisex names can have other origins or patrons; the selected association is
not exclusive.

## Result

- **79 given-name entries added on 32 dates**, all typed `prenom`.
- English entries: **449 → 526**; `prenom` entries: **36 → 115**.
- `Theodosious` corrected to `Theodosius` on 11 January.
- Isolated `Abbot` and `Apostle` entries removed: they are titles, not additional
  saints or given names in these records.
- Existing principal saints, feast dates, entity IDs and other languages preserved,
  except for the spelling correction above.

Examples:

| Date | Existing patron | Added names |
|---|---|---|
| 10 January | William | Bill, Billy, Will |
| 1 March | David | Dave, Davy |
| 19 March | Joseph | Joe, Joey |
| 23 June | Etheldreda | Audrey |
| 24 June | John the Baptist | Jack, Johnny, Johnnie |
| 3 July | Thomas | Tom, Tommy, Thom |
| 13 July | Henry | Harry, Hank |
| 25 July | James | Jim, Jimmy, Jamie |
| 9 August | Teresa Benedicta | Edith |
| 17 November | Elizabeth of Hungary | Liz, Lizzie, Beth, Betty, Eliza |
| 6 December | Nicholas | Nickolas, Nick, Nicky |
| 26 December | Stephen | Steven, Steve, Stevie |

Audrey is explicitly given as Etheldreda's alternative name in the English
national calendar. Edith is the given name of Edith Stein / Teresa Benedicta
of the Cross, not a new saint invented from a similar spelling.

## Sources

Every assignment has separate name-relationship and feast references in
[english-name-days-sources.json](english-name-days-sources.json).

Monthly calendar references consulted:
[January](https://www.catholic.org/calendar/january.php),
[February](https://www.catholic.org/calendar/february.php),
[March](https://www.catholic.org/calendar/march.php),
[April](https://www.catholic.org/calendar/april.php),
[May](https://www.catholic.org/calendar/may.php),
[June](https://www.catholic.org/calendar/june.php),
[July](https://www.catholic.org/calendar/july.php),
[August](https://www.catholic.org/calendar/august.php),
[September](https://www.catholic.org/calendar/september.php),
[October](https://www.catholic.org/calendar/october.php),
[November](https://www.catholic.org/calendar/november.php),
[December](https://www.catholic.org/calendar/december.php).

British dates and alternative names:
[National Calendar for England](https://www.liturgyoffice.org.uk/Calendar/National/England1.shtml).
The calendar's older explanatory text is not treated as an up-to-date exhaustive
list of canonizations.

Corrections are supported by Catholic Online's entries for
[11 January](https://www.catholic.org/calendar/january.php#2026-01-11),
[17 January](https://www.catholic.org/calendar/january.php#2026-01-17), and
[27 December](https://www.catholic.org/calendar/december.php#2026-12-27).

## Deliberately unresolved or excluded

- **Amber is not automatically assigned to Ambrose** on 7 December. A French
  association between Ambre and Ambroise is not sufficient evidence for English.
- Names such as Olivia, Amelia, Oliver and Noah are not assigned dates merely
  because their French counterparts have them.
- Historical/regional differences, including Gregory the Great on 12 March and
  3 September, and Basil on 14 June, are not automatically deleted as duplicates.
- **29 February / Augustus** remains to be verified separately. The attempted
  leap-day source did not return usable saint records; no date was invented.
- The dataset mixes short names and historical figures' full names; the audit does
  not pretend to identify every person behind a short existing entry.
- Existing saint/sainte classification also needs a broader review, for example
  Ann, Mildred and Gertrude currently use the generic `saint` category. This pass
  does not silently reclassify them while enriching name forms.

## Offline checks

```sh
python3 scripts/validate_languages.py
python3 scripts/validate_english_name_days.py
python3 scripts/validate_french_name_days.py
python3 -m unittest discover -s tests -v
```

The English check validates real calendar keys, duplicate names, state length,
the existing patron for every added name, both source fields, and the `prenom`
classification. It protects the title/spelling corrections. It does not retrieve
web pages or independently prove a name-day tradition.
