# Profils GSX laissés par une scène retirée

**Origine** : R&D 2026-12-17 (idée exclusive : SGM est le seul à savoir quelle scène a fourni quel profil GSX).
**Statut** : **décision de Fabian** (champ ajouté au journal GSX, bandeau visible). Aucun accès réseau, aucune
bibliothèque, aucun serveur. **Auteur** : agent `recherche-developpement`, 2026-12-17. Aucun signalement d'utilisateur
à ce jour sur ce point.

## 1. Le besoin

Un simmer installe une scène, SGM copie son profil GSX dans `%APPDATA%\Virtuali\GSX\MSFS…`. Plus tard la scène
quitte les dossiers lus par MSFS :

- **désinstallée** (Orbx Central, installeur de l'éditeur, dossier supprimé) ;
- **désactivée** par un gestionnaire de liens (MSFS Addons Linker, Addon Manager), parfois vol par vol ;
- **remplacée** par une autre scène du même aéroport.

Le profil, lui, reste dans le dossier GSX : personne ne le retire. GSX l'applique alors à l'aéroport par défaut (ou à
l'autre scène) : portes décalées, passerelles et VDGS fantômes, véhicules dans l'herbe. Le simmer accuse GSX ou la
nouvelle scène.

Variante proche : la scène est **mise à jour** et son profil change de nom (`EBBR-v1.ini` → `EBBR-v2.ini`). SGM
installe le nouveau, l'ancien reste : deux profils pour le même aéroport.

Sources (données publiques, secondaires) :
- [flyawaysimulation, installer et utiliser des profils GSX dans MSFS](https://flyawaysimulation.com/ask/answers/install-use-gsx-profiles-msfs/) :
  « un profil d'aéroport doit correspondre au paquet de scène installé et à son plan, pas seulement à son code OACI » ;
  « un profil pour l'aéroport d'origine ne correspond pas forcément à une version tierce » ; conseil de retirer les
  profils obsolètes visant le même aéroport.
- [forum iniBuilds, OMDB 2024](https://forum.inibuilds.com/topic/34241-omdb-2024-gsx-profile-double-vgds-and-incorrect-parking-positions/) :
  VDGS en double et parkings faux, attribués par l'utilisateur à des restes d'une ancienne installation (témoignage,
  non confirmé par l'éditeur).

**Ce qui existe dans SGM** (lecture de `statics_manager.py`) :
- Le **journal GSX** (`gsx_record` vers la ligne 1979, `gsx_mark_written`) note pour chaque profil écrit par SGM s'il
  existait avant (`existed`) et l'empreinte laissée (`written`). Il ne note **pas** d'où vient le profil (scène ou
  archive).
- `_gsx_restore` (vers la ligne 2025) sait déjà retirer un profil ajouté par SGM, **seulement s'il est encore
  exactement celui que SGM a écrit** (G1), avec sauvegarde dans `SGM_data\backups\_GSX` et Annuler.
- La vue de SGM part des **scènes** : un profil sans scène n'apparaît nulle part. Seul « Outils › Tout restaurer » le
  retirerait, mais avec tout le reste.
- `gsx_manual_profiles` (vers la ligne 2258) signale un autre profil du même OACI, mais seulement si une scène de cet
  OACI est encore listée.

**Outils voisins** : les gestionnaires de liens activent ou désactivent des paquets sans toucher au dossier GSX ;
les gestionnaires de profils GSX (ex. Dave's GSX Profile Manager, cité dans la fiche doublons OACI) gèrent les
profils sans savoir quelle scène les a fournis (non vérifié en détail). SGM est le seul à avoir copié le profil
**depuis** la scène : il peut dire « ce profil venait de telle scène, qui n'est plus là ».

## 2. Faisabilité

Tout est local et déjà lu : liste des scènes (`scan_all`), dossier GSX (`gsx_dest_index`), journal GSX.

**Étape 1 — noter l'origine (petit changement du journal).** Dans `_copy_gsx` (vers la ligne 2287), à l'écriture,
ajouter à l'entrée du journal : `"from": "scene"` et `"scene": "<nom du dossier du paquet>"` (nom seul, pas de
chemin). Dans `_install_profile_files` : `"from": "archive"`. Les entrées anciennes sans `"from"` ne sont jamais
signalées (prudence).

**Étape 2 — détection (lecture seule), après chaque analyse.** Un profil est « laissé » si :
1. son entrée du journal a `"from": "scene"` et `existed: false` (SGM l'a ajouté, il n'a rien remplacé) ;
2. le fichier est **encore exactement** celui que SGM a écrit (`written` = empreinte actuelle) ;
3. **et** soit aucune scène listée n'a ce nom de dossier (scène retirée), soit la scène est là mais ne contient plus
   ce fichier (ancienne version, cas `EBBR-v1.ini`).

Cas limites :
- **Scène désactivée par un gestionnaire de liens** : c'est justement un cas utile (le profil s'applique à
  l'aéroport par défaut). Si l'utilisateur la réactive, la colonne GSX repropose « Copier dans GSX » : le retrait est
  sans perte. Le libellé dit « scène introuvable », pas « désinstallée ».
- **Dossier non lu par SGM** (disque débranché, dossier manuel retiré des réglages) : même libellé ; rien n'est fait
  sans clic de l'utilisateur.
- **Scène renommée par l'éditeur** (nouveau nom de dossier) : vue comme retirée ; le nouveau paquet apporte son
  profil. Le retrait de l'ancien est alors le bon geste, mais à confirmer.
- **Profil retouché dans l'éditeur GSX** (4.1) : empreinte différente → jamais proposé (règle 2). On peut seulement
  le citer en information, sans bouton.
- **Profil qui remplaçait un profil existant** (`existed: true`) : ambigu (remettre l'ancien ? le garder ?) →
  jamais proposé.
- **Profils installés depuis une archive** (`"from": "archive"`) : ils visent souvent un aéroport par défaut ou du
  Marketplace, qui n'est pas une scène listée → **jamais** signalés.
- **Les deux simulateurs** : un journal par dossier GSX (clé `_gsx_journal_dir`) ; si 2020 et 2024 partagent
  `GSX\MSFS`, une scène présente pour un seul simulateur ne doit pas faire signaler son profil pour l'autre. Ne
  signaler que si la scène est introuvable dans les dossiers des **deux** simulateurs connus de SGM, ou ne vérifier
  que le simulateur choisi quand les dossiers GSX diffèrent. À trancher au développement, test dédié.

**Étape 3 — action.** Un bandeau discret (comme le bandeau « Réappliquer » prévu, Prêt n°2) : « 2 profils GSX
viennent de scènes introuvables — GSX les applique peut-être au mauvais aéroport. [Voir] ». [Voir] ouvre une
confirmation listant `nom du profil — scène d'origine` et propose « Retirer de GSX » (cases cochées par défaut ?
→ question pour Fabian). Le retrait appelle `gsx_restore(dest, noms)` existant : sauvegarde, G1, Annuler. « Ignorer »
mémorise le choix par profil dans `config.json`.

## 3. Risques

- **Fichiers des utilisateurs** : faible. Aucune écriture nouvelle : le retrait réutilise `_gsx_restore` (sauvegarde,
  comparaison de contenu, Annuler, `ensure_sim_closed()`). Seuls les profils ajoutés par SGM et inchangés depuis sont
  proposés ; jamais de retrait automatique. Écriture : journal dans `SGM_data` uniquement.
- **Faux positifs** : scène momentanément absente (lien désactivé, disque) → un clic de trop, réversible (Annuler, ou
  « Copier dans GSX » au retour de la scène).
- **Confidentialité** : nom de dossier du paquet seulement, dans `SGM_data` (local). Rien dans le rapport d'analyse.
- **Réseau** : aucun.
- **3AM** : nouvelle couleur éventuelle du bandeau via un jeton de `C` ; nouvelle écriture → `ensure_sim_closed()`.

## 4. Coût et étapes livrables

Total **S à M**.

| Étape | Contenu | Coût |
|---|---|---|
| 0 | Fonction de détection pure + tests dans le bac à sable (journal fictif, scène retirée, renommée, profil retouché, archive, `existed: true`) | S |
| 1 | Champ `"from"` / `"scene"` dans le journal (copie depuis une scène, installation d'archive) | S — **décision de Fabian** (format du journal, déjà en question dans la fiche du 2026-12-03) |
| 2 | Bandeau + confirmation + retrait par `gsx_restore`, textes 12 langues, guide EN/FR, README | S à M — **décision de Fabian** (élément visible) |
| 3 | Information « profil retouché, scène introuvable » sans bouton | S |

L'étape 1 doit précéder les autres de quelques versions : seules les copies faites après elle seront reconnues.
Elle peut aussi être livrée seule, avec le champ de version du paquet proposé le 2026-12-03 (même format).

## 5. Prototype

Aucun : l'étape 0 est un simple test, à faire en sprint si Fabian place le sujet dans « Prêt ».

## 6. Questions pour Fabian

1. Ajouter `"from"` et le nom du dossier de la scène au journal GSX (avec la version du paquet de la fiche du
   2026-12-03) ?
2. Bandeau après l'analyse, ou seulement une entrée « Outils › Profils GSX sans scène… » (plus discret) ?
3. Dans la confirmation, profils cochés par défaut ou à cocher un par un ?
