# Audit des prénoms français — 7 décembre 2026

## Périmètre et résultat

Cette passe compare les **366 dates** du calendrier français aux douze calendriers
mensuels de prénoms Nominis pour 2028 (année bissextile). Elle porte sur 979
associations prénom/date de ces calendriers. Elle complète cette comparaison par
la consultation de **279 fiches individuelles** : prénoms issus des classements
Nominis de 1900, 1920, 1940, 1960, 1980, 1990, 2000, 2010, 2020, 2023 et 2024,
ainsi que les différences relevées dans les calendriers mensuels.

Il s'agit d'une comparaison annuelle et d'un enrichissement ciblé des variantes,
**pas d'une certification exhaustive de tous les prénoms existants**, ni d'une
validation de chaque saint historique déjà présent. Les fiches sans date explicite
ou les sources contradictoires restent à examiner.

- **86 entrées ajoutées sur 64 dates**, toutes classées `prenom`.
- **3 entrées erronées retirées du 29 février**.
- Les noms, catégories et l'ordre des saints principaux ne changent pas.
- Ambre (7 décembre), Lola (15 septembre) et Noa (10 novembre) restent présents.
- Aucun changement de capteur, d'identifiant d'entité ou d'automatisation.
- Les autres langues sont inchangées.

## Références annuelles

| Mois | Calendrier Nominis | Jours comparés | Ajouts |
|---|---|---:|---:|
| Janvier | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/1.html) | 31 | 12 |
| Février | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/2.html) | 29 | 3 |
| Mars | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/3.html) | 31 | 7 |
| Avril | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/4.html) | 30 | 6 |
| Mai | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/5.html) | 31 | 7 |
| Juin | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/6.html) | 30 | 5 |
| Juillet | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/7.html) | 31 | 11 |
| Août | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/8.html) | 31 | 12 |
| Septembre | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/9.html) | 30 | 9 |
| Octobre | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/10.html) | 31 | 3 |
| Novembre | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/11.html) | 30 | 5 |
| Décembre | [Source](https://nominis.cef.fr/contenus/prenom/calendrier/complet/2028/12.html) | 31 | 6 |

Une cellule sans prénom, comme le 29 février chez Nominis, a bien été examinée :
elle ne constitue pas une source de prénoms supplémentaires pour cette date.

## Justification des ajouts

Le fichier [french-name-days-sources.json](french-name-days-sources.json)
associe chaque ajout à une date et à sa source précise. La majorité provient
de la rubrique « Dates de Fête » des fiches Nominis ; Maël, Maëlle, Maëlys et
Marceau sont documentés par le Journal des Femmes ou Parents.

Les variantes sont ajoutées comme `prenom`, jamais comme un nouveau saint ou
une nouvelle sainte. Aucune date n'est déduite d'une simple ressemblance entre
deux noms. Lorsque la source donne plusieurs dates, cette passe retient une
date attestée pour l'ajout, sans dupliquer automatiquement toutes les possibilités.
Cette sélection n'affirme pas que les autres dates sont erronées.

Exemples : Anna/Annie/Anaïs le 26 juillet, Julia/Giulia le 8 avril,
Manon/Marion/Mia le 15 août, Léo/Noah le 10 novembre.

Les doublons ne sont interdits qu'au sein d'une même date. Un prénom peut
légitimement être fêté plusieurs jours, pour des saints différents ou selon les
traditions. François est ainsi ajouté le 24 janvier, aux côtés de François de
Sales, et Thomas le 28 janvier, aux côtés de Thomas d'Aquin ; leurs autres dates
restent inchangées.

## Correction du 29 février

Les trois entrées suivantes étaient également présentes le 29 février, sans
justification dans les sources consultées :

- [Benoît-Joseph](https://nominis.cef.fr/contenus/prenom/1155/Beno%C3%AEt-Joseph.html) : 16 avril.
- [Bernadette](https://nominis.cef.fr/contenus/prenom/354/Bernadette.html) :
  18 février et 16 avril.
- [Druon](https://nominis.cef.fr/contenus/prenom/3368/Druon.html) : 16 avril.

Elles sont retirées uniquement du 29 février et conservées aux dates déjà
présentes et attestées. Le saint principal du 29 février n'est pas modifié.

## Différences volontairement non importées

- **Jean Baptiste / Jean-Baptiste** : même nom à l'espace/tiret près le 24 juin,
  pas de deuxième entrée artificielle.
- **Sienne** : n'est pas réintroduit comme prénom ; le nom de Catherine de Sienne
  reste inchangé.
- **Assomption / Tous les prénoms** : ne sont pas ajoutés comme des personnes.
- **Bertille** : Nominis indique le 5 novembre alors que le calendrier français
  usuel la place le 6. Le choix du 6 novembre déjà adopté dans le projet est
  conservé ; le doublon du 5 novembre n'est pas réintroduit.
- Les noms historiques plus complets et les fêtes religieuses ne sont pas
  supprimés parce qu'ils diffèrent d'un calendrier simplifié de prénoms.

## Cas à approfondir

Ces fiches consultées ne fournissaient pas de rubrique « Dates de Fête »
exploitable. Ce constat ne signifie pas que le prénom n'a aucune fête :

- [Berthe](https://nominis.cef.fr/contenus/prenom/3265/Berthe.html)
- [Jean-Claude](https://nominis.cef.fr/contenus/prenom/2257/Jean-Claude.html)
- [Corinne](https://nominis.cef.fr/contenus/prenom/1658/Corinne.html)
- [Jean-Luc](https://nominis.cef.fr/contenus/prenom/391/Jean-Luc.html)
- [Mélanie](https://nominis.cef.fr/contenus/prenom/3696/M%C3%A9lanie.html)
- [Sarah](https://nominis.cef.fr/contenus/prenom/3897/Sarah.html)
- [Cindy](https://nominis.cef.fr/contenus/prenom/4645/Cindy.html)
- [Louna](https://nominis.cef.fr/contenus/prenom/4882/Louna.html)
- [Eden](https://nominis.cef.fr/contenus/prenom/4755/Eden.html)
- [Mila](https://nominis.cef.fr/contenus/prenom/5793/Mila.html)
- [Mohamed](https://nominis.cef.fr/contenus/prenom/6409/Mohamed.html)
- [Tiago](https://nominis.cef.fr/contenus/prenom/5419/Tiago.html)
- [Alma](https://nominis.cef.fr/contenus/prenom/4594/Alma.html)

Le Journal des Femmes donne par exemple le 9 octobre dans sa fiche
[Sara](https://www.journaldesfemmes.fr/prenoms/sara/prenom-7785) mais le 25 mai
dans sa fiche [Sarah](https://www.journaldesfemmes.fr/prenoms/sarah/prenom-8051).
Ces traditions distinctes demandent une décision documentée avant un ajout,
plutôt qu'un rattachement automatique.

## Vérification hors ligne

```sh
python3 scripts/validate_languages.py
python3 scripts/validate_french_name_days.py
python3 -m unittest discover -s tests -v
```

Le contrôle français vérifie les 366 vraies dates (pas seulement leur nombre),
les doublons par date, la présence et le classement des 86 ajouts sourcés, et
les régressions Ambre/Lola/Noa et du 29 février. Il ne consulte pas Internet et
ne prouve pas, à lui seul, l'exactitude historique des sources.
