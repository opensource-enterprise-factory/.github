# CFP-005 — Constitution de l'équipe technique et plan de missions

**OSEF WORLD TOUR 2027 · proposition v0.1 · 30/12/2026 (UTC) · PREPARATION / NOT_STARTED.**
Le [Speaker & Demonstration Book](CFP-005-SPEAKER-BOOK.md) a rejoint `main` par la [PR #31](https://github.com/opensource-enterprise-factory/.github/pull/31) le 30/12/2026 à 12:34:18 UTC, merge `0f50965c94b566022a0346f1c9c203065ab7f78c` ; six fichiers relus à l'identique. Ce document précise les sept profils et critères du [dossier CFP-005](CFP-005.md), sans changer le périmètre ni les attendus [D1–D6](cfp-005/expected.json). Aucune personne désignée, aucune candidature ouverte, aucune équipe GitHub créée, aucun accès modifié, aucune exécution autorisée. Ce n'est ni un kickoff ni un Sprint 0. Rattachements : [#5 gouvernance](https://github.com/opensource-enterprise-factory/.github/issues/5), [#6 événements](https://github.com/opensource-enterprise-factory/.github/issues/6), [#8 CFP](https://github.com/opensource-enterprise-factory/.github/issues/8), [#10 preuves](https://github.com/opensource-enterprise-factory/.github/issues/10). Les quatre issues restent ouvertes. Aucun nouveau Lab, dépôt ou ticket : utiliser les missions ci-dessous comme backlog fonctionnel canonique et référencer les issues existantes.

## 1. Organisation et capacité NAWA

Groupe de travail CFP-005 proposé, transversal aux six domaines du dossier :
- Pilotage : WT-01 (arbitrages/GO), WT-02 (coordination), WT-10 (responsable technique), WT-11 (fonction démonstration), WT-12/13 (CFP et coaching), WT-15 (qualité), WT-06 (calendrier) ; rôles existants de la [Task Force](TASK-FORCE.md), pas de nouveaux postes de gouvernance.
- Production : les sept fonctions ci-dessous. Les chiffres sont des plafonds indicatifs de préparation incrémentale, **pas sept recrutements additionnels aux 15 postes ni 92 h supplémentaires à une autre mission**. Mutualiser lorsque compétence, charge et indépendance le permettent. Si cumul de rôles, le PM recalcule le total par personne ; aucun cumul qui empêche une revue indépendante. La mission [WT-MISSION-001 / #30](https://github.com/opensource-enterprise-factory/.github/issues/30) demeure distincte (12 h) ; aucune réaffectation de son titulaire.
- La fonction lead speaker/architecte n'est pas un speaker accepté ; candidature/consentement distincts. Un suppléant technique peut être proposé au sein des contributeurs disponibles, sans huitième charge implicite ni garantie de mobilité.

| Mission | Fonction proposée (sans titulaire) | h/sem. | h/4 sem. | Livrable de sortie | Rattachement fonctionnel |
|---|---|---:|---:|---|---|
| CFP-005-M01 | Lead speaker / Payment Architect | 4 | 16 | périmètre, contrat, narration validables | WT-10 / #8 #10 |
| CFP-005-M02 | Demo Engineer | 4 | 16 | runbook, fixtures et replay/backup | WT-11 / #10 |
| CFP-005-M03 | Risk & KYC Engineer | 3 | 12 | scénario D4 et limites | référent Lab / #10 |
| CFP-005-M04 | Data & Ledger Engineer | 3 | 12 | oracle indépendant, rapprochement | référent Lab / #10 |
| CFP-005-M05 | Platform & DevSecOps Engineer | 4 | 16 | isolation, manifeste, reprise D6 | référent Lab / #5 #10 |
| CFP-005-M06 | CFP Editor / Speaker Coach | 3 | 12 | dossier FR/EN, répétition, dossier décision | WT-12/13 / #6 #8 |
| CFP-005-M07 | Independent QA Reviewer | 2 | 8 | rapport de recette et recommandation GO/NO-GO | WT-15 / #10 |
| **Total** | **7 fonctions VACANT / NOT_STARTED** | **23** | **92** | **Aucune charge engagée** | WT-02 coordonne |

### Constitution (processus à approuver, non lancé)
1. Comité/directeur valide périmètre, budget horaire (pas de dépense) et appel interne. Privilégier les ingénieurs déjà actifs sur les Labs et les contributeurs à distance.
2. Utiliser le processus J1–J14, formulaire privé et grille de recrutement /100 de la [Task Force](TASK-FORCE.md) (compétence 30, preuve 25, disponibilité 20, motivation 15, collaboration 10 ; seuil proposé 70). Deux évaluateurs non en conflit, décision et retour privés ; ne pas publier contacts, scores ou identités. Exercice court et consenti : revue d'un artefact public, énoncé d'un invariant et d'une limite, reproduction envisagée ; aucune exécution de Lab imposée.
3. Pour M01 speaker, appliquer en plus la [grille speaker](CFP-005-SPEAKER-BOOK.md#6-grille-de-sélection-des-speakers-pas-celle-des-délégations) (35/25/20/10/10, seuil proposé 70/100, expertise >=3/5, anglais >=3/5 pour conférence EN). M02 relève technique uniquement si disponible et consentant ; rôle speaker et délégation soumis à décisions indépendantes.
4. Avant onboarding : consentement explicite (rôle, disponibilité réelle, possibilité de retrait, charte NAWA, règles employeur/IP, lien avec Labs), validation du gate individuel #5, moindre privilège et accord des responsables des dépôts. Le dernier état documenté de #5 reste ouvert : 6/10 terminés, 2 partiels, 2 en attente ; 2FA et permissions effectives à vérifier. Aucun droit acquis par une affectation ou un rôle proposé. L'équipe GitHub existante [osef-world-tour-2027](https://github.com/orgs/opensource-enterprise-factory/teams/osef-world-tour-2027) est une référence, pas un mandat d'adhésion ou d'accès.
5. Seul un GO explicite pour cette activité peut faire passer une mission à READY ; le démarrage effectif nécessite un ordre séparé. Ne pas comprimer le processus ni contourner le gate pour les échéances CFP ; ajuster périmètre ou différer. Revue asynchrone (réalisé, preuve, prochain livrable, blocage, consommation h) après GO seulement ; pas de sollicitation ici.

## 2. Fiches de mission — 7 lots de préparation

Chaque lot est une fiche de travail interne réutilisant les tickets Labs existants ; statut initial NOT_STARTED, personne à désigner, aucune case cochée. Les heures sont des charges de valorisation/qualification de preuves, pas une estimation du développement complet de la stack. Une dépendance non prête déclenche BLOCKED ou périmètre réduit soumis à arbitrage, pas un dépassement implicite.

### CFP-005-M01 — Lead speaker / Payment Architect · 16 h
**Compétences :** systèmes de paiement et ISO 20022 au niveau interface, doubles écritures et invariants, architecture distribuée, présentation technique. **Sources :** [PAYMENT-001 #44](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/44), [OPB-015 #35](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/35), [OPB-008 #8](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/8) / [#27](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/27).
- W1 / 4 h : confirmer le périmètre MVP D1/D2/D5 ; décider avec responsables Labs l'arbitrage #8/#27 (Fineract option hors MVP), produire ADR et matrice versions/licences inconnues.
- W2 / 4 h : spécifier contrat d'événement, statuts et limites adaptateur expérimental, valider les assertions D1–D3 avec M02/M04.
- W3 / 4 h : relire traces et oracle, expliquer écarts/compromis, réécrire le récit avec preuves et expérience réelle.
- W4 / 4 h : relire slides, dry run narratif et Q&A; préciser ce qui est montré/omis et décision proposée.
**Premier livrable :** ADR de périmètre et contrat versionné (références sources, inconnues, séparation paiement/journal). **Acceptation :** aucune intégration native/agrément revendiquée ; invariants et dépendances explicites ; au moins D1/D2/D5 en critères ; revue WT-10 et QA distinct. D1/D2/D5 non PASS => recommandation conceptuelle interne ou différer, jamais promesse de démo intégrée.

### CFP-005-M02 — Demo Engineer · 16 h
**Compétences :** intégration, API/HTTP, fixtures, CLI, tests reproductibles et secours. **Sources :** #44/#35, [Book](CFP-005-SPEAKER-BOOK.md#4-recette--approche-et-scripts), [attendus](cfp-005/expected.json), [checker](cfp-005/check_recipe.py).
- W1 / 4 h : inventorier commandes réelles des Labs et contrats ; runbook à compléter, baseline, IDs synthétiques, signature SHA du jeu.
- W2 / 4 h : assembler harness autorisé et scripts normalisant les sorties D1/D2/D3/D5, sans recopier les attendus comme observés ; si Lab non prêt, produire statut BLOCKED et commandes non exécutées.
- W3 / 4 h : sous autorisation d'exécution, rejouer la chaîne, conserver traces expurgées, hashes et rapport checker ; sinon qualifier les artefacts existants et bloquants.
- W4 / 4 h : répétition 12 min de démo, test du backup approuvé local et basculement >30 s si incident; passation écrite.
**Premier livrable :** plan de replay et index des commandes/fixtures traçables. **Acceptation :** D1, D2 et D5 reproductibles à partir de sources distinctes, D3 si montré, aucun réseau réel, état final et reset documentés ; auto-check et revue M07 ; pas de capture inventée. Aucun run avant GO.

### CFP-005-M03 — Risk & KYC Engineer · 12 h
**Compétences :** détection et contrôle de risques, Tazama, tests de scénarios synthétiques, revue humaine. **Sources :** [FRAUD-002 #50](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/50), [PR #76](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/pull/76), [KYC #135](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/135), [KYC-AML #110](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/110).
- W1 / 3 h : inventorier preuves historiques #50 (recette Lab rapportée, revue indépendante attendue) et classifier utilisable/non réutilisable ; KYC distinct optionnel.
- W2 / 3 h : définir deux fixtures ALRT/NALT à partir du contrat autorisé, limites et enregistrement fictif revue humaine.
- W3 / 3 h : sous GO, documenter replay D4 et signaux observés, pièces + hash ; sinon BLOCKED. Ne pas extrapoler 83 tests unitaires/39 assertions Newman à CFP-005.
- W4 / 3 h : relire narration risques/faux positifs et préparer réduction de périmètre si D4 n'est pas validé.
**Premier livrable :** inventaire de preuve et protocole D4. **Acceptation :** ALRT/NALT et trace de revue humaine expurgées si montré ; aucune décision réelle, taux de détection, conformité BCEAO ou certitude de purge/charge revendiqués. M07 revue indépendante.

### CFP-005-M04 — Data & Ledger Engineer · 12 h
**Compétences :** ledger, qualité de données, rapprochement, SQL/Python, invariants par devise. **Sources :** #35, #44, [DATA-FIN-001 #107](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/107).
- W1 / 3 h : spécifier vérité de référence indépendante du journal, dictionnaire et normalisation event_id/currency/amount_minor.
- W2 / 3 h : définir oracle et fixture propre/écart 100, règles déterministes et hash avant/après.
- W3 / 3 h : après GO, comparer D1/D2/D5, rapport attendu/observé et pièces, consommation, anomalies ; sinon BLOCKED.
- W4 / 3 h : revue croisée avec M01/M02 et M07, expliquer limites, fournir éléments de restitution.
**Premier livrable :** spécification d'oracle et jeu de rapprochement. **Acceptation :** Oracle indépendant (pas même code/flux que résultat testé), D1 débite/crédite 1 000 unités mineures XOF, D2 aucune duplication, D5 écart détecté uniquement sur copie ; documentation des contrôles négatifs. Ne pas écrire dans un journal réel.

### CFP-005-M05 — Platform & DevSecOps Engineer · 16 h
**Compétences :** Kubernetes/GitOps, IAM, politiques admission, sauvegarde/reprise, SBOM et ressources. **Sources :** [OPB-018 #38](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/38), [FDS-S04 #154](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/154), [Kyverno #16](https://github.com/opensource-enterprise-factory/osef-compliance-engineering/issues/16), [Workload Conformance #4](https://github.com/opensource-enterprise-factory/osef-tech-intelligence/issues/4).
- W1 / 4 h : définir prérequis et plan d'isolation/gate, inventaire version/digest/licences/SBOM, coûts ressources hypothétiques, accès à autoriser.
- W2 / 4 h : planifier namespaces jetables, RBAC, absence de route rails réels, secret hors Git, baseline et rollback ; procédures de Lab à valider par owner.
- W3 / 4 h : uniquement après GO sur environnement autorisé, qualifier preuve de l'admission négative et restauration D6, durée et CPU/RAM/disque ; sinon BLOCKED.
- W4 / 4 h : préparer preflight, teardown, preuves de nettoyage et secours hors ligne, limites de reprise.
**Premier livrable :** checklist isolation/manifest/rollback, aucun changement d'accès. **Acceptation :** D6 si montré : workload invalide rejeté, baseline restaurée vérifiée et durée mesurée finie >=0 ; aucun SLA, certification ni audit production. Gate d'entrée obligatoire même si D6 omis.

### CFP-005-M06 — CFP Editor / Speaker Coach · 12 h
**Compétences :** rédaction technique bilingue, adéquation organisateur, pédagogie et répétition. **Sources :** [CFP-005](CFP-005.md), [Book](CFP-005-SPEAKER-BOOK.md), [slides](CFP-005-slides.md), [page organisateur citée](https://events.linuxfoundation.org/open-source-summit-north-america/program/cfp/), [registre CFP](CFP.md).
- W1 / 3 h : préparer fiche de vérification organisateur (date, heure/fuseau exact, format, admissibilité, droits, limite sujets, auteur). Priorité Vancouver sous réserve ; date interne 29/01, contradiction page/calendrier non résolue ici.
- W2 / 3 h : aligner abstract FR/EN et deck sur périmètre/proofs planifiés, distinguer faits et hypothèses, vérifier droits et accessibilité.
- W3 / 3 h : intégrer uniquement preuves indépendamment validées, faire réécrire par auteur consentant ; grille de sélection et résultats privés.
- W4 / 3 h : répétition complète 35 min, Q&A, relecture bilingue, préparer dossier de décision et alternatives sans soumission.
**Premier livrable :** checklist organisateur et de relecture. **Acceptation :** sources datées revérifiées par WT-06/12 avant décision, format acceptable, titre/abstract cohérents, allégations sourcées, auteur consentant, aucun envoi. PowerPoint privé non publié ; source versionnée seulement. Revue WT-12/13 et M01, GO WT-01 séparé.

### CFP-005-M07 — Independent QA Reviewer · 8 h
**Compétences :** recette et audit de provenance, revue PR, confidentialité, jugement indépendant. **Sources :** [expected.json](cfp-005/expected.json), [check_recipe.py](cfp-005/check_recipe.py), [Book](CFP-005-SPEAKER-BOOK.md), #10.
- W1 / 2 h : revue des critères, risques, indépendance et gate ; refuser une preuve auto-approuvée.
- W2 / 2 h : contrôler quels artefacts normalisés, hashes et logs sont attendus ; contrôler limites du vérificateur (10/10 auto-tests de l'outil ne sont pas des résultats Labs).
- W3 / 2 h : vérifier provenance et refaire/reproduire sous autorisation les contrôles critiques, relever écarts ; si temps ou preuve insuffisants : BLOCKED, pas PASS.
- W4 / 2 h : rapport de recette, statut par D1–D6, réserves, recommandation et plan de correction (aucune approbation de sa propre production).
**Premier livrable :** checklist de revue et PV vierge. **Acceptation :** comparaison attendus/observés, hashes, source SHA, limites, statut motivé et reviewer distinct ; D1/D2/D5 PASS indépendants pour présenter MVP intégré ; D3/D4/D6 seulement si PASS ou explicitement omis. Aucun GO automatique.

## 3. Dépendances et plan conditionnel

Les tickets suivants ont été relus le 30/12/2026 dans GitHub ; le statut d'issue n'est pas une preuve de recette.
| Domaine | Sources canoniques relues | État observé / besoin de validation | Mission/cas |
|---|---|---|---|
| Payment & Banking | [#44](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/44), [#35](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/35) | ouvertes ; #44 vise paiement fictif, #35 à concevoir/non validé ; adapter contrat | M01/02/04, D1–D3/D5 |
| Financial Crime | [#50](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/50) | ouverte, recette locale rapportée, revue indépendante/clôture en attente | M03, D4 |
| Financial DevSecOps | [#38](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/38), [#154](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/154) | ouvertes ; #38 non validé, #154 PROPOSED/NOT_RUN | M05, D6 |
| RegTech & Compliance | [#135](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/135), [#110](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/110), [#16](https://github.com/opensource-enterprise-factory/osef-compliance-engineering/issues/16) | ouvertes ; KYC #135 non exécuté, #110 workflow fictif, #16 à réaliser ; option KYC distincte | M03/M05, D4/D6 |
| Enterprise Data | [#107](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/107), #35 | ouvertes ; proposition audit data non exécutée, oracle à concevoir | M04, D5 |
| Cloud Native | [#4](https://github.com/opensource-enterprise-factory/osef-tech-intelligence/issues/4), #16 | ouvertes ; #4 proposé/non réalisé, #16 à réaliser | M05, D6 |
| Option Fineract/Mojaloop | [#8](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/8) et [#27](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/27) | mêmes titres, ouverts, arbitrage propriétaire nécessaire ; aucun troisième Lab | M01, hors MVP |
Aucun changement sur ces tickets, ni sur #30. Pas de présomption de compatibilité, versions, API, licences ou ressources déployées.

| Fenêtre proposée UTC | h maximum (7 fonctions) | Prérequis / sortie attendue |
|---|---:|---|
| W1 — 4–10 janv. | 23 | gate individuel et mandat autorisés, périmètre et owner Labs confirmés, ADR, inventaire de preuves/manifest et risques ; si sélection incomplète replanifier |
| W2 — 11–17 janv. | 23 | G00/G01 validés et dépendances prêtes ; contrat, fixtures et commandes exactes, oracle, plan isolé (aucun débordement vers infrastructure réelle) |
| W3 — 18–24 janv. | 23 | G02 autorisé + disponibilité ; collecte de véritables observations, rejeu/revue indépendante, abstract réécrit sur résultats ; sinon BLOCKED |
| W4 — 25–29 janv. | 23 | G03/G04 : répétition 35 min, secours, preuves/limites et GO/NO-GO interne au 29/01, jamais soumission |
| **Total** | **92** | report ou périmètre réduit si manque de capacité; aucune surcharge automatique |
W4 plus courte : vérifier disponibilité plutôt que l'imposer ; le recrutement J1–J14 peut chevaucher cette fenêtre. Jalons conditionnels (pas un Sprint 0, pas de démarrage). Les urgences CFP sont triées seulement par responsables déjà autorisés selon Master Plan ; si retard ou blocage, ne pas rogner le contrôle sécurité/QA. Toute exécution intégrale supplémentaire, coût ou nouvelle compétence demande décision séparée.

## 4. Critères de recette D1–D6 — tous NOT_RUN

**Portée :** valeurs normalisées de [expected.json](cfp-005/expected.json) à conserver. Il s'agit d'attendus synthétiques, pas de mesures. Le contrat impose des vérifications sémantiques plus strictes que le vérificateur hors ligne. Chaque cas doit fournir `observed.json` (contrat du Book), version et SHA source, fixture SHA256, run_id, UTC, composants/versions/licences/digests, pièces locales expurgées + SHA256, mesures, baseline, commande effective et limites. En cas de dépendance manquante, renseigner BLOCKED et raison, pas de faux résultat.

| ID / politique de présentation | Réalisation proposée / relecture | Préconditions et contrôles d'acceptation mesurables | Preuves attendues / négatif |
|---|---|---|---|
| D1 — obligatoire MVP | M02/M04, M01 consulté, M07 indépendant | deux DFSP simulés; paiement `SUCCESS`, `E-001`, `XOF`, debit_minor=credit_minor=1000, accounting_effects=1 ; état terminal observé, équilibrage par devise | trace TTK et état final, journal expurgé, rapprochement externe; déséquilibre/doublon => FAIL |
| D2 — obligatoire MVP | M02/M04, M07 | D1 baseline conservée ; rejeu exact E-001, accounting_effects_before=after=1, hash ledger avant/après identique (SHA256 valide), corrélation trace ; pas d'effet financier en plus | événements avant/après et empreintes calculées ; hash différent ou compteur ≠1 => FAIL |
| D3 — si montré | M02/M01, M07 | environnement jetable ; timeout/rejet contrôlé, état PENDING ou REJECTED, unexplained_debit_minor=0, trace_explicit=true ; preuve du retour baseline | trace échec + état et journal ; succès fictif ou débit non expliqué => FAIL |
| D4 — si montré | M03, M07 | références de fixture indépendantes ; alert_case=ALRT, no_alert_case=NALT, human_review_recorded=true ; revue humaine simulée, aucun règlement/decision réelle | sortie Tazama et dossier synthétique; alerte inattendue ou preuve revue absente => FAIL |
| D5 — obligatoire MVP | M04/M02, M07 | oracle non dérivé du journal testé ; injecter écart connu 100 unités mineures dans **copie**, discrepancy_minor=100, flagged=true, clean_baseline_flagged=false; original inchangé | fixture propre/altérée, rapport oracle et hashes, absence de faux écart sur baseline; négatif non détecté ou baseline signalée => FAIL |
| D6 — si montré | M05, M07 | namespace autorisé; invalid_workload_rejected=true, restore_verified=true, recovery_seconds >=0 finie; vérification fonctionnelle post-restauration et remise à l'état initial | rapport admission, trace restauration, durée et ressources mesurées, teardown; acceptation invalide/restauration non prouvée => FAIL |
**Policy de décision :** aucun cas PASS par le seul auto-check. `NOT_RUN` = non observé ; `BLOCKED` = dépendance/autorisation indisponible, raison ; `FAIL` = écart ou artefact invalide ; `CHECK_OK_PENDING_REVIEW` = assertions et hashes vérifiés par l'outil, pas verdict ; `PASS` = observation, preuves, reproductibilité/revue indépendante et approbation tracées ; `N/A` uniquement pour cas optionnel omis, décision motivée de QA et réduction de scope approuvée. Les trois cas MVP ne peuvent pas être N/A dans une présentation intégrée. La dépendance #50 rapportée ne vaut pas résultat D4 intégré. Les 10/10 auto-tests du checker documentés dans #31 prouvent uniquement ses assertions de vérification ; aucune recette intégrée n'est acquise.

### PV vierge de recette (modèle de consolidation, pas de preuve)
| Cas | État initial | Run ID / SHA / preuve expurgée | Reviewer indépendant / décision / UTC | Réserve / correction |
|---|---|---|---|---|
| D1 | NOT_RUN | à compléter | à compléter | — |
| D2 | NOT_RUN | à compléter | à compléter | — |
| D3 | NOT_RUN | à compléter | à compléter | — |
| D4 | NOT_RUN | à compléter | à compléter | — |
| D5 | NOT_RUN | à compléter | à compléter | — |
| D6 | NOT_RUN | à compléter | à compléter | — |
Les personnes et données privées ne figurent pas dans ce modèle public ; les revues publiques autorisées peuvent être liées par PR, sans exposer pièces brutes. Vérifier le rapport auto avec le script actuel : `python3 check_recipe.py --self-test` puis, seulement sur des preuves effectivement produites et autorisées, `python3 check_recipe.py --expected expected.json --observed /chemin/autorise/observed.json --evidence-root /chemin/autorise/preuves`. Aucun endpoint ni adaptateur inventé ; le fichier d'attendus et le script approuvés en #31 ne sont pas modifiés par cette PR. Ne pas traiter un code retour 0 comme un PASS.

## 5. Gates et responsabilités (complément, Task Force prévaut)

| Gate | Signataire fonctionnel proposé (non désigné) | Conditions de sortie / preuve | Initial |
|---|---|---|---|
| G00 — Constitution / sécurité #5 | WT-01 A, WT-02 R, sécurité C | accord comité, consentements & charge individuelle, charte, conflits, 2FA effective, droits minimaux, owner dépôts, périmètre ; revue écrite | OPEN / NON_VALIDÉ |
| G01 — Périmètre / architecture #10 | WT-10 A, M01/M04/M05 R | ADR MVP et exceptions, sources et contrats, compatibilités/licences, indépendance oracle, plan ressources et rollback, arbitrage options ; PR revue | NOT_STARTED |
| G02 — Autorisation recette #5/#10 | WT-10 A, M02/M05 R, owner Labs et sécurité C (accord préalable), M07 C | isolation/namespace jetable et aucun rail réel, autorisation d'exécution explicite, versions/digests, SBOM, secrets hors Git, fixture hash, sauvegarde et arrêt | NOT_STARTED |
| G03 — Recette technique #10 | WT-10 A, M02/03/04/05 R, M07 revue indépendante | D1/D2/D5 PASS pour MVP et D3/D4/D6 PASS si montrés ; PV, preuves expurgées, limites et reproduction vérifiées ; réserves critiques non tolérées | NOT_RUN |
| G04 — Speaker/CFP #8/#6 | WT-02 A, WT-12/13 + M06 R, auteur/ENG/QA C | consentement speaker, disponibilité, FR/EN relus, sources organisateur revérifiées, éligibilité, droits, répétition 35 min et backup; dossier GO/NO-GO | NOT_STARTED |
| G05 — décision de soumission #5/#8 | WT-01 A, WT-12 R, auteur/WT-10/WT-15 C | décision explicite écrite distincte de recette et de la documentation ; envoi uniquement sous mandat futur | NO_GO PAR DÉFAUT |
RACI simplifié : un seul A par gate ; approbations sécurité/owners/auteur ne sont jamais remplacées par A. M07 ne valide pas sa propre implémentation ; si WT-10 a produit une preuve, la revue d'un ingénieur indépendant est obligatoire, et les décisions sont escaladées au directeur en cas de conflit. WT-14 consulté sur métriques et restitutions ; WT-03 sur communication seulement après autorisation. Aucun événement, déplacement, investissement, sponsor ou diffusion autorisé.

### Risques et règles d'arrêt
- R01 sécurité #5 non validée → pas d'accès supplémentaire, pas de Lab run, remédiation distincte autorisée.
- R02 Labs non prêts / preuve insuffisante → réduire à preuve #50 effectivement revue et scope conceptuel explicite, ou différer. Aucun patch upstream ni contact externe sans mandat.
- R03 horaire CFP incertain / recrutement trop court → WT-06/12 revérifient organisateur au jalon ; si doute, NO-GO et autre cible. Date 29/01 = jalon interne conditionnel, pas échéance officielle confirmée.
- R04 surcharge / double imputation → PM contrôle heures par personne et par issue ; tenir les 92 h, réallouer uniquement après validation, jamais au détriment du repos/emploi.
- R05 données réelles, secret, fuite, accès inattendu, isolation ou baseline irrécupérable → STOP immédiat, ne pas publier, escalade sécurisée au PM/owner, retrait de l'artefact et analyse via canal approuvé.
- R06 échec live / aucune preuve validée → secours local uniquement approuvé ; sinon omettre et signaler ; jamais simuler une réussite.
- R07 reviewer auteur ou conflit → désigner un indépendant avec consentement ; si indisponible, différer. Pas d'auto-approbation.

## 6. Décision actuelle et prochaine autorisation

- [ ] Valider cette organisation et les sept fiches de mission (document uniquement).
- [ ] Autoriser séparément appel interne, comité et sélection (aucun lancement implicite).
- [ ] Confirmer les titulaires consentants, leurs disponibilités et les gates #5/G00.
- [ ] Valider G01 et autoriser explicitement G02 avant les tests.
- [ ] Obtenir preuves D1–D6 et revue indépendante G03 ; G04 à finaliser.
- [ ] Décider GO/NO-GO au jalon interne du 29 janvier, soumission séparée G05.
Le CFP reste **idée qualifiée, non soumise** ; aucun critère historique de #5–10 n'est réputé acquis. Pas de fusion automatique de la PR qui porte ce complément. Aucun démarrage du Sprint 0, de campagne de recrutement ni de mission technique par la seule validation de la documentation.
