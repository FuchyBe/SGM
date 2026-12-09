# Audit de l'interface — revue qualité du 2026-12-09

Agent : designer-interface. Branche `qualite/2026-12-09` (depuis `main` 5836c8b), `i18n.py` avec les 11 corrections
italiennes du traducteur. Seul changement de code depuis l'audit du 2026-12-02 (PR #44, non fusionnée) : 5836c8b,
lien de don Ko-fi (`DONATE_URL`). Cet audit vérifie ce lien (bouton cœur, menu Aide, fenêtre À propos), l'italien,
et reprend seulement les points de la PR #44 encore présents.

## Captures

| Fichier | Langue | Taille | Contenu |
|---|---|---|---|
| `en.png`, `fr.png`, `de.png`, `ar.png`, `ja.png`, `it.png` | 6 langues | 1280 × 900 | fenêtre principale |
| `de-1024.png`, `fr-1024.png` | de, fr | 1024 × 700 | fenêtre étroite (en-tête compact) |
| `<langue>-menu-aide.png` | en, fr, de, ar, ja, it | taille du menu | menu Aide (« Soutenir le projet… ») |
| `<langue>-apropos.png` | en, fr, de, ar, ja, it | 400 × 290 (ja 400 × 327) | fenêtre À propos avec le lien Ko-fi |

Menus et fenêtre À propos capturés hors écran par un petit script (menu ouvert puis `grab()`, `about()` sans
`exec()`). Le chemin affiché dans À propos est un dossier temporaire de capture (aucune donnée personnelle).

## Problèmes, par priorité

### N6 — Arabe : fenêtre À propos alignée à gauche, chemin retourné — **corrigé**
- Avant : le texte commence par « SGM — Statics… » (latin), donc Qt traitait tout le bloc en gauche-à-droite :
  lignes arabes collées à gauche, phrase des crédits dans le désordre, et après un premier essai le chemin
  s'affichait « tmp/…/SGM_data/ » (barre oblique déplacée à la fin).
- Correction dans `i18n.py` (arabe seulement, `about_text`) : bloc `<div dir="rtl">…</div>` et chemin isolé en
  gauche-à-droite `‪{path}‬` (même procédé que `ltr_fragments`). Résultat : `ar-apropos.png`, tout
  aligné à droite, crédits lisibles, chemin intact, lien Ko-fi à droite.
- Champs `{ver}`, `{author}`, `{path}` inchangés ; `check_i18n.py` : 0 erreur.

### N5 — Mineur : rien ne dit que « Soutenir le projet » ouvre un site — idée « À trier »
- `fr-menu-aide.png` : « Soutenir le projet… » (avec « … », qui annonce d'habitude une fenêtre) ouvre directement
  ko-fi.com dans le navigateur ; le cœur de la barre de menus aussi (info-bulle « Soutenir le projet »).
- `fr-apropos.png` : le lien est clair (« ko-fi.com/fabianfuchs », bleu, cliquable : `openExternalLinks` vérifié),
  mais le ♥ est blanc alors que le cœur du coin est rose (`C['heart']`).
- Proposition : info-bulle « Soutenir le projet (ko-fi.com) » et ♥ en `C['heart']`. Présentation du don = choix de
  Fabian → « À trier ».

### Toujours présents (signalés par la PR #44, non fusionnée)
- **N1** barre d'état coupée après « Analyser » avec plusieurs dossiers : code inchangé (`self.status` est un
  `QLabel` simple). Idée dans la ROADMAP de la PR #44 : non recopiée ici pour éviter un doublon.
- **N2** « OFF / ON » en dur : visible dans `de-1024.png` (« ● OFF  ● ON » alors que les lignes disent
  « Statics AUS / AN ») ; `all_already` reçoit toujours « ON » / « OFF ». Idée dans la PR #44.
- P1 (2026-11-25) flèche du menu « Profils de statics » invisible en arabe : toujours visible dans `ar.png`.

## Textes du traducteur (italien)

| Texte | Où | Résultat |
|---|---|---|
| `col_statics` « STATICS » | en-tête de colonne | OK (`it.png`), aligné sur les autres langues. |
| `st_none` « Senza statics » | ligne Amsterdam | OK, cohérent avec « Nessun file statics in questo scenario ». |
| `statics_tip` « Statics » | info-bulle | OK. |
| `m_restore_all` « Ripristina tutto allo stato originale… » | menu Strumenti, info-bulle d'Annulla | Menu Strumenti 350 px (es 346 px) : rien de coupé. |
| `banner_first` | bandeau du premier lancement | OK sur une ligne à 1280 (`it.png`). |
| `tip_col_resize`, `arch_deleted`, `sim_running` | info-bulle / fenêtres | Textes plus courts ou égaux : OK. |

Fenêtre principale `it.png` : boutons « Cartelle / Analizza / Installa profilo GSX… / Profili degli statics »
sans débordement, « Tutto OFF / Tutto ON » entiers, compteur en couleurs justes.

## Rendu général (en, fr, de, ar, ja, it ; 1280 et 1024)
- Aucun texte coupé sans info-bulle dans la liste ; colonnes fixes respectées ; boutons de même hauteur.
- Couleurs cohérentes : vert = ON, orange = À vérifier, bleu = GSX / « Copier dans GSX », rouge = pastille de
  « Tout OFF ». Rien de nouveau.
- Arabe : liste et menus en miroir corrects ; menu Aide aligné à droite, « … » du bon côté (`ar-menu-aide.png`).
- Menu Aide : largeurs 177 à 255 px selon la langue, rien de coupé.

## Parcours d'un nouvel utilisateur
Code identique aux revues précédentes pour le premier lancement, l'état d'une scène, la bascule, le profil GSX,
la restauration et le signalement : mêmes hésitations (voir AUDIT du 2026-11-25 et du 2026-12-02). Nouveau :
1. Cœur rose en haut à droite : on comprend « soutenir » au survol, mais pas qu'un site va s'ouvrir (N5).
2. Arabe, Aide › À propos : texte mal aligné (N6, corrigé).

## Corrections faites
- `i18n.py`, arabe `about_text` : direction droite-à-gauche et chemin isolé (N6). Aucun autre fichier `.py`
  modifié ; `statics_manager.py` inchangé.
- `bash tests/run_tests.sh` : 177 tests OK (5 ignorés) ; `scripts/check_i18n.py` : 0 erreur.

Avis : **Interface OK** pour le lien Ko-fi et les textes italiens, après la correction de la fenêtre À propos en
arabe ; une idée mineure (N5) en « À trier » ; N1 et N2 toujours présents (PR #44).
