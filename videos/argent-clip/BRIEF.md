# Clip — « Argent » (adambourbiia)

Lyric video cinétique pour YouTube, 16:9 (1920×1080), 60 i/s, 2 min 31 : `renders/argent-clip-16x9.mp4`.

## Idée : la graine
Une pièce tombe dans la terre à la fin de l'intro ; à chaque « chaque mois je plante » une autre
pièce est plantée et l'arbre pousse un peu plus : tige au refrain 1, premières pièces-feuilles au
refrain 2, arbre doré au refrain 3. La nuit vert sombre devient or (refrain final et outro).
Images des couplets : vieux bocal, téléphone « voiture de rêve » et ses trois clics, 10 % mis de
côté, carte de crédit à 20 %, boule de neige des intérêts composés, ampoule, billets jetés en l'air,
horloge (« le temps c'est de l'argent »).

## Calage
Voix isolée (Demucs), whisper medium (fr) par segments, corrigé contre les paroles officielles du
MP3 et l'énergie de la voix : `tools/make_lyrics.py` → `tools/lyrics.json`. Tempo 138 BPM.

## Reconstruire
```bash
node tools/build.mjs
npx hyperframes render --quality high --fps 60 --output renders/master.mp4
```
Moteur de paroles et assemblage repris du clip « Liberté, réveille-toi » (`src/lyrics.js`, `tools/build.mjs`).
