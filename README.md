# Ace Attorney — Dossier X

Première base du site web du fangame.

## Contenu
- `index.html` : page d'accueil et galerie interactive.
- `characters.json` : catalogue des 10 personnages et des 2 672 références d'images.

## Tester
Les deux fichiers doivent rester dans le même dossier. Pour tester localement, il faut les servir depuis un petit serveur web ; ouvrir `index.html` directement (`file://`) peut empêcher le chargement du JSON.

## Publier gratuitement avec GitHub Pages
1. Crée un dépôt GitHub public.
2. Ajoute `index.html` et `characters.json` à la racine du dépôt.
3. Ouvre **Settings → Pages**.
4. Dans **Build and deployment**, choisis **Deploy from a branch**.
5. Choisis la branche `main` et le dossier `/ (root)`, puis sauvegarde.
6. GitHub affichera l'adresse du site dans cette même page après le déploiement.

Les images sont chargées à partir des URL présentes dans le catalogue. Le site ne contient pas les fichiers image eux-mêmes. La disponibilité des liens peut changer. Respecte les droits des ayants droit et les conditions du site source.
