# Export / import des réglages et des profils de statics

**Origine** : revue R&D E1 à E5 (ROADMAP, « Prêt » point 2 : « export / import des réglages et profils »).
**Statut** : proposition, **sans réseau**, sans bibliothèque (JSON de la bibliothèque standard). Deux points
**« décision de Fabian »** : l'endroit où le fichier d'export est écrit, et la nouvelle fenêtre de résumé de l'import.
**Auteur** : agent `recherche-developpement`, 2026-12-03. Aucun signalement d'utilisateur à ce jour.

## 1. Le besoin

**Qui, quand** :
- le simmer qui **change d'ordinateur** ou **réinstalle Windows / MSFS** : ses profils de statics (« Trafic IA dense »,
  « Vols photo »), ses choix de version GSX (FULL/LITE…) et ses préférences sont perdus ;
- celui qui **déplace son dossier Community** (autre disque) : les profils de statics ne retrouvent plus leurs scènes ;
- celui qui passe d'une version **portable sur clé USB** à un autre PC, ou qui veut **partager** un profil de statics
  avec un ami (même scènes, autres chemins).

**Ce qui existe déjà** :
- **Reprise portable → installée** (v1.0, `find_portable_data`, `import_portable`) : copie **tout** `SGM_data` (réglages,
  profils, sauvegardes, états d'origine, Annuler) vers `%APPDATA%\SGM`, sur le **même** PC. Elle marche parce que les
  chemins restent valables. Elle ne sert à rien sur un autre PC.
- Copier `config.json` à la main sur un autre PC : ne marche pas, car **les clés sont des chemins complets**.

Vérifié dans `statics_manager.py` :
- `Scene.key` = `norm_key(self.root)` = chemin absolu normalisé du paquet.
- `config.json` (`Config.save`, version 3) : par simulateur (`profiles["MSFS 2024"]`, `profiles["MSFS 2020"]`) :
  `statics_profiles` `{nom: {clé de scène: "on"/"off"}}`, `gsx_choices` `{clé de scène: variant_id}`, `known_scenes`
  (clés), `manual_folders` et `gsx_folder` (chemins). Globalement : `lang`, `check_downloads`, `archive_cleanup`,
  `download_folders` (chemins), `update_check`, `update_last`, `update_skip`, `columns`, `seen_archives`.
- `variant_id(scene, v)` = chemin **relatif** de la version dans la scène (`"gsx/full"`…) : portable.
- `_clean_statics_profiles` borne déjà les profils (30 au plus, nom de 40 caractères, valeurs `on`/`off`).
- `profile_plan` ne touche que les cas simples et compte les scènes introuvables : un profil importé passe par lui.

**Outils voisins** : les gestionnaires d'add-ons (MSFS Addons Linker, Addon Manager) gèrent des listes de paquets
activés ; leurs fonctions d'export n'ont pas été vérifiées pour cette fiche (aucune source consultée). Aucun ne
transporte des états de statics par scène.

## 2. Faisabilité

### Ce qui voyage et ce qui ne voyage pas

| Donnée | Exportée | Comment |
|---|---|---|
| Profils de statics (par simulateur) | **oui** | clé de scène traduite en **nom du dossier du paquet** + `title`/`creator` du manifeste |
| Choix de version GSX | **oui** | même traduction de clé ; `variant_id` relatif tel quel |
| Langue, colonnes, `check_downloads`, `archive_cleanup` | **oui** | valeurs bornées comme dans `Config.__init__` |
| `update_check` (accès réseau) | **non** | le consentement au réseau se donne sur chaque PC (décision du 2026-11-15) |
| `manual_folders`, `gsx_folder`, `download_folders` | **non** | chemins ; l'export note seulement « dossier GSX personnalisé : oui » pour le rappeler à l'import |
| `known_scenes`, `seen_archives`, `update_last`, `update_skip` | **non** | propres à la machine |
| Photos d'origine (`origin/`), journal GSX, sauvegardes (`backups/`), Annuler (`undo/`), journaux, rapports | **non** | liés aux fichiers de cette machine ; les transporter rendrait la restauration dangereuse |
| Fichiers de profils GSX (`.ini`/`.py`) | **non** | ils viennent des scènes ou de l'utilisateur ; hors champ (voir § 4, piste écartée) |

### Format (proposé)

Un seul fichier JSON, `SGM-export-AAAAMMJJ.json` :

```json
{"schema": "sgm-export", "version": 1, "app": "SGM v1.0", "created": "2026-12-03",
 "prefs": {"lang": "fr", "columns": {...}, "check_downloads": true, "archive_cleanup": "ask"},
 "sims": {"MSFS 2024": {
     "custom_gsx_folder": true,
     "scenes": {"s1": {"folder": "orbx-airport-ebbr", "title": "…", "creator": "Orbx"}},
     "statics_profiles": {"Trafic IA dense": {"s1": "off"}},
     "gsx_choices": {"s1": "gsx/full"}}}}
```

Les scènes sont numérotées (`s1`, `s2`…) : aucun chemin, aucun nom d'utilisateur. Fonctions moteur proposées (pures,
testables dans le bac à sable) : `export_settings(config, scenes_by_sim) -> dict`, `import_plan(data, scenes) -> plan`,
`apply_import(config, plan)`.

### Import : correspondance des scènes

Pour chaque scène du fichier, chercher parmi les scènes **déjà trouvées par SGM** sur ce PC (`self.scenes`) celle dont
`root.name` est identique (casse ignorée) :
- **une seule** → retenue ;
- **plusieurs** (même dossier dans Community et dans une autre source) → départager par `title` + `creator` ; sinon
  **non retenue**, signalée « à vérifier » (cas ambigu = on ne touche à rien) ;
- **aucune** → signalée « introuvable » (scène pas encore installée) ; l'entrée est ignorée.

L'import ne **fabrique jamais de chemin** à partir du fichier : il ne fait que choisir parmi les scènes que SGM a déjà
trouvées dans les dossiers autorisés. Un `variant_id` importé n'est retenu que s'il est égal à un `variant_id` existant
de la scène retrouvée.

### Ce que fait l'import (et ne fait pas)

- Il **mémorise** : profils de statics ajoutés à `config.json` ; choix GSX mémorisés ; préférences.
- Il **ne bascule aucun static** et **ne copie aucun profil GSX**. L'utilisateur applique ensuite un profil par le menu
  habituel (`apply_profile` → `profile_plan` → confirmation, `ensure_sim_closed()`, sauvegardes, Annuler). Un choix GSX
  importé qui ne correspond pas au dossier GSX apparaît naturellement en orange (`reason_drift`) : l'utilisateur décide.
- Avant d'écrire : **résumé et confirmation** (« 3 profils, 41 scènes retrouvées, 2 introuvables, 1 à vérifier ;
  le profil « Vols photo » existe déjà : remplacer / garder les deux »). Puis **copie de sauvegarde** de `config.json`
  dans `SGM_data/backups/config-AAAAMMJJ-HHMMSS.json`, puis `Config.save()` (écriture atomique existante).

### Cas limites

- Fichier d'une **version future** (`version` > 1) : refusé avec un message, rien n'est changé.
- **Simulateur absent** du fichier ou du PC : seule la partie présente est proposée.
- **Plus de 30 profils** au total après fusion : on garde la limite de `_clean_statics_profiles` ; le résumé le dit.
- **Dossier Community déplacé sur le même PC** : la même correspondance par nom de dossier permettrait de
  **réassocier** les profils existants dont la clé ne pointe plus sur rien (étape 3, bonus).
- **3AM** : 3AM a ses propres réglages ; l'export ne couvre que ceux de SGM. Les fonctions moteur restent appelables
  par 3AM ; aucune accroche renommée.

## 3. Risques

- **Fichiers des add-ons** : **aucune** écriture dans les scènes ni dans GSX. Seule écriture : `config.json` et sa
  sauvegarde dans `SGM_data`, après confirmation.
- **Fichier importé = donnée non fiable** (il peut venir d'un ami ou d'un forum) : taille limitée (256 Ko, comme
  `USERCFG_MAX`), JSON seulement, `schema`/`version` vérifiés, champs inconnus ignorés, chaînes tronquées, valeurs
  limitées à `on`/`off` et aux listes connues ; `folder` refusé s'il contient `/`, `\`, `:` ou `..` ; aucun champ
  n'est jamais utilisé comme chemin ni exécuté. Test : un fichier piégé (chemin absolu, `..`, 10 Mo, JSON profond,
  `update_check: true`) ne change rien.
- **Confidentialité** : l'export ne contient aucun chemin ni nom d'utilisateur Windows (test qui cherche `:\`, `\\`,
  `/Users/`, le dossier personnel). Il révèle en revanche **la liste des scènes** de l'utilisateur (noms de dossiers,
  éditeurs) : le dire dans la fenêtre d'export (« ce fichier liste vos scènes ; ne le partagez que si vous le
  souhaitez »).
- **Écriture du fichier d'export** : écrire où l'utilisateur veut (Bureau, clé USB) est une écriture **hors** des
  dossiers autorisés par les règles du projet. **Décision de Fabian** :
  - option 1 (conforme aux règles actuelles) : écrire dans `SGM_data/exports/` et ouvrir ce dossier dans l'Explorateur,
    comme pour les rapports d'analyse (`SGM_data/reports/`) ; l'utilisateur copie le fichier lui-même ;
  - option 2 : fenêtre « Enregistrer sous » ; nouveau fichier seulement (jamais d'écrasement sans la confirmation de
    Windows), extension imposée `.json`.
- **Réseau, bibliothèque, serveur** : aucun.

## 4. Coût et étapes

1. **Moteur** : `export_settings`, `import_plan`, `apply_import`, validation ; tests (aller-retour sur deux bacs à
   sable aux chemins différents, ambiguïtés, fichier piégé, absence de chemin dans l'export). **M.**
2. **Interface** : Paramètres › « Exporter les réglages… » / « Importer des réglages… », fenêtre de résumé
   (maquette du `designer-interface`, **nouvel écran : accord de Fabian**), 12 langues, guide EN + FR, README. **M.**
3. **Bonus** : « Réassocier » les profils dont les scènes ont changé de dossier, avec la même correspondance. **S.**

Total **M** (environ deux sprints). Pas de prototype : la logique est dans des fonctions pures, à écrire en sprint si
Fabian place le sujet dans « Prêt ».

**Pistes écartées** : exporter les fichiers de profils GSX installés à la main (ce sont des fichiers de tiers, à
redistribuer ou non selon leur licence ; ils se réinstallent depuis flightsim.to) ; synchronisation en ligne (réseau
et serveur, contraire au produit portable).

## 5. Questions pour Fabian

- Fichier d'export : dans `SGM_data/exports/` (règles actuelles) ou « Enregistrer sous » n'importe où ?
- Les choix GSX font-ils partie de l'export, ou seulement les profils de statics et les préférences ?
- Accord pour la fenêtre de résumé de l'import (nouvel écran) ?
