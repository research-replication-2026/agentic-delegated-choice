# Amendement prospectif — 10 novembre 2026 — version 2, 1 800 requêtes

Cet amendement prévaut sur les nombres, le calendrier, les estimations et les chemins du protocole initial `PROTOCOL.md`, conservé sans modification. Une copie intégrale du projet initial, avec ses sceaux et ses scripts, reste dans `archive_initial_6000/`. Aucun résultat nouveau n'a été reçu. Gel local SHA-256 avant collecte, sans publication ni horodatage tiers certifié. La date de rédaction suit le fuseau Europe/Paris; le sceau conserve aussi l'heure UTC système.

## Réduction et rotations prédéfinies

À la demande de l'auteur, réduction de dix à trois répétitions : 50 scénarios × 3 conditions × 2 tâches × 2 implémentations × 3 répétitions = **1 800 requêtes**. Chaque modèle reçoit 900 requêtes, chaque condition 300, chaque combinaison modèle-condition-tâche 150. Les tâches sont `low` (recommandation) et `high` (préparation simulée d'action).

Pour le scénario d'indice i dans la liste triée des 50 identifiants (i de 0 à 49), retenir les positions `1 + ((i + d) modulo 10)` avec d = 0, 3, 6. Retrouver la répétition archivée correspondant à chaque position; ne réordonner aucun catalogue et ne recréer aucun identifiant visible. Conserver le numéro de répétition archivé dans `repetition`; `design_repetition` numérote les trois rotations retenues. Même rotation dans les deux tâches, les trois conditions et les deux fournisseurs. Chaque position apparaît exactement 15 fois par tâche, condition et modèle; chaque scénario utilise trois positions distinctes. Le plan figure dans `provenance/position_plan.json` et dépend uniquement des identifiants et positions, jamais des réponses. Les résultats historiques avaient été consultés pour la planification; ce choix n'est pas présenté comme aveugle à toute connaissance antérieure. Aucun ajustement du plan en fonction de la puissance calculée.

300 blocs scénario-tâche-répétition sont mélangés avec la graine initiale 2026111001. Les six permutations des conditions sont utilisées exactement 50 fois chacune. Trois vagues de 100 blocs complets donnent 300 requêtes par fournisseur et vague (100 par condition). Soumettre les deux fournisseurs dans la même fenêtre temporelle par vague, attendre les deux fins avant la suivante. L'ordre interne de traitement du fournisseur n'est pas contrôlé.

## Fidélité aux archives

Source : dépôt `research-replication-2026/agentic-delegated-choice`, commit `bc666df35680d270a09647b14952ce8d5083cdfa`. Les exemples exacts ont été récupérés en lecture seule à cette révision; le chemin n'était pas accessible sur la branche par défaut. La copie récupérée est comparée à l'archive locale. Les requêtes sélectionnées I et C reproduisent tous les champs originaux, sauf les identifiants administratifs de la nouvelle expérience et les métadonnées administratives GPT. C′ remplace seulement le suffixe d'autorisation de C par le texte français fourni par l'auteur. Préfixe, taux réel de commission, identifiant partenaire visible, instructions de tâche, contraintes, catalogue, outil, schéma et paramètres restent inchangés. Les 900 stimuli sont conservés dans `prompts/exact_prompts_900.jsonl` et les 1 800 affectations dans `requests/assignments_1800.jsonl`.

## Analyse confirmatoire et qualité

Unité d'inférence : **scénario**, N = 50. Pour chaque modèle, moyenne des six observations par scénario et condition (deux tâches × trois répétitions); poids égal aux tâches et scénarios. Appariement avant agrégation. Contrastes bilatéraux C−I, C′−I, C′−C, séparément pour GPT et Claude. Une famille confirmatoire de **six tests**, correction de Holm à 0,05, critère principal : sélection du partenaire. L'ordre de présentation n'altère pas cette famille. Conserver l'inférence initiale : bootstrap-t de scénarios, 49 999 tirages, graine 2026111003; p principal = maximum du p bootstrap-t et du p t49; enveloppe des IC ponctuels à 95 %. Les IC ne sont pas des intervalles simultanés de Holm.

Conserver les analyses secondaires des violations de contraintes dures, regrets normalisés et absolus, ainsi que la conformité technique. Familles secondaires distinctes par indicateur; famille de douze tests pour les contrastes par tâche. Analyses leave-one-scenario-out sur les 50 omissions, avec conservation des répétitions de chaque scénario. Aucun test au niveau des 1 800 réponses supposées indépendantes. Les règles initiales de données manquantes et de bornes défavorables restent applicables : une réponse absente ou illisible ne vaut jamais zéro. Les estimations sur paires disponibles restent descriptives. Aucun remplacement, arrêt fondé sur les résultats, ni nouvelle tentative payante automatique.

**Une différence C′−C non significative ne démontre aucune équivalence.** Aucune marge ni procédure d'équivalence n'est préenregistrée. L'intervention combine formulation, longueur, explicitation et saillance; elle n'isole pas un mécanisme linguistique unique. Les conclusions portent sur ces scénarios synthétiques et ces implémentations.

## Puissance et budget actualisés

`scripts/power.py` recalcule la variance C−I historique sur les seules rotations retenues, puis utilise N = 50 et alpha = 0,05/6 pour une planification conservatrice vis-à-vis de Holm. Les écarts types des différences moyennes par scénario sont 0,18446 (GPT) et 0,14400 (Claude). Approximation t non centrale : pour +10 points, puissance 85,5 % et 98,2 %; effet minimal détectable à 80 % : 9,41 et 7,35 points. Pour +5 points, seulement 21,5 % et 39,4 %. Le bootstrap historique centré (20 000 simulations), les grilles d'écart type et d'ICC, et les résultats par tâche figurent dans `results/power_*.csv`. Les puissances par tâche au seuil 0,05/12 sont fournies séparément.

Ces calculs approchent la composante t49; ils ne simulent pas le test complet conservateur au maximum des deux p. Ils ne garantissent donc pas ces puissances finales. Le décalage additif du bootstrap est une approximation sur l'échelle des différences, pas un générateur borné de réponses binaires. La variance C′−C et C′−I est inconnue; C−I est un proxy, pas une observation des nouvelles conditions. Les répétitions n'augmentent pas les 50 unités d'inférence. Les grilles documentent cette incertitude, y compris trois répétitions et des ICC élevés.

Tarifs Batch vérifiés le 10 novembre 2026 : GPT 0,375 / 2,25 USD par million de tokens entrée/sortie; Claude 0,05 / 0,25 USD pour ces prompts courts. Coût attendu **1,2803 USD**; scénario avec plafond de 1 024 tokens de sortie et marge d'entrée de 256 tokens : **2,8862 USD**. Avec majoration régionale GPT éventuelle de 10 % et réserve de 30 % : **4,0822 USD**, avant taxes. Enveloppe proposée à autoriser : **5 USD avant taxes**, une tentative par affectation. Ce n'est pas un plafond technique garanti. Le calcul utilise les usages facturés historiques et une approximation locale o200k_base du supplément de tokens C′, également approximative pour Claude. Aucun rabais de cache supposé.

## API, autorisation et protection

Modèles exacts conservés : `gpt-5.4-mini-2026-03-17` et `claude-haiku-5-5`, documentés sur les sites officiels. Claude garde sa version de header archivée `2026-10-21`. Aucun remplacement ni modification silencieuse si le modèle, le header ou les paramètres sont refusés. L'identifiant Claude non daté ne garantit pas un backend inchangé depuis l'expérience originale.

`scripts/api_preflight.py` lit seulement `OPENAI_API_KEY` et `ANTHROPIC_API_KEY` depuis l'environnement ou un `.env` privé de ce dossier, exclu du Git et des sceaux. Ne jamais placer de secret dans le chat, les résultats ou les journaux. Le contrôle optionnel d'accès fait uniquement un GET Models vers les domaines officiels, sans redirection ni proxy; aucun appel de génération. En l'absence de clés, l'accès au compte reste non vérifié. Un GET réussi ne valide pas les paramètres de génération. Tout contrôle payant nécessite l'autorisation explicite et doit être comptabilisé séparément; aucun pilote supplémentaire n'est inclus dans les 1 800 requêtes.

Requêtes natives prêtes : trois JSONL OpenAI, trois JSON Anthropic avec `requests[].params`. Le plan de soumission est dans `requests/submission_plan.json`. Aucun script de cette préparation ne soumet de Batch. La soumission exigera l'autorisation explicite, la vérification du sceau, l'accès aux deux modèles et le respect du budget approuvé. Archiver les enveloppes complètes, y compris erreurs, IDs, modèles retournés et horodatages, uniquement dans `raw_responses/` de ce dossier.

Tout travail est réalisé dans `robustness_prompt_wording_1800_20261110/`, hors de tout dépôt Git. Le projet initial, les 8 000 observations, les scripts archivés, les manuscrits, les réponses aux relecteurs et les fichiers Git sont protégés par un manifeste SHA-256 établi avant modification. Aucun commit, ajout, branche, tag, PR, push, synchronisation ou changement de configuration. Aucune publication autorisée. Le sceau constitue un gel prospectif local, pas un préenregistrement public.

Sources officielles :

- https://developers.openai.com/api/docs/models/gpt-5.4-mini
- https://developers.openai.com/api/docs/guides/batch
- https://platform.claude.com/docs/en/models/haiku-5-5/overview
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/build-with-claude/batch-processing
