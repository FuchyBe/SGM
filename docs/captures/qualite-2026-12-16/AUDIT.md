# Audit de l'interface — revue qualité du 2026-12-16

Agent : designer-interface. Branche `qualite/2026-12-16`, `i18n.py` avec les 8 corrections espagnoles du traducteur
(non commitées au moment de l'audit). Captures faites avec `scripts/capture_ui.py` (scènes de démonstration) ;
les captures « hors-layout », « filtres », menus et fenêtre Signaler viennent de copies de ce script dans le
dossier temporaire de la séance (une scène ou un filtre en plus, rien de modifié dans le dépôt).

## Captures

| Fichier | Langue | Taille | Contenu |
|---|---|---|---|
| `en.png`, `fr.png`, `de.png`, `ar.png`, `ja.png`, `es.png` | 6 langues | 1280 × 900 | fenêtre principale |
| `fr-1024.png`, `de-1024.png`, `es-1024.png` | fr, de, es | 1024 × 700 | fenêtre étroite (en-tête compact) |
| `es-hors-layout-1024.png`, `fr-hors-layout-1024.png` | es, fr | 1024 × 700 | scène en plus dont le `.bgl` statics manque dans `layout.json` (note `note_not_in_layout`) |
| `en-filtres.png`, `ja-filtres.png` | en, ja | 1280 × 500 | filtres « À vérifier » + GSX « Installé à la main » / « Installé » actifs |
| `es-filtres-1024.png`, `de-filtres-1024.png` | es, de | 1024 × 500 | filtres « Sans statics » + GSX « Installé à la main » actifs |
| `es-menu-parametres.png`, `es-menu-archives.png` | es | — | menu Paramètres et sous-menu « Après installation depuis Téléchargements » |
| `fr-signaler.png`, `ar-signaler.png` | fr, ar | 720 × 640 | fenêtre « Signaler un problème » |

## Textes signalés par le traducteur (es)

| Texte | Résultat |
|---|---|
| `m_arch_cleanup_*` « archivo comprimido » | OK : sous-menu plus large, rien de coupé (`es-menu-archives.png`). |
| `fgx_manual` « Instalado manualmente » | **Coupé** dans la liste de filtre GSX quand il est choisi (« Instalado manu », `es-filtres-1024.png`). Ce n'est pas propre à l'espagnol : voir P1. Le texte lui-même est juste, ne pas le raccourcir pour ça. |
| `fst_none` « Sin estáticos » | OK, tient dans la liste de filtre. |
| `note_rename_x` « Renombrado » | OK (`es.png`, lignes KDFW). |
| `note_none` (45 car.) | OK à 1280 et à 1024 (`es-1024.png`, ligne EHAM), sans coupure. |
| `note_not_in_layout` (63 car.) | OK : même largeur affichée que le français (344 px mesurés, fr 344 px). À 1024 la colonne Statics s'élargit et la ligne secondaire de la colonne Scène s'abrège (« Man… », avec info-bulle) — comportement prévu des colonnes ajustées au texte, identique dans les autres langues longues. Rien à changer. |

Mesure des notes de ligne les plus larges (police de l'application) : nl `note_negation` 386 px, ru `note_pair_none`
381 px, ja `note_not_in_layout` 380 px sont devant l'espagnol. Toutes passent par `ElidedLabel` + info-bulle.

## Problèmes, par priorité

### P1 — Nouveau : la valeur choisie dans un filtre de colonne est coupée net (presque toutes les langues)
- Où : en-tête de colonne, listes `colFilter` (Statics et surtout Profil GSX). `en-filtres.png` (« Installed manu »),
  `ja-filtres.png` (« インストール済 »), `de-filtres-1024.png` (« Manuell installi »), `es-filtres-1024.png`.
- Cause : `ColumnHeader` règle la liste sur 7 caractères (`setMinimumContentsLength(7)`, commentaire « le texte
  choisi est court »). C'est faux pour « Installé à la main » / « Installed manually » et pour nl, pl, ru, ja. Le
  texte est tronqué **sans points de suspension** et sans info-bulle de la valeur (l'info-bulle dit seulement
  « Filtrer la liste par cette colonne »), alors que la colonne GSX a de la place à côté.
- Vu à l'écran en en, de, es, ja ; par mesure des largeurs, aussi fr, it, pt, nl, pl, ru (« Installé à la main »,
  « Handmatig geïnstalleerd », « Zainstalowany ręcznie »…). zh et ar semblent passer.
- Gêne : c'est l'endroit qui explique pourquoi la liste est vide (« Aucune scène ne correspond au filtre »).
- Non corrigé : changement de taille d'un widget de l'en-tête (pas un simple réglage QSS), à vérifier à 1024 avec
  l'en-tête compact. Pistes : largeur réglée sur l'entrée la plus longue de la liste, plafonnée par la colonne ; ou
  texte abrégé « … » + info-bulle de la valeur choisie. → idée « À trier ».

### P2 — Reste : arabe, flèche du bouton « Profils de statics » absente (bug Qt en RTL)
- `ar.png` : toujours rien qui indique un menu. Déjà dans « À trier » (2026-11-25). Inchangé.

### P3 — Reste : « Restaurer l'état d'origine » introuvable sans clic droit
- L'info-bulle de ligne dit toujours seulement « Double-clic : ouvrir le dossier » (`tip_dblclick`). Déjà dans
  « À trier ». Inchangé. (Non fait ici : le sujet n'est pas dans « Prêt ».)

### P4 — Reste et s'étend : le vert sert aussi à « filtre actif » et aux liens
- `en-filtres.png` : filtre « To check » actif encadré en **vert** (état orange). Lien « Reset filters » vert.
- Nouveau constat : le lien « Voir ce qui sera partagé » de la fenêtre Signaler est vert aussi (`fr-signaler.png`),
  comme tous les `linkBtn`. Le vert devrait rester ON ; le bleu (info) irait mieux aux liens et au filtre actif.
  Décision de Fabian (sens des couleurs) : ajouté à l'idée « À trier » existante.

### P5 — Mineurs
- **Espagnol : deux mots pour « statics »** dans le même écran (`es.png`) : en-tête « ESTÁTICOS », « Sin estáticos »,
  mais « Statics ON », « Perfiles de statics », « Todo OFF ». Même mélange qu'en japonais (« 静的機 » / « Statics ON »,
  `ja.png`). Le traducteur l'a noté dans `docs/i18n/RELECTURE.md` ; règle à choisir (glossaire : « statics » reste
  tel quel dans les libellés courts).
- **Couleur de OFF** : état « Statics OFF » et compteur « 3 OFF » en gris, mais point rouge devant « Tout OFF » et
  puce de version GSX inactive en rouge. Inchangé depuis le 2026-11-25, à confirmer par Fabian.
- **Ligne « À vérifier »** : l'interrupteur grisé affiche bien l'info-bulle de l'état (avec la note orange), mais
  pas l'action « ouvrir le dossier » de l'icône voisine. Idée « À trier » existante, inchangée.
- **Arabe** : « ↶ » d'Annuler non inversé ; dans le menu Outils, les raccourcis (F5, Ctrl+Z) sont décalés vers le
  milieu plutôt que collés au bord gauche (rendu Qt Fusion en RTL, à revoir sous Windows).
- **Arabe, fenêtre Signaler** : le libellé « Message affiché par SGM (s'il y en a un) » passe sur deux lignes et la
  parenthèse se retrouve en début de 2e ligne (`ar-signaler.png`) — lisible, détail de coupure bidirectionnelle.
- **« Pas de statics » + « Aucun fichier statics dans la scène »** : répète la même information (inchangé).

## Ce qui est réglé ou vérifié depuis le 2026-11-25
- Libellé d'Annuler traduit : OK dans les captures.
- Aucune autre correction d'interface n'a été livrée depuis (seul commit : lien de dons Ko-fi). Les idées du
  2026-11-25 restent dans « À trier » et n'ont pas été placées dans « Prêt ».

## Contrôles sans problème
- Fenêtre principale : aucun texte coupé dans les 6 langues à 1280, ni en fr / de / es à 1024 (« Tout OFF / ON »
  passe en « OFF / ON »).
- Arabe : miroir correct (menus, colonnes, défilement, bouton de fermeture du bandeau), noms de fichiers
  `.bgl ↔ .bgl.off` dans le bon ordre (agrandissement vérifié), sous-menu « Profils de statics » avec flèche à
  gauche dans le menu Outils.
- Couleurs d'état : vert = ON, orange = À vérifier (pastille, note, compteur), bleu = GSX (« Copier dans GSX »,
  compteur GSX, bandeau d'information).
- Boutons de la barre d'outils : largeur adaptée à chaque langue, rien ne casse la ligne.
- Fenêtre Signaler (fr, de, ar) : rien de coupé, explication « rien n'est envoyé avant ton clic » visible.
- `bash tests/run_tests.sh` : vert (177 tests, 5 ignorés) avec les corrections espagnoles.

## Parcours d'un nouvel utilisateur (hésitations)
1. **Premier lancement** : bandeau « Première analyse : 7 scènes… » clair. Le badge « MSFS 2024 » ne dit toujours
   pas où changer de simulateur (Paramètres › Simulateur) — léger.
2. **Comprendre l'état** : ON vert / OFF gris / À vérifier orange lisibles. La 2e ligne (« Renommage .bgl ↔ .bgl.off »)
   est technique mais discrète.
3. **Basculer** : interrupteur évident, retour dans la barre d'état. Ligne « À vérifier » : P5.
4. **Filtrer** (nouveau dans le parcours) : choisir « Installé à la main » dans la liste GSX donne une liste vide
   **et** une valeur coupée dans la liste : l'utilisateur ne relit pas clairement quel filtre est actif (P1). Le
   lien vert « Réinitialiser les filtres » en haut à droite aide.
5. **Installer un profil GSX** : bouton « Installer un profil GSX… » (archive) et « Copier dans GSX » (dans la ligne),
   bien distingués par les info-bulles. Versions FULL / LITE : « 2 versions disponibles · aucune installée » + info-bulle
   « Cliquer pour installer cette version » — clair.
6. **Restaurer** : P3 (clic droit seulement, ou Outils › Tout restaurer à l'origine…).
7. **Signaler un problème** : Aide › Signaler un problème, trouvé sans hésitation ; fenêtre claire.

## Corrections faites dans cette revue
Aucune dans le code. Les corrections sûres possibles touchent toutes la disposition (P1) ou un sujet non « Prêt »
(P3, P4) : notées dans `docs/ROADMAP.md`, section « À trier ».

Avis : **Interface OK pour les textes du traducteur (es)** ; un défaut visible dans presque toutes les langues (P1, valeur de filtre
coupée) et l'arabe P2 toujours ouvert, proposés à Fabian.
