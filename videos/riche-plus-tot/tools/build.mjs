// node tools/build.mjs -> compositions/*.html + index.html (1080x1920)
// Scenes in src/scenes/<id>.html (markup + <style> + <script> defining render(t)); bg and captions span the film.
import fs from "node:fs";
import path from "node:path";
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const W = 1080, H = 1920;
const T = JSON.parse(fs.readFileSync(path.join(ROOT, "tools/timeline.json"), "utf8"));
const read = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
const lib = read("src/lib.js");
const base = read("src/base.css");
const r3 = (v) => Math.round(v * 1000) / 1000;
fs.mkdirSync(path.join(ROOT, "compositions"), { recursive: true });
const list = [{ id: "bg", start: 0, end: T.total, track: 0, kind: "graphics" }, ...T.scenes.map((s) => ({ ...s, track: 1, kind: "graphics" })), { id: "captions", start: 0, end: T.total, track: 2, kind: "captions" }];
for (const s of list) {
  const src = read(`src/scenes/${s.id}.html`);
  const style = (src.match(/<style>([\s\S]*?)<\/style>/) || [, ""])[1];
  const script = (src.match(/<script>([\s\S]*?)<\/script>/) || [, ""])[1];
  const markup = src.replace(/<style>[\s\S]*?<\/style>/, "").replace(/<script>[\s\S]*?<\/script>/, "").trim();
  const dur = s.end - s.start;
  fs.writeFileSync(path.join(ROOT, "compositions", s.id + ".html"), `<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
${base}
${style}
      </style>
      <div id="root" data-composition-id="${s.id}" data-width="${W}" data-height="${H}" data-duration="${r3(dur)}">
${markup}
      </div>
      <script>
${lib}
(function () {
  const ID = "${s.id}";
  const DUR = ${r3(dur)};
  const T0 = ${r3(s.start)};
  const A = (x) => x - T0; // absolute (voice-over) time -> scene time
  const W = ${W}, H = ${H};
  const TL = ${JSON.stringify({ captions: s.id === "captions" ? T.captions : undefined })};
  const root = document.querySelector('[data-composition-id="${s.id}"]');
  const q = (sel) => root.querySelector(sel);
  const qa = (sel) => Array.from(root.querySelectorAll(sel));
${script}
  VX.ready(['400 100px "Archivo Black"', '900 100px "Inter"', '600 40px "Inter"']).then(() => {
    const tl = gsap.timeline({ paused: true });
    VX.clock(tl, DUR, render);
    window.__timelines[ID] = tl;
  });
})();
      </script>
    </template>
  </body>
</html>
`);
}
const hosts = list.map((s) => `      <div id="slot-${s.id}" class="clip" data-composition-id="${s.id}" data-composition-src="compositions/${s.id}.html" data-track-kind="${s.kind}" data-start="${r3(s.start)}" data-duration="${r3(s.end - s.start)}" data-track-index="${s.track}" data-width="${W}" data-height="${H}"></div>`).join("\n");
const audio = [
  ...T.vo.map((v) => `      <audio id="${v.id}" src="${v.src}" data-start="${v.start}" data-duration="${v.dur}" data-track-index="10" data-volume="1"></audio>`),
  `      <audio id="music" src="assets/audio/music.wav" data-start="0" data-duration="${T.total}" data-track-index="11" data-volume="0.22"></audio>`,
  `      <audio id="sfx" src="assets/audio/sfx.wav" data-start="0" data-duration="${T.total}" data-track-index="12" data-volume="0.6"></audio>`,
].join("\n");
fs.writeFileSync(path.join(ROOT, "index.html"), `<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=${W}, height=${H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: ${W}px; height: ${H}px; overflow: hidden; background: #f4efe6; }
      #root { width: 100%; height: 100%; position: relative; background: #f4efe6; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="${T.total}" data-width="${W}" data-height="${H}">
${hosts}
${audio}
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
`);
console.log("built", list.length, "compositions");
