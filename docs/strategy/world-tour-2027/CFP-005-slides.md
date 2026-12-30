# CFP-005 — Source du support bilingue / Bilingual slide source
Version 0.1 — projet. 10 slides. Aucun résultat intégré. Source : [CFP-005](CFP-005.md). Deck 35 min, langage de la conférence; pas de soumission.

## 1. Open Source for African Financial Infrastructure
**FR : Infrastructures financières africaines ouvertes**



*Notes :* Open with the engineering question: how can local teams verify and operate interfaces, accounting and risk controls? / Poser la question de maîtrise des interfaces, de la comptabilité et des contrôles. Draft; no submitted or accepted talk.

## 2. What the testbed must prove
**FR : Ce que le banc d’essai doit démontrer**

- **Interoperability / Interopérabilité**
  - EN: Two fictional providers exchange a synthetic payment through a test hub.
  - FR: Deux prestataires fictifs échangent un paiement synthétique dans un hub de test.
- **Control / Maîtrise**
  - EN: Keep payment status distinct from accounting status; reconcile independently.
  - FR: Distinguer état du paiement et état comptable ; rapprocher indépendamment.
- **Resilience / Résilience**
  - EN: Replay, failure and recovery must leave an auditable trace.
  - FR: Rejeu, panne et récupération doivent laisser une preuve auditable.

*Notes :* 5 min context. This is a proposed engineering testbed, not an operating rail. No data about real customers or claims about African institutions.

## 3. Six domains, one candidate scope
**FR : Six domaines, un périmètre candidat**

- **Payment & banking / Paiement et banque**
  - EN: Mojaloop TTK / hub and auxiliary Formance ledger: #44, #35.
  - FR: Mojaloop TTK / hub et journal Formance auxiliaire : #44, #35.
- **Risk and compliance / Risque et conformité**
  - EN: Tazama #50; KYC #135 and #110 only after contract validation.
  - FR: Tazama #50 ; KYC #135 et #110 selon validation des contrats.
- **Data, DevSecOps and cloud / Data, DevSecOps et cloud**
  - EN: Data #107; DevSecOps #38/#154; Kyverno #16 and conformance #4.
  - FR: Data #107 ; DevSecOps #38/#154 ; Kyverno #16 et conformité #4.

*Notes :* 7 min architecture segment begins. Numbers refer to source repositories listed in CFP-005.md. No native integrations presumed; #8/#27 duplicate title requires canonical decision.

## 4. Reference architecture
**FR : Architecture de référence proposée**

Architecture prévue : DFSP fictifs → Mojaloop TTK/hub → adaptateur expérimental → journal auxiliaire ; adaptateur → risque Tazama → revue humaine ; journal → oracle indépendant ; Kubernetes/GitOps/IAM en contrôles transverses. Options Fineract/KYC distinctes, pas d'intégration présumée.

*Notes :* Explain that the adapter is experimental and the ledger auxiliary. The independent oracle compares payment events with journal entries. Tazama produces advisory signals only. Fineract and KYC optional; Kubernetes controls only after isolation gate.

## 5. D1 & D2: nominal payment and replay
**FR : D1 et D2 : paiement nominal et rejeu**

- **D1 — expected / D1 — attendu**
  - EN: One terminal success, balanced debit/credit entries for 1,000 XOF minor units (synthetic).
  - FR: Un succès terminal et des écritures débit/crédit équilibrées de 1 000 unités mineures XOF (synthétiques).
- **D2 — expected / D2 — attendu**
  - EN: Resubmit identical event ID: accounting delta = 0; no duplicate effect.
  - FR: Rejouer le même ID événement : delta comptable = 0 ; aucun doublon.
- **Evidence / Preuves**
  - EN: Event trace, ledger extract and independent reconciliation report.
  - FR: Trace événementielle, extrait du journal et rapport de rapprochement indépendant.

*Notes :* Demo segment starts. Example 1,000 units only synthetic fixture; actual outcome NOT_RUN. Show actual outputs only once approved.

## 6. D3 & D5: failures and discrepancies
**FR : D3 et D5 : échecs et écarts**

- **D3 — expected / D3 — attendu**
  - EN: Timeout remains explicitly pending or rejected. No unexplained debit.
  - FR: Timeout explicitement en attente ou rejeté. Aucun débit inexpliqué.
- **D5 — expected / D5 — attendu**
  - EN: Inject a known 100-unit difference into a disposable fixture; oracle flags it.
  - FR: Injecter un écart connu de 100 unités dans un jeu jetable ; l’oracle le signale.
- **Evidence / Preuves**
  - EN: State trace plus observed-vs-expected differences; restore baseline.
  - FR: Trace d’état et écarts observé/attendu ; rétablir le jeu initial.

*Notes :* Do not confuse detection with adjustment. Never write to a live ledger. All integrated results NOT_RUN.

## 7. D4 & D6: risk and platform recovery
**FR : D4 et D6 : risque et récupération**

- **D4 — expected / D4 — attendu**
  - EN: Synthetic risk signals follow fixture expectations; human review is recorded.
  - FR: Les signaux de risque suivent le jeu synthétique ; la revue humaine est tracée.
- **D6 — expected / D6 — attendu**
  - EN: Reject a deliberately invalid workload in isolation; measure supported restore.
  - FR: Rejeter une charge volontairement invalide en isolation ; mesurer la restauration supportée.
- **Limits / Limites**
  - EN: No fraud accuracy, SLA, real decision or regulatory conformity claim.
  - FR: Aucune affirmation de précision antifraude, SLA, décision réelle ou conformité réglementaire.

*Notes :* D4 prior #50 reporting is not a new integrated result. D6 requires approval, baseline and controlled test namespace. If blocked, skip and state why.

## 8. Evidence before conclusions
**FR : Les preuves avant les conclusions**

- **Record / Consigner**
  - EN: Run ID, git SHA, version/edition/license, fixture hash and UTC timestamps.
  - FR: ID de recette, SHA Git, version/édition/licence, hachage du jeu et dates UTC.
- **Compare / Comparer**
  - EN: Expected vs observed; resource usage, failure trace, recovery duration.
  - FR: Attendu et observé ; ressources, trace d’échec, durée de récupération.
- **Review / Relire**
  - EN: Independent QA marks PASS / FAIL / BLOCKED / N/A; all integrated tests NOT_RUN today.
  - FR: QA indépendant : PASS / FAIL / BLOCKED / N/A ; tous les tests intégrés NOT_RUN à ce jour.

*Notes :* Lessons segment: explain tradeoffs only after evidence review. The current book is preparation, not an evidence of integration.

## 9. What we can teach from a verified run
**FR : Les enseignements à tirer d’une recette vérifiée**

- **Contract boundaries / Frontières de contrats**
  - EN: Separate provider transaction, event delivery and accounting state.
  - FR: Séparer transaction prestataire, livraison événementielle et état comptable.
- **Independent checks / Contrôles indépendants**
  - EN: Use a reconciliation oracle and replay fixture instead of assuming correctness.
  - FR: Utiliser un oracle de rapprochement et un rejeu plutôt que présumer la correction.
- **Portability trade-offs / Arbitrages de portabilité**
  - EN: Publish measured prerequisites, limitations, and reproduction steps when reviewed.
  - FR: Publier prérequis mesurés, limites et étapes de reproduction après revue.

*Notes :* These are design lessons/candidate learning outcomes, not proof of platform capabilities. Discuss actual findings once recorded.

## 10. Questions and next steps
**FR : Questions et prochaines étapes**

- **Discussion / Discussion**
  - EN: How would you separate payment truth from ledger truth?
  - FR: Comment sépareriez-vous la vérité du paiement de celle du journal ?
- **Reproduction / Reproduction**
  - EN: Which fixture, version and failure mode would a reviewer need?
  - FR: Quels jeux, versions et modes de panne faudrait-il au relecteur ?
- **Follow-up / Suite**
  - EN: Offer reviewed public artifacts only after authorization.
  - FR: Partager uniquement les artefacts publics relus après autorisation.

*Notes :* 5 min Q&A. No sponsor commitments, travel guarantee, submission, production or approval claims. Replace planned observations with personal engineering experience before CFP submission.
