# Clip — « Liberté, réveille-toi » (adambourbiia)

Lyric video cinétique, 2 min 36, en deux formats : `renders/clip-16x9.mp4` (1920×1080) et
`renders/clip-9x16.mp4` (1080×1920), 60 i/s. Son : le morceau tel quel (`assets/audio/song.mp3`).

## Idée
Un seul monde : la nuit qui devient jour au fil de la chanson. Le soleil monte à chaque refrain
(escalade), le dernier refrain et l'outro sont en plein jour ; la fin (« Alors avance ! », route vers le
soleil, titre) répond à l'ouverture (« Debout ! » dans la nuit).
Paroles mot à mot, calées sur la voix. Images pour le sens : réveil qui sonne, chaînes qui cassent sur
« réveille-toi », pas 1-2-3, maison tracée puis remplie brique par brique, 7 qui tombe / 8 qui se lève,
couronne du roi, lumière qui envahit l'écran avant le dernier refrain.

## Calage
Voix isolée avec Demucs (htdemucs), transcrite par whisper medium (fr) par segments, puis
corrigée à la main contre les paroles officielles (métadonnées du MP3) et l'énergie de la voix :
`tools/make_lyrics.py` → `tools/lyrics.json`. Tempo 140 BPM (`beats.json`, `npx hyperframes beats`).

## Structure
- `src/world.html` — ciel, étoiles, soleil, rayons sur le beat des refrains, collines, grain.
- `src/lyrics.js` — moteur de typo (tailles adaptées au format, entrées pop / slam / masque / héros).
- `src/motifs/sN.html` — images par section ; `src/motifs/_chorus.html` est copié dans s3, s5, s8.
- `tools/build.mjs` — `node tools/build.mjs` (16:9, racine) ; `node tools/build.mjs --portrait` (9:16, dossier `portrait/`).

## Rendu
```bash
node tools/build.mjs && npx hyperframes render --quality high --fps 60 --output renders/clip-16x9.mp4
node tools/build.mjs --portrait && (cd portrait && npx hyperframes render --quality high --fps 60 --output ../renders/clip-9x16.mp4)
```
