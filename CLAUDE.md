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

## Où on en est (à proposer en début de session)
- Abonnement Fish Audio **Plus** : 250 000 crédits, renouvelés le 2 janvier 2027. Voice Design disponible.
- Prochaines étapes prévues, à lancer uniquement avec le signal de l'utilisateur :
  1. Générer **12 poses** de Scrubby (nano-banana-2-1, image de référence `images/scrubby_reference.webp`, fond blanc, environ 450 crédits par pose) : choqué, bras croisés méfiant, pétrit énervé, roule un croissant, allongé dans un évier, croque un plat, verse dans une poêle, remue une poêle, pointe le spectateur, fatigué, montre ses muscles, rit aux éclats.
  2. Créer 2 ou 3 voix d'essai originales pour Scrubby avec Voice Design.
  3. Refaire la vidéo des croissants : toutes les poses, le script oral (`scripts/script_croissants_v3_oral.txt`), la nouvelle voix et le miroir.

## Organisation du dépôt
- `FICHE_RECAP.md` : tout ce qu'on a appris (à lire en premier).
- `images/` : Scrubby (référence et poses détourées).
- `outils/` : `detour.py` (détourage du fond blanc), `whoosh.py` (fabrication de whoosh), `montage_v2.py` (montage complet, modèle à adapter).
- `scripts/` : exemples de scripts de voix off.
- `sfx/` : whoosh fabriqués par Claude et effets sonores découpés.
- `sources/` : vidéos d'origine (Bart, croissants, pack d'effets), utilisées avec l'autorisation des créateurs.
- `croissants/` : tout le projet croissants (voix, transcriptions, scripts, plan, vidéos v1 et v2).
- `essais/` : premiers essais de voix (goéland, Titi, Bob…) et de images.
