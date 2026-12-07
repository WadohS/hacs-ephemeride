# Bilan des six calendriers de prénoms initiaux

État de la version 1.4.8, le 7 décembre 2026. Les **six langues initiales ont une passe
documentée**, avec des sources, un validateur hors ligne et des tests de
régression. Cela clôt la première série d'enrichissements linguistiques,
**pas un audit historique exhaustif de chaque entrée**.

Le polonais ajouté ensuite dispose d'un [bilan séparé](polish-name-days-audit.md).
Le roumain dispose également d'un [bilan séparé](romanian-name-days-audit.md).
L'intégration prend désormais en charge huit langues ; les chiffres ci-dessous
décrivent les six passes initiales.

## Résultats

| Langue | Ajouts prénom/date de la passe | Entrées actuelles | Dont `prenom` | Bilan et sources |
| --- | ---: | ---: | ---: | --- |
| Français | 86 | 1 202 | 729 | [Audit](french-name-days-audit.md) |
| Anglais | 79 | 526 | 115 | [Audit](english-name-days-audit.md) |
| Allemand | 69 | 876 | 113 | [Audit](german-name-days-audit.md) |
| Espagnol | 33 | 1 219 | 490 | [Audit](spanish-name-days-audit.md) |
| Italien | 40 | 945 | 504 | [Audit](italian-name-days-audit.md) |
| Portugais | 14 | 826 | 152 | [Audit](portuguese-name-days-audit.md) |

Chaque fichier contient **366 dates**. Les passes documentent **321 ajouts
prénom/date**, dont 86 français déjà publiés dans la version 1.4.7 et
**235 ajouts dans les cinq autres langues inclus dans la version 1.4.8**. Ce décompte
ne représente pas 321 prénoms uniques et ne constitue pas un solde net :
le français et l'anglais comportent aussi les corrections décrites dans
leurs audits respectifs.

## Conventions conservées

- **Français** : référence Nominis, avec divergences et exceptions documentées,
  dont Bertille conservée au 6 novembre.
- **Anglais** : variantes rattachées à des patrons documentés selon une
  convention du projet, pas à un calendrier national universel.
- **Allemand** : listes de Namenstage du diocèse d'Augsbourg ;
  Matthias au 24 février et Elisabeth au 19 novembre.
- **Espagnol** : Espagne comme référence, traditions et formes régionales
  conservées ; Macarena au 18 décembre, pas de date fixe inventée pour Rocío.
- **Italien** : usages de l'onomastico, dévotions et alternatives locales
  attestées ; plusieurs fêtes possibles ne sont pas automatiquement des erreurs.
- **Portugais** : Portugal comme référence ; jour onomastique explicite
  distingué du rattachement à une invocation mariale documentée.

Tous les nouveaux prénoms portent `type: prenom` et `source_type: prenom`.
Les catégories anciennes discutables ne sont pas corrigées sans vérification
dans le seul but d'uniformiser les fichiers.

## Incertitudes qui restent ouvertes

- Certaines notices françaises n'ont pas fourni de date exploitable ;
  Sarah présente des sources contradictoires.
- Augustus au 29 février en anglais reste à vérifier. Les autres calendriers
  ne prétendent pas non plus résoudre toutes les questions historiques du
  29 février.
- Les recoupements ne sont pas systématiques pour chaque ajout. Plusieurs
  associations reposent sur une seule rédaction ; les audits donnent la
  méthode effectivement utilisée.
- Pour le portugais, les passages d'Infopédia et de Liturgia ont été lus
  dans des extraits indexés après refus d'accès direct HTTP 403. Socorro,
  Bibiana et Leonor restent en attente.
- Les fêtes mobiles et toutes les variantes régionales ou confessionnelles
  ne sont pas couvertes par ce calendrier fixe.

## Vérification finale et Home Assistant

Une commande lance les neuf validateurs (structure générale et huit langues)
ainsi que la suite de tests :

```sh
python3 scripts/validate_name_days.py
git diff --check
```

Le contrôle final réussit avec **76 tests**. Les validateurs vérifient les
choix de provenance enregistrés, pas la vérité historique de chaque source
ni sa disponibilité future. La longueur maximale de la concaténation de
tous les noms d'une date est de **111 caractères** sur les six calendriers,
donc inférieure à la limite de 255.

Aucun code de capteur, identifiant d'entité, version ni automatisation n'est
modifié par cette finalisation. La limite existante de cinq noms exposés
au total et par catégorie est conservée ; certains ajouts restent hors des
listes exposées, comme détaillé dans les audits italien, espagnol et allemand.

Aucun essai sur une instance Home Assistant en fonctionnement ni déploiement.
Après installation, contrôler dans chaque langue les capteurs du jour,
les catégories et la conservation des identifiants d'entité. Les cinq passes
complémentaires sont regroupées dans la version 1.4.8 ; les bilans linguistiques
décrivent les vérifications et limites constatées pendant chaque passe.
