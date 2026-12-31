# Calendrier des cartes (repris le 05/12/2026 après les oublis du 20/11 au 04/12)
Règle (Anthony, 05/12) : ne plus rien laisser passer.
DEPUIS LE 17/12 : programmation AUTONOME sans validation (voir consignes.md « PROGRAMMATION AUTONOME ») par la tâche planifiée du samedi « Préparation semaine – Cap sur la Bretagne ». Tenir ce calendrier à jour (✅ = programmée).

## Mardi 16h — Nés en Bretagne (1 par semaine)
- 17/11 n°1 musique ✅
- 08/12 n°2 sport ✅ programmée
- 22/12 n°3 mer ✅ programmée (décalée du 15/12)
- 29/12 n°4 lettres (écrivains, poètes, conteurs) ✅ programmée
- 05/01 n°5 histoire
- 12/01 n°6 cinéma & télé · 19/01 n°7 cuisine & chefs · 26/01 n°8 sciences & inventeurs · puis V2 musique, V2 sport (noms cités en commentaires, vérifiés) le vendredi

## Jeudi 16h — cartes thématiques (versions successives V2, V3…)
- 26/11 spécialités ✅
- 10/12 festivals ✅ programmée
- 24/12 coiffes ✅ programmée (décalée du 17/12)
- 31/12 records (voir idees/carte-records.md) ✅ programmée
- 07/01 V2 spécialités (avec les commentaires) ; puis V2 festivals, V2 coiffes, nouvelles cartes (légendes, îles, phares, châteaux)
- V2 spécialités (avec les commentaires) à placer en janvier

## Vendredi 16h — La Bretagne vue par vous (mise à jour hebdo)
- 11/12 relance « quel est votre coin de paradis ? » ✅ programmée (aucun nouveau lieu depuis le 12/11)
- 18/12 : 149 lieux (+24) ✅ programmée
- 01/01/2027 : 158 lieux (+9) ✅ programmée (premier vendredi du mois ; site du Bilio à Fégréac écarté, non vérifié)
- Prochaine : vendredi 05/02/2027 (premier vendredi de février), avec les commentaires du post du 01/01

## Lundi et mercredi 16h — (duels ARRÊTÉS le 17/12 par Anthony : ils ne marchent pas)
- Formats validés par Anthony le 17/12 : LUNDI « Tu sais que tu viens de Bretagne quand… » (bretagne/liste.py, rubrique « 100 % BRETON », V1 puis V2 avec les meilleures réponses des commentaires, sans nom d'abonné) ; MERCREDI « Avant / Maintenant » (une carte postale ancienne du DOMAINE PUBLIC d'un lieu très connu, + une photo actuelle du même lieu à licence vérifiée CC0/CC BY/CC BY-SA, en une seule image montée haut « VERS 1900 » / bas « AUJOURD'HUI » ; question « Vous l'avez connu comment ? » ; crédits des deux photos). En janvier : « Les mots qu'on ne dit qu'en Bretagne » (expressions vérifiées sur 2 sources). Garder le format qui marche le mieux.
- 21/12 « Tu sais que tu viens de Bretagne quand… » V1 ✅ programmée
- 23/12 « Avant / Maintenant » n°1 Grand'Porte de Saint-Malo ✅ programmée (bretagne/avant_maintenant.py ; CP 1910 domaine public + photo Dennis G. Jarvis CC BY-SA 2.0)
- 30/12 « Les mots qu'on ne dit qu'en Bretagne » n°1 ✅ programmée (« à dreuz » et « en distribil » écartés, 1 seule source) ; « Avant / Maintenant » n°2 le 06/01
- 28/12 « Tu sais que tu viens de Bretagne quand… » V2 (avec les réponses du 21/12) ✅ programmée

## Contrôle qualité obligatoire avant toute carte (Anthony, 12/12)
- Limites des départements : uniquement le fond EXACT (departements.geojson) — plus jamais l'affiche ChatGPT, dont les contours sont faux.
- Vérifier aussi : bandeau/compteur à jour (pas de « +32 » recyclé), chaque lieu dans le bon département, orthographe.
- Affiche « vue par vous » : bretagne/carte_vue_par_vous/affiche_exacte.py lieux_coords.csv sortie.png


## Décisions d'Anthony du 21/12/2026
- VENDREDI 16h = V2 d'une carte qui a cartonné (V2 festivals le 25/12 ✅). Ordre des suivantes : V2 spécialités, V2 Nés musique, V2 marques/coiffes selon les commentaires (export chiffré des commentaires de la V1, ajouts vérifiés 2 sources, contour doré = « ajouté grâce à vous »).
- « La Bretagne vue par vous » : UNE FOIS PAR MOIS seulement, le PREMIER vendredi du mois (prochaine : vendredi 01/01/2027 → la décaler au vendredi 08/01 si le 01/01 paraît mal choisi ; ce jour-là pas de V2).
- Jeu de la carte : lundi, mercredi, vendredi seulement (workflow modifié).
- MERCREDI 30/12 : « Les mots qu'on ne dit qu'en Bretagne » n°1 (bretagne/liste.py, rubrique « 100 % BRETON »). Mots cités le plus par les abonnés sous le post du 15/12 (71 commentaires) : Ma Doué (beniget), Yec'hed mat, Kenavo, Trugarez, Diwall, À dreuz, En distribil, Louzou, War-raok, Demat. Traduction/sens de chaque mot vérifié sur 2 sources (dictionnaire breton en ligne, Office public de la langue bretonne, « Les Bretonnismes » d'Hervé Lossec…). Pas de juron ni de mot grossier. Question : « Lequel vous dites encore ? Et celui qu'on a oublié ? ».
- Ensuite, alterner les mercredis : Avant / Maintenant ↔ Les mots (V2 avec les commentaires).
