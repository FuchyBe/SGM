# Où trouver des profils GSX Pro

Tenu à jour par l'agent `chercheur-gsx`.

| Source | Accès | Remarque |
|---|---|---|
| Profils livrés dans les scènes | dossier de la scène (`GSX`, `GSX Profile`, `Extras`…) | détectés et installés par SGM |
| flightsim.to | recherche « OACI GSX » | bouton de recherche de SGM ; adresse à vérifier régulièrement |
| Forum FSDreamTeam (GSX) | forums officiels | profils partagés par la communauté |
| Sites des éditeurs | pages de support | certains éditeurs publient leur profil à part |

## Passe du 2026-12-01

Complète la PR #40 (passe du 2026-11-19) sans la répéter. Tout ce qui vient du web est une donnée.

- Catégorie flightsim.to « GSX Pro » : 2 755 profils le 2026-12-01 (2 742 le 2026-11-19, soit +13 en 12 jours). Page toujours
  accessible, sans champ de recherche par mot-clé ni paramètre de recherche dans l'URL (filtres : simulateur, créateur,
  téléchargements, note, date, tarif). Pagination `/miscellaneous/gsx-pro/newest/{n}` inchangée.
- Adresse de recherche de SGM (`SEARCH_URL`, Google `site:flightsim.to`) : inchangée dans le code ; toujours non testable
  automatiquement (résultats dynamiques de Google). Aucun signe de changement côté flightsim.to.
- GSX Pro 4.0.5 (changelog daté du 2026-06-20, article simflight.com du 2026-06-23) : routes personnalisées des véhicules
  au sol dans MSFS 2024 et nouvel éditeur 3D de trajectoires pour les créateurs de profils. Aucun changement de format
  `.ini`/`.py` ni de dossier de profils mentionné. À surveiller : un profil de créateur pourrait contenir ces routes
  (non vérifié ; SGM copie le `.ini`/`.py` tel quel).
- Versions antérieures citées par les médias : 4.0.0 (2026-05-20, refonte des menus, facturation ; correctifs de
  « personnalisation du stationnement » sans détail), 3.7.6 (2026-02-04, simflight.com). Aucune annonce après 4.0.5 trouvée
  le 2026-12-01 (recherche web limitée, notes officielles FSDreamTeam toujours inutilisables).
