# WT-MISSION-001 — KubeCon Readiness & CFP Starter Kit
Statut : proposition, non démarrée. Rattachements #5 (gouvernance), #6 (événement), #8 (CFP), #10 (démo/impact). Liens canoniques : https://github.com/opensource-enterprise-factory/.github/issues/5 ; https://github.com/opensource-enterprise-factory/.github/issues/6 ; https://github.com/opensource-enterprise-factory/.github/issues/8 ; https://github.com/opensource-enterprise-factory/.github/issues/10.
Candidat proposé WT-11 : Jason Eraste (@Jeraste2k1), sous réserve de son acceptation, disponibilité et validation du gate individuel. Aucun assigné GitHub, aucune habilitation, aucune candidature externe. Ne pas publier les échanges privés ni données de candidature.
## Fiche événement — sources primaires consultées le 30/12/2026
- CNCF : Barcelone, Espagne, 15–18 mars 2027 ; programme annoncé le 9 décembre 2026. CFP principal fermé le 11 octobre 2026 à 23:59 CEST ; notifications le 7 décembre.
- Travel Fund : 18 janvier 2027 23:59 CET (22:59 UTC) ; bourse inscription : 5 février 23:59 CET ; tarif standard jusqu'au 4 février 23:59 CET. Éligibilité individuelle et financement non acquis.
- Sources : https://www.cncf.io/announcements/2026/12/09/cncf-announces-kubecon-cloudnativecon-europe-2027-schedule/ ; https://contribute.cncf.io/events/cfp/ ; https://www.cncf.io/blog/2026/12/15/whats-on-the-agenda-in-barcelona-the-kubecon-cloudnativecon-europe-2027-schedule-is-live/
- Événements associés : 16 annoncés le 15 mars ; CFP distincts à contrôler individuellement. Signal urgent Cloud Native Rejekts : bulletin CNCF du 14 décembre indique 3 janvier 23:59 CET, 13–14 mars ; à confirmer chez son organisateur avant décision : https://contribute.cncf.io/blog/2026/12/14/cloud-native-project-monthly-december-2026/
- Prix exacts, accès distant, visas, transport et hébergement non vérifiés ; aucune réservation. Mode C du Master Plan conservé, travail distant possible sans présumer diffusion en direct.
## Guide FR — version initiale à enrichir
1. Choisir un objectif (apprendre, contribuer, rencontrer des mainteneurs, présenter un retour d'expérience). Vérifier programme et échéances sur sources officielles.
2. Sélectionner sessions et projets pertinents ; lire documentation, licences et règles de contribution ; préparer questions et reproduire un exemple.
3. Pour un futur CFP ouvert : choisir audience, problème concret, approche, preuves, limites et trois acquis ; vérifier format, longueur, politique de contenu et échéance ; rédiger en anglais et faire relire par deux pairs.
4. Préparer démo reproductible, données synthétiques, versions épinglées, scripts, résultats et secours hors ligne. Aucun secret ni donnée client.
5. Avant toute soumission/inscription : accord auteur, comité, gate sécurité et financement si mobilité. Ne pas soumettre au CFP principal fermé.
6. Après participation effective : notes J+2, restitution J+7, suivi contributions J+30. Si absence, produire une synthèse des ressources publiques sans prétendre avoir assisté.
## CFP starter template EN — illustrative, not submitted
Title: Reproducible Policy Enforcement for Resource-Constrained Kubernetes Platforms
Audience: platform engineers and SREs; intermediate.
Abstract: This proposed session explores how a small engineering team can build a repeatable Kubernetes policy-validation workflow using open source tools. We plan to demonstrate a synthetic workload, admission policy tests and a controlled failure scenario. The session will discuss trade-offs in resource usage, operational complexity and portability. Before submission, we will replace planned outcomes with measured evidence and publish reproducible instructions where authorized.
Takeaways: design a minimal policy test workflow; reproduce and interpret allow/deny cases; identify limitations and operational trade-offs.
Speaker bio: [Name, verified role, relevant contributions, approved public links]. Track, duration and word limit: adapt to actual future CFP. No invented benchmarks, affiliations or acceptance.
## Démonstrateur candidat
Kubernetes + Kyverno (proposition à rattacher à un Lab existant après audit #10). Cluster local isolé, namespace test, manifeste conforme/non conforme, policy, test automatisé, journal des décisions, suppression des ressources. Critères : installation reproductible, cas positif accepté et négatif rejeté, versions/licences documentées, limites et consommation mesurées, relecture indépendante. Aucun résultat prétendu ni nouveau Lab créé.
## Backlog et charges
| Livrable | Charge | Dépendance | Critère |
|---|---:|---|---|
| L01 fiche événement | 2h | #6 | sources primaires datées, statut CFP exact, inconnues explicites |
| L02 guide FR | 3h | L01 | parcours relu et réutilisable |
| L03 modèle CFP EN | 3h | L01, #8 | anglais relu, preuves/limites, aucun envoi |
| L04 démo candidate | 3h | #10 | lien Lab existant vérifié, scénario et critères ; exécution complète hors estimation |
| L05 consolidation PR | 1h | L01–04 | liens, relecture, corrections |
Total 12h, 4h/semaine sur trois semaines après acceptation et autorisation. S1 L01 + 2h L02 ; S2 1h L02 + L03 ; S3 L04 + L05. Triage des échéances urgentes par responsables déjà autorisés, sans attendre ce planning. Gate #5, revue ENG/CFP/qualité, validation humaine ; Sprint 0 non démarré.
