# Prénoms portugais : première passe ciblée

Vérification du 7 décembre 2026 : **14 associations prénom/date sur 10 dates**,
soit 14 formes distinctes. Le calendrier passe de 812 à **826 entrées**,
dont 138 à **152 `prenom`**, sur 366 dates.

## Référence et méthode

Référence : les usages catholiques du **Portugal**, sans prétendre représenter
toutes les traditions du Brésil ou des autres pays lusophones. Les prénoms
composés sont conservés comme tels, avec leurs prépositions et accents.
Le calendrier n'est pas traduit du français ou de l'espagnol.

Deux niveaux d'attestation sont distingués dans
[`portuguese-name-days-sources.json`](portuguese-name-days-sources.json) :

- **`explicit-name-day`** : la notice anthroponymique de la Porto Editora
  indique explicitement un « Dia onomástico », avec le prénom ou sa forme
  composée. Cela concerne six ajouts sur trois dates.
- **`documented-devotion`** : la Porto Editora atteste le prénom comme
  invocation mariale utilisée en anthroponymie ; une source liturgique ou
  religieuse atteste séparément la fête. Cela concerne huit ajouts sur sept
  dates. Ce n'est pas une affirmation explicite de fête du prénom par
  chacune des deux sources.

**Limite d'accès importante :** les requêtes directes vers Infopédia et
Liturgia ont renvoyé HTTP 403. Les passages cités ont été lus dans les
extraits indexés du moteur de recherche, pas dans des téléchargements
complets de ces pages. La provenance reste donc moins solide qu'une
lecture intégrale et archivée ; les liens permettent un contrôle manuel.
Les attestations de prénoms reposent sur une seule rédaction lexicographique,
pas sur plusieurs sources indépendantes.

## Ajouts retenus

| Date | Prénoms ajoutés | Attestation |
| --- | --- | --- |
| 11 février | Lurdes, Maria de Lurdes, Maria de Lourdes | Jour onomastique explicite |
| 13 mai | Maria de Fátima | Jour onomastique explicite |
| 6 juillet | Goreti, Maria Goreti | Jour onomastique explicite |
| 16 juillet | Carmo | Invocation mariale et fête du Carmo |
| 5 août | Neves | Invocation mariale et dédicace de Sainte-Marie-Majeure |
| 15 août | Maria da Assunção | Prénom composé et fête de l'Assomption |
| 8 septembre | Natividade | Invocation mariale et Nativité de Marie |
| 15 septembre | Dores | Invocation mariale et Notre-Dame des Douleurs |
| 7 octobre | Rosário | Invocation mariale et Notre-Dame du Rosaire |
| 8 décembre | Conceição, Maria da Conceição | Invocation mariale et Immaculée Conception |

L'article **Maria** d'Infopédia explique précisément qu'au Portugal des
invocations mariales deviennent des prénoms, parfois en remplaçant le
composé : Conceição pour Maria da Conceição, par exemple. Carmo, Neves,
Natividade, Dores et Rosário figurent explicitement dans sa liste.
Les dates proviennent notamment du Secretariado Nacional de Liturgia,
des Carmélites séculières du Portugal et de ressources en portugais
européen d'Opus Dei.

La date fixe d'une dévotion ne désigne pas nécessairement le week-end
d'une fête municipale ou paroissiale. Aucun calcul de fête mobile ni
harmonisation de toutes les fêtes mariales n'est introduit.

## Choix prudents et limites

- **Socorro** reste en attente : la notice évoque le Perpétuel Secours
  mais donne le 8 septembre. Ne pas déduire arbitrairement une date du patron.
- **Bibiana** reste en attente : la date du 28 août donnée dans l'extrait
  nécessite un recoupement avant de l'associer à la martyre romaine.
- **Leonor** n'est pas ajouté à partir de la seule notice d'Eleonora :
  une parenté incertaine ne suffit pas à transférer une fête.
- Lourdes, Fátima, Assunção et Maria Goretti sont déjà présents : ils
  ne sont ni dupliqués ni reclassés. Leurs catégories historiques, parfois
  discutables, restent inchangées.
- Ce travail n'est **pas un audit exhaustif des 826 entrées**, ni une
  validation de toutes les dates ou catégories antérieures.

## Préservation et contrôles

Les nouveaux noms sont tous classés `prenom` dans `type` et `source_type`,
après les entrées existantes. La comparaison au fichier initial confirme
la préservation intégrale de ses entrées, catégories et ordre ; les ajouts
correspondent exactement aux 14 associations documentées.
Les cinq autres calendriers et les rapports, validateurs et tests précédents
ont conservé leurs empreintes pendant cette passe.

Aucun code de capteur, identifiant d'entité ou numéro de version modifié.
La limite d'affichage existante de cinq noms au total et par catégorie
reste inchangée. Aucune date enrichie ne dépasse cinq entrées `prenom`
ni cinq entrées au total. En concaténant tous les noms, le maximum du
calendrier portugais est de **61 caractères**, inférieur à 255.

Contrôles exécutés avec succès :

```sh
python3 scripts/validate_languages.py
python3 scripts/validate_french_name_days.py
python3 scripts/validate_english_name_days.py
python3 scripts/validate_italian_name_days.py
python3 scripts/validate_spanish_name_days.py
python3 scripts/validate_german_name_days.py
python3 scripts/validate_portuguese_name_days.py
python3 -m unittest discover -s tests -v
git diff --check
```

**76 tests réussis**, dont 14 tests portugais. Les tests hors ligne vérifient
la structure et les choix de provenance enregistrés, pas la véracité ou
le contenu futur des sites.

Pas de déploiement ni d'essai sur une instance Home Assistant en fonctionnement.
Après installation : sélectionner le portugais, contrôler les capteurs
du jour et leurs catégories, et vérifier que les identifiants d'entité
restent inchangés. Aucun commit, push ou release dans cette passe.
