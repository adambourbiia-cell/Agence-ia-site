// Assembles the clip for one format.
//   node tools/build.mjs             -> 16:9  compositions/ + index.html
//   node tools/build.mjs --portrait  -> 9:16  compositions-916/ + index-916.html
// Each scene = world-independent lyric layer (data from tools/lyrics.json) + an optional motif
// (src/motifs/<id>.html: markup, <style>, and a <script> defining MOTIF(ta, api)).
import fs from "node:fs";
import path from "node:path";

const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const PORTRAIT = process.argv.includes("--portrait");
const W = PORTRAIT ? 1080 : 1920, H = PORTRAIT ? 1920 : 1080;
// the 9:16 cut is its own project folder (portrait/) sharing assets/ through a symlink
const OUTDIR = PORTRAIT ? path.join(ROOT, "portrait") : ROOT;
const OUTC = "compositions";
const INDEX = "index.html";
const L = JSON.parse(fs.readFileSync(path.join(ROOT, "tools/lyrics.json"), "utf8"));
const read = (p) => fs.readFileSync(path.join(ROOT, p), "utf8");
const lib = read("src/lib.js") + "\n" + read("src/lyrics.js");
const base = read("src/base.css");
fs.mkdirSync(path.join(OUTDIR, OUTC), { recursive: true });
if (PORTRAIT) {
  if (!fs.existsSync(path.join(OUTDIR, "assets"))) fs.symlinkSync("../assets", path.join(OUTDIR, "assets"));
  for (const f of ["hyperframes.json", "package.json", "meta.json"]) fs.copyFileSync(path.join(ROOT, f), path.join(OUTDIR, f));
}
const r3 = (v) => Math.round(v * 1000) / 1000;
const TOTAL = 156.024;
const LIGHT = new Set(["s8", "s9"]);

function parts(file) {
  if (!fs.existsSync(path.join(ROOT, file))) return { style: "", script: "", markup: "" };
  const src = read(file);
  return {
    style: (src.match(/<style>([\s\S]*?)<\/style>/) || [, ""])[1],
    script: (src.match(/<script>([\s\S]*?)<\/script>/) || [, ""])[1],
    markup: src.replace(/<style>[\s\S]*?<\/style>/, "").replace(/<script>[\s\S]*?<\/script>/, "").trim(),
  };
}

function scene(id, start, dur, body) {
  return `<!doctype html>
<html>
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
${base}
${body.style}
      </style>
      <div id="root" data-composition-id="${id}" data-width="${W}" data-height="${H}" data-duration="${r3(dur)}">
${body.markup}
      </div>
      <script>
${lib}
(function () {
  const ID = "${id}";
  const DUR = ${r3(dur)};
  const T0 = ${r3(start)};
  const W = ${W}, H = ${H}, PORTRAIT = ${PORTRAIT};
  const BEATS = ${JSON.stringify(L.beats)};
  const root = document.querySelector('[data-composition-id="${id}"]');
  const q = (sel) => root.querySelector(sel);
  const qa = (sel) => Array.from(root.querySelectorAll(sel));
${body.script}
})();
      </script>
    </template>
  </body>
</html>
`;
}

const slots = [];
// world: sky, sun, stars, horizon, rays, grain for the whole song
const world = parts("src/world.html");
fs.writeFileSync(path.join(OUTDIR, OUTC, "world.html"), scene("world", 0, TOTAL, {
  ...world,
  script: world.script + `
VX.ready(['400 100px "League Gothic"']).then(() => {
  const tl = gsap.timeline({ paused: true });
  VX.clock(tl, DUR, render);
  window.__timelines[ID] = tl;
});`,
}));
slots.push({ id: "world", start: 0, dur: TOTAL, track: 0 });

for (const [id, sc] of Object.entries(L.scenes)) {
  const m = parts(`src/motifs/${id}.html`);
  const dur = sc.end - sc.start;
  const script = `
const SC = ${JSON.stringify(sc)};
const ctx = { W, H, PORTRAIT };
const cam = q(".cam");
const lyr = q(".lyr");
const items = LY.build(lyr, SC.groups, ctx);
const slams = SC.groups.filter((g) => g.style === "slam" || g.hero).map((g) => g.t[0]);
let MOTIF = null;
${m.script}
let laid = false;
function render(t) {
  const ta = t + T0;
  if (!laid) { LY.layout(items, ctx); laid = true; }
  items.forEach((o) => LY.render(o, ta, ctx));
  const sh = LY.shake(ta, slams, PORTRAIT ? 12 : 16);
  const bp = SC.chorus ? LY.pulse(ta, BEATS).v : 0;
  cam.style.transform = \`translate3d(\${sh.x.toFixed(1)}px, \${sh.y.toFixed(1)}px, 0) rotate(\${sh.r.toFixed(3)}deg) scale(\${(1 + bp * 0.014).toFixed(4)})\`;
  if (MOTIF) MOTIF(ta, { t, items, bp });
}
VX.ready(['400 100px "League Gothic"', '400 100px "Archivo Black"']).then(() => {
  const tl = gsap.timeline({ paused: true });
  VX.clock(tl, DUR, render);
  window.__timelines[ID] = tl;
});`;
  fs.writeFileSync(path.join(OUTDIR, OUTC, id + ".html"), scene(id, sc.start, dur, {
    cls: LIGHT.has(id) ? "light" : "",
    style: m.style,
    markup: `<div class="cam${LIGHT.has(id) ? " light" : ""}"><div class="motif">${m.markup}</div><div class="lyr"></div></div>`,
    script,
  }));
  slots.push({ id, start: sc.start, dur, track: 1 });
}

const hosts = slots.map((s) => `      <div id="slot-${s.id}" class="clip" data-composition-id="${s.id}" data-composition-src="${OUTC}/${s.id}.html" data-track-kind="graphics" data-start="${r3(s.start)}" data-duration="${r3(s.dur)}" data-track-index="${s.track}" data-width="${W}" data-height="${H}"></div>`).join("\n");

fs.writeFileSync(path.join(OUTDIR, INDEX), `<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=${W}, height=${H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: ${W}px; height: ${H}px; overflow: hidden; background: #070a1f; }
      #root { width: 100%; height: 100%; position: relative; background: #070a1f; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="${TOTAL}" data-width="${W}" data-height="${H}">
${hosts}
      <audio id="song" src="assets/audio/song.mp3" data-start="0" data-duration="${TOTAL}" data-track-index="10" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({ paused: true });
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
`);
console.log(`built ${slots.length} compositions (${W}x${H})`);
