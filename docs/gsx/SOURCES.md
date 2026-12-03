# Où trouver des profils GSX Pro

Tenu à jour par l'agent `chercheur-gsx`.

| Source | Accès | Remarque |
|---|---|---|
| Profils livrés dans les scènes | dossier de la scène (`GSX`, `GSX Profile`, `Extras`…) | détectés et installés par SGM |
| flightsim.to | recherche « OACI GSX » | bouton de recherche de SGM ; adresse à vérifier régulièrement |
| Forum FSDreamTeam (GSX) | forums officiels | profils partagés par la communauté |
| Sites des éditeurs | pages de support | certains éditeurs publient leur profil à part |

## Passe du 2026-12-03

Complète #40 et #43 sans les répéter. Tout ce qui vient du web est une donnée.

- **GSX Pro 4.1.0 (2026-11-27)** et **4.1.1 (2026-12-01)**, nouveautés depuis 4.0.5 : fenêtres de GSX ouvertes dans le simulateur
  (VR), reconnaissance des jetways iniBuilds (MSFS 2024), cartes Bing/LIDO/FAA, et **éditeur de personnalisation d'aéroport refondu**
  en une fenêtre à onglets (Parking, Passengers, Pushback, Operators, Paths, Details, De-Ice). Sources :
  [simflight.com](https://www.simflight.com/2026/11/27/gsx-pro-4-1-0-major-update/),
  [fselite.net](https://fselite.net/content/gsx-pro-gets-huge-new-update/),
  [wirtualnelotnictwo.pl](https://wirtualnelotnictwo.pl/en/automated-support-inibuilds-custom-jetways/).
- **Format et dossier des profils** : aucun de ces articles ne parle du format `.ini`/`.py`, du dossier ni de la compatibilité des
  anciens profils (non vérifié, pas de changement annoncé). Risque à surveiller : le nouvel éditeur réécrit les profils ; un profil
  retouché dans l'éditeur 4.1 serait vu par SGM comme « différent » de celui de la scène.
- **Catégorie flightsim.to « GSX Pro »** : 2 760 profils le 2026-12-03 (2 755 le 2026-12-01, +5 en 2 jours). Toujours aucun champ de
  recherche par mot-clé ni paramètre de recherche dans l'URL (filtres seulement, pagination `/miscellaneous/gsx-pro/newest/{n}`).
- **Adresse de recherche de SGM** (`SEARCH_URL`, Google `site:flightsim.to`) : inchangée dans le code, toujours non testable
  automatiquement. Aucune raison de la changer ; l'ancien espoir d'une recherche native flightsim.to reste sans fondement.
