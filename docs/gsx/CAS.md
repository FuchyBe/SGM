# Cas réels de profils GSX

Noms de profils et d'archives observés, et comportement de SGM. Tenu à jour par l'agent `chercheur-gsx`.

_(à remplir)_

## Passe du 2026-12-03

Titres vus en tête de la catégorie flightsim.to « GSX Pro » le 2026-12-03 (noms réels, contenu de test factice) :

| Titre (extrait) | Particularité | Attendu de SGM |
|---|---|---|
| « GearDown Sao Paulo SBGR GSX Profile » | OACI en fin de nom de ville, mot « Sao » (3 lettres) | OACI SBGR |
| « VOGO Goa Dabolim Airport GSX Profile » | « VOGO » est à la fois un OACI et le préfixe d'un éditeur (déjà vu le 2026-12-01) | OACI VOGO |
| « Gaya Simulations KSBA - Santa Barbara GSX Profile » | OACI collé à un tiret et suivi du nom | OACI KSBA |

Comportement déduit de la lecture de `detect_icao`, non essayé dans MSFS.

### Cas « profil peut-être périmé » (matière pour le `testeur`, à créer si Fabian valide E1–E5)

Cas factices : `ebbr-a.ini` installé dans GSX avec un contenu différent de celui de la scène (déjà « différent » aujourd'hui),
même profil retouché dans l'éditeur GSX 4.1 (faux positif), profil manuel `ebbr-oldversion.ini` à côté du profil de la scène
(déjà listé par `gsx_manual_profiles`). Aucun cas réel de profil versionné par nom de fichier observé à ce jour.
