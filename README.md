# Ephemeride - Home Assistant Integration

[Français](README.fr.md) | English | [Polski](README.pl.md) | [Română](README.ro.md)

[![GitHub Release][releases-shield]][releases]
[![GitHub Activity][commits-shield]][commits]
[![License][license-shield]](LICENSE)
[![hacs][hacsbadge]][hacs]
![Project Maintenance][maintenance-shield]
[![Community Forum][forum-shield]][forum]

_Home Assistant integration that exposes the visible commemorations of the day with dedicated sensors for saints, female saints, feasts, religious dates, given names and other events._

**Ephemeride** is a HACS custom integration for **name days**, **saint of the day**
and today's and tomorrow's commemorations in French, English, German, Spanish,
Italian, Portuguese, Polish and Romanian. It provides local calendar data for Home Assistant
dashboards and automations, with documented name-day traditions
(*fête du prénom*, *Namenstage*, *onomástica*, *onomastico*).

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=WadohS&repository=hacs-ephemeride&category=integration)

![Ephemeride icon](https://raw.githubusercontent.com/WadohS/hacs-ephemeride/main/custom_components/ephemeride/icon.png)

## Features

This integration creates the following platform:

Platform | Description
-- | --
`sensor` | Sensors exposing the day's commemorations plus dedicated category sensors

### `sensor.saints_du_jour`

- State: list of the day's commemorations, limited to 5 entries
- Attributes:
  - `saint_demain`: tomorrow's main saint
  - `commemoration_principale_aujourdhui`: today's first entry
  - `commemoration_principale_demain`: tomorrow's first entry
  - `langue`: configured language
  - `date`: current local date in Home Assistant timezone
  - `tous_saints_aujourdhui`: full list for today, limited to 5 items
  - `tous_saints_demain`: full list for tomorrow, limited to 5 items
  - `nombre_saints_aujourdhui`: total number of entries today
  - `nombre_saints_demain`: total number of entries tomorrow

### Additional sensors

- `sensor.saint_du_jour`
- `sensor.sainte_du_jour`
- `sensor.fete_du_jour`
- `sensor.date_religieuse_du_jour`
- `sensor.prenom_du_jour`
- `sensor.autre_du_jour`

Each category sensor displays the matching entries for today, limited to 5 items, and also exposes the primary entry for today and tomorrow in its attributes. Untyped entries remain in `sensor.autre_du_jour` until the corresponding language file provides explicit metadata. Given names can now be isolated in `sensor.prenom_du_jour` instead of being mixed with saints.

## Supported Languages

- French (`fr`)
- English (`en`)
- German (`de`)
- Spanish (`es`)
- Italian (`it`)
- Portuguese (`pt`)
- Polish (`pl`) — Polski, with a local imieniny calendar
- Romanian (`ro`) — Română, with Romanian Orthodox commemorations and name days

## Installation

### HACS

1. Open HACS in Home Assistant
2. Go to `Integrations`
3. Open the menu in the top-right corner and choose `Custom repositories`
4. Add `https://github.com/WadohS/hacs-ephemeride`
5. Select the `Integration` category
6. Search for `Ephemeride` and install it
7. Restart Home Assistant

### Manual installation

1. Copy `custom_components/ephemeride` into your Home Assistant `custom_components/` directory
2. Restart Home Assistant

## Configuration

Configuration is fully handled from the UI:

1. Go to `Settings` -> `Devices & Services`
2. Click `Add integration`
3. Search for `Ephemeride`
4. Select the language you want
5. Submit the form

To change the language later:

1. Open the `Ephemeride` integration card
2. Click `Configure`
3. Select the new language
4. Submit the form

The integration reloads automatically when the language is updated.

## Lovelace Example

```yaml
type: entity
entity: sensor.saints_du_jour
name: Saints of the day
icon: mdi:calendar-star
```

## Automation Example

```yaml
automation:
  - alias: "Saint of the day notification"
    trigger:
      - platform: time
        at: "08:00:00"
    action:
      - service: notify.mobile_app
        data:
          title: "Saints of the day"
          message: "Today we celebrate {{ states('sensor.saints_du_jour') }}"
```

## Development Notes

- Language data is stored in `custom_components/ephemeride/languages/`
- UI translations are stored in `custom_components/ephemeride/translations/`
- Local branding is shipped in `custom_components/ephemeride/brand/`
- The integration supports plain string lists, tuple-like entries and object entries in language files
- Country-specific calendars are preserved and classified at runtime without forcing a single shared dataset

### Progressive language migration

- Coverage audit: `python3 scripts/report_language_typing.py`
- Convert one file to explicit objects: `python3 scripts/migrate_language_file.py fr`
- Write the converted file back: `python3 scripts/migrate_language_file.py fr --write`
- Converted entries use `name` and `type`, and keep `source_type` when the original file already carried a business-specific label
- All shipped language files are now stored as explicit typed objects

### French name-day audit

- [Annual review and sources for additions (French)](docs/french-name-days-audit.md)
- Offline checks: `python3 scripts/validate_french_name_days.py`
- Regression tests: `python3 -m unittest discover -s tests -v`

### Name-day calendars

- [Consolidated results, conventions and remaining uncertainties (French)](docs/name-days-overview.md)
- Run all offline validators and regression tests: `python3 scripts/validate_name_days.py`
- These are documented enrichment passes, not exhaustive historical audits

### English name forms and patron dates

- [Review, calendar convention and sources](docs/english-name-days-audit.md)
- Offline checks: `python3 scripts/validate_english_name_days.py`
- English name forms are linked to documented patron dates; this is not a universal national name-day calendar

### Italian onomastico

- [Review, Italian traditions and per-addition sources (French)](docs/italian-name-days-audit.md)
- Offline checks: `python3 scripts/validate_italian_name_days.py`
- Explicit Italian name-day dates, including Marian devotions and local alternatives; not translated from French

### Spanish onomástica

- [Review, traditions in Spain and per-addition sources (French)](docs/spanish-name-days-audit.md)
- Offline checks: `python3 scripts/validate_spanish_name_days.py`
- Regional forms and Marian devotions are documented; movable Rocío celebrations are not assigned an arbitrary fixed date

### German Namenstage

- [Review, German Catholic usage and per-addition sources (French)](docs/german-name-days-audit.md)
- Offline checks: `python3 scripts/validate_german_name_days.py`
- Explicit name-day forms from the Diocese of Augsburg; German calendar dates for Matthias and Elisabeth are preserved

### Portuguese name forms

- [Review, Portuguese devotional names and source limitations (French)](docs/portuguese-name-days-audit.md)
- Offline checks: `python3 scripts/validate_portuguese_name_days.py`
- Portugal is the reference; explicit name days are distinguished from documented Marian associations

### Romanian name days

- Select **Română** in the integration options; configuration texts and all seven sensor titles are translated.
- 366 dates with sourced commemorations and selected explicitly attested name days; not an exhaustive list of Romanian names.
- Orthodox Easter, Florii (including flower names), Ascension and Pentecost are calculated annually, separately from Catholic observances.
- [Romanian setup guide](README.ro.md) · [Sources and limitations (French)](docs/romanian-name-days-audit.md)

### Polish imieniny

- [Polish setup guide](README.pl.md) and [calendar provenance and limitations (French)](docs/polish-name-days-audit.md)
- 366 dates, 720 name/date pairs and 8 selected fixed feasts, using the existing typed JSON format
- Select **Polski** in the integration options; configuration texts, sensor titles and movable feast labels are translated
- Offline checks: `python3 scripts/validate_polish_name_days.py`
- Name-day entries are given names, not an exhaustive daily list of saints; the five-name display limit is unchanged

## Changelog

### Version 1.4.9
- Add Polish (`pl`) calendar data, UI translations and localized sensor titles.
- Apply Polish Ascension and Christ the King dates without changing existing language calendars.
- Add Romanian (`ro`) calendar data, UI translations and localized sensor titles.
- Calculate Romanian Orthodox movable feasts, Florii name days and common-year transfers for leap-day saints.
- Document sources and limitations; validate all eight calendars with 116 passing regression tests.

### Version 1.4.8
- Add 235 documented name/date associations: English (79), German (69), Italian (40), Spanish (33) and Portuguese (14).
- Preserve local traditions and distinguish given-name forms from saints and Marian feasts.
- Correct English Theodosious to Theodosius and remove isolated Abbot/Apostle titles.
- Document sources, conventions and unresolved cases for all six languages.
- Add a single offline validation command and expand regression coverage to 76 tests.
- No sensor or entity ID changes; the five-name display limit remains unchanged.

### Version 1.4.7
- Add Ambre on 7 December and 86 source-backed French name-day entries across 64 dates
- Remove three misplaced name-day entries from 29 February while keeping their attested dates
- Document the annual French calendar audit, remaining uncertainties, and per-addition sources
- Add offline calendar validation and 10 regression tests without changing entity IDs

### Version 1.4.6
- Keep Bertille only on 6 November in the French name-day calendar

### Version 1.4.5
- Add Lola and Noa to the French name-day calendar

### Version 1.4.4
- Avoid re-triggering recorder history migration when an old manually renamed saint entity still points to the historical general unique_id but the modern plural sensor already exists

### Version 1.4.3
- Avoid re-migrating the old general saint unique_id when the modern singular and plural sensors already coexist, which reduces recurring recorder history migration warnings

### Version 1.4.2
- Stabilize Ephemeride entity migrations so the plural and singular saint sensors keep the correct entity ids after reloads and restarts

### Version 1.4.1
- Restore the last known sensor state and attributes after Home Assistant restarts until fresh ephemeris data is loaded again

### Version 1.4.0
- Add a dedicated `prenom` sensor category and expand shipped name-day datasets across all supported languages
- Rename the main saint entities to match their real role and migrate legacy Home Assistant entity ids on reload
- Show all visible commemorations in sensor states instead of collapsing each day to the first entry only

### Version 1.3.3
- Fully convert all shipped language files to explicit typed objects
- Improve automatic typing heuristics so saints, saintes and feasts are populated across all supported languages

### Version 1.3.2
- Add progressive migration tools to audit and type language files without losing country-specific calendars

### Version 1.3.1
- Add yearly computation of movable liturgical dates and merge them with country-specific calendars at runtime
- Improve category detection so liturgical and feast sensors are populated more consistently

### Version 1.3.0
- Added dedicated sensors for male saints, female saints, feasts, religious dates and other commemorations
- Added local integration branding for recent Home Assistant versions
- Added a language file validation script

### Version 1.2.5
- Fixed option changes so switching language reloads the integration correctly
- Fixed date handling to use the Home Assistant timezone instead of raw system time
- Updated documentation in French and English

### Version 1.2.4
- Added official icons and logos
- Improved compatibility between coordinator data and sensor state handling

### Version 1.2.3
- Fixed JSON compatibility across supported language formats
- Fixed unknown state issues on `sensor.saint_du_jour`
- Limited large state attributes to avoid recorder size issues

## Support

If you hit a bug, please open an issue with:

- Home Assistant version
- Integration version
- Selected language
- Detailed description
- Relevant logs

[releases-shield]: https://img.shields.io/github/release/WadohS/hacs-ephemeride.svg?style=for-the-badge
[releases]: https://github.com/WadohS/hacs-ephemeride/releases
[commits-shield]: https://img.shields.io/github/commit-activity/y/WadohS/hacs-ephemeride.svg?style=for-the-badge
[commits]: https://github.com/WadohS/hacs-ephemeride/commits/main
[license-shield]: https://img.shields.io/github/license/WadohS/hacs-ephemeride.svg?style=for-the-badge
[hacsbadge]: https://img.shields.io/badge/HACS-Custom-orange.svg?style=for-the-badge
[hacs]: https://github.com/hacs/integration
[maintenance-shield]: https://img.shields.io/badge/maintainer-WadohS-blue.svg?style=for-the-badge
[forum-shield]: https://img.shields.io/badge/community-forum-brightgreen.svg?style=for-the-badge
[forum]: https://community.home-assistant.io/
