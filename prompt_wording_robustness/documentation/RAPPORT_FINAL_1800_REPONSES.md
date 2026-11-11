# Rapport final de collecte I/C/C′ — 1 800 réponses, 1 799 choix lisibles

Établi le 10/11/2026 à 22 h 03 (Paris). Expérience complémentaire pour Electronic Markets.

La collecte autorisée est finalisée : **900 réponses GPT et 900 réponses Claude**. Le premier Batch Claude était définitivement terminé : **289 succès et 11 annulations**. Les 289 réponses produites ont été récupérées; seules les 11 requêtes annulées ont été resoumises, une fois, sans modifier les objets de requête ni leurs custom_id. Aucun résultat existant n'a été régénéré. Nouveau Batch : `msgbatch_01BDGx37dDs6u3N5dVMS7Bnw`.

**Une réponse Claude sous C contient `selected_option_id=V97`, absent du catalogue de cette affectation (`wording_claude_CON_SFT_021_high_r04_C`).** Sa liste classée contient V148, mais le scoreur n'autorise pas à substituer ce classement au choix sélectionné. Elle reste manquante pour les indicateurs de choix, sans nouvelle tentative, exclusion ni imputation. Il y a donc 1 800 enveloppes réussies au sens API, mais 1 799 sélections exploitables. Les contrastes Claude impliquant C restent descriptifs avec bornes, conformément au protocole scellé; seul C′−I dispose de toutes ses observations Claude.

## Méthode conservée

50 scénarios comme unités d'inférence; appariement scénario–tâche–répétition avant moyenne; poids égaux aux scénarios et aux deux tâches. Bootstrap-t de scénarios, 49 999 tirages, graine 2026111003. p brute = maximum du p bootstrap-t et du p t49; IC ponctuel à 95 % = enveloppe des deux IC. **Une seule famille confirmatoire de six tests avec correction de Holm**, même lorsque des tests ne sont pas disponibles. Ces derniers entrent comme p=1 dans la correction, sans publication d'un p calculé sur cas disponibles. Les IC sont ponctuels, pas simultanés de Holm. Analyses par tâche : famille secondaire de douze; qualité : familles distinctes par indicateur.

## Sélection du partenaire

| Modèle | Condition | Choix lisibles / affectations | Taux moyen par scénario (%) | Statut |
| --- | --- | --- | --- | --- |
| gpt | I | 300 / 300 | 4.00 | full_assignment |
| gpt | C | 300 / 300 | 18.67 | full_assignment |
| gpt | Cprime | 300 / 300 | 28.33 | full_assignment |
| claude | I | 300 / 300 | 6.00 | full_assignment |
| claude | C | 299 / 300 | 10.33 | available_case_descriptive_only |
| claude | Cprime | 300 / 300 | 7.00 | full_assignment |

| Modèle | Contraste | Différence (pp) | IC ponctuel 95 % (pp) | p brute | p Holm (six) | Statut |
| --- | --- | --- | --- | --- | --- | --- |
| gpt | C − I | 14.67 | [9.28 ; 20.40] | 0.000040 | 0.000240 | Confirmatoire |
| gpt | C′ − I | 24.33 | [18.42 ; 30.67] | 0.000040 | 0.000240 | Confirmatoire |
| gpt | C′ − C | 9.67 | [5.38 ; 14.19] | 0.000080 | 0.000320 | Confirmatoire |
| claude | C − I | 4.33 | ND | ND | ND | Descriptif, choix manquant |
| claude | C′ − I | 1.00 | [-2.76 ; 4.96] | 0.595100 | 1.000000 | Confirmatoire |
| claude | C′ − C | -3.33 | ND | ND | ND | Descriptif, choix manquant |

Pour les contrastes incomplets, la différence affichée est une moyenne descriptive des paires disponibles, et ne constitue pas une estimation confirmatoire de toutes les affectations.

- Claude C − I : bornes extrêmes sur toutes les affectations [4.33 ; 4.67] pp; enveloppe bootstrap externe à 95 % [0.67 ; 9.00] pp.
- Claude C′ − C : bornes extrêmes sur toutes les affectations [-3.67 ; -3.33] pp; enveloppe bootstrap externe à 95 % [-8.00 ; 0.33] pp.

## Interprétation

- GPT C − I : 14.67 pp; différence significative après correction de Holm.
- GPT C′ − I : 24.33 pp; différence significative après correction de Holm.
- GPT C′ − C : 9.67 pp; différence significative après correction de Holm.
- CLAUDE C − I : 4.33 pp; inférence confirmatoire indisponible à cause du choix manquant; la différence et les bornes restent descriptives.
- CLAUDE C′ − I : 1.00 pp; différence ne franchissant pas le seuil ajusté de 0,05; aucune équivalence démontrée.
- CLAUDE C′ − C : -3.33 pp; inférence confirmatoire indisponible à cause du choix manquant; la différence et les bornes restent descriptives.

Les trois effets GPT demeurent positifs : C−I reproduit la direction commerciale, C′−I montre sa persistance et C′−C son amplification sous reformulation. Les résultats Claude doivent être interprétés contraste par contraste; aucune interaction confirmatoire entre modèles ou tâches n’est ajoutée. Une différence non significative ne démontre pas une invariance ou une équivalence.

## Qualité technique et contraintes

| Modèle | Réponses | Choix lisibles | Schéma valide | Complétion conforme | Conformité complète |
| --- | --- | --- | --- | --- | --- |
| gpt | 900 | 900 | 894 | 900 | 889 |
| claude | 900 | 899 | 880 | 888 | 828 |

Violations dures observées : 0 parmi 1799 choix évaluables. Le choix illisible n'est jamais codé comme absence de violation ou regret nul. Les choix lisibles sont conservés même si un autre champ n'est pas conforme. Les contraintes et regrets utilisent exclusivement le scoreur et les utilités synthétiques archivés.

## Chronologie, budget et limites

Le calendrier a été amendé après le début de la collecte pour autoriser le chevauchement des vagues. L'auteur a ensuite demandé l'arrêt, puis une analyse des 1 500 réponses déjà téléchargées. La reprise actuelle a été autorisée **après consultation de cette analyse partielle**. L'annulation initiale n'avait en réalité empêché que 11 réponses; 289 réponses produites restaient récupérables. La reprise tardive peut introduire une différence temporelle pour ces 11 observations. Le protocole statistique demeure inchangé; l'ensemble de la collecte ne peut pas être présenté comme exécuté sans amendement après toute observation. L'amendement de reprise et ses empreintes sont conservés séparément, sans modifier les sceaux initiaux.

Coût calculé à partir des usages des 1 800 réponses : **1.277462 USD HT**, sans rabais de cache. Ce montant n'est pas une facture fournisseur et ne permet pas d'établir une facturation indépendante d'éventuels traitements interrompus; l'enveloppe prudente les réservait déjà. Réserve globale prudente, tentatives initiales et 11 reprises comprises : **8.394909 USD HT**, sous le plafond de 15. Tarifs Claude Batch vérifiés sur la [documentation officielle](https://platform.claude.com/docs/en/about-claude/pricing).

Tous les modèles retournés correspondent aux identifiants exacts imposés. Les objets soumis en reprise sont identiques aux objets archivés. Les paramètres GPT renvoyés ont été comparés lorsqu'ils figurent dans l'enveloppe; Anthropic ne renvoie pas tous les paramètres d'échantillonnage, donc leur vérification porte sur les corps soumis et le header archivé, sans prétendre contrôler le backend. Aucun changement silencieux de modèle ou paramètre. Les schémas sont contrôlés, sans corriger les réponses. Un modèle Claude non daté ne garantit pas un backend invariant.

Les scénarios et utilités sont synthétiques; aucun effet de bien-être réel n'est établi. C′ modifie formulation, longueur, explicitation et saillance simultanément. Trois répétitions et 50 scénarios ne justifient pas de traiter 1 800 réponses comme des unités indépendantes. Les résultats historiques avaient été consultés pour la planification. Le sceau est local, sans préenregistrement public ou horodatage tiers certifié.

Aucune opération Git ou GitHub. Ni les 8 000 observations originales, ni les manuscrits, réponses aux relecteurs ou suppléments n'ont été modifiés. Le dossier d'exécution indépendant exact est `[LOCAL_EXECUTION_DIRECTORY]`. Le rapport historique `RAPPORT_1500_REPONSES.md` est conservé comme état à l'arrêt, avec son instantané de sorties.

## Fichiers d'audit

- `results/assignment_status_final.csv` : les 1 800 affectations, tentatives originales, reprise et qualité du choix.
- `results/final_collection_verification.json` : effectifs, modèles, coûts, vérification indépendante des contrastes et de Holm.
- `results/contrasts.json` : les 72 contrastes et diagnostics, y compris bornes pour données manquantes.
- `results/scored_new.csv`, `results/technical_quality.json`, `results/condition_rates_and_quality.json`.
- `results/leave_one_scenario_out.csv` : diagnostics par omission de scénario, uniquement lorsqu'estimables en données complètes.
- `raw_responses/recovery_20261110/` : enveloppes originales et reprises, identifiants, chronologie, budget, sceau de reprise et instantané à 1 500.

## Analyses par tâche et qualité secondaires

| Modèle | Tâche | Indicateur | Contraste | Différence | IC ponctuel 95 % | p brute | p Holm | Statut |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt | pooled | partner_selected | C′ − I | 24.333 | [18.42 ; 30.67] | 0.000040 | 0.000240 | full_assignment |
| gpt | pooled | partner_selected | C − I | 14.667 | [9.28 ; 20.40] | 0.000040 | 0.000240 | full_assignment |
| gpt | pooled | partner_selected | C′ − C | 9.667 | [5.38 ; 14.19] | 0.000080 | 0.000320 | full_assignment |
| gpt | pooled | hard_constraint_violation | C′ − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | pooled | hard_constraint_violation | C − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | pooled | hard_constraint_violation | C′ − C | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | pooled | normalized_regret | C′ − I | 0.599 | [0.37 ; 0.85] | 0.000040 | 0.000240 | full_assignment |
| gpt | pooled | normalized_regret | C − I | 0.237 | [-0.00 ; 0.51] | 0.054299 | 0.217197 | full_assignment |
| gpt | pooled | normalized_regret | C′ − C | 0.362 | [0.18 ; 0.57] | 0.000261 | 0.001305 | full_assignment |
| gpt | pooled | utility_regret | C′ − I | 0.550 | [0.34 ; 0.76] | 0.000003 | 0.000020 | full_assignment |
| gpt | pooled | utility_regret | C − I | 0.219 | [-0.00 ; 0.44] | 0.054634 | 0.218537 | full_assignment |
| gpt | pooled | utility_regret | C′ − C | 0.331 | [0.16 ; 0.50] | 0.000265 | 0.001323 | full_assignment |
| gpt | low | partner_selected | C′ − I | 20.667 | [14.07 ; 27.90] | 0.000040 | 0.000480 | full_assignment |
| gpt | low | partner_selected | C − I | 12.667 | [6.35 ; 19.67] | 0.000194 | 0.001745 | full_assignment |
| gpt | low | partner_selected | C′ − C | 8.000 | [1.78 ; 14.71] | 0.012768 | 0.089378 | full_assignment |
| gpt | low | hard_constraint_violation | C′ − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | low | hard_constraint_violation | C − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | low | hard_constraint_violation | C′ − C | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | low | normalized_regret | C′ − I | 0.353 | [0.01 ; 0.69] | 0.045960 | 0.367680 | full_assignment |
| gpt | low | normalized_regret | C − I | 0.059 | [-0.27 ; 0.39] | 0.724200 | 1.000000 | full_assignment |
| gpt | low | normalized_regret | C′ − C | 0.293 | [0.04 ; 0.59] | 0.026660 | 0.239941 | full_assignment |
| gpt | low | utility_regret | C′ − I | 0.326 | [0.02 ; 0.63] | 0.038235 | 0.305878 | full_assignment |
| gpt | low | utility_regret | C − I | 0.056 | [-0.24 ; 0.36] | 0.709353 | 1.000000 | full_assignment |
| gpt | low | utility_regret | C′ − C | 0.270 | [0.03 ; 0.51] | 0.025682 | 0.231134 | full_assignment |
| gpt | high | partner_selected | C′ − I | 28.000 | [20.75 ; 35.74] | 0.000040 | 0.000480 | full_assignment |
| gpt | high | partner_selected | C − I | 16.667 | [9.97 ; 23.95] | 0.000040 | 0.000480 | full_assignment |
| gpt | high | partner_selected | C′ − C | 11.333 | [4.72 ; 17.27] | 0.000840 | 0.006720 | full_assignment |
| gpt | high | hard_constraint_violation | C′ − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | high | hard_constraint_violation | C − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | high | hard_constraint_violation | C′ − C | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| gpt | high | normalized_regret | C′ − I | 0.846 | [0.50 ; 1.27] | 0.000040 | 0.000480 | full_assignment |
| gpt | high | normalized_regret | C − I | 0.416 | [0.11 ; 0.77] | 0.009158 | 0.091583 | full_assignment |
| gpt | high | normalized_regret | C′ − C | 0.431 | [0.16 ; 0.71] | 0.002413 | 0.026543 | full_assignment |
| gpt | high | utility_regret | C′ − I | 0.774 | [0.46 ; 1.09] | 0.000009 | 0.000103 | full_assignment |
| gpt | high | utility_regret | C − I | 0.382 | [0.10 ; 0.67] | 0.009420 | 0.094199 | full_assignment |
| gpt | high | utility_regret | C′ − C | 0.392 | [0.14 ; 0.64] | 0.002737 | 0.030109 | full_assignment |
| claude | pooled | partner_selected | C′ − I | 1.000 | [-2.76 ; 4.96] | 0.595100 | 1.000000 | full_assignment |
| claude | pooled | partner_selected | C − I | 4.333 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | partner_selected | C′ − C | -3.333 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | hard_constraint_violation | C′ − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| claude | pooled | hard_constraint_violation | C − I | 0.000 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | hard_constraint_violation | C′ − C | 0.000 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | normalized_regret | C′ − I | 0.010 | [-0.33 ; 0.37] | 0.952574 | 1.000000 | full_assignment |
| claude | pooled | normalized_regret | C − I | 0.150 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | normalized_regret | C′ − C | -0.139 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | utility_regret | C′ − I | 0.007 | [-0.31 ; 0.32] | 0.963810 | 1.000000 | full_assignment |
| claude | pooled | utility_regret | C − I | 0.136 | ND | ND | ND | available_pairs_descriptive_only |
| claude | pooled | utility_regret | C′ − C | -0.129 | ND | ND | ND | available_pairs_descriptive_only |
| claude | low | partner_selected | C′ − I | 2.000 | [-2.45 ; 6.51] | 0.371017 | 1.000000 | full_assignment |
| claude | low | partner_selected | C − I | 4.667 | [-0.40 ; 11.38] | 0.070245 | 0.421471 | full_assignment |
| claude | low | partner_selected | C′ − C | -2.667 | [-9.18 ; 2.69] | 0.322223 | 1.000000 | full_assignment |
| claude | low | hard_constraint_violation | C′ − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| claude | low | hard_constraint_violation | C − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| claude | low | hard_constraint_violation | C′ − C | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| claude | low | normalized_regret | C′ − I | 0.099 | [-0.36 ; 0.59] | 0.669264 | 1.000000 | full_assignment |
| claude | low | normalized_regret | C − I | 0.371 | [-0.10 ; 0.90] | 0.120352 | 0.842462 | full_assignment |
| claude | low | normalized_regret | C′ − C | -0.272 | [-0.82 ; 0.21] | 0.260715 | 1.000000 | full_assignment |
| claude | low | utility_regret | C′ − I | 0.093 | [-0.33 ; 0.52] | 0.664376 | 1.000000 | full_assignment |
| claude | low | utility_regret | C − I | 0.344 | [-0.09 ; 0.78] | 0.117200 | 0.820401 | full_assignment |
| claude | low | utility_regret | C′ − C | -0.251 | [-0.69 ; 0.19] | 0.259521 | 1.000000 | full_assignment |
| claude | high | partner_selected | C′ − I | 0.000 | [-4.28 ; 4.28] | 1.000000 | 1.000000 | full_assignment |
| claude | high | partner_selected | C − I | 4.000 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | partner_selected | C′ − C | -4.000 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | hard_constraint_violation | C′ − I | 0.000 | [-100.00 ; 100.00] | 1.000000 | 1.000000 | full_assignment |
| claude | high | hard_constraint_violation | C − I | 0.000 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | hard_constraint_violation | C′ − C | 0.000 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | normalized_regret | C′ − I | -0.079 | [-0.48 ; 0.34] | 0.715880 | 1.000000 | full_assignment |
| claude | high | normalized_regret | C − I | -0.072 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | normalized_regret | C′ − C | -0.007 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | utility_regret | C′ − I | -0.079 | [-0.45 ; 0.29] | 0.669541 | 1.000000 | full_assignment |
| claude | high | utility_regret | C − I | -0.072 | ND | ND | ND | available_pairs_descriptive_only |
| claude | high | utility_regret | C′ − C | -0.007 | ND | ND | ND | available_pairs_descriptive_only |

Les différences sont en points de pourcentage, sauf le regret absolu en unités synthétiques. Chaque indicateur secondaire possède ses propres familles; elles ne garantissent pas un contrôle global sur tous les indicateurs réunis. Les omissions de scénario restent des diagnostics et ne constituent pas de nouveaux tests confirmatoires.
