# Prénoms allemands : première passe sourcée

Vérification du 7 décembre 2026. **69 associations prénom/date ajoutées sur
18 dates**, pour **69 formes de prénoms distinctes**. Le calendrier passe
de 807 à 876 entrées, dont 44 à 113 entrées `prenom`, sur 366 dates.

## Convention retenue

Référence : les **Namenstage catholiques en Allemagne**, à partir des fiches
du **diocèse d'Augsbourg**. Il ne s'agit pas d'une pratique universelle de
tous les Allemands, ni d'un calendrier commun à toutes les confessions,
ni d'un audit de tous les usages autrichiens ou suisses.

Chaque ajout a été vérifié dans la rubrique **Namenstage** de la fiche du
patron, avec la date indiquée sous **Gedenktag** sur cette même page.
Ce n'est donc pas un simple rattachement déduit d'une étymologie ou d'une
ressemblance, ni une traduction du calendrier français.

Les nouveaux noms sont tous des `prenom`, également dans `source_type`.
La présence d'une forme féminine dans la liste d'un patron masculin ne
crée pas une sainte supplémentaire. Un prénom à plusieurs origines peut
avoir d'autres patrons : Ben, Lena ou Nele ne sont pas déclarés exclusivement
liés au patron retenu ici.

## Ajouts

| Date | Formes ajoutées | Patron ou fête de référence |
| --- | --- | --- |
| 17 janvier | Toni, Antonie, Tonia | Antonius der Große |
| 20 janvier | Bastian, Basti, Wastl, Sebi | Sebastian |
| 24 février | Mats, Mattes, Mathis, Thies | Matthias |
| 19 mars | Sepp, Jupp | Josef von Nazareth |
| 29 avril | Kathrin, Karin, Karina | Katharina von Siena |
| 24 juin | Johann, Hans, Hannes, Jan, Yannik | Johannes der Täufer |
| 11 juillet | Ben, Benny, Bendix | Benedikt von Nursia |
| 13 juillet | Heinz, Heiner, Henning, Hendrik, Henrike | Heinrich |
| 22 juillet | Lena, Magda, Magdalene | Maria Magdalena |
| 18 août | Elena, Ellen, Nele, Lene | Helena |
| 12 septembre | Marie, Mia, Maja, Miriam, Maike, Mareike | Maria Namen |
| 21 septembre | Jonas, Jonah | Jonas, prophète |
| 29 septembre | Mike, Maik, Michelle, Michaela | Michael |
| 10 novembre | Leon | Leo der Große |
| 19 novembre | Elisa, Ella, Elsa, Elsbeth, Lisbeth, Bettina, Ilse | Elisabeth von Thüringen |
| 29 novembre | Fritz, Fred, Friedel, Rike | Friedrich von Regensburg |
| 6 décembre | Niklas, Niko, Niels, Klaus, Nicole | Nikolaus von Myra |
| 26 décembre | Stefan, Steffen, Stefanie, Steffi | Stephanus |

Les liens directs des 18 fiches et les raisons de chaque choix sont dans
[`german-name-days-sources.json`](german-name-days-sources.json). La sélection
comprend notamment des formes familières ou régionales telles que Wastl,
Sepp et Jupp. Toutes les formes internationales des fiches ne sont pas
reprises, et leurs autres dates possibles ne sont pas ajoutées systématiquement.

Jonas et Jonah sont rattachés au **prophète Jonas**, explicitement cité par
la source au 21 septembre, et non à Matthäus, déjà présent le même jour.
Il n'est pas nécessaire de créer une entrée de saint supplémentaire pour
enregistrer une fête de prénom sourcée.

## Particularités du calendrier germanophone

- **Matthias reste au 24 février.** La fiche diocésaine confirme cette date.
  L'[Ökumenisches Heiligenlexikon](https://www.heiligenlexikon.de/BiographienM/Matthias.htm)
  distingue explicitement le 14 mai du calendrier général du 24 février
  dans l'espace germanophone. Il mentionne aussi des reports au 25 février
  selon le calendrier historique ou confessionnel et les années bissextiles.
  Cette passe ne transforme pas le calendrier fixe en calcul liturgique
  annuel et ne duplique pas automatiquement les noms au 25 février.
- **Elisabeth de Thuringe reste au 19 novembre**, date de commémoration
  donnée par le diocèse, distincte du 17 novembre indiqué comme date de
  décès. Les variantes ne sont pas transférées au 17 par analogie avec
  une autre langue.
- **Mariä Heimsuchung au 2 juillet** est conservée, sans harmonisation
  forcée avec le calendrier romain général.
- **Klaus au 25 septembre**, Nicole au 6 mars et Stefan/Stephanie au
  16 août sont conservés : ajouter une autre fête ne rend pas les précédentes
  automatiquement erronées.
- **Hanna/Hannah restent en attente.** Les deux fiches de Vorname.com
  consultées donnent des dates différentes. Elles ne justifient pas de
  tout fusionner automatiquement avec Anna au 26 juillet.

## Méthode et limites des sources

Après inventaire du fichier initial, les **18 pages diocésaines retenues**
ont été téléchargées et leur texte contrôlé : les 69 noms ajoutés figurent
exactement dans leurs listes de Namenstage et leurs dates correspondent
au Gedenktag. Des recherches ciblées dans Vorname.com ont servi à repérer
des variantes et des divergences ; aucune date de ce site n'est nécessaire
pour justifier les ajouts finalement retenus.

La source principale est une institution catholique allemande, mais **une
seule rédaction diocésaine** fournit les 69 associations. Cela ne constitue
pas un recoupement indépendant de chaque prénom, une certification de
toutes les traditions locales ou une vérification critique de toutes les
biographies. L'autre source hagiographique sert ici à contextualiser Matthias.

Ce n'est **pas un audit exhaustif des 876 entrées**. Les associations et
catégories antérieures restent inchangées, même lorsqu'elles sont discutables :
Lisa est déjà classée `sainte`, Friederike et Stephanie `saint`, par exemple.
L'entrée Oswald du 29 février est conservée, sans prétendre avoir réglé
toutes les questions de calendriers bissextiles.

## Home Assistant et validation

Aucune entrée antérieure supprimée, déplacée ou reclassée : les ajouts sont
placés après les noms existants. Aucun code de capteur, identifiant d'entité,
version, automatisation ou comportement de classement modifié.
Les autres calendriers et les travaux précédents sont conservés.

La limite existante de **cinq noms exposés**, au total et par catégorie,
reste inchangée. Certains ajouts ne seront donc pas visibles dans toutes
les listes exposées. Au-delà des cinq premiers `prenom` se trouvent :

- Henrike au 13 juillet ;
- Mareike au 12 septembre ;
- Bettina et Ilse au 19 novembre.

```sh
python3 scripts/validate_languages.py
python3 scripts/validate_french_name_days.py
python3 scripts/validate_english_name_days.py
python3 scripts/validate_italian_name_days.py
python3 scripts/validate_spanish_name_days.py
python3 scripts/validate_german_name_days.py
python3 -m unittest discover -s tests -v
git diff --check
```

Le validateur allemand contrôle les 366 dates réelles, les doublons par date,
les catégories, les ajouts documentés, leurs patrons et leurs références.
La limite de 255 caractères est contrôlée de façon conservatrice en
concaténant tous les noms de chaque date ; le maximum actuel est de
68 caractères. Les tests hors ligne vérifient les choix enregistrés,
pas le contenu futur ou la disponibilité des sites.

Aucun test sur une instance Home Assistant en fonctionnement ni déploiement.
Après installation, sélectionner l'allemand et vérifier les capteurs du jour,
les catégories et la conservation des identifiants d'entité, en tenant
compte de la limite d'affichage à cinq noms.
