# Cas réels de profils GSX

Noms de profils et d'archives observés, et comportement de SGM. Tenu à jour par l'agent `chercheur-gsx`.

_(à remplir)_

## Passe du 2026-12-01

Titres vus en tête de la catégorie flightsim.to « GSX Pro » le 2026-12-01 (noms réels, contenu de test factice) :

| Titre (extrait) | Particularité | Attendu de SGM |
|---|---|---|
| « GSX Pro Profile for SamScene3D ZSHC - Hangzhou Xiaoshan » | OACI en milieu de titre, après le nom de l'éditeur | OACI ZSHC |
| « LTAJ Oguzeli GSX Profile » | OACI en début de titre | OACI LTAJ |
| « KVSceneries Ahmedabad (VAAH)-GSX Profile » | « KVSceneries » est un mot de 4+ lettres commençant par K : ne doit pas être pris pour un OACI ; VAAH entre parenthèses collé au tiret | OACI VAAH (vérifier `ICAO_STOP`/mots de 4 majuscules) |
| « RKJJ Gwangju Airport (YSG 3DMESH) - GSX Profile » | « 3DMESH » et « YSG » entre parenthèses, déjà vu pour RKPU | OACI RKJJ |
| « prakshepak VOGO-GSX Pro Profile » | OACI VOGO collé au tiret et à « GSX » | OACI VOGO |

Cas limite pour le `testeur` : titre « VOGO-GSX Pro Profile » (tiret entre l'OACI et GSX) et « Ahmedabad (VAAH)-GSX Profile ».
Comportement déduit de la lecture de `detect_icao`, non essayé dans MSFS.
