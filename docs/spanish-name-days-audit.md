# Prénoms espagnols : première passe sourcée

Vérification du 7 décembre 2026. **33 associations prénom/date ajoutées sur
19 dates**, pour **31 prénoms distincts**. Le calendrier passe de 1 186 à
1 219 entrées, dont 457 à 490 entrées `prenom`, sur 366 dates.

## Périmètre et convention

Référence : les usages de l'**onomástica en Espagne**, avec leurs traditions
mariales et leurs formes régionales. Ce n'est ni une traduction du français,
ni un calendrier national obligatoire, ni un audit exhaustif de tous les
usages hispanophones. Le fichier `es.json` conserve notamment les références
latino-américaines déjà présentes ; elles ne sont pas supprimées pour imposer
une uniformité espagnole.

Les nouveaux noms portent `type: prenom` et `source_type: prenom`. Une
féminisation ou un diminutif n'est pas présenté comme un saint supplémentaire.
La provenance distingue :

- **`explicit-name-day`** : la source donne explicitement le prénom et la date,
  même lorsqu'elle explique que la célébration passe par un autre nom
  (Daniela via Daniel, par exemple).
- **`documented-variant`** : la source atteste le lien avec un prénom ou une
  dévotion ; la variante est rattachée ici à cette fête documentée. Cela concerne
  Pepa, Lolita/Loli/Loles, Xabier/Xavier/Javi et Concha/Conchita/Conchi/Inma.
  Ce rattachement n'est pas une déclaration liturgique indépendante pour
  chaque forme courte.

Les 33 associations, leur méthode, les sources et les raisons figurent dans
[`spanish-name-days-sources.json`](spanish-name-days-sources.json).

## Choix représentatifs

| Date | Ajouts | Usage documenté |
| --- | --- | --- |
| 1er janvier | Manuela, Nela | Date explicitement donnée par les deux fiches |
| 17 janvier | Antón | Antonio de Egipto, patron des animaux |
| 2 février | Candela | Virgen de la Candelaria |
| 12 février et 10 décembre | Laia | Usages associés à Eulalia, Barcelone et Mérida |
| 19 mars | Josefa, Pepa | San José, également fête des pères en Espagne |
| 23 avril | Jordi, Gorka | Formes catalane et basque associées à Jorge |
| 16 juillet | Carmela | Dévotion du Carmel, vérifiée dans une source espagnole |
| 21 juillet | Daniela | Fête explicitement rattachée à Daniel par la source |
| 4 septembre | Consuelo, Consolación | Tradition mariale agustinienne |
| 15 septembre | Lola, Lolita, Loli, Loles | Nuestra Señora de los Dolores |
| 29 septembre | Gabriela, Rafaela, Rafa | Usages associés aux archanges |
| 7 octobre | Charo | Forme familière de Rosario |
| 3 décembre | Xabier, Xavier, Javi | Francisco Javier, copatron de Navarre |
| 8 décembre | Concha, Conchita, Conchi, Inma | Concepción et Inmaculada |
| 18 décembre | Macarena | Dévotion sévillane à la Virgen de la Esperanza |

Valentina est également ajoutée aux **14 février et 25 juillet**, deux dates
explicitement attestées par les articles de prénoms consultés. La première
est une association à Valentín ; la seconde est conservée comme usage
onomastique éditorial sans affirmer une identification hagiographique non
vérifiée. Lía est ajoutée au **22 mars**, date indiquée par sa fiche : cela
n'identifie pas la Lía biblique à la veuve romaine Lea.

## Sources et arbitrages

- **Guía Infantil** : fiches de prénoms et articles d'onomastique en espagnol,
  utilisés pour les dates et les formes usuelles. Leurs passages de
  numérologie, descriptions de personnalité et étymologies discutables
  ne sont pas utilisés comme preuves.
- **Ser Padres España** : fiches Josefa et Laia, notamment pour l'usage
  de Pepa comme prénom autonome et les deux dates de Laia.
- **Archevêché de Barcelone** : recoupement des fêtes d'Eulalia, Jorge,
  Nuestra Señora de los Dolores et de l'Immaculée Conception.
- **Agustinos Recoletos** et **Catholic.net** : fête de la Consolación
  au 4 septembre et lien avec les noms Consuelo/Consolación.
- **Enciclopedia Galega Universal, Xunta de Galicia**, et **Hermandad de
  la Macarena à Séville** : prénom Macarena et fête du 18 décembre.

Les recoupements sont ciblés, pas systématiques pour chaque ajout. Plusieurs
associations reposent sur une seule source éditoriale ; ces sources ne
certifient pas un calendrier liturgique national pour chaque prénom.
Les recherches web et consultations ciblées ont fourni les références
retenues. La tentative de collecte directe automatisée de 61 adresses de
fiches Guía Infantil a échoué (HTTP 403) ; elle n'est pas comptée comme
61 fiches lues et n'a justifié aucun ajout.

### Macarena : priorité à l'usage local

Une fiche générique Guía Infantil indique le 1er avril. L'encyclopédie de
la Xunta relie explicitement le prénom à l'advocation sévillane et au
**18 décembre**, date confirmée par la confrérie locale. Seule cette dernière
date est ajoutée ; le 1er avril n'est pas adopté.

### Rocío : pas de date fixe inventée

Les fiches généralistes consultées divergent entre Pâques et une date
d'avril. La Hermandad Matriz d'Almonte décrit la fête principale en lien avec
**la Pentecôte**, avec des célébrations datées différemment en 2025 et 2026.
Rocío n'est donc ajouté à aucune date fixe dans cette passe. Une éventuelle
prise en charge des fêtes mobiles demanderait un travail distinct sur le
modèle de calendrier, hors du présent enrichissement de données.

## Préservation, limites et Home Assistant

- Aucun nom antérieur supprimé, déplacé ou reclassé. Les ajouts suivent
  les entrées existantes ; les premières entrées et leur ordre sont conservés.
- Les fêtes locales déjà présentes, notamment Covadonga, Almudena et
  Rafael au 24 octobre, sont conservées.
- Pas d'import automatique des variantes italiennes : Carmine n'est pas
  ajouté au 16 juillet par simple analogie avec l'italien.
- Les catégories antérieures discutables restent inchangées, notamment
  Carmen, Rosario et Pilar classés `saint`, et Purificación au 2 février.
  Une vérification des catégories existantes constitue un autre périmètre.
- Ce n'est **pas un audit exhaustif des 1 219 entrées**, ni une validation
  historique de toutes les dates antérieures, notamment du 29 février.
- Aucun code de capteur, identifiant d'entité, version ou comportement
  d'intégration modifié. Aucun déploiement sur une instance Home Assistant.
- La limite existante de **cinq noms exposés**, au total et par catégorie,
  reste inchangée. Loles au 15 septembre et Inma au 8 décembre se trouvent
  au-delà des cinq premiers prénoms de leur date : présents dans le fichier,
  ils ne seront pas tous visibles dans les listes actuellement exposées.

## Validation

```sh
python3 scripts/validate_languages.py
python3 scripts/validate_french_name_days.py
python3 scripts/validate_english_name_days.py
python3 scripts/validate_italian_name_days.py
python3 scripts/validate_spanish_name_days.py
python3 -m unittest discover -s tests -v
git diff --check
```

Le validateur espagnol vérifie les 366 dates réelles, les doublons par date,
les catégories, la présence des ajouts et de leur provenance, la distinction
entre attestations explicites et variantes, ainsi que les noms de référence
de ces dernières. Il contrôle aussi une limite conservatrice de
255 caractères en concaténant **tous** les noms d'une date ; le maximum
actuel est de 111 caractères. Les tests hors ligne vérifient les choix
enregistrés, pas la véracité historique ni la disponibilité des sites.

Contrôle manuel conseillé après installation : sélectionner l'espagnol et
vérifier les capteurs du jour, leurs catégories et la conservation des
identifiants d'entité. Tenir compte de la limite d'affichage à cinq noms.
