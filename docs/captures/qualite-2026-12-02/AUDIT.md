# Audit de l'interface — revue qualité du 2026-12-02

Agent : designer-interface. Branche `qualite/2026-12-02` (depuis `main` c8e044a), i18n.py avec les 15 corrections
du traducteur (es 11, ja 4). Le code de `main` n'a pas changé depuis l'audit du 2026-11-25
(`docs/captures/qualite-2026-11-25/AUDIT.md`) : cet audit ne reprend que ce qui est nouveau.

## Captures

| Fichier | Langue | Taille | Contenu |
|---|---|---|---|
| `en.png`, `fr.png`, `de.png`, `ar.png`, `ja.png`, `es.png` | 6 langues | 1280 × 900 | fenêtre principale |
| `fr-1024.png`, `de-1024.png`, `es-1024.png`, `nl-1024.png`, `ar-1024.png` | 5 langues | 1024 × 700 | fenêtre étroite (en-tête compact) |
| `es-menu-reglages.png`, `es-menu-archives.png`, `es-menu-outils.png` | es | taille du menu | Réglages, sous-menu « Tras instalar desde Descargas », Herramientas |
| `ja-menu-reglages.png`, `ja-menu-outils.png` | ja | taille du menu | 設定, ツール |
| `es-dossiers.png` | es | 660 × 526 | fenêtre Carpetas (section Carpetas de descargas, `dl_folders`) |
| `es-etat-dl-none-1024.png` | es | 1024 × 700 | barre d'état après Analizar sans nouvelle archive (`dl_none`, texte raccourci) |
| `es-etat-long-1024.png` | es | 1024 × 700 | même barre avec trois dossiers (Community, Community2024, Manual) : texte coupé (N1) |

Menus capturés hors écran par un petit script (menus ouverts puis `grab()`), largeurs mesurées sur le widget réel.
Les info-bulles ne se capturent pas : texte et longueur vérifiés par calcul.

## Textes changés par le traducteur

| Texte | Où | Résultat |
|---|---|---|
| es `m_arch_cleanup_ask / auto / never` (jusqu'à 47 caractères) | Ajustes › Tras instalar desde Descargas | OK : sous-menu 377 px, plus large que les autres langues (fr 320, nl 350) mais rien de coupé (`es-menu-archives.png`). |
| es `m_restore_all` « Restaurar todo al estado original… » | Herramientas | OK, menu 346 px (`es-menu-outils.png`). |
| es `m_restore_all` dans l'info-bulle d'Annuler | bouton Deshacer | « Deshacer: ↺ Restaurar todo al estado original  (Ctrl+Z) » : OK (55 caractères). |
| es `tip_scan` | info-bulle Analizar | 110 caractères sur une ligne (≈ 650 px) : long mais lisible. OK. |
| es `dl_folders` | fenêtre Carpetas | Titre « Carpetas de descargas » + explication sur une ligne à 660 px (`es-dossiers.png`). OK. |
| es `dl_none` | barre d'état après Analizar | **Trop long** : 81 caractères, la plus longue des 12 langues. Avec les dossiers « Community, Manual » la barre d'état atteignait 997 px et la largeur minimale de la fenêtre 1049 px. **Raccourci** (voir Corrections). |
| es `note_rename_x` « Renombrado » | 2e ligne de la colonne Estáticos | OK (`es-1024.png`). |
| ja `col_statics` « STATICS » | en-tête de colonne | OK, même largeur que les autres langues, cohérent avec « Statics ON / OFF » (`ja.png`). |
| ja `st_none` « statics なし » | ligne Amsterdam | OK (`ja.png`). |
| ja `cat_statics` « statics あり » | — | **Clé jamais affichée** : les clés `cat_*` ne sont plus utilisées dans le code (comme `f_*` le 2026-11-25). Rien à voir à l'écran. |

## Problèmes nouveaux, par priorité

### N1 — Barre d'état : texte long coupé sans « … », ou fenêtre élargie de force
- `es-etat-long-1024.png`. La barre d'état est un `QLabel` simple (ni `ElidedLabel` ni retour à la ligne).
- Après « Analyser » sans nouvelle archive, le texte est « {n} scènes · dossiers : {noms} · dernière analyse ·
  aucune nouvelle archive ». Mesures avec trois dossiers (Community, Community2024, Manuel) : es 1027 px,
  fr 1032 px, ja 1014 px, pour une largeur minimale de fenêtre de 1008 px. Hors écran, le texte est coupé net
  (« …en tus c ») ; sous Windows, la largeur minimale de la fenêtre passe à 1080 px environ, plus large qu'un écran de 1024.
- Corrigé pour le cas courant (deux dossiers) en raccourcissant es `dl_none`. Le vrai remède est dans le code
  (`ElidedLabel` + info-bulle complète) → idée « À trier ».

### N2 — « OFF / ON » écrits en dur dans l'en-tête Statics en fenêtre étroite
- `ar-1024.png`, `nl-1024.png`, `de-1024.png`. À 1024 px, `set_compact` remplace « Alle AUS / Alle AN » par
  « OFF / ON » en latin, alors que les lignes et le compteur disent « AUS / AN » (de), « UIT / AAN » (nl),
  « 关 / 开 » (zh), « إيقاف / تشغيل » (ar). Le message `all_already` reçoit lui aussi « ON » / « OFF » codés en dur
  (« Alle angezeigten Szenerien sind bereits Statics ON. »). Texte visible hors `i18n.py` → idée « À trier »
  (deux clés courtes, 12 langues).

### N3 — Clés de traduction mortes, suite
- `cat_all`, `cat_statics`, `cat_gsx_scene`, `cat_gsx_manual`, `cat_gsx_none`, `cat_tip`, `gsx_found_tip`,
  `sim_switch_restart`, `gsx_none_note`, `arch_none` ne sont jamais affichées. Le traducteur les relit pour
  rien. Ajoutées à l'idée « Nettoyer les clés de traduction mortes ».

### N4 — Mineur : vocabulaire espagnol mélangé
- `es.png` : colonne « ESTÁTICOS », état « Sin estáticos », mais « Statics ON / OFF » et bouton « Perfiles de
  statics ». Déjà noté par le traducteur comme doute pour un locuteur natif (`docs/i18n/RELECTURE.md`). Rien à
  corriger maintenant ; le japonais a été tranché dans ce sens (« statics » dans les libellés courts).

## Points du 2026-11-25 : suivi dans la ROADMAP

| Point | « À trier » | Note |
|---|---|---|
| P1 flèche de menu en arabe | présent | toujours visible (`ar.png`, `ar-1024.png`) ; complété avec la flèche « ↶ » non inversée (P5) |
| P2 restaurer par clic droit | présent | |
| P3 vert pour le filtre actif | présent | complété avec la pastille rouge de « Tout OFF » (P5) |
| P4 interrupteur grisé sans explication | présent | |
| P5 clés mortes | présent | complété (N3) |
| P5 japonais « 静的機 » | réglé par le traducteur | « statics » dans les libellés courts, « 静的機 » dans les phrases (glossaire) |
| P5 libellé d'Annuler | corrigé le 2026-11-25 | |

Remarque pour Fabian : « Annuler la dernière action » et « Profils de statics » sont toujours dans « À trier »
alors qu'ils sont livrés (PR #16 et #17). Non modifié : à retirer si tu le veux.

## Parcours d'un nouvel utilisateur : hésitations nouvelles
Rien de nouveau par rapport au 2026-11-25 sur le premier lancement, l'état d'une scène, la bascule, le profil GSX,
la restauration et le signalement (code identique). Seuls ajouts :
1. **Analyser** (es, fr, ja avec plusieurs dossiers) : la réponse « aucune nouvelle archive » est le dernier
   morceau de la barre d'état, donc le premier coupé (N1). L'utilisateur peut croire qu'il ne s'est rien passé.
2. **Fenêtre étroite** (de, nl, zh, ar) : « OFF / ON » dans l'en-tête ne ressemble pas aux états des lignes (N2) ;
   le lien entre le bouton et l'état est moins évident.

## Corrections faites
- es `dl_none` : « No hay archivos comprimidos nuevos con perfiles GSX en tus carpetas de descargas. » →
  « No hay archivos comprimidos nuevos con perfiles GSX en tus descargas. » (69 caractères ; glossaire respecté).
  Barre d'état avec « Community, Manual » : 926 px au lieu de 997, largeur minimale de la fenêtre de nouveau
  1008 px. Aucun code `.py` modifié hors `i18n.py`. `bash tests/run_tests.sh` : 177 tests OK.

Avis : **Interface OK pour les textes du traducteur** (après le raccourcissement de es `dl_none`) ; deux défauts
nouveaux (N1 barre d'état, N2 OFF/ON en dur) proposés à Fabian en « À trier ».
