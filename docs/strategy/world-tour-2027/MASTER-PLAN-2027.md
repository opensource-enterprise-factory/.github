# Master Plan 2027 — rebaseline du 30 décembre 2026
Statut : proposition pour revue, aucun engagement. Base Abidjan. Conserver la [stratégie v1](../OSEF-WORLD-TOUR-2027.md), les issues #5–10 et les registres existants. Périmètre annuel de préparation et couverture ; missions historiques octobre–novembre prioritaires.
## Audit
PR #3, #4, #11, #12 fusionnées ; #21 connexe fusionnée ; #25 brouillon ouvert, diff CFP.md et EVENTS.md lu. Ne pas modifier ces deux fichiers dans cette PR pour éviter conflit ; leur mise à jour canonique dépend de la revue #25. Les huit fichiers de #4 existent dans main, ainsi que prospectus FR/EN et CSV. Issues #5–10 relues individuellement : toutes ouvertes, sans affectation, critères historiques conservés. Stratégie SHA 5f731d279fcb9dd5bb8742b47a39c89bfac44db9. Registres : [index](README.md), [sponsors](SPONSORS.md), [budget](BUDGET.md), [impact](IMPACT.md), [voyages](TRAVEL.md), [partenariats](PARTNERSHIPS.md), [CFP](CFP.md), [événements](EVENTS.md). Prospectus déjà produits : ne pas recréer. 40 prospects selon PR #12 (21 P1, 19 P2), qualification réelle à revoir ; aucun financement présumé. Audit des portefeuilles limité à inventaire des dépôts, pas à la recette de chaque lab ni à l'intégralité des PR.
## Objectifs
Préserver 8 conférences couvertes, 3 missions physiques maximum du responsable, 20 ingénieurs, 12 soumissions à partir de 6 sujets, 4 acceptations, 30 rendez-vous qualifiés, 5 labs reproductibles, 3 partenariats formalisés, 6 restitutions et 1 rapport. Aucun résultat présumé. A = responsable physique, B = délégation, C = couverture distante si contenus disponibles. Pas de confusion entre veille et participation officielle.
## Portefeuille et sélection de démonstrateurs
Dépôts recensés dans l'organisation ; rapprochements proposés, non preuves de maturité :
| Domaine | Dépôt | Démonstrateur / preuve attendue |
|---|---|---|
| Cloud Native, OSPO | osef-tech-intelligence | GitOps, autoscaling, SBOM ; tests et PR upstream |
| IA | osef-ai-engineering | inférence privée et agents isolés ; mesures et données synthétiques |
| Finance | osef-open-source-payment-banking-labs | flux paiement et ledger ; réconciliation et tests |
| Compliance | osef-compliance-engineering | KYC et politiques ; traçabilité |
| Financial Crime | osef-financial-crime-platform | détection et revue humaine ; scénario synthétique |
| DevSecOps | osef-financial-devsecops | pipeline et preuves de sécurité |
| Workplace | osef-essentiel-digital-workplace | collaboration, SSO, restauration |
| ITSM | osef-support-enterprise | ticket et SLA de test |
| Data | osef-enterprise-data-engineering | pipeline, qualité, lineage |
| Social | osef-social-innovation-engineering | collecte et restitution anonymisée |
| DFIR | osef-digital-investigation-engineering | chaîne de preuve de test |
| Circular | osef-circular-electronics-engineering | diagnostic et réemploi |
| Twin | osef-digital-twin-simulation-engineering | simulation reproductible |
| Automation | osef-system-automation-operations | déploiement et rollback |
| Formation | osef-university | parcours contributeur ; confidentialité |
Cinq candidats prioritaires à arbitrer #10 : Cloud Native, IA, Finance/Financial Crime (un démonstrateur transversal), Workplace, Data. Score sur 100 : reproductibilité 30, preuves 25, adéquation événement 20, upstream 15, capacité 10. Seuil proposé 75 et aucun blocage sécurité/licence. Référencer issue et commit exact avant sélection finale. Aucun résultat client confidentiel.
## Roadmap
T1 : Sprint 0, CFP urgents, preuves, revue sponsoring ; T2 : couverture Europe/Finance selon financement ; T3 : recettes et préparation des missions ; T4 : missions conditionnelles, restitution, bilan. ADVISE stratégie/OSPO, BUILD intégration, OPERATE SRE ; pas de nouveau SKU. Rapprocher prospects de #21 et CRM privé, ne pas compter deux fois.
## Sprint 0 et responsabilités (#5–10)
J1–J30 à compter de validation, sauf triage CFP à faire avant échéance. Charges indicatives en jours-personne, disponibilité à confirmer.
| Issue | Responsable fonctionnel proposé (non affecté) | Action / charge | Acceptation |
|---|---|---|---|
| #5 | Directeur programme + PM | J1–5 charte, RACI, cadence / 3j | comité nommé, délégations validées |
| #6 | PM + mobilité | J1–7 sources, priorités, rapprochement #25 / 4j | registre sans doublons, dates et CFP sourcés |
| #7 | Sponsoring + partenariats | J8–15 revue 40 cibles et prospectus FR/EN / 5j | rapprochement CSV, offres et statut ; aucun contact |
| #8 | CFP lead + tech lead | J1–3 triage urgent, J8–21 six abstracts / 6j | auteur, preuve, revue et décision ; aucune soumission sans accord |
| #9 | Finance + mobilité | J8–21 devis indicatifs à rechercher sans engagement / 4j | trois scénarios, contrôle financement et formalités |
| #10 | Tech lead + communication/qualité | J5–30 cinq labs, scorecard / 6j | liens de preuve, modèles J+2/J+7/J+30 |
Total 28 j-personne proposés, hors exécution labs. Directeur accountable pour arbitrages, PM responsable de coordination ; finance contrôle dépenses séparément, tech valide preuves, CFP valide dossier avec auteur, sponsoring/partenariats qualifient, mobilité contrôle formalités, communication/qualité valide restitution. Comité consulté sur décisions ; ingénieurs informés. Aucun rôle nominatif attribué. Revue hebdomadaire Sprint 0 puis cadence README. Gate sortie : responsables consentants, registre et budget revus, preuves et risques documentés, validation humaine ; pas de lancement automatique.
## Calendrier
Voir instantané des quatre EVT historiques et complément Finance dans la section rebaseline du README ; vérification primaire indépendante à compléter ; radar T1/T2 reste dans PR #25. Priorité immédiate 4 janvier : OpenShellCon et OpenSearchCon ; aucune candidature présumée. 
## Risques et contrôle
Visa, financement, chevauchements, refus CFP, maturité, confidentialité, conflits d'intérêts : mode C de repli, preuve avant annonce, aucun engagement non remboursable sans fonds encaissés et autorisations. Aucune donnée personnelle ou contrat confidentiel public. Suivi coût par résultat, marge encaissée distincte des leads. Revue humaine requise.

## Consolidation des issues et gates de revue
- [#5](https://github.com/opensource-enterprise-factory/.github/issues/5) : charte, délégations, responsables de registres et escalade à valider.
- [#6](https://github.com/opensource-enterprise-factory/.github/issues/6) : dates et modalités à contrôler sur pages organisateurs ; rapprocher PR #25 avant mise à jour canonique.
- [#7](https://github.com/opensource-enterprise-factory/.github/issues/7) : prospectus et registre déjà présents via #11/#12 ; revue de qualification restante, pas de démarchage.
- [#8](https://github.com/opensource-enterprise-factory/.github/issues/8) : six abstracts à produire ; priorité CFP-003/006, preuves et accord auteur obligatoires.
- [#9](https://github.com/opensource-enterprise-factory/.github/issues/9) : scénarios documentés, devis et financement restent à vérifier.
- [#10](https://github.com/opensource-enterprise-factory/.github/issues/10) : cinq candidats proposés, recette et preuves restantes.
Aucune issue clôturée. Aucun critère réputé satisfait par la seule rédaction. Le calendrier du README est un instantané de travail : la vérification indépendante auprès des organisateurs n'est pas établie par cette consolidation. 
### Modèle de preuve et restitution (#10)
ID événement / issue lab / SHA / URL contribution / résultat mesuré / méthode / responsable / date / statut vérifié / coût approuvé. J+2 : compte rendu et preuves ; J+7 : actions internes et responsables ; J+30 : bilan des suites et écarts. Rapport annuel : objectifs vs résultats prouvés, contributions, compétences, partenariats signés, coûts et revenus encaissés, risques, recommandations 2028. Toute relance externe requiert autorisation.

## Mobilisation Task Force
Voir [Task Force](TASK-FORCE.md) : 15 postes proposés, 46 h/semaine, recrutement J1–J14 après autorisation, contrôle financier indépendant transverse. [Kit communication](COMMUNICATION-KIT.md). Rattachement aux issues #5–10 sans nouvelles issues ; conserver la cible historique de 20 ingénieurs et distinguer recrutement, participation et mobilité. Le Sprint 0 ne démarre pas automatiquement ; triage CFP urgent séparé.
