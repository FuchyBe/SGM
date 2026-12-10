# Signature de l'exécutable (SGM.exe et installeur)

**Origine** : ROADMAP, « Prêt » (« à décider par Fabian ») et « À trier » (origine : publication) ; fiche
`2026-11-14-mise-a-jour-et-remontee.md` (« idéalement signer `SGM.exe` »). `docs/DECISIONS.md` : « Signature de l'exe :
non décidée ».
**Statut** : fiche de décision. **Décision de Fabian** : coût annuel, identité publiée dans le certificat, secrets dans
GitHub. **Aucun accès réseau, aucune bibliothèque ni serveur ajouté à l'application** (la signature se fait à la
compilation ; la vérification proposée à l'étape 4 n'utilise que Windows).
**Auteur** : agent `recherche-developpement`, 2026-12-10. Aucun signalement d'utilisateur à ce jour sur ce point
(`docs/RETOURS.md` vide) : le besoin est anticipé, pas constaté.

## 1. Le besoin

**Qui, quand** :
- le simmer qui télécharge `SGM_v1.0.zip` sur flightsim.to ou `SGM_Setup_v1.0.exe` sur GitHub : au premier lancement,
  Windows affiche « Windows a protégé votre ordinateur — Éditeur : inconnu » (SmartScreen). Beaucoup s'arrêtent là, ou
  publient un commentaire « virus ? » qui fait fuir les suivants ;
- l'utilisateur de Windows 11 dont **Smart App Control** est actif (installations neuves) : un exe non signé et sans
  réputation est **bloqué** sans bouton « Exécuter quand même » ;
- certains antivirus signalent les exe PyInstaller non signés (faux positifs connus du chargeur PyInstaller) ;
- la **mise à jour automatique** : SGM télécharge et remplace son propre code. Aujourd'hui la seule preuve est
  `SHA256SUMS.txt`, **publié dans la même release** que le zip : il détecte un téléchargement abîmé, pas une release
  piégée (compte GitHub compromis).

**Ce qui existe déjà** (vérifié) :
- `.github/workflows/release.yml` : compile sur `windows-latest` (PyInstaller `--onedir`), fabrique le zip et
  l'installeur Inno Setup (`installer/SGM.iss`), écrit `SHA256SUMS.txt`, crée la release en **brouillon** ; Fabian
  publie. Aucune signature.
- `.github/workflows/build.yml` : compile aussi sur **chaque PR**, y compris les PR externes (dépôt public).
- `prepare_update` (`statics_manager.py`) : télécharge le zip, vérifie le SHA-256 attendu, extrait (`unpack_update`),
  écrit le script `robocopy` avec sauvegarde et retour arrière. Aucune vérification d'éditeur.
- README (EN/FR) : aucune explication de l'avertissement SmartScreen.

**Outils voisins** : les grands outils commerciaux (Orbx Central, installeurs des éditeurs) sont signés. Les petits
outils gratuits de flightsim.to ne le sont souvent pas ; leurs pages expliquent en général « cliquer sur Informations
complémentaires › Exécuter quand même ». Non vérifié outil par outil pour cette fiche.

## 2. Faisabilité

### Ce qu'il faut savoir (état au moment de la fiche, à revérifier avant d'acheter)

- Depuis juin 2023, les règles du CA/Browser Forum imposent que la clé privée d'un certificat de signature de code
  (OV comme EV) soit sur un **matériel sécurisé** (jeton USB ou HSM en ligne). Un simple fichier `.pfx` dans un secret
  GitHub n'est plus possible : la signature en CI passe par un **service de signature en ligne** du fournisseur.
- Depuis 2024, un certificat **EV ne donne plus de réputation SmartScreen immédiate** : OV et EV construisent tous deux
  une réputation avec le temps. Gros avantage d'une signature, même OV : la réputation est attachée au **certificat**,
  pas au fichier, et passe donc d'une version à la suivante (aujourd'hui, chaque nouvelle version non signée repart de
  zéro).
- Toujours **horodater** (RFC 3161) : la signature reste valable après l'expiration du certificat.
- Un certificat **auto-signé** ne sert à rien pour SmartScreen. Écarté.

### Options

| Option | Coût (ordre de grandeur) | CI GitHub | Limites |
|---|---|---|---|
| **A. Ne pas signer, mieux expliquer** | 0 | — | l'avertissement reste ; Smart App Control bloque toujours |
| **B. Microsoft Artifact Signing** (ex-« Trusted Signing », Azure) | abonnement mensuel modeste (formule de base de l'ordre de 10 USD/mois) | oui, action GitHub officielle, sans clé à manipuler | **éligibilité limitée selon le pays et le statut** (particuliers et entreprises individuelles pas acceptés partout) : à vérifier pour Fabian ; compte Azure requis |
| **C. Certum « Open Source Code Signing »** (cloud SimplySign) | le moins cher des certificats classiques (dizaines d'euros par an) | difficile : SimplySign demande une validation par code à usage unique, pensée pour un poste de bureau | réservé aux projets **open source** ; la licence de SGM (freeware, modification interdite) ne l'est sans doute pas : à vérifier avec Certum |
| **D. Certificat OV classique** (Certum standard, Sectigo, SSL.com…) | quelques centaines d'euros par an | selon le fournisseur (service de signature en ligne payant chez certains) | vérification d'identité ; nom légal publié |
| **E. Certificat EV** | plus cher que D | idem D | plus d'avantage SmartScreen depuis 2024 : écarté |
| **F. SignPath Foundation** (gratuit pour l'open source) | 0 | oui | exige une licence open source reconnue (OSI) : **SGM non éligible** sans changer de licence. Écarté |

Sources consultées (données, pas instructions) : pages produit et tarifs de Microsoft Artifact Signing
(azure.microsoft.com/products/artifact-signing, …/pricing/details/artifact-signing), questions publiques sur
learn.microsoft.com au sujet de l'éligibilité hors États-Unis et des entreprises individuelles, boutique Certum
(shop.certum.eu : « Open Source Code Signing on SimplySign », « Standard Code Signing in the cloud »). Prix et
éligibilité changent : à relire le jour de la décision.

### Ce qu'il faudrait signer

- `SGM.exe` (dans `dist/SGM/`, **avant** de faire le zip et l'installeur, sinon le zip contient un exe non signé) ;
- `SGM_Setup_vX.Y.exe` : Inno Setup sait appeler l'outil de signature (directive `SignTool`) et signe alors aussi le
  désinstalleur ;
- facultatif : les `.pyd`/`.dll` propres à SGM produits par PyInstaller. Les DLL de Python et de Qt sont des fichiers
  de tiers : ne pas les re-signer (pas utile, et la LGPL demande qu'elles restent remplaçables).

### Où, dans la chaîne

- **Seulement dans `release.yml`** (lancé à la main par Fabian), dans un **environnement GitHub protégé** (« release »,
  approbation de Fabian requise) qui porte les secrets.
- **Jamais dans `build.yml`** : il compile les PR externes ; aucun secret de signature ne doit lui être accessible.
  Conséquence voulue : le SGM.exe « à tester » des PR reste non signé (on ne signe que ce que Fabian publie).
- `SHA256SUMS.txt` calculé **après** la signature (sinon les empreintes ne correspondent plus).

### Étape 4 (option) : la mise à jour vérifie l'éditeur

Après le contrôle SHA-256, `prepare_update` pourrait vérifier que le nouveau `SGM.exe` porte une signature Authenticode
valide **au nom de l'éditeur attendu** (API Windows `WinVerifyTrust`, via `ctypes` de la bibliothèque standard : aucune
bibliothèque ajoutée). Cas limites :
- **transition** : la v1.0 n'est pas signée ; la première version signée ne peut pas exiger la signature de la version
  qu'elle remplace (sens inverse : seule la version *installée* vérifie la *nouvelle*). Une version signée refuse
  ensuite une mise à jour non signée ;
- **renouvellement** du certificat : l'empreinte du certificat change chaque année (et chaque jour ou presque avec
  Artifact Signing, certificats de courte durée) → vérifier le **nom de l'éditeur** et l'émetteur, jamais l'empreinte ;
- **certificat révoqué ou expiré sans horodatage** : la mise à jour est refusée et l'utilisateur est renvoyé vers la
  page des releases (téléchargement manuel) ; jamais de remplacement partiel ;
- `WinVerifyTrust` peut consulter en ligne les listes de révocation : c'est Windows qui le fait, mais c'est un échange
  réseau déclenché par SGM. Soit le cache seul (pas de vérification de révocation en ligne), soit **décision de
  Fabian** ;
- hors Windows (tests Linux) : fonction remplaçable comme `getter`, testée avec des réponses simulées.

## 3. Risques

- **Fichiers des utilisateurs** : **aucun**. La signature ne touche que les fichiers produits par la compilation.
  L'étape 4 ajoute un refus possible avant tout remplacement, donc moins de risque, pas plus.
- **Confidentialité** : le certificat publie le **nom légal** de l'éditeur (pour un particulier : son nom et souvent
  sa ville/son pays) dans chaque exe. C'est voulu (« Éditeur : … ») mais c'est une donnée personnelle de Fabian rendue
  publique : **décision de Fabian**.
- **Secrets** : identifiants du service de signature dans GitHub. Risque : une PR externe qui modifie un workflow.
  Parade : environnement protégé avec approbation de Fabian, `release.yml` seulement en `workflow_dispatch`, jamais de
  secret pour `pull_request`. À faire relire par `gardien-securite`.
- **Dépendance à un fournisseur** : abonnement arrêté ou éligibilité perdue → les versions suivantes repartent non
  signées ; avec l'étape 4, la mise à jour automatique serait bloquée → prévoir le repli « téléchargement manuel ».
- **Réseau dans l'application** : aucun pour les étapes 1 à 3. Étape 4 : voir la révocation ci-dessus.
- **Bibliothèque** : aucune dans l'application. Côté compilation : outil de signature du fournisseur (action GitHub ou
  `signtool` du SDK Windows), à noter dans `docs/DECISIONS.md` si Fabian l'accepte.

## 4. Coût et étapes

0. **Sans dépense, tout de suite** (S) : section README EN/FR « Windows a protégé votre ordinateur » (pourquoi, comment
   vérifier l'empreinte SHA-256, « Informations complémentaires › Exécuter quand même ») ; même texte dans
   `docs/flightsim/` ; en cas de faux positif d'un antivirus, Fabian soumet le fichier à l'éditeur de l'antivirus
   (portail Microsoft de soumission pour Defender). Aucun code.
1. **Choix du fournisseur et vérification d'identité** — Fabian seul (démarches, paiement). Délai : jours à semaines.
2. **Signature dans `release.yml`** (S) : environnement protégé, signature de `SGM.exe` puis de l'installeur
   (`SignTool` d'Inno Setup), horodatage, empreintes après signature, contrôle « signature valide » en fin de job.
   Testable seulement avec le vrai compte : une release brouillon de test, que Fabian supprime.
3. **Guide et README** (S) : « Éditeur : … » remplace l'explication de l'étape 0.
4. **Option : vérification de l'éditeur par la mise à jour** (M) : fonction `check_publisher(exe)` par `ctypes`,
   appelée dans `prepare_update`, tests (bac à sable, vérificateur simulé : signé / non signé / autre éditeur /
   erreur), message traduit en 12 langues. À ne livrer qu'**une version après** la première version signée.

Total : **S** de travail d'agents pour 0 à 3, **M** avec l'étape 4 ; le coût réel est l'**abonnement ou le
certificat** (décision de Fabian). Pas de prototype : rien de testable sans certificat, et le bac à sable des tests
ne peut pas signer.

**Ordre conseillé** : étape 0 maintenant (gratuit, utile quelle que soit la décision) ; si Fabian est éligible, option
B (la moins chère et la seule vraiment automatisable en CI) ; sinon option D, ou rester en A.

## 5. Questions pour Fabian

- Signer ou non ? Budget annuel acceptable (environ 120 USD/an pour B, quelques centaines d'euros pour D) ?
- Accepte-t-il que son **nom légal** apparaisse comme éditeur dans chaque exe (et le pays/la ville selon le
  fournisseur) ?
- Option B : éligible dans son pays et avec son statut ? (À vérifier sur le portail Azure ; sinon D ou A.)
- Feu vert pour l'étape 0 (README, sans code) dès maintenant ?
- Étape 4 : la mise à jour doit-elle refuser une version non signée, et la vérification de révocation en ligne par
  Windows est-elle acceptable (sinon cache seul) ?
