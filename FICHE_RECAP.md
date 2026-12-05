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
- **Modèle à suivre : `sources/reference_voix_douce.mp4`** (vidéo de référence envoyée par l'utilisateur, transcription dans `sources/reference_voix_douce_stt.json`).
  - Voix **douce, calme, pince-sans-rire**, qui déroule sans s'arrêter : environ **260 mots par minute**, pauses de 0,02 à 0,1 s entre les phrases. Elle ne joue pas la comédie : ce sont les mots qui sont drôles, pas le ton.
  - **Le texte compte pour la génération** : chaque virgule, chaque point et chaque retour à la ligne change la voix. Il faut donc écrire des phrases propres et bien ponctuées :
    - une phrase = une étape, terminée par un point ;
    - des virgules seulement là où l'on respire ;
    - pas de « … », pas de « hein », « bah » ni « nan mais », pas de voyelles étirées ;
    - pas (ou très peu) de balises d'émotion entre crochets ;
    - pas de lignes vides.
  - Ne PAS accélérer la voix après coup : c'est le script, assez dense, qui donne le rythme.
- (Ancienne méthode « oral avec … et [émotions] » : abandonnée, elle donnait une voix lente et forcée.)

## Le style du script (consignes de l'utilisateur + vidéo de référence)
- **La recette d'abord**, étape par étape, dans l'ordre exact des images. Les gens regardent pour la recette.
- **L'accroche** : une phrase absurde au début, puis on enchaîne direct sur la recette. Formules possibles :
  - « Je comprends pas les gens qui paient [truc sans rapport : GTA 6…] alors que… » ;
  - « payés 6 000 euros de l'heure pour faire ça, alors que c'est facile » ;
  - une fausse histoire courte (« J'ai bossé 60 ans chez [chaîne] et ils m'ont viré, alors pour me venger je balance leur recette… »).
- **Les blagues sont DANS la phrase de la recette**, dites sur le même ton calme, sans pause et sans explication :
  - un faux détail absurde : « un œuf pondu par ton oncle éloigné », « le four de l'esthéticien du banquier de ton dentiste » ;
  - un mot qui se répète : « sucre sucré », « sel salé » ;
  - une fausse précision : « de manière impaire », « fait maison » sur un produit acheté, « Nutri-Score A » sur une pâte à tartiner ;
  - une alternative idiote : « mains propres ou sales, ça dépend pour qui tu cuisines » ;
  - une contradiction : « sans beurre » puis « tu mets 10 kilos de beurre ».
- **Blagues ULTRA courtes : 2 à 5 mots, glissées dans la phrase. Vite dit, vite fini.** Jamais une phrase entière en plus pour une blague.
  - Bon : « du sel salé », « un œuf de dinosaure », « du beurre mou, pas trop mou ».
  - Trop long (vidéo 3, à ne plus faire) : « sinon tu remontes le temps », « Moi j'ai des gants, mais je les prête pas », « La troisième, tu la manges, c'est le salaire du chef », « pour que tes invités croient que c'est healthy ».
  - Dans le doute : couper la blague et garder la recette.
- **Fin** : « Et voilà, nous y est. » (faute volontaire) puis « Je te laisse écouter ce bruit [croustillant…] quand je prends une bouchée », suivi d'un bruit absurde sans rapport (chasse d'eau, verre cassé…). Plus les appels à l'action.
- **Durée cible : entre 1 min 00 et 1 min 06.** Toute la recette doit rester (chaque étape visible). Pour tenir le temps : couper des moments inutiles des images, accélérer certains plans, et raccourcir les blagues (jamais la recette).
- Les quantités, temps et températures restent exacts (sauf quand c'est clairement une blague).
- Toujours écrire des blagues **originales** : ne pas recopier celles des vidéos de référence.

## Le montage (script : `outils/montage_v2.py`)
- Format 1080 × 1920, 30 images/s, durée cible de 1 min à 1 min 08.
- Les images de cuisine sont coupées sur chaque phrase (ralenties ou accélérées pour coller à la voix). **Couper** les textes incrustés et le visage du créateur d'origine.
- **Miroir** (consigne de l'utilisateur, avec l'accord du créateur) : retourner horizontalement certains plans et en laisser d'autres à l'endroit, en alternance, sans casser la lecture. Ne jamais retourner un plan où un texte serait lu à l'envers, ni deux plans qui s'enchaînent sur le même geste (sinon le mouvement « saute »). Avec ffmpeg : ajouter `hflip` aux plans choisis. Si un emballage ou un texte est dans le décor (ex. boîtes en haut de l'image), zoomer à 1,55 calé en bas sur les plans retournés pour le sortir du cadre (voir `projet2/fond.py`).
- **Nouvelle consigne (5 déc. 2026) : miroir sur TOUTE la vidéo** (tous les plans retournés). Ajouter un zoom 1,3 calé en bas pour sortir les emballages écrits du cadre ; sauter les plans avec un texte important (pancartes, œufs annotés). Voir `projet4/fond.py`.
- Pour viser 1 min 00 à 1 min 06 sans accélérer la voix : ajouter de petites pauses (0,45 s) entre les étapes avec `projet4/voix_assemble.py`.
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
- **Vidéo 4 (croque-monsieur panés, miroir complet, 1 min 02)** : `projet4/`. Bruit de fin : `outils/boing.py` (`sfx/decoupes/boing.wav`).
- **Vidéo 3 (cookie Nutella, nouveau style recette + voix fluide)** : `projet3/` (`fond.py`, `montage.py`, `video_cookie_nutella.mp4`). Bruit absurde de fin fabriqué par `outils/pouet.py` (klaxon de clown, `sfx/decoupes/pouet.wav`). La voix Bob n°1 sans « … » ni balises parle à environ 215 mots/min : propre du premier coup.
- **Vidéo 2 (fondant Kinder Bueno)** : `projet2/` (`fond.py` = plans + miroir, `montage.py` = Scrubby, sous-titres, effets ; vidéo `projet2/video_fondant_kinder.mp4`).
- Vidéo test v2 : `croissants/video_croissants_v2.mp4`.
- Effets sonores découpés : `sfx/decoupes/`.
- Whoosh de synthèse : `sfx/`.
