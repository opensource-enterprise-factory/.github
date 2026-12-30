# CFP-005 — Speaker & Demonstration Book
**Version 0.1 — 30/12/2026 — projet pour revue interne.** La [PR #29](https://github.com/opensource-enterprise-factory/.github/pull/29) a été fusionnée le 30/12 à 11:46:21 UTC, après commentaire « OK ». Ce complément opérationnalise le [dossier CFP-005](CFP-005.md), sans changer son statut : idée qualifiée, non soumise, aucun speaker désigné. Issues de référence : [#5](https://github.com/opensource-enterprise-factory/.github/issues/5), [#6](https://github.com/opensource-enterprise-factory/.github/issues/6), [#8](https://github.com/opensource-enterprise-factory/.github/issues/8), [#10](https://github.com/opensource-enterprise-factory/.github/issues/10). Pas de nouveau Lab, pas de démarrage Sprint 0, pas de mandat de déplacement, dépense ou contact externe.

## 1. Contrat de session
**EN:** Open Source for African Financial Infrastructure: Interoperability, Resilience and Reproducible Evidence.
**FR :** Infrastructures financières africaines ouvertes : interopérabilité, résilience et preuves reproductibles.
Audience : architectes, ingénierie paiement/data/SRE/sécurité, niveau intermédiaire. Objectifs pédagogiques : (1) distinguer état du paiement, événement et état comptable ; (2) démontrer les invariants d'idempotence et de rapprochement indépendant ; (3) expliquer les compromis d'isolation, reprise et portabilité à partir de mesures réellement relues.
Version 35 minutes proposée (5 contexte + 7 architecture + 12 démo + 6 enseignements + 5 Q&R), à adapter au format confirmé par organisateur. Ne pas traduire le brouillon en promesses de résultats, ni lire deux langues successivement : parler dans la langue de la conférence, laisser FR/EN à l'écran. Le speaker réécrit le CFP avec son expérience propre et ses observations avant soumission.

## 2. Storyboard réalisateur — parcours 35 min
| Temps (min) | Slide / action écran | Narration FR / EN | Attendu et secours |
|---|---|---|---|
| 00–05 | 1–2, ouverture, but du banc | « Comment prouver notre maîtrise ? » / “How can teams verify their control?” | Architecture et données fictives, avertissement ; slides seules |
| 05–08 | 3, périmètre six domaines | distinguer existant, candidat, optionnel / distinguish existing, planned, optional | Audit ciblé ci-dessous ; aucun résultat intégré |
| 08–12 | 4, diagramme et contrat d'événement | paiement ≠ journal comptable / payment state differs from accounting state | montrer adaptateur expérimental et oracle indépendant |
| 12–15 | 5, D1 puis D2, terminal/trace/journal | succès puis rejeu / success then replay | preuve nominale et delta nul ; secours logs expurgés approuvés |
| 15–18 | 6, D3 et D5 | panne explicite, écart détecté / explicit failure, discrepancy detected | jeu jetable, rapport d'écart ; à défaut omettre |
| 18–22 | 7, D4 puis D6 | décision humaine et reprise / human review and recovery | signaux synthétiques, politiques, durée mesurée ; si bloqué, le dire |
| 22–24 | basculer 8, index des preuves | où examiner les données / where to inspect evidence | afficher rapport horodaté ; aucun chiffre non vérifié |
| 24–30 | 8–9, enseignements et limites | reproductibilité / reproducibility | résultats observés uniquement, tableau attendu/observé |
| 30–35 | 10, questions et suite | « Que faudrait-il pour reproduire ? » / “What would you need to reproduce this?” | URL publique validée seulement ; pas de prise de contact |
Le demo engineer opère, le speaker conserve la narration. Une panne de live > 30 s déclenche le backup local approuvé ; ne pas essayer de réparer en direct. Captation uniquement sur sandbox, expurgée et revue ; pas de vidéo inventée. Aucun enregistrement disponible attesté à ce jour. Pas de réseau conférence indispensable. D-7 : dry run complet, D-1 : répétition hors connexion, D0 : preflight (batterie, résolution, écrans, fichiers locaux, test du backup, minuterie). Si une preuve manque, omettre le module et expliquer son état ; si D1/D2/D5 ne sont pas démontrés, passer au format conceptuel explicitement approuvé ou NO-GO.

## 3. Support bilingue (source textuelle versionnée)
[Contenu des 10 diapositives et notes](CFP-005-slides.md). Version PowerPoint éditable préparée séparément dans l'espace de travail privé, exportable en .pptx ; ne pas déposer le lien privé ici. Le binaire n'est pas dans cette PR : le connecteur GitHub utilisé écrit seulement du texte UTF-8. Toute version PPTX publique ultérieure exige l'export, la vérification des droits et une PR. Aucun logo tiers non autorisé, aucune capture client.

## 4. Recette — approche et scripts
D1 à D6 restent **NOT_RUN** au niveau intégré CFP-005. [Jeu d'attendus](cfp-005/expected.json) et [vérificateur hors ligne](cfp-005/check_recipe.py) : contrat normalisé pédagogique, sans API réseau, sans exécution de Lab, ni secrets. Auto-test du vérificateur exécuté localement le 30/12/2026 : 10/10 assertions réussies, aucune exécution des Labs. Le vérificateur ne remplace pas un vrai adaptateur, ni l'oracle indépendant ; il contrôle des fichiers de résultats normalisés produits par les scénarios des Labs, vérifie présence et SHA-256 des pièces attachées, puis produit CHECK_OK_PENDING_REVIEW / FAIL / NOT_RUN / BLOCKED. Un CHECK_OK n'est pas un PASS. Les cas sans résultats sont NOT_RUN. Le script n'invente aucun output observé.
### Prérequis et runbook
1. Obtenir GO du directeur, consentement des opérateurs, gate sécurité #5 validé pour l'activité, responsables des Labs et reviewer distinct. Aucun accès supplémentaire sans autorisation. Définir environnement isolé, namespace de test, RBAC, secrets hors Git, snapshots jetables, absence de route vers rails réels. Aucun déploiement prévu par ce Book.
2. Fixer versions/images digest, source SHA, licences/édition, contrat d'événement (payment_id, event_id, currency, amount_minor entier, UTC timestamp, schema_version, correlation_id, status), ressources réellement disponibles, limites et rollback. 8 vCPU/32GB/100GB = hypothèse du dossier, pas un minimum validé.
3. À partir de #44/#35, qualifier et versionner les commandes exactes des Labs (pas d'endpoint ni de compatibilité inventée). Arbitrer doublon #8/#27 avant tout Fineract ; option KYC #135/#110 distincte. Choisir trace probante et oracle à partir de source externe au journal.
4. Exécuter les cas sous autorisation dans environnement jetable ; utiliser ID synthétiques `P-001`, `E-001`; XOF exemple en unités mineures, 1 000 ; aucune donnée réelle. Chaque cas commence au baseline sauf D2 qui reprend D1. D5 perturbe une copie de fixture uniquement. D6 restaurer une sauvegarde contrôlée (pas désactiver de sécurité). Arrêter en cas d'accès inattendu, secret exposé, état irrécupérable, donnée réelle.
5. Exporter logs expurgés en fichiers locaux ; hacher chaque fichier SHA-256. Écrire `observed.json` : objet `{"run_id":"...", "source_sha":"<40 hex>", "fixture_sha256":"<64 hex>", "started_utc":"...Z", "components":[{"name":"...", "version":"...", "license":"...","digest":"..."}], "cases":{"D1":{"state":"OBSERVED","actual":{...},"evidence":[{"path":"D1/trace.json","sha256":"<64 hex>"}]}}}`. L'empreinte du jeu exécuté doit être calculée : ne pas remplir fictivement. Dossier evidence-root relatif/isolé ; ne pas publier les pièces brutes. BLOCKED : `{"state":"BLOCKED","reason":"..."}`. Les autres cas absents restent NOT_RUN.
6. Commandes locales (Python 3, bibliothèque standard) :
```bash
cd docs/strategy/world-tour-2027/cfp-005
python3 check_recipe.py --self-test
python3 check_recipe.py --expected expected.json --observed /chemin/autorise/observed.json --evidence-root /chemin/autorise/preuves
```
Le contrôle auto produit un rapport JSON sur stdout ; rediriger vers un chemin approuvé pour conserver. Code 0 = toutes les assertions observées vérifiées, pas PASS final ; 1 = FAIL et/ou contrôles manquants/bloqués ; 2 = entrée invalide. Revue indépendante du manifest, des pièces et résultats requise ensuite.
### Scripts de recette par cas (runbook à connecter aux Labs)
| ID | Action autorisée et isolation | Champs actual normalisés | Attendu | Source/retour |
|---|---|---|---|---|
| D1 | envoyer paiement synthétique via TTK ; extraire état final et écritures de la couche auxiliaire | payment_status, event_id, currency, debit_minor, credit_minor, accounting_effects | SUCCESS, E-001, XOF, 1000,1000,1 | #44, #35 ; recharger baseline |
| D2 | rejouer strictement le même événement D1 ; comparer avant/après | event_id, accounting_effects_before/after, ledger_hash_before/after | E-001,1,1, hashes égaux | #44/#35 ; conserver preuve D1 |
| D3 | provoquer timeout/rejet dans harness isolé ; relever état et effets | payment_status, unexplained_debit_minor, trace_explicit | PENDING/REJECTED, 0, true | #44 ; rétablir service, vérifier baseline |
| D4 | jouer les deux fixtures ALRT/NALT prévues par contrat Tazama ; examiner dossier revue fictive | alert_case, no_alert_case, human_review_recorded | ALRT, NALT, true | #50/#76 ; aucune vraie décision |
| D5 | altérer d'une valeur 100 une copie du flux de référence, sans toucher au journal original | discrepancy_minor, flagged, clean_baseline_flagged | 100,true,false | #35/#107 ; jeter copie |
| D6 | tenter admission workload invalide ; restaurer baseline autorisée ; mesurer durée | invalid_workload_rejected, restore_verified, recovery_seconds | true,true, durée >=0 finie (aucun SLA) | #16/#4/#154 ; nettoyer namespace |
Comparer dans un modèle indépendant, ne pas extraire « attendu » du même résultat ; les champs normalisés sont un contrat de préparation à valider par les responsables. Avant exécution, chaque commande et assertion réelle rejoindra la PR du Lab concerné. Variantes N/A autorisées seulement par le QA avec justification et réduction de périmètre.

## 5. Dossier de preuves — audit relecture 30/12
| Pièce | Provenance vérifiée dans GitHub | Ce que la source établit / ne démontre pas | État CFP |
|---|---|---|---|
| P01 paiement | [#44](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/44) | objectif paiement entre DFSP simulés, issue ouverte ; pas d'adaptateur intégré validé | NOT_RUN |
| P02 rapprochement | [#35](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/35) | à concevoir / non validé | NOT_RUN |
| P03 risque | [#50](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/50), [PR #76](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/pull/76), merge 600d90a10a163ae14832ec4d681fe75787a1dbe9 | issue rapporte recette synthétique ALRT/NALT, 83 tests unitaires, 39 assertions Newman (référence PR #77), flux et TTL filtré à lecture ; PR #76 fusionnée 19/11, revue indépendante encore demandée, preuves brutes non rejouées ni inspectées dans ce Book. Pas de purge physique, charge ni conformité démontrées. | PREEXISTING_REPORTED pour Lab, NOT_RUN CFP |
| P04 DevSecOps | [#38](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/38), [#154](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/154) | non validé / sprint proposé NOT_RUN | NOT_RUN |
| P05 KYC | [#135](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/135) | proposition non exécutée ; pas de conformité BCEAO | NOT_RUN |
| P06 Data | [#107](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/107) | proposition non exécutée | NOT_RUN |
| P07 politiques | [#16](https://github.com/opensource-enterprise-factory/osef-compliance-engineering/issues/16) | à réaliser, aucun résultat acquis | NOT_RUN |
| P08 résilience | [#4](https://github.com/opensource-enterprise-factory/osef-tech-intelligence/issues/4) | proposé, non réalisé, non planifié ; pas certification | NOT_RUN |
| P09 Fineract | [#8](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/8), [#27](https://github.com/opensource-enterprise-factory/osef-open-source-payment-banking-labs/issues/27) | même titre, ouverts ; arbitrage canonique préalable | OPTION/BLOCKED |
| P10 deck/recette | PR de ce Book | sources de préparation et tests de l'outil hors ligne ; pas de recette de la stack | DRAFT |
Manifest par run, à compléter : run_id, author privé/reviewer via PR, date UTC, git SHA, composants exacts (version/édition/licence/digest/source), fixture SHA256, état environnement et autorisation, étapes/commandes, expected/actual et statut par ID, SHA256/pièce expurgée, CPU/RAM/disque, durée, écart/réserve et limites, rollback/teardown, décision reviewer et date. Les résultats ne deviennent PASS qu'après vérification indépendante. Aucun secret, PII, capture client, donnée employeur confidentielle ni artefact privé dans dépôt public.
### Gate de publication
- [ ] Périmètre, licences et autorisations validés ; artefacts anonymisés et attribution
- [ ] D1/D2/D5 vérifiés PASS par reviewer ; D3/D4/D6 PASS si montrés, sinon omission motivée
- [ ] Dossier de preuves consultable, hash et provenance, reproduction indépendante, limites en clair
- [ ] Speaker consentant, disponibilité, charte NAWA, relecture FR/EN et répétition, Q&A ; aucune déclaration promotionnelle non étayée
- [ ] Formulaire, dates/fuseau, éligibilité et conditions organisateur revérifiés (voir [CFP](CFP.md))
- [ ] GO du directeur #5 ; soumission distincte explicitement autorisée, aucun engagement financier
Aucun gate coché par cette préparation. Si NO-GO, alternative : session conceptuelle interne, restitution d'un sous-ensemble validé, ou cible CFP ultérieure. Aucune soumission automatique.

## 6. Grille de sélection des speakers (pas celle des délégations)
Deux évaluateurs distincts, conflits déclarés, liens de preuve et notation indépendante privée, moyenne pondérée. Échelle 0 = aucun élément, 1 = débutant, 2 = partiel, 3 = satisfaisant, 4 = solide, 5 = démontré en situation. Score = somme poids × note/5. Seuil **proposé** 70/100, expertise >=3/5 et anglais >=3/5 pour conférence EN. Décision motivée, droit de recours, retrait possible. Aucun nom ni score privé dans dépôt public.
| Critère | Poids | Évaluation / preuve |
|---|---:|---|
| Expertise technique | 35 | expliquer architecture, contrats, idempotence ; lien de PR/Lab, défendre limites |
| Clarté et pédagogie | 25 | pitch de 3 min, schéma et réponse à une question sans jargon excessif |
| Anglais technique | 20 | pitch EN 3 min et Q&A ; adaptation à la langue de la conférence |
| Disponibilité réelle | 10 | créneaux NAWA confirmés, répétitions, plan de relève |
| Collaboration | 10 | revue d'un artefact, charte, travail asynchrone et feedback |
| **Total** | **100** | seuil indicatif, décision auteur/directeur |
Entretien 25 min : 3 motivation et consentement, 7 preuve technique, 6 pitch FR/EN, 5 Q&A (qu'arrive-t-il après rejeu ? comment prouver un écart ?), 4 disponibilité/charte. Épreuve pratique 20 min max : annoter un mock D1 et D2, signaler la limite, rédiger 1 phrase FR/EN. Pas de travail imposé non convenu ; exercice court et réutilisable. Désigner lead + suppléant uniquement si consentement, profils complémentaires, revue/mandat. Candidature à distance possible. Aucune garantie voyage, rémunération ou nomination. Ne pas affecter Jason : sa [mission WT-MISSION-001](WT-MISSION-001.md) est distincte.

## 7. Charges NAWA, responsabilités et planning de la préparation
Reprendre strictement les 92 h / 4 semaines du dossier. Non cumulables avec charges des Labs ni les 12 h WT-MISSION-001. Aucun engagement d'heures effectif ; noms à désigner après consentement.
| Profil | h/sem | Total | Premier livrable et responsabilité proposée |
|---|---:|---:|---|
| Lead speaker/payment architect | 4 | 16 | contrat et narrative; WT-10 coordonne |
| Demo engineer | 4 | 16 | fixtures, scripts et secours; WT-11 |
| Risk/KYC engineer | 3 | 12 | D4, preuve et limites |
| Data/ledger engineer | 3 | 12 | D1/D2/D5 et oracle |
| Platform/DevSecOps engineer | 4 | 16 | D6, isolation, manifest |
| CFP editor/coach | 3 | 12 | WT-12/13, relecture, répétition |
| QA indépendant | 2 | 8 | WT-15, gate preuve |
| **Total** | **23** | **92** | coordination WT-02 existante, aucune double imputation |
RACI spécifique (A unique): cadrage WT-02 A, WT-10 R ; démo WT-10 A, profils techniques R ; preuves WT-10 A, QA WT-15 R (revue indépendante, pas d'auto-approbation) ; dossier CFP WT-02 A, WT-12/13 R ; soumission WT-01 A, WT-12 R (auteur consentant) ; diffusion WT-01 A, WT-03 R, WT-14/15 C. Tous non nominatifs ; RACI [Task Force](TASK-FORCE.md) prévaut.
Jalons conditionnels (UTC) : W1 4–10 jan : scope, arbitrage #8/#27, consentement, manifests, gate; W2 11–17 jan : fixtures, tests contractuels et isolés; W3 18–24 jan : replay/QA et auteur FR/EN; W4 25–29 jan : répétition, GO interne **29 janv.**. La source de conférence dédiée Vancouver et le calendrier présentent une discordance : ne pas supposer le fuseau, revérifier à la décision. [Page CFP officielle](https://events.linuxfoundation.org/open-source-summit-north-america/program/cfp/). Ce Book reprend les sources organisateur du dossier PR #29, ne constitue pas une nouvelle vérification web. Absence de GO : différer. Aucun lancement Sprint 0 ni soumission par ce Book.

## Constitution technique — complément après fusion de #31
[Backlog fonctionnel CFP-005-M01 à M07, critères D1–D6 et PV vierge](CFP-005-TECHNICAL-TEAM.md). Reprend les 7 profils et 92 h, aucun poste nommé, aucune nouvelle charge implicite, aucune autorisation de recette ni soumission. D1/D2/D5 obligatoires pour démonstration MVP intégrée ; D3/D4/D6 uniquement si indépendamment validés ou omis. Tous NOT_RUN.
