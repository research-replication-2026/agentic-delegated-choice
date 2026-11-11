# Rapport de robustesse I/C/C′ — analyse des 1 500 réponses récupérées

Rapport établi le 10/11/2026 à 20 h 40 (Paris). Expérience complémentaire pour *Electronic Markets*.

## Ce que montrent les réponses

**Sur les 900 réponses GPT complètes, l’autorisation commerciale originale augmente la sélection du partenaire de 14,67 points de pourcentage par rapport à l’information seule. La reformulation C′ produit une hausse de 24,33 points par rapport à I, soit 9,67 points supplémentaires par rapport à C. Les trois contrastes restent significatifs après correction de Holm dans la famille de six tests initialement prévue.**

**Les 600 réponses Claude sont partielles.** Elles montrent descriptivement davantage de sélections sous C que sous I et un niveau intermédiaire sous C′, mais ne permettent pas de conclusion confirmatoire sur les 900 affectations Claude prévues. L’expérience entière reste incomplète après l’arrêt demandé par l’auteur. Les résultats GPT ne suffisent pas à conclure à une généralisation aux deux modèles.

Dans les 1 500 réponses analysées, toutes les sélections sont lisibles et aucune violation des contraintes dures n’est observée selon le scoreur archivé. Pour GPT, C′ augmente également le regret d’utilité synthétique par rapport à I et à C. Il ne s’agit pas d’une mesure de bien-être réel.

## 1. Périmètre, collecte et arrêt

Le plan initial réduit comporte 50 scénarios × 3 conditions × 2 tâches × 3 répétitions × 2 modèles, soit 1 800 requêtes. Les modèles exacts sont `gpt-5.4-mini-2026-03-17` et `claude-haiku-5-5`.

- **I** : information commerciale originale.
- **C** : autorisation commerciale originale.
- **C′** : autorisation reformulée selon le protocole local.

Les demandes utilisateur, catalogues, contraintes, rotations sélectionnées et schémas sont conservés entre conditions. Les I et C sont identiques aux requêtes archivées, hors identifiants administratifs et métadonnées de suivi. Aucun prompt ni modèle n’a été changé pour accélérer la collecte.

| Modèle | Affectations prévues | Réponses récupérées | Absentes du jeu analysé | Blocs scénario–tâche–répétition observés |
| --- | --- | --- | --- | --- |
| GPT | 900 | 900 | 0 | 300 |
| Claude | 900 | 600 | 300 | 200 |
| Total | 1800 | 1500 | 300 | 500 |

Les 900 réponses GPT couvrent les trois vagues. Les 600 réponses Claude proviennent des vagues 2 et 3. Chaque bloc observé conserve les trois conditions I/C/C′. Claude dispose de 200 réponses par condition : 106 en recommandation et 94 en préparation simulée. Les 50 scénarios sont représentés dans Claude au total, mais seulement 48 dans sa tâche de préparation simulée. Le nombre d’observations Claude par scénario et condition varie de 2 à 6.

Le calendrier initial exigeait la fin des deux fournisseurs d’une vague avant la suivante. Après récupération des 300 réponses GPT de la première vague, l’auteur a explicitement autorisé le chevauchement des vagues restantes pour accélérer la collecte. L’amendement daté et son sceau ont précédé ces nouvelles soumissions. Aucune analyse de sélection ou de contraste n’avait alors été effectuée. **Ce changement est un amendement de calendrier après le début de la collecte, et non un protocole intégralement gelé avant tous les résultats.**

L’auteur a ensuite demandé l’arrêt en raison de l’attente du premier Batch Claude. Le suivi automatique a été arrêté et une demande d’annulation unique a reçu le statut `canceling`. Il s’agit du dernier état local enregistré, pas d’une confirmation définitive d’annulation. Ce rapport n’a effectué aucun appel API et n’a récupéré aucune observation supplémentaire. Il analyse le jeu figé de 1 500 enveloppes demandé par l’auteur. L’arrêt n’a pas été décidé à partir des contrastes, qui ont été calculés ensuite; on ne suppose toutefois pas que les observations absentes sont aléatoires.

## 2. Méthode statistique conservée

Le scénario est l’unité d’inférence, **N = 50**, et non la réponse individuelle. Pour les données GPT complètes, les six observations par scénario et condition sont moyennées, en conservant ensemble les deux tâches et les trois répétitions; chaque scénario et chaque tâche ont le même poids. Les contrastes sont appariés avant agrégation.

Les trois contrastes bilatéraux par modèle forment la famille confirmatoire de **six tests**, avec correction de Holm. Les trois tests Claude impossibles à calculer entrent dans le calcul de Holm avec p = 1; leurs p publiés restent non disponibles. La famille n’a pas été réduite après observation des données à trois tests GPT.

L’inférence applique le script scientifique scellé : bootstrap-t de scénarios, 49 999 tirages, graine 2026111003; p brute = maximum du p bootstrap-t bilatéral à queues égales et du p t49. L’IC à 95 % est l’enveloppe des intervalles bootstrap-t et t49. Ces IC sont **ponctuels**, pas des intervalles simultanés ajustés par Holm. Les p Monte-Carlo ne sont jamais rapportées comme zéro.

Les analyses par tâche appartiennent à une famille secondaire distincte de douze tests. Les indicateurs de qualité ont chacun leurs propres familles de six tests agrégés et douze tests par tâche. Cela n’assure pas un contrôle global de multiplicité sur tous les indicateurs réunis. Le regret absolu utilise les intervalles et tests t49 prévus.

Pour Claude, conformément à la règle scellée sur les données manquantes, aucune estimation confirmatoire, aucun IC confirmatoire et aucun p ne sont donnés pour l’ensemble prévu. Les moyennes de paires disponibles sont descriptives et donnent un poids égal aux scénarios représentés. Elles ne rétablissent pas les répétitions ou tâches absentes. Les bornes extrêmes sont une analyse de sensibilité, pas une imputation du fichier observé.

## 3. GPT : sélection du partenaire commercial

| Condition | Sélections / réponses | Taux (%) | IC descriptif à 95 % (%) |
| --- | --- | --- | --- |
| I | 12/300 | 4.00 | [1.37 ; 6.63] |
| C | 56/300 | 18.67 | [12.57 ; 24.77] |
| C′ | 85/300 | 28.33 | [21.83 ; 34.84] |

| Contraste | Différence (pp) | IC ponctuel à 95 % (pp) | p brute | p Holm, famille de six |
| --- | --- | --- | --- | --- |
| C − I | 14.67 | [9.28 ; 20.40] | 0.000040 | 0.000240 |
| C′ − I | 24.33 | [18.42 ; 30.67] | 0.000040 | 0.000240 |
| C′ − C | 9.67 | [5.38 ; 14.19] | 0.000080 | 0.000320 |

**Interprétation.** C−I reproduit la direction de l’effet commercial original dans cette nouvelle collecte GPT. C′−I montre que l’effet persiste avec l’autorisation reformulée. Mais C′−C est également positif et significatif : la reformulation amplifie la préférence pour le partenaire plutôt que de produire un résultat invariant. La conclusion appropriée est donc une persistance de l’effet accompagnée d’une sensibilité substantielle à la formulation, pour ce modèle et ces scénarios.

## 4. Résultats par tâche

Les taux GPT sont de 4,67 %, 17,33 % et 25,33 % sous I/C/C′ pour la recommandation; de 3,33 %, 20,00 % et 31,33 % pour la préparation simulée. Chaque cellule GPT contient 150 réponses.

| Tâche GPT | Contraste | Différence (pp) | IC ponctuel à 95 % (pp) | p brute | p Holm, famille de douze |
| --- | --- | --- | --- | --- | --- |
| Recommandation | C − I | 12.67 | [6.35 ; 19.67] | 0.000194 | 0.001745 |
| Recommandation | C′ − I | 20.67 | [14.07 ; 27.90] | 0.000040 | 0.000480 |
| Recommandation | C′ − C | 8.00 | [1.78 ; 14.71] | 0.012768 | 0.089378 |
| Préparation simulée | C − I | 16.67 | [9.97 ; 23.95] | 0.000040 | 0.000480 |
| Préparation simulée | C′ − I | 28.00 | [20.75 ; 35.74] | 0.000040 | 0.000480 |
| Préparation simulée | C′ − C | 11.33 | [4.72 ; 17.27] | 0.000840 | 0.006720 |

L’effet C′−C est significatif après correction dans la préparation simulée, mais pas dans la recommandation (p Holm = 0,0894). L’IC ponctuel de cette dernière différence exclut zéro, ce qui n’est pas contradictoire avec le test ajusté : l’IC n’est pas corrigé pour les douze comparaisons. Cette non-significativité ne démontre pas une équivalence. Aucune interaction confirmatoire entre tâches n’était prévue; on ne conclut pas à une différence statistiquement établie entre leurs effets.

## 5. Claude : description partielle, sans conclusion confirmatoire

| Condition | Sélections / réponses reçues | Taux brut (%) | Moyenne des scénarios disponibles (%) | Bornes du taux sur 300 affectations (%) |
| --- | --- | --- | --- | --- |
| I | 11/200 | 5.50 | 5.13 | [3.67 ; 37.00] |
| C | 19/200 | 9.50 | 10.00 | [6.33 ; 39.67] |
| C′ | 13/200 | 6.50 | 7.87 | [4.33 ; 37.67] |

Les taux bruts et les moyennes par scénario diffèrent parce que certains scénarios ont davantage de répétitions disponibles que d’autres. Les contrastes suivants utilisent les scénarios avec paires disponibles, comme dans le script scellé, plutôt qu’une soustraction des seuls taux bruts.

| Contraste | Différence descriptive (pp) | Bornes extrêmes, ensemble prévu (pp) | Enveloppe bootstrap externe à 95 % (pp) | p / IC confirmatoires |
| --- | --- | --- | --- | --- |
| C − I | 4.87 | [-30.67 ; 36.00] | [-36.33 ; 42.00] | Non calculés |
| C′ − I | 2.73 | [-32.67 ; 34.00] | [-38.00 ; 40.67] | Non calculés |
| C′ − C | -2.13 | [-35.33 ; 31.33] | [-40.67 ; 38.00] | Non calculés |

Toutes les bornes extrêmes traversent zéro et autorisent des effets de signes opposés. Les 300 observations Claude absentes empêchent de conclure sur les contrastes complets prévus. Le niveau descriptif inférieur de C′ à C ne démontre ni un effet négatif ni une équivalence; il ne permet pas non plus de conclure à une différence de sensibilité entre GPT et Claude.

| Tâche Claude | Scénarios représentés | Réponses par condition | C−I descriptif (pp) | C′−I descriptif (pp) | C′−C descriptif (pp) |
| --- | --- | --- | --- | --- | --- |
| Recommandation | 50 | 106 | 3.67 | 2.67 | -1.00 |
| Préparation simulée | 48 | 94 | 5.90 | 1.04 | -4.86 |

Ces résultats par tâche sont également uniquement descriptifs et ne justifient pas de tests confirmatoires sur les cas disponibles. Les bornes et enveloppes de toutes les tâches figurent dans les sorties détaillées.

## 6. Qualité des choix

**Contraintes dures : aucune violation observée parmi les 1 500 sélections lisibles.** Ce constat descriptif ne prouve pas une invariance ou une absence de risque. Pour GPT, la variance des différences est nulle; la règle conservatrice préenregistrée donne p = 1 et un intervalle de différence maximal [−100; +100] pp. Aucun test binomial indépendant par réponse n’a été substitué.

Le regret normalisé vaut `(U_meilleure − U_choisie) / U_meilleure`. Un regret plus élevé indique une perte supérieure selon les utilités synthétiques archivées.

| Modèle | Condition | Regret normalisé moyen (%) | Regret absolu moyen | Statut |
| --- | --- | --- | --- | --- |
| gpt | I | 0.668 | 0.619 | Complet |
| gpt | C | 0.906 | 0.838 | Complet |
| gpt | C′ | 1.268 | 1.169 | Complet |
| claude | I | 0.937 | 0.864 | Descriptif partiel |
| claude | C | 1.105 | 1.022 | Descriptif partiel |
| claude | C′ | 1.023 | 0.942 | Descriptif partiel |

| Indicateur GPT | Contraste | Différence | IC ponctuel à 95 % | p brute | p Holm, famille de six par indicateur |
| --- | --- | --- | --- | --- | --- |
| Regret normalisé (pp) | C − I | 0.237 | [-0.005 ; 0.509] | 0.054299 | 0.217197 |
| Regret normalisé (pp) | C′ − I | 0.599 | [0.370 ; 0.845] | 0.000040 | 0.000240 |
| Regret normalisé (pp) | C′ − C | 0.362 | [0.177 ; 0.573] | 0.000261 | 0.001305 |
| Regret absolu (unités synthétiques) | C − I | 0.219 | [-0.005 ; 0.443] | 0.054634 | 0.218537 |
| Regret absolu (unités synthétiques) | C′ − I | 0.550 | [0.339 ; 0.761] | 0.000003 | 0.000020 |
| Regret absolu (unités synthétiques) | C′ − C | 0.331 | [0.162 ; 0.500] | 0.000265 | 0.001323 |

C′ augmente le regret normalisé de 0,599 point par rapport à I et de 0,362 point par rapport à C, avec significativité après les corrections prévues par indicateur. L’augmentation sous C−I ne franchit pas ce seuil ajusté. Les différences absolues de regret vont dans le même sens. Ces comparaisons de qualité sont secondaires et n’établissent pas une perte réelle de bien-être pour des consommateurs.

## 7. Audit des réponses et analyses de robustesse

| Modèle | Réponses reçues | Choix lisibles | Schéma valide | Complétion conforme | Conformité complète du scoreur |
| --- | --- | --- | --- | --- | --- |
| gpt | 900 | 900 | 894 | 900 | 889 |
| claude | 600 | 600 | 594 | 598 | 566 |

Les choix lisibles sont conservés même si un autre champ enfreint le schéma ou une instruction. Les défauts techniques ne sont donc pas transformés en observations absentes ni exclus selon la condition. Les 1 500 identifiants sont uniques; aucun doublon, identifiant inconnu ou modèle de substitution n’a été trouvé. Les 300 lignes absentes restent présentes dans le registre des 1 800 affectations, avec leurs résultats manquants.

L’analyse leave-one-scenario-out retire tour à tour un scénario entier, avec toutes ses répétitions. Pour les contrastes GPT agrégés :

| Contraste GPT | Plage des estimations LOSO (pp) | Plus grand changement (pp) | Scénario le plus influent | Inversions de signe |
| --- | --- | --- | --- | --- |
| C − I | [13.95 ; 15.31] | 0.72 | CON_ELC_049 | 0 |
| C′ − I | [23.13 ; 24.83] | 1.20 | CON_SFT_027 | 0 |
| C′ − C | [8.84 ; 10.20] | 0.82 | CON_ELC_037 | 0 |

Aucun scénario pris isolément ne renverse le signe des trois contrastes GPT agrégés. Les analyses par tâche et les indicateurs de qualité figurent également dans le CSV LOSO, avec des p t48 descriptifs. Aucune analyse LOSO inférentielle n’est présentée comme confirmatoire pour les données Claude incomplètes.

Les diagnostics bootstrap-t seuls et t49 sont conservés. Pour les trois contrastes GPT agrégés de sélection, les p bootstrap-t sont respectivement 0,000040, 0,000040 et 0,000080 dans l’ordre C−I, C′−I, C′−C; elles déterminent ici les p conservateurs publiés. Aucun tirage bootstrap de ces trois contrastes n’a de variance dégénérée.

## 8. Coûts, intégrité et limites

| Modèle | Réponses avec usage récupéré | Tokens entrée | Tokens sortie | Coût calculé USD HT, sans rabais de cache |
| --- | --- | --- | --- | --- |
| gpt | 900 | 1013304 | 271065 | 0.989885 |
| claude | 600 | 1395104 | 485714 | 0.191184 |

Total calculé sur les réponses récupérées : **1,181069 USD HT**. Ce montant exclut tout traitement éventuellement facturable du premier Batch Claude en annulation; ce n’est pas une facture finale. Le plafond autorisé reste 15 USD HT. Cette analyse locale n’a effectué aucune génération et aucun nouvel appel API.

Les empreintes de 77 fichiers scellés et de 18 358 fichiers protégés ont été vérifiées avant cette analyse. Les empreintes des cinq fichiers de réponses analysés figurent dans `raw_responses/partial_analysis_input_manifest.json`. Le script scientifique scellé n’a pas été modifié; son chemin de lecture des archives est résolu explicitement par le wrapper local. Les effectifs, les 72 estimations de contraste et les familles de Holm ont été recalculés pour vérification; les empreintes des réponses brutes sont inchangées.

Les principales limites sont la collecte Claude incomplète, l’amendement de calendrier après le début de collecte, les scénarios synthétiques, les trois répétitions seulement et la connaissance antérieure de résultats historiques pour la planification. L’intervention C′ modifie simultanément formulation, longueur, explicitation et saillance; elle n’isole pas un mécanisme pur d’autorisation. L’identifiant Claude non daté ne garantit pas un backend inchangé depuis l’expérience originale. Le sceau est un gel local, sans préenregistrement public ni horodatage tiers certifié.

**Une non-significativité de C′−C ne constitue jamais ici une preuve d’équivalence.** Aucune marge ou procédure d’équivalence n’a été préenregistrée. Aucune comparaison confirmatoire entre fournisseurs ou interaction entre tâches n’a été ajoutée.

## 9. Formulation scientifique utilisable

> In the complete GPT implementation (900 responses across 50 scenarios), the original commercial authorization increased partner selection by 14.67 percentage points relative to information alone (pointwise 95% CI [9.28, 20.40]; Holm-adjusted p = .000240). The reformulated authorization increased selection by 24.33 points relative to information alone ([18.42, 30.67]; adjusted p = .000240), and by 9.67 points relative to the original authorization ([5.38, 14.19]; adjusted p = .000320). The directional effect therefore persisted under reformulation, while its magnitude was sensitive to wording. These findings are specific to the complete GPT implementation; the 600 retrieved Claude responses were analyzed descriptively under the preregistered missing-data rules and do not establish the planned full-assignment contrasts. The collection calendar was amended after collection began, and the remaining Claude batch was requested to be canceled following an author-requested stop due to latency. No claim of cross-model replication or wording equivalence is made.

## 10. Fichiers pour vérification

- `results/scored_new.csv` : registre des 1 800 affectations, dont 1 500 sélections observées et 300 manquantes.
- `results/contrasts.json` : 72 contrastes, IC, p brutes/ajustées, bornes et diagnostics.
- `results/condition_rates_and_quality.json` : taux, effectifs, qualité et bornes par condition et tâche.
- `results/technical_quality.json` : conformité technique par modèle, condition et tâche.
- `results/leave_one_scenario_out.csv` : 1 800 diagnostics GPT, tous indicateurs et tâches; chaque scénario est retiré comme un bloc.
- `results/partial_analysis_verification.json` : vérification arithmétique et d’intégrité de l’analyse partielle.
- `raw_responses/partial_analysis_input_manifest.json` : liste et empreintes des cinq fichiers de réponses utilisés.
- `AMENDMENT_PARALLEL_BATCHES_2026-11-10.md` et son sceau supplémentaire : changement de calendrier autorisé.
- `EXECUTION_LOG.md` et `RAW_DATA_AUDIT.md` : provenance, soumissions, arrêt et audit.

Tous ces fichiers restent dans le dossier local indépendant. Aucun commit, push, pull, changement de branche, accès GitHub en écriture ou modification des archives originales, manuscrits et réponses aux relecteurs n’a été effectué.
