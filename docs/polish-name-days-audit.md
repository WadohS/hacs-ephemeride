# Ajout du polonais (`pl`)

Vérification du 7 décembre 2026 : **366 dates, 720 associations prénom/date,
362 prénoms distincts et 8 fêtes fixes**, soit 728 entrées dans le fichier.
Il s'agit d'une nouvelle langue, pas de la traduction d'un calendrier existant.

## Format et méthode

Le fichier `custom_components/ephemeride/languages/pl.json` reprend exactement
la structure typée des autres langues : clés `MM-DD`, listes d'objets
`name`, `source_type`, `type`, UTF-8, indentation de deux espaces.
Les prénoms sont tous `prenom` dans les deux champs de catégorie.
Les huit fêtes sont `fete` ; elles suivent les prénoms.
Aucun nom de saint individuel n'est déduit de la seule présence d'un prénom.
Les capteurs saint/sainte peuvent donc rester vides en polonais.

Les **366 pages quotidiennes de KalendarzSwiat.pl** ont été téléchargées.
La sélection conserve les prénoms de leur liste principale, généralement
un ou deux par jour, avec une exception documentée pour le 29 février.
Les listes secondaires ne sont pas importées systématiquement.

Les noms proviennent des liens de la rubrique d'imieniny **au nominatif** :
Mieczysław, non Mieczysława ; Józef, non Józefa lorsqu'il s'agit de Józef.
Les noms de calendrier au génitif ne sont pas convertis par des règles
approximatives. Les caractères polonais, dont ł, restent intacts.

La [présentation du calendrier](https://www.kalendarzswiat.pl/imieniny)
explique les divergences et cite Fros/Sowa, Grzenia et Wikipédia parmi ses
références. Ces ouvrages ne sont pas présentés ici comme directement consultés.
La qualification de « liste principale » appartient à cette rédaction :
elle ne prouve pas une popularité nationale mesurée pour chaque date.

La provenance de chaque date et l'empreinte du téléchargement utilisé sont
enregistrées dans [polish-name-days-sources.json](polish-name-days-sources.json).
Les pages HTML restent dans le cache de recherche local, pas dans l'intégration.
L'empreinte identifie la collecte ; elle ne permet pas à elle seule de
revérifier une page distante qui aurait changé.

## 29 février

La liste principale de la page consultée donne Rufin et Hilary, tandis que
ses noms secondaires et d'autres calendriers divergent. Nous retenons
**Oswald, Antonia et August**, présents dans sa liste secondaire et dans les
deux recoupements :

- [bimKal, 29 février 2028](https://bimkal.pl/kalendarz/29-lutego-2028) ;
- [Kalbi, 29 février](https://www.kalbi.pl/29-lutego).

Les autres formes sont omises, pas déclarées fausses. Aucune fête du
29 février n'est automatiquement transférée au 28 février ou au 1er mars
les années non bissextiles.

## Support dans l'intégration

- `pl` et **Polski** ajoutés à `SUPPORTED_LANGUAGES` et `LANGUAGE_OPTIONS`.
  Les flux existants de configuration et d'options utilisent déjà cette table :
  aucune refonte des formulaires.
- `translations/pl.json` : mêmes clés que la traduction anglaise.
- Titres polonais des sept capteurs et état inconnu **Nieznane**, y compris
  les catégories sans entrée. Les anciens états de repli des autres langues
  restent inchangés.
- Les 16 libellés mobiles ont une traduction polonaise ; pas de repli français.
- **Ascension : Pâques + 42 jours**, le dimanche en Pologne.
- **Christ-Roi : dimanche précédant le premier dimanche de l'Avent**.
  Ces règles sont appliquées uniquement à `pl`.

Les dates et libellés ont été vérifiés notamment dans le
[calendrier polonais de 2026](https://www.kalendarzswiat.pl/swieta_koscielne/2026),
la [notice de l'Ascension](https://www.kalendarzswiat.pl/wniebowstapienie/2026)
et le [Brewiarz du 22 novembre 2026](https://brewiarz.pl/xi_26/2211/index.php3).
Par exemple : Pâques le 5 avril, Ascension le 17 mai, Boże Ciało le
4 juin, Christ-Roi le 22 novembre et Avent le 29 novembre 2026.

Le calcul historique du Christ-Roi dans les autres langues reste inchangé
(28 jours avant l'Avent dans le code existant). Cette divergence préexistante
mérite une correction séparée, plutôt qu'une migration silencieuse dans
l'ajout du polonais.

Les fêtes fixes sélectionnées sont le 1er et le 6 janvier, le 2 février,
le 15 et le 26 août, le 1er novembre, le 8 et le 25 décembre. Elles ne
constituent pas un calendrier liturgique complet : les reports annuels
de solennités ne sont pas tous modélisés. Les imieniny restent un calendrier
fixe distinct des célébrations liturgiques annuelles.

## Validation et limites

```sh
python3 scripts/validate_name_days.py
python3 -m compileall -q custom_components/ephemeride scripts tests
git diff --check
```

**101 tests réussis**, dont 25 nouveaux tests pour le polonais.
Ils couvrent les 366 dates, la provenance, le format exact, les caractères,
les catégories, le 29 février, les traductions et les fêtes mobiles.
Les méthodes réelles du flux de configuration, du coordinateur et des capteurs sont
exécutées avec des doublures de l'API Home Assistant : lecture du fichier,
priorité des options, passage au 29 février, changement d'année et fusion
des fêtes mobiles. Ce n'est pas un test sur une instance Home Assistant.

Les six fichiers de calendriers précédents sont identiques octet pour octet.
Les sorties mobiles de ces langues ont été comparées à la version précédente
pour 2024–2035 et restent identiques. Identifiants d'entité et migrations
du registre non modifiés. Aucune dépendance ni requête réseau à l'exécution :
les nouvelles données sont locales.

La concaténation de toutes les entrées fixes d'une date atteint au maximum
**64 caractères**. La limite existante de cinq éléments exposés est conservée.
Ce n'est pas une liste exhaustive de tous les imieniny ni un audit indépendant
de chaque patron ; la source principale est une seule rédaction éditoriale.

Le fichier peut être régénéré **hors ligne** depuis les références revues :
`python3 scripts/build_polish_calendar.py`. Ne pas modifier le calendrier
généré seul : corriger aussi les références, puis relancer la validation.

## Contrôle manuel avant publication

1. Sur une installation de test, sélectionner **Polski** dans les options ;
   vérifier le rechargement et l'absence de nouvelles entités en doublon.
2. Vérifier les prénoms du jour et de demain, les accents et le capteur Imieniny.
3. Avec l'interface Home Assistant en polonais, vérifier les formulaires.
4. Revenir au français ou à une autre langue, puis vérifier les mêmes entités.

Aucun déploiement, commit, push ni nouvelle release dans cette passe.
