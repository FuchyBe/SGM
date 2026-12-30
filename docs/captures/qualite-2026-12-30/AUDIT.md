# Audit de l'interface — revue qualité du 2026-12-30

Agent : designer-interface. Branche `qualite/2026-12-30`, `i18n.py` avec les 11 corrections espagnoles du
traducteur. Captures faites avec `scripts/capture_ui.py` (scènes de démonstration).

## Captures

| Fichier | Langue | Taille | Contenu |
|---|---|---|---|
| `en.png`, `fr.png`, `de.png`, `ar.png`, `ja.png`, `es.png` | 6 langues | 1280 × 900 | fenêtre principale |
| `fr-1024.png`, `de-1024.png` | fr, de | 1024 × 700 | fenêtre étroite (en-tête compact) |
| `es-a-verifier.png`, `es-a-verifier-1024.png`, `es-a-verifier-800.png` | es | 1280 / 1024 / 800 (largeur mini) | filtre Statics « Por revisar » actif (lien « Restablecer filtros » visible), scène de démonstration OXXX « aucune version active » ajoutée seulement pour la capture (variante du script, non commitée) |
| `en-a-verifier-800.png` | en | 800 × 600 | même vue en anglais, pour comparer à la largeur minimale |

## Questions du traducteur (es)

| Texte | Résultat |
|---|---|
| `note_pair_none` « (sin aeropuerto) » → « (sin aeropuerto cargado) » | **Appliqué.** Tient sans coupure à 1280 et 1024 (`es-a-verifier*.png`). À 800 (largeur minimale de la fenêtre) la note est raccourcie par « … » ; l'anglais l'est aussi à cette largeur, et le texte complet reste dans l'info-bulle de la colonne Statics. |
| `btn_reset_filters` « Borrar filtros » → « Restablecer filtros » | **Appliqué.** Lien sans largeur fixe, tient à 1280, 1024 et 800 ; la barre de recherche rétrécit un peu, rien ne passe à la ligne. |

## Problèmes, par priorité

### P1 — Arabe : la flèche du bouton « Profils de statics » n'est toujours pas dessinée (toujours présent)
- `ar.png` : place réservée à gauche du texte, aucune flèche. Idée déjà dans « À trier » (2026-11-25). Inchangé.

### P2 — Scène « aucune version active » : « Mixed » + interrupteur sur OFF (nouveau)
- `es-a-verifier.png`, ligne OXXX (même chose en anglais, `en-a-verifier-800.png`) : l'état dit « Mixto » /
  « Mixed », couleur orange, l'interrupteur est actif et dessiné sur OFF. Trois messages contradictoires : « mixte »
  fait penser à une partie ON et une partie OFF, l'interrupteur à OFF, la note à « rien n'est chargé ».
- Le compteur dit « 2 por revisar » et le filtre « Por revisar » montre cette ligne : le mot « To check » serait
  cohérent. Changement d'affichage → idée « À trier » (décision de Fabian).

### P3 — « Restaurer l'état d'origine » toujours caché dans le clic droit (toujours présent)
- `tip_dblclick` dit encore seulement « Double-click: open folder ». Le menu Outils n'a que « Restaurer tout ».
  Idée déjà dans « À trier ».

### P4 — Filtre actif et lien « Réinitialiser les filtres » en vert (toujours présent)
- `es-a-verifier.png` : liste « Por revisar » encadrée en vert, lien « Restablecer filtros » vert, alors que le
  vert veut dire ON. Idée déjà dans « À trier ».

### P5 — Interrupteur grisé d'une scène « À vérifier » sans explication (toujours présent)
- Ligne EBCI : l'info-bulle de l'interrupteur est celle de la colonne (liste des fichiers), pas `tip_manual`.
  Idée déjà dans « À trier ».

### P6 — Mineurs
- **Espagnol : « estáticos » / « statics » mélangés** (`es.png`) : colonne « ESTÁTICOS », filtre « Sin
  estáticos », mais « Statics ON / OFF » et « Perfiles de statics ». Même chose en ja (`静的機` / « statics
  プロファイル »), zh, ar, ru. Question de glossaire → idée « À trier ».
- **Arabe** : flèche « ↶ » d'Annuler non inversée — toujours présent, détail.
- **Clés mortes** `f_all`, `f_on`… et `FILTER_KEYS` toujours là — idée déjà dans « À trier ».
- **Japonais 1280 × 900** : lignes plus hautes, la dernière passe sous le défilement — normal.

## Contrôles sans problème
- Aucun texte coupé en en, fr, de, ar, ja, es à 1280, ni en fr / de à 1024 (« Tout OFF / Tout ON » passe en
  « OFF / ON »). Les nouveaux textes espagnols du traducteur (« Sin estáticos », « Renombrado .bgl ↔ .off »)
  tiennent dans la colonne.
- Arabe : miroir correct (menus, colonnes, défilement), points de suspension de « تثبيت ملف تعريف GSX… » du bon
  côté, noms de fichiers `.bgl ↔ .bgl.off` dans le bon ordre, compteurs lisibles.
- Couleurs : vert = ON, orange = à vérifier (état, note, compteur), bleu = GSX (« Copier dans GSX », compteur,
  bandeau d'information), gris = OFF / pas de statics. Contraste correct sur fond sombre.
- Boutons de la barre d'outils : largeur suivant la langue, ligne jamais cassée.

## Parcours d'un nouvel utilisateur (hésitations)
1. **Premier lancement** : bandeau « Première analyse : 7 scènes… » clair et fermable. Le badge « MSFS 2024 » ne
   dit pas où changer de simulateur (info-bulle « change-le dans Paramètres ») — léger.
2. **Comprendre l'état** : ON vert / OFF gris / À vérifier orange lisibles. Cas « aucune version active » : voir P2.
   La 2e ligne (méthode `.bgl ↔ .bgl.off`) reste technique mais discrète.
3. **Basculer** : interrupteur évident, Annuler (Ctrl+Z) à côté. Scène « À vérifier » : voir P5.
4. **Installer un profil GSX** : « Installer un profil GSX… » (archive) et « Copier dans GSX » (ligne) distingués
   par les info-bulles ; « flightsim.to ↗ » annonce bien une page web.
5. **Restaurer** : voir P3.
6. **Signaler un problème** : Aide › Signaler un problème, trouvé sans hésitation.

Avis : **Interface OK** pour les textes du traducteur (deux textes es appliqués après vérification) ; un nouveau
point d'ergonomie (P2) et les points déjà connus proposés à Fabian.
