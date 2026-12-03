# Profil GSX installé différent de celui de la scène : le dire mieux, sans jamais dire « périmé »

**Origine** : revue R&D E1 à E5 (ROADMAP, « Prêt » point 2 : « profil GSX peut-être périmé »).
**Statut** : proposition, **sans réseau**, lecture seule. Étapes 1 et 2 sans changement de format ; étape 3 (version
du paquet notée dans le journal GSX) = **décision de Fabian**. Changement de texte visible : maquette du
`designer-interface` avant développement.
**Auteur** : agent `recherche-developpement`, 2026-12-03, d'après la passe du `chercheur-gsx` du même jour
(`docs/gsx/SOURCES.md`, `docs/gsx/CAS.md`). Aucun signalement d'utilisateur à ce jour.

## 1. Le besoin

**Qui, quand** : le simmer qui a installé le profil GSX fourni par une scène, puis met à jour la scène (Orbx Central,
Contrail, Marketplace, nouvelle archive). L'éditeur livre parfois un profil corrigé (postes renumérotés, jetways). Le
profil installé dans GSX reste l'ancien : GSX place mal les véhicules ou les postes ne correspondent plus. Inversement,
l'utilisateur qui a **retouché** le profil dans l'éditeur de GSX ne veut surtout pas qu'on le lui écrase.

**Ce qui existe déjà dans SGM** (vérifié dans `statics_manager.py`) :

- `gsx_status(files, dest_dir)` compare **par contenu** (`same_content`) chaque fichier de la scène à celui du dossier
  GSX : `GSX_SAME`, `GSX_DIFF`, `GSX_MISSING`.
- Une seule version : `GSX_DIFF` affiche le bouton orange `gsx_diff` et la note `gsx_diff_note` (« Version différente
  installée »), info-bulle `gsx_info_diff` (« … diffère — clic pour le remplacer »). Le clic passe par la confirmation
  `gsx_update_q` qui liste les fichiers remplacés, avec sauvegarde (`_copy_gsx`, `backups/_GSX/`).
- Plusieurs versions : `gsx_variant_state` rend `VAR_CHECK` + `reason_drift` quand la version mémorisée ne correspond
  plus au dossier GSX.
- `gsx_manual_profiles(scene, dest_names)` liste les profils du même OACI installés à la main.
- **Journal GSX** (`_gsx_journal_dir` → `SGM_data/origin/_GSX/<clé>/journal.json`) : `gsx_record` note l'état
  d'origine (une fois), `gsx_mark_written` note à **chaque** écriture l'empreinte laissée par SGM (`"written"`).
  Utilisé aujourd'hui seulement par la restauration (sécurité G1).
- `_pkg_version(root)` lit `package_version` du `manifest.json` ; il est gardé pour la photo des statics
  (`snapshot_scene`, `origin.json` → `"version"`), **pas** dans le journal GSX.
- `_copy_gsx` et `_install_profile_files` utilisent `shutil.copy2` : la date du fichier installé est celle du
  fichier de la scène, pas celle de l'installation.

**Le défaut actuel** : « différent » ne dit pas **pourquoi**. Les trois situations ont le même bouton orange et la
même invitation à remplacer :
1. la scène fournit un profil plus récent que celui installé (cas utile : il faudrait réinstaller) ;
2. l'utilisateur a retouché le profil installé, par exemple dans l'éditeur de GSX (cas où remplacer détruit son
   travail, même si une sauvegarde existe) ;
3. un profil du même nom est venu d'ailleurs (flightsim.to, autre version de la scène).

**Nouveau fait (chercheur GSX, 2026-12-03)** : GSX Pro 4.1.0 (2026-11-27) et 4.1.1 (2026-12-01) ont refondu
l'éditeur de personnalisation d'aéroport en une fenêtre à onglets (sources : simflight.com, fselite.net, citées dans
`docs/gsx/SOURCES.md`). On peut s'attendre à **plus** de profils retouchés par les utilisateurs, donc à plus de cas 2.
Le format `.ini`/`.py` et le dossier des profils ne sont pas annoncés comme changés (non vérifié).

**Outils voisins** : les gestionnaires d'add-ons (MSFS Addons Linker, Addon Manager) ne regardent pas les profils
GSX ; GSX lui-même ne compare pas son profil à celui livré par la scène (non vérifié, aucune source trouvée). Fonction
propre à SGM, qui connaît les deux côtés.

## 2. Faisabilité

### Les indices possibles

| Indice | Ce qu'il dit | Fiabilité | Retenu |
|---|---|---|---|
| **A** Contenu différent de la scène | « différent » (existant, `gsx_status`) | sûre, mais muette sur la cause | oui (base) |
| **A′** Empreinte `"written"` du journal | distingue cas 1 (installé == ce que SGM a écrit, la scène a changé) et cas 2/3 (installé ≠ ce que SGM a écrit : modifié après SGM) | sûre, **déjà enregistrée** | **oui, nouveau** |
| **B** `package_version` notée à l'installation | « la scène est passée de 1.2 à 1.3 depuis l'installation » | sûre si l'éditeur incrémente sa version | oui, étape 3 (**décision de Fabian** : format du journal) |
| **C** Autre profil du même OACI | un profil manuel coexiste (`gsx_manual_profiles`) | sûre, déjà affichée | oui, en complément du texte |
| **D** Dates des fichiers | `copy2` conserve la date de la scène ; GSX réécrit à la date du jour | faible, trompeuse | jamais seule ; au plus en info-bulle |
| **E** Version dans le nom ou l'en-tête du `.ini` | aucune convention observée (`docs/gsx/CAS.md`) | non vérifié | **écarté** |
| **F** Version de GSX installée | demanderait le réseau ou la lecture de fichiers de GSX hors du dossier choisi | impossible sans réseau | **écarté** |

### A′ : l'indice qui manque est déjà dans `SGM_data`

Pour un fichier de la scène `f` et le fichier installé `d = dest_dir / f.name` en `GSX_DIFF`, et l'entrée `e` du
journal (`_gsx_load(dest_dir)["files"][f.name.lower()]`) :

- `e` absente → **origine inconnue** (installé avant SGM ou à la main) : texte actuel, prudent.
- `file_hash(d) == e["written"]` → le fichier installé est **exactement** ce que SGM a écrit ; c'est donc la scène qui
  a changé depuis → « La scène fournit un profil différent de celui installé par SGM le … » (cas 1). C'est le seul cas
  où SGM peut **suggérer** la réinstallation (toujours par clic et confirmation).
- `file_hash(d) != e["written"]` → modifié **après** SGM (éditeur GSX, autre installation) → « Profil modifié depuis
  son installation par SGM (éditeur GSX ?) » ; le bouton reste disponible mais la confirmation dit clairement que les
  retouches seront remplacées (sauvegarde dans `backups/_GSX`).

Fonction pure proposée, testable dans le bac à sable : `gsx_diff_reason(files, dest_dir) -> "scene_changed" |
"edited_after_sgm" | "unknown"` ; elle lit seulement le journal et les empreintes (cache `file_hash`).

### Cas limites

- **Annuler** une copie GSX remet l'ancien fichier sans mettre à jour `"written"` : le fichier apparaîtrait
  « modifié après SGM ». Correction : considérer aussi l'empreinte de la copie d'origine (`files/` du journal, quand
  `existed`) comme « état connu » → raison `unknown`, pas `edited_after_sgm`.
- **Plusieurs fichiers** (`.ini` + `.py`) : la raison la plus prudente l'emporte (`edited_after_sgm` > `unknown` >
  `scene_changed`).
- **Plusieurs versions** (FULL/LITE) : s'applique à la version mémorisée quand `reason_drift` ; ne change pas
  `reason_multi` ni `reason_unknown`.
- **Dossier GSX changé** (autre `gsx_folder`) : le journal est par dossier (`_gsx_journal_dir(dest_dir)`) → pas
  d'entrée → `unknown`. Correct.
- **Version installée ↔ portable** : `import_portable` copie `origin/` ; la clé du journal dépend du chemin du dossier
  GSX, qui ne change pas sur le même PC → l'indice survit à la reprise.
- **Fins de ligne / encodage** retouchés par GSX sans changement réel : comptés comme « modifié » (prudent).

## 3. Risques

- **Fichiers** : nul pour les étapes 1 et 2 (lecture seule : `journal.json`, empreintes). Aucun remplacement
  automatique, aucune nouvelle écriture dans le dossier GSX. Le clic de remplacement reste le chemin existant
  (`copy_gsx` : `ensure_sim_closed()`, sauvegarde, `undoable`, journal).
- **Libellé** : ne jamais écrire « périmé » ni « obsolète » : SGM ne sait pas lequel est le bon. Toujours « différent
  de la scène » + la raison connue. Un profil retouché par l'utilisateur est son travail, pas une erreur.
- **Étape 3 (B)** : ajouter `"scene_version"` aux entrées du journal. Champ **additif** (les versions actuelles
  l'ignorent), mais c'est un changement de format d'un fichier qui sert à la restauration → **décision de Fabian**,
  et relecture du `gardien-securite`. Pas de chemin personnel ajouté (une version de paquet seulement).
- **Confidentialité, réseau** : aucun. Pas de nouvelle bibliothèque.
- **3AM** : la fonction est moteur ; 3AM peut l'appeler. Aucune accroche renommée.

## 4. Coût et étapes

1. **Raison de la différence** (A′ + C) : `gsx_diff_reason()`, textes de note et d'info-bulle par raison (12 langues),
   texte de confirmation renforcé pour `edited_after_sgm`, guide EN + FR et README. Tests : trois cas du bac à sable
   (scène modifiée, profil retouché, origine inconnue) + Annuler. **S à M.**
2. **Filtre ou compteur** « profils GSX différents de la scène » (réutilise le filtre « À vérifier » ou une ligne
   d'état), lecture seule. **S.** À voir avec le designer ; facultatif.
3. **Version du paquet à l'installation** (B) : `scene_version` dans `gsx_record`/`gsx_mark_written`, affichée
   « installé depuis la version 1.2, la scène est en 1.3 ». **S.** **Décision de Fabian** (format du journal).

Indice D en info-bulle seulement si Fabian le souhaite ; E et F écartés.

Lien avec le sujet « Réappliquer » (#38, bandeau quand une mise à jour de scène remet les statics) : même
déclencheur (la scène a été mise à jour). Un seul bandeau commun pourrait annoncer « statics remis » et « profil GSX
de la scène changé » ; à décider après la fusion de #38.

**Pas de prototype** : la logique tient dans une fonction pure ; à écrire directement en sprint si Fabian la place dans
« Prêt ».

## 5. Questions pour Fabian

- Le libellé « différent de la scène » + raison (« la scène a changé » / « modifié depuis SGM » / « origine
  inconnue ») vous convient-il, en excluant définitivement « périmé » ?
- Accepte-t-on d'ajouter la version du paquet au journal GSX (étape 3) ?
- Un bandeau commun avec « Réappliquer » (#38), ou seulement la note sur la ligne ?
