# Brumeval : Le Chant des Échos

Jeu d'aventure, d'exploration et de capture en 2,5D sur navigateur (WebGL 2), dans un univers entièrement original : créatures, personnages, contrées, histoire, décors et musiques ont été créés pour ce jeu.

**Jouer : https://misterlebn.github.io/brumeval/** (ordinateur ou téléphone, aucune installation)

## L'histoire
À Brumeval, chaque Écho est né d'un son. Une nuit, un groupe qui ne parle qu'en chuchotant, la Sourdine, vole la voix des cinq Souverains, et le ciel se fêle. On te retrouve au pied d'une fontaine, un grelot dans la main. Trois jours plus tard, ta mère te réveille : c'est le jour du grand départ.

## Ce qu'on y trouve (V01.04)
- 121 Échos (93 espèces et 28 timbres), 13 types, évolutions par niveau, par éclat ou par lien, talents, objets à tenir, attaques signatures
- 6 contrées : Vallée de Clairval, Bois des Sporées, Côte des Salines, Canyon d'Ambre, Monts de Verre, Toit des Brumes
- 12 Gardiens et leurs médaillons, une Guilde, une rivale ou un rival, 5 Souverains à apaiser, des grottes à énigmes, une suite après la fin
- Une cinquantaine de missions, 10 quêtes à choix, 36 pages de carnet à retrouver
- 60 fragments de mélodie cachés loin des chemins, qui tintent quand on approche, et un arbre d'aptitudes : 25 bonus en cinq branches, à reprendre quand on veut
- Trois compagnons de départ. Les deux que tu ne choisis pas se retrouvent très loin, très rarement, et ne se laissent pas faire
- Des timbres : le même Écho, né dans une autre contrée, avec d'autres couleurs, d'autres types et sa propre attaque. Trois voyageurs d'Outre-Brume échangent les leurs
- Une Nichée pour les œufs, une maison à aménager, un champ, un atelier, une tour de combats
- Cycle jour et nuit, météo, montures, films passables, partie aléatoire, six emplacements de sauvegarde

## Commandes
ZQSD ou flèches (marcher), Maj (courir), C (sans bruit), Espace (agir), X (rouler), F (lancer un grelot), B (lancer une baie), V (monture), A et E (tourner la vue), Tab (menu). Au téléphone : moitié gauche pour marcher, boutons à droite.

La partie est gardée dans le navigateur.

## Dossiers
- `index.html` : le jeu ; `combat/` et `film/` : images chargées à la demande
- `src/` : le code ; `build.py` : assemble `index.html`
- `bake/` : les outils qui fabriquent les images (rendu 3D maison en C, réduit en pixels)
