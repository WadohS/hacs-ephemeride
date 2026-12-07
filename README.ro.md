# Éphéméride pentru Home Assistant

[English](README.md) | [Français](README.fr.md) | Română

## Activarea limbii române

1. Instalați o versiune care include limba română.
2. Deschideți **Setări → Dispozitive și servicii → Éphéméride → Configurare**.
3. Alegeți **Română** și salvați. Integrarea se reîncarcă automat.

Datele calendarului sunt locale; integrarea nu accesează site-urile sursă.
Limba interfeței Home Assistant controlează traducerea formularelor.
Opțiunea integrării controlează calendarul și titlurile senzorilor.
Identificatorii entităților existente nu se schimbă.

## Calendar

- 366 de date, inclusiv 29 februarie, cu o selecție de sfinți și sărbători.
- Prenume și variante onomastice atestate explicit de surse românești.
- Paștile ortodox, Floriile, Înălțarea și Rusaliile sunt calculate anual.
- Prenumele de flori sunt asociate Duminicii Floriilor, nu unei date fixe.
- Sfinții Ioan Casian și Gherman sunt afișați la 28 februarie în anii nebisecți.
- Sunt afișate cel mult cinci nume; lista nu reprezintă un sinaxar complet.

Nu toate zilele au prenume în categoria onomastică. Atunci când o categorie
nu are date, senzorul afișează **Necunoscut**. Nu deducem automat variante
de prenume pornind de la numele unui sfânt.

Surse principale: Doxologia (Arhiepiscopia Iașilor) și Ministerul Afacerilor
Interne. [Metoda și limitele, în franceză](docs/romanian-name-days-audit.md).
