# Ajout du roumain (`ro`)

## Périmètre et sources

Le calendrier suit la tradition **orthodoxe roumaine**, pas une traduction
du calendrier catholique. Les fêtes fixes utilisent les dates civiles ;
Pâques suit le comput julien converti en date grégorienne.

Le fichier [de provenance](romanian-name-days-sources.json) enregistre chaque
association date/libellé/catégorie et son URL. Les commémorations proviennent
des 24 calendriers mensuels **Doxologia 2024 et 2026**, site de l'Arhiepiscopia
Iașilor : exemple <https://doxologia.ro/calendar-ortodox/202601>.
Les références incluent les empreintes SHA-256 des pages collectées.

Une commémoration stable entre les deux années est retenue par jour, avec
quelques grandes fêtes fixes en complément. Le 29 février repose sur 2024,
avec Ioan Casian et Gherman ; leur report au 28 février en année commune
est attesté dans le calendrier de février 2026.
Les événements annuels mobiles, lectures et liens de navigation ne sont
pas importés comme des fêtes fixes.

Les variantes de prénoms viennent de communiqués **MAI / DGEP** qui les
associent explicitement à leur fête : Vasile, Ioan, Constantin et Elena,
Petru et Pavel, Maria, Mihail et Gavriil, Andrei, Nicolae et Ștefan.
Les liens exacts figurent dans chaque référence. Les anciennes cédilles
roumaines sont normalisées en virgules souscrites (`ș`, `ț`) et en NFC.

## Contenu et limites

- **366 dates, 476 entrées fixes**, dont 103 associations prénom/date.
- `prenom` : prénom attesté, jamais un saint inventé.
- `saint` / `sainte` : commémoration individuelle, avec son intitulé sourcé.
- `fete` : fête ou commémoration collective, sans genre artificiellement imposé.
- Pas d'extrapolation automatique des variantes, ni de translittération
  depuis les calendriers français ou polonais.
- Sélection non exhaustive : une date couverte ne signifie pas que tous
  les saints et tous les prénoms de ce jour sont présents. Les catégories
  sans entrée affichent **Necunoscut**.
- Pour Maria, le 15 août suit le communiqué MAI cité. Les usages familiaux
  peuvent différer ; aucune variante n'est automatiquement dupliquée au
  8 septembre.
- Aucune affirmation de licence ouverte des sites sources ; la provenance
  ne vaut pas autorisation de réutiliser leurs textes longs ou illustrations.
  Seuls des libellés calendaires et prénoms sont enregistrés.

## Fêtes mobiles

Branche propre au roumain : début du Grand Carême (Pâques −48), dimanche
de l'Orthodoxie (−42), samedi de Lazare (−8), Florii (−7), jeudi/vendredi/
samedi saints (−3/−2/−1), Pâques, lundi de Pâques, Ascension (+39),
Pentecôte (+49), Sainte Trinité (+50), Tous les Saints (+56).
Les Cendres, Fête-Dieu, Sacré-Cœur et Avent catholiques ne sont pas repris.

Les dix prénoms floraux de Florii sont attestés par
[le MAI](https://www.mai.gov.ro/aproape-1-500-000-de-romani-poarta-nume-de-flori).
Ils suivent Pâques orthodoxe −7 chaque année ; ils ne sont pas inscrits dans
le JSON fixe. Leur affichage reste soumis à la limite habituelle de cinq.

Repères vérifiés : Pâques le **12 avril 2026**, Ascension le **21 mai**,
Pentecôte le **31 mai** ; en 2028, **16 avril**, **25 mai**, **4 juin**.
Source : <https://www.crestinortodox.ro/calendar-ortodox/>.

## Intégration et validation

Option **Română**, traduction des formulaires, titres des sept capteurs,
repli **Necunoscut**. Aucune modification des identifiants d'entité.
Pas de dépendance réseau ou de bibliothèque Python supplémentaire à l'exécution.

```sh
python3 scripts/build_romanian_calendar.py
python3 scripts/validate_name_days.py
python3 -m compileall -q custom_components/ephemeride scripts tests
git diff --check
```

Le générateur reconstruit le JSON hors ligne depuis la provenance. Les tests
couvrent le format, Unicode, les sources, le comput orthodoxe, les prénoms
mobiles, les années bissextiles, configuration/options, coordinateur et
capteurs. Les tests d'intégration utilisent des doublures Home Assistant ;
ils ne remplacent pas un essai sur une instance réelle.

Résultat : **116 tests réussis**, dont 15 tests roumains ; compilation Python
et contrôle des espaces Git réussis. Les sept calendriers et traductions
antérieurs sont identiques octet pour octet aux sauvegardes précédant cet
ajout. Leurs sorties mobiles ont été comparées à ces sauvegardes sur
2024–2035, sans changement.

### Vérification manuelle restante

1. Sur une instance de test, sélectionner **Română** et vérifier le rechargement.
2. Contrôler titres/états des sept capteurs, sans changement de leurs identifiants.
3. Avec Home Assistant en roumain, vérifier les formulaires de configuration.
4. Revenir au polonais ou au français et vérifier le calendrier correspondant.
