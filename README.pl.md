# Éphéméride — integracja z Home Assistant

[English](README.md) | [Français](README.fr.md) | Polski

Lokalny kalendarz imienin i wybranych świąt na dziś i jutro, dostępny jako
integracja niestandardowa w HACS.

## Włączenie języka polskiego

1. Zainstaluj wersję integracji zawierającą obsługę języka polskiego.
2. Uruchom ponownie Home Assistant.
3. Otwórz **Ustawienia → Urządzenia i usługi → Éphéméride → Opcje**.
4. Wybierz **Polski** i zapisz. Integracja przeładuje się automatycznie.

Język kalendarza wybiera się w opcjach integracji. Język formularzy zależy
od języka interfejsu Home Assistant.

## Dane i czujniki

- 366 dat, również 29 lutego.
- 720 przypisań imion do dat oraz 8 wybranych świąt stałych.
- Polskie znaki i podstawowe formy imion: Józef, Łukasz, Mieczysław.
- Czujnik **Imieniny** (`sensor.prenom_du_jour`, zależnie od identyfikatora
  zapisanego w Twojej instalacji).
- Polskie nazwy świąt ruchomych, m.in. Wielkanoc i Boże Ciało.
- Wniebowstąpienie Pańskie w niedzielę, zgodnie z kalendarzem w Polsce.

Identyfikatory istniejących encji nie są zmieniane przez dodanie języka.
Listy wyświetlają maksymalnie **pięć pozycji**, także po dodaniu świąt ruchomych.

## Źródła i ograniczenia

Podstawowe imieniny wybrano z dziennych zestawień
[Kalendarza Świąt](https://www.kalendarzswiat.pl/imieniny).
Datę 29 lutego porównano dodatkowo z Kalbi i bimKal.
To wybrane imieniny, a nie pełny wykaz wszystkich świętych i wszystkich
możliwych dat. Jedno imię może mieć kilka terminów; warto zapytać daną osobę,
który z nich obchodzi.

Imiona są zapisane jako `prenom`, święta jako `fete`. Czujniki świętych i
świętych kobiet nie są uzupełniane samymi imionami bez ustalenia patrona.

[Szczegóły metody i testów (po francusku)](docs/polish-name-days-audit.md).
Nie przeprowadzono testu na działającej instalacji Home Assistant.
