# Ligne de commande et raccourcis de profils de statics

**Origine** : revue R&D E1 à E5 (ROADMAP, « Prêt » point 2 : « ligne de commande », à **décision de Fabian**) ;
la passe R&D du 2026-11-19 l'avait laissée « à ficher ».
**Statut** : **décision de Fabian** (nouvelle façon de modifier les fichiers sans la fenêtre de SGM). Aucun accès
réseau, aucune bibliothèque (module `argparse` de Python et `QLockFile` de Qt, déjà présents).
**Auteur** : agent `recherche-developpement`, 2026-12-01. Aucun signalement d'utilisateur à ce jour (aucune issue
ouverte, `docs/RETOURS.md` vide).

## 1. Le besoin

**Qui, quand** : le simmer qui change d'habitude selon le vol — vol en ligne sur VATSIM / IVAO (statics OFF, sinon
le contrôleur attribue des postes occupés), trafic IA injecté (FSLTL, AIG : statics OFF), vol photo ou VFR (statics
ON). Aujourd'hui il ouvre SGM, attend l'analyse, choisit un profil de statics, confirme, ferme SGM, puis lance MSFS.
Ce qu'il voudrait : **un raccourci sur le bureau** (« MSFS en ligne ») qui applique le profil puis lance le
simulateur, ou une ligne dans le script de lancement qu'il utilise déjà.

Les plaintes publiques vont dans ce sens : postes occupés par des statics en vol en ligne et conflits avec le trafic
injecté ([avsim, static aircraft with payware](https://www.avsim.com/forums/topic/658172-static-aircraft-with-payware/)) ;
« faire des statics une option » ([avsim, static aircraft to be or not to be](https://www.avsim.com/forums/topic/692489-static-aircraft-to-be-or-not-to-be/)).

**Ce qui existe dans SGM** : les **profils de statics** (`Config.statics_profiles`, `profile_plan`,
`MainWindow.apply_profile`, PR #17) font déjà le travail, mais seulement depuis la fenêtre. `main()` ne lit pas
`sys.argv` (il est seulement passé à `QApplication`). L'exe est construit en `--windowed` (`build_exe.bat`) : pas de
console, donc rien d'affiché dans une invite de commandes.

**Outils voisins** : les gestionnaires d'add-ons (MSFS Addons Linker, Addon Manager) proposent des **profils de
paquets** qu'on choisit dans leur fenêtre avant de lancer le simulateur ; aucun ne sait basculer les statics d'une
scène. Un raccourci « profil de statics + lancement » serait propre à SGM.

## 2. Faisabilité

Deux niveaux, du plus sûr au plus automatique.

**Niveau 1 — raccourci avec confirmation (recommandé en premier).**
`SGM.exe --profil "Vols en ligne"` ouvre SGM normalement, analyse, puis appelle `apply_profile(nom)` : la **même
question de confirmation** que le menu s'affiche (nombre de bascules, scènes « À vérifier » laissées telles quelles).
Aucune règle de sécurité nouvelle, seulement un point d'entrée. Un bouton « Créer un raccourci sur le bureau » dans le
menu Profils de statics éviterait à l'utilisateur de taper la commande (fichier `.lnk` écrit sur le Bureau : écriture
**hors** des dossiers autorisés par CLAUDE.md → soit on l'exclut, soit Fabian l'autorise explicitement ; alternative
sans écriture : afficher la ligne à copier).

**Niveau 2 — application silencieuse.**
`SGM.exe --profil "Vols en ligne" --sans-fenetre` : analyse, `profile_plan`, bascules, puis fermeture, sans
question. Points à traiter :

- **Simulateur** : `ensure_sim_closed()` demande à l'utilisateur quand l'état est inconnu. En silencieux, « inconnu »
  et « ouvert » = **refus**, rien n'est modifié. Conséquence : impossible de lancer SGM par `EXE.xml` (lancement au
  démarrage du simulateur), puisque MSFS tourne déjà ; l'ordre doit être « SGM puis MSFS » (script ou raccourci).
- **Simulateur visé** : `--sim 2020|2024` (sinon celui de `config.json`). Les profils sont propres à chaque simulateur.
- **Une seule instance** : si la fenêtre de SGM est déjà ouverte, ses scènes en mémoire deviennent fausses après une
  bascule faite à côté. Verrou `QLockFile` dans `SGM_data` ; si pris, le mode silencieux refuse (code de sortie) et
  le mode fenêtre transmet ou refuse. Aujourd'hui SGM n'a aucun verrou : deux fenêtres ouvertes en même temps posent
  déjà ce problème (à noter dans « À trier »).
- **Retour d'information** : pas de console (`--windowed`). Codes de sortie (0 fait, 1 rien à faire, 2 refus
  simulateur, 3 erreurs partielles, 4 profil inconnu, 5 SGM déjà ouvert), ligne dans `SGM_data/logs/sgm.log`, et
  éventuellement une notification Windows non bloquante (`QSystemTrayIcon.showMessage`, déjà dans Qt).
- **Annuler** : la série de bascules reste une action `undoable` ; à la prochaine ouverture, « Annuler » la défait.
- **Mise à jour** : en silencieux, aucune vérification de mise à jour (pas de réseau sans fenêtre).
- **3AM** : la ligne de commande n'existe que pour `SGM.exe` ; en mode hôte (`HOST_REPLACE` défini) elle est ignorée.
  Valeur par défaut sans effet, conforme à la règle des accroches.

**Ce qui n'est pas proposé** : aucun argument de chemin (`--dossier`, `--scene C:\…`) ni « Tout OFF » en ligne de
commande. Seuls des **profils enregistrés par l'utilisateur dans SGM** peuvent être appliqués : la ligne de commande
ne peut rien faire que l'utilisateur n'ait déjà préparé dans la fenêtre.

## 3. Risques

- **Fichiers** : niveau 1, aucun risque nouveau (mêmes confirmations, mêmes sauvegardes). Niveau 2 : on retire la
  confirmation, mais on garde tout le reste — `profile_plan` ne bascule que les cas simples (`simple_statics`), les
  scènes absentes ou « À vérifier » ne sont jamais touchées, `backup_files` et `undoable` inchangés, refus si le
  simulateur tourne ou si son état est inconnu. Risque principal : une scène **mise à jour** entre l'enregistrement du
  profil et son application (cas de la PR #38) ; `profile_plan` relit l'état réel, donc pas de bascule à l'aveugle.
- **Programme tiers** : n'importe quel programme lancé par l'utilisateur pourrait appeler SGM en silencieux. Il ne
  peut appliquer qu'un profil existant, dans les dossiers déjà autorisés : pas d'élargissement de ce que SGM peut
  écrire. Acceptable, mais c'est pour cela que le niveau 2 est une **décision de Fabian**.
- **Confidentialité / réseau** : rien. Le journal n'écrit pas de chemin (`scrub`).

## 4. Coût et étapes

1. **Niveau 1** : `--profil` et `--sim` lus dans `main()`, profil appliqué après la première analyse ; message si le
   profil n'existe pas ; ligne « copier la commande » dans le menu Profils ; guide EN + FR, README, 12 langues ;
   tests (analyse des arguments, profil inconnu, mode hôte ignoré). **S.**
2. **Verrou une seule instance** (utile même sans ligne de commande). **S.**
3. **Niveau 2** `--sans-fenetre` : codes de sortie, journal, notification, refus si simulateur ouvert / inconnu ou
   verrou pris ; tests dans le bac à sable (`tests/helpers.py`). **M.**
4. (Option) Raccourci `.lnk` créé par SGM : seulement si Fabian autorise cette écriture hors des dossiers habituels. **S.**

**Pas de prototype** : le niveau 1 est simple mais touche `main()` et l'interface ; il attend la décision.

## 5. Questions pour Fabian

- Ligne de commande oui ou non ; si oui, niveau 1 seul (confirmation gardée) ou aussi niveau 2 silencieux ?
- Raccourci sur le Bureau créé par SGM, ou seulement la ligne à copier ?
