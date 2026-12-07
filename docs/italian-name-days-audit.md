# Prénoms italiens : première passe sourcée

Vérification du 7 décembre 2026. **40 associations prénom/date ajoutées sur
32 dates**, pour 36 prénoms distincts. Le calendrier passe de 905 à 945 entrées,
dont 464 à 504 entrées `prenom`, sur 366 dates.

## Convention retenue

Référence : les usages italiens de l'**onomastico**, et non une traduction du
calendrier français. Les dates attestées par une fiche de prénom italienne
peuvent relever d'un saint, d'un bienheureux ou d'une dévotion mariale.
Elles ne constituent pas une date nationale obligatoire pour chaque prénom.
Les nouveaux noms portent `type: prenom` et `source_type: prenom` : ils
ne créent pas artificiellement des saints supplémentaires.

- **Carmela, Carmelo, Carmine et Carmen : 16 juillet**, Madonna del Carmine.
- **Addolorata : 15 septembre**, **Rosaria : 7 octobre** et
  **Concetta : 8 décembre** : usages mariaux explicitement attestés.
- **Gaspare, Baldassarre et Melchiorre : 6 janvier**, tradition des Rois mages.
- **Paola : 26 janvier**, Paola romana, et non le 25 janvier par féminisation
  mécanique de Paolo.
- **Stefano et Stefania : 26 décembre** : les deux fiches donnent cette fête.
- **Salvatore : 18 mars et 6 août** : Salvatore da Horta et Transfiguration.
- **Giulia : 21 et 22 mai** : le dictionnaire Santi e Beati cite le 21 comme
  fête traditionnelle et le 22 dans certains lieux ; Nomix retient le 22.
  Les deux usages sont documentés, sans prétendre à deux saintes distinctes.
- **Alice : 5 février et 11 juin**, pour deux patronnes différentes.
- **Valentina : 14 février et 25 juillet** : association traditionnelle à
  Valentino, puis fête d'une sainte homonyme.

La liste complète et le motif de chaque ajout figurent dans
[`italian-name-days-sources.json`](italian-name-days-sources.json).

## Sources et méthode

1. Inventaire du calendrier italien existant : dates, noms et catégories.
2. Consultation de la liste d'onomastici de
   [Luigi Rignanese](https://luirig.altervista.org/calendario/onomast.htm)
   comme piste de recherche, pas comme autorité unique. Cette liste ancienne
   diverge notamment sur Beatrice, Natalia et Letizia.
3. Consultation de 51 pages candidates de
   [Nomix](https://www.nomix.it/), rubrique *Onomastico del nome* :
   49 ont fourni une fiche exploitable ; les adresses Giada et Ambra
   ont renvoyé une page générique et ne justifient aucun ajout.
   Les dates « Santi tradizionali » et « Altri Santi e Beati » sont distinguées
   lors de la lecture ; cette passe ne reprend pas toutes les alternatives.
4. Recoupement ciblé dans le dictionnaire
   [Santi e Beati pour Giulia](https://www.santiebeati.it/nomi/Detailed/2617.html)
   et [Carmela](https://www.santiebeati.it/nomi/Detailed/1720.html).
5. Ajout uniquement de couples prénom/date explicitement attestés ; aucun
   rattachement déduit d'une simple ressemblance ou d'une traduction.

Les références sont des sources éditoriales italiennes d'onomastique et
d'hagiographie, pas une certification liturgique nationale. La plupart des
ajouts reposent sur une seule fiche Nomix ; le recoupement n'est pas systématique.
Les tentatives de collecte directe de Nostrofiglio ont échoué (HTTP 403) :
elles n'ont servi à justifier aucun ajout.

## Préservation et limites

- Aucun nom antérieur supprimé, déplacé ou reclassé. L'ordre des entrées
  antérieures est conservé et les ajouts sont placés après elles.
- Les usages régionaux existants (notamment Efisio en Sardaigne et Rosalia
  à Palerme) sont conservés, sans prétendre à un audit de toutes leurs dates.
- Pas d'ajout automatique des prénoms *adespoti* à la Toussaint. Pas
  d'Ambra au 7 décembre par analogie avec Ambre/Ambroise en français.
- Natalia est ajoutée au 27 juillet, explicitement attesté par Nomix ;
  le 25 décembre de l'ancienne liste n'est pas importé sans recoupement.
- Natale existe déjà comme fête au 25 décembre : pas de doublon `prenom`
  de même libellé, ni de changement de sa catégorie dans cette passe.
- Le calendrier initial contient des catégories discutables, notamment
  `Ognissanti` et `Trasfigurazione del Signore` classés `saint`.
  Elles restent inchangées ici : leur correction relève d'un audit distinct.
- **Pas un audit exhaustif des 945 entrées** : le 29 février et les associations
  antérieures ne sont pas tous revérifiés. Les autres variantes et dates
  secondaires des fiches consultées ne sont pas ajoutées systématiquement.

## Home Assistant et contrôles

Aucun code de capteur, identifiant d'entité, version ou comportement de
classement modifié. Les nouvelles entrées sont explicitement des prénoms.
Le comportement existant limite les listes exposées aux cinq premières
entrées (au total et par catégorie) : une date riche peut donc ne pas afficher
tous ses nouveaux prénoms. Par exemple, Carmen au 16 juillet reste au-delà
des cinq premiers prénoms. Cette limite n'est pas modifiée par cet enrichissement.

```sh
python3 scripts/validate_languages.py
python3 scripts/validate_french_name_days.py
python3 scripts/validate_english_name_days.py
python3 scripts/validate_italian_name_days.py
python3 -m unittest discover -s tests -v
git diff --check
```

Le validateur italien contrôle les 366 dates réelles, les doublons par date,
les catégories, les références des ajouts et une limite conservatrice de
255 caractères même en concaténant tous les noms d'une date. Les tests hors
ligne protègent les choix documentés ; ils ne revérifient pas les sites distants.

Vérification manuelle conseillée après installation : sélectionner l'italien,
contrôler les prénoms du jour et vérifier que les identifiants d'entité existants
restent inchangés. Aucun test sur une instance Home Assistant en fonctionnement
n'a été effectué.
