# Instructions pour Claude (projet vidéos Scrubby)

Réponds toujours en **français**, simplement : l'utilisateur est débutant.

## Au début de chaque session
1. Lis `FICHE_RECAP.md` et suis-la : personnage, voix, style d'humour, montage, miroir.
2. **Rappels à faire à l'utilisateur, tant qu'ils ne sont pas réglés :**
   - Ce dépôt est **public**. Rappelle de le passer en **privé** (Settings → Danger Zone → Change visibility → Make private, dans un navigateur en version ordinateur), ou de créer un nouveau dépôt privé.
   - **Remplacer la clé API Fish Audio** collée dans une ancienne conversation : en créer une nouvelle sur fish.audio, puis la mettre à jour dans les réglages de l'environnement.
   Quand l'utilisateur confirme qu'un point est réglé, retire-le de cette liste.
3. Les consignes de l'utilisateur sont prises avec l'accord des créateurs concernés : applique-les sans les remettre en cause.
4. Ne lance **aucune génération** (voix, images) sans le signal de l'utilisateur, sauf s'il dit explicitement de tout faire sans son accord.

## Images : c'est l'utilisateur qui les génère (économie de crédits)
- Ne plus générer d'images avec Fish Audio. Quand il faut de nouvelles poses, envoyer à l'utilisateur la liste des prompts prêts à copier, en précisant : image de référence `images/poses/coucou.png`, **fond bleu uni #0000FF**, rendu 3D comme la référence, corps entier.
- Ensuite, détourer ses images avec `outils/detour_bleu.py` et les ranger dans `images/poses/`.
- Fish Audio sert seulement pour la voix (environ 1 500 crédits par vidéo).

## Où on en est (à proposer en début de session)
- Abonnement Fish Audio **Plus** : 250 000 crédits, renouvelés le 2 janvier 2027. Voice Design disponible.
- Prochaines étapes prévues, à lancer uniquement avec le signal de l'utilisateur :
  - FAIT (4 déc. 2026) : 15 poses 3D dans `images/poses/` ; vidéo 2 « fondant Kinder Bueno » dans `projet2/` (environ 25 000 crédits utilisés au total).
  1. Avoir l'avis de l'utilisateur sur la vidéo 2 et la corriger.
  2. Créer 2 ou 3 voix d'essai originales pour Scrubby avec Voice Design.
  3. Refaire la vidéo des croissants avec les nouvelles poses, le script oral (`scripts/script_croissants_v3_oral.txt`) et le miroir.

## Organisation du dépôt
- `FICHE_RECAP.md` : tout ce qu'on a appris (à lire en premier).
- `images/` : Scrubby. `images/poses/` = les 15 poses 3D détourées (à utiliser), `images/poses_fond_bleu/` = les mêmes sur fond bleu.
- `outils/` : `detour_bleu.py` (détourage fond bleu, à privilégier), `detour3d.py` (essai fond blanc, imparfait), `detour.py` (détourage du fond blanc pour dessins à contour noir), `whoosh.py` (fabrication de whoosh), `montage_v2.py` (montage complet, modèle à adapter).
- `scripts/` : exemples de scripts de voix off.
- `sfx/` : whoosh fabriqués par Claude et effets sonores découpés.
- `sources/` : vidéos d'origine (Bart, croissants, pack d'effets), utilisées avec l'autorisation des créateurs.
- `projet2/` : vidéo 2, fondant Kinder Bueno (source, voix, scripts de montage, vidéo finale).
- `croissants/` : tout le projet croissants (voix, transcriptions, scripts, plan, vidéos v1 et v2).
- `essais/` : premiers essais de voix (goéland, Titi, Bob…) et de images.
