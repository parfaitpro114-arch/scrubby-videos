# Fiche récap : vidéos de recettes avec Scrubby

À redonner à Claude au début de chaque nouvelle session.

## Le personnage
- **Scrubby** : éponge de cuisine orange, cheveux en grattoir vert, toque blanche, gants blancs, tablier blanc avec une poche, baskets rouges, une dent en or. Personnage original.
- Image de référence (fond blanc) : `images/scrubby_reference.webp`. Version détourée : `images/scrubby_reference_detoure.png`.
- Poses disponibles : coucou (référence) et clin d'œil (`images/scrubby_clin_oeil_detoure.png`).
- Nouvelles poses : Fish Audio, modèle `nano-banana-2-1` (édition avec l'image de référence), 450 crédits la pose.
  - Bien préciser « same 3D render, realistic porous sponge texture, NOT a flat 2D drawing », sinon certaines sortent en dessin 2D.
  - **Fond BLEU uni (#0000FF)**, puis `outils/detour_bleu.py` : détourage parfait. Le fond blanc abîme la toque et les gants blancs (images 3D sans contour noir). Jamais de fond vert (cheveux verts).
  - Toujours vérifier le résultat : une fois, l'IA a dessiné un autre personnage.
- **Bibliothèque de poses 3D détourées : `images/poses/`** (choque, chuchote, colere, coucou, evier, fatigue, fouette, mange, mefiant, muscles, pleure, pointe, pouce, rit, verse). Les anciennes `scrubby_reference` et `clin_oeil` sont d'un style différent : ne plus les mélanger aux nouvelles.
- Poses utiles à demander : choqué, bras croisés et méfiant, en train de pétrir l'air énervé, en train de rouler un croissant, allongé dans un évier, en train de croquer un plat.

## La voix
- Fish Audio, voix « Bob l'éponge » française n°1 : id `5115ccff573e487d92d5aba8866c9606`. Alternative : la n°3, `40e8d6baa4744ca7849cd7b1db674a83`.
- Avec l'abonnement Plus : passer par le **connecteur Fish Audio** (`text_to_speech`, modèle `s2.1-pro`), qui utilise les crédits de l'abonnement (environ 1 crédit par caractère). L'API directe (curl) a un porte-monnaie séparé, vide : elle n'accepte que `model: s2.1-pro-free`.
  - Le modèle `drama-3` joue trop lentement (98 s au lieu de 73 s) : à éviter pour ces vidéos.
  - Si un mot est raté (ex. « voilààà » bafouillé), régénérer **seulement la phrase** et la recoller.
- Modèle gratuit (API) : en-tête `model: s2.1-pro-free`. Les indications d'émotion entre crochets sont jouées, pas lues : `[excited]`, `[laughs]`, `[sighs]`, `[whispers]`, `[shocked]`, `[angry]`, `[suspicious]`, `[proud]`.
- **Pour une voix naturelle, pas « IA »** :
  - Écrire le script **comme on parle** : « nan mais attends », « bon », « hein », « bah », « allez ».
  - Étirer certaines voyelles : « grossiiir », « voilààà ». Mettre des « … » pour les pauses.
  - Une émotion différente presque à chaque phrase.
  - **Ne pas accélérer la voix** et **ne pas couper les respirations** : c'est ce qui la rend robotique. Raccourcir plutôt le script (environ 170 mots pour 1 minute).
- Exemple de script à l'oral : `scripts/script_croissants_v3_oral.txt` (écrit, jamais généré).

## Le style du script (consignes de l'utilisateur, 4 déc. 2026)
- **La recette d'abord.** Les gens regardent pour la recette : la suivre étape par étape, clairement (« on verse la farine, attention à ne pas… »). Quantités, temps, températures exacts.
- **Une seule grosse blague, au début** : une accroche débile qui compare avec un truc sans rapport. Exemples : « Je comprends pas les gens qui paient GTA 6 alors que tu peux faire ça… », « Je comprends pas qu'il y ait des gens payés 6 000 euros de l'heure pour faire ces pâtes, alors que c'est super facile ».
- **Ensuite, seulement des mini-blagues de 2 ou 3 mots collées aux ingrédients** : « du sucre sucré », « du fromage râpé râpé », « des œufs de poule ou de dinosaure ». Pas d'explication.
- **Pas de blagues longues** qui coupent la recette (à éviter : « tu tapes comme sur la tête de ton petit frère », « sieste au fond de l'évier »…).
- Durée : **1 minute ou un peu plus**. Les silences ne sont pas un problème : on peut laisser respirer la recette.
- Garder les appels à l'action : « enregistre la vidéo » au milieu, « partage, enregistre, abonne-toi » à la fin.
- Écrire comme on parle (« bon », « hein », « allez ») pour une voix naturelle.

## Le montage (script : `outils/montage_v2.py`)
- Format 1080 × 1920, 30 images/s, durée cible de 1 min à 1 min 08.
- Les images de cuisine sont coupées sur chaque phrase (ralenties ou accélérées pour coller à la voix). **Couper** les textes incrustés et le visage du créateur d'origine.
- **Miroir** (consigne de l'utilisateur, avec l'accord du créateur) : retourner horizontalement certains plans et en laisser d'autres à l'endroit, en alternance, sans casser la lecture. Ne jamais retourner un plan où un texte serait lu à l'envers, ni deux plans qui s'enchaînent sur le même geste (sinon le mouvement « saute »). Avec ffmpeg : ajouter `hflip` aux plans choisis. Si un emballage ou un texte est dans le décor (ex. boîtes en haut de l'image), zoomer à 1,55 calé en bas sur les plans retournés pour le sortir du cadre (voir `projet2/fond.py`).
- Scrubby en bas de l'écran, environ 1/3 de la hauteur, pieds légèrement sous le bord. Il **change de côté à chaque phrase** et entre en glissant (0,2 s) avec un petit rebond. Il « respire » légèrement.
- Petits dessins sur les blagues : !!, ?, #!, Zzz, fumée, cœurs.
- Sous-titres mot par mot, au centre, en majuscules blanches avec un contour noir. Les mots-chocs en jaune.
- Effets sonores au mot près, grâce à la transcription ElevenLabs : bloop à l'apparition, ka-ching sur un prix, whoosh à chaque changement de pose, clic sur « enregistre » et « abonne-toi », suspense sur les gags, choc sur une chute, montée puis boom sur le résultat final.
- Détourage du fond blanc : `outils/detour.py` (usage : `python3 outils/detour.py image.png sortie.png 90`) (remplissage depuis les bords).
- Pas de musique : l'ajouter dans TikTok au moment de publier.

## Les outils et leurs limites
- **ElevenLabs** (forfait gratuit) : transcription et minutage des mots. Seules les voix de base sont utilisables.
- **Fish Audio** :
  - Voix gratuites via l'API (clé enregistrée dans l'environnement).
  - Images via le connecteur : **3 images par jour maximum** sur le forfait gratuit, environ 450 crédits par pose avec nano-banana-2-1.
  - Solde restant : environ 7 250 crédits.
- Le site `platform.r2.fish.audio` est autorisé, pour télécharger les images générées.

## Pour publier
- Utiliser **ses propres images filmées** et des **effets sonores libres de droits** (Pixabay). Les images de cuisine et les effets du test viennent d'autres créateurs.
- Pas de personnages existants (Bart, Titi, Bob l'éponge…) : c'est un risque de suppression ou de démonétisation.

## Fichiers de référence
- **Vidéo 2 (fondant Kinder Bueno)** : `projet2/` (`fond.py` = plans + miroir, `montage.py` = Scrubby, sous-titres, effets ; vidéo `projet2/video_fondant_kinder.mp4`).
- Vidéo test v2 : `croissants/video_croissants_v2.mp4`.
- Effets sonores découpés : `sfx/decoupes/`.
- Whoosh de synthèse : `sfx/`.
