// Kinetic lyric engine. Inlined after lib.js into every scene by tools/build.mjs.
// Groups come from tools/lyrics.json: { text ("/" = line break), t: [word start times], style, emph, end, hero, sub }.
// Everything is a pure function of absolute song time `ta`.
window.LY = window.LY || (function () {
  const { clamp, prog, E, sp, spring, rng, textW } = VX;
  const ANTICIPATE = 0.035; // a word lands a hair before it is sung

  function words(text) {
    return text.split("/").map((line) => line.split(" ").filter(Boolean));
  }

  // Build DOM for every group of a scene. ctx: { W, H, PORTRAIT, dark, accent }
  function build(container, groups, ctx) {
    const R = rng(7);
    const out = groups.map((g, gi) => {
      const el = document.createElement("div");
      el.className = "grp" + (g.hero ? " hero" : "") + (g.sub ? " sub" : "") + (g.style === "title" ? " title" : "");
      const lines = words(g.text);
      let k = 0;
      const wordEls = [];
      lines.forEach((ln) => {
        const lineEl = document.createElement("div");
        lineEl.className = "ln";
        ln.forEach((w, wi) => {
          const m = document.createElement("span");
          m.className = "wm";
          const s = document.createElement("span");
          s.className = "w" + ((g.emph || []).includes(k) ? " em" : "");
          if (g.hero) {
            // hero words animate per letter
            Array.from(w).forEach((ch) => {
              const l = document.createElement("span");
              l.className = "ch";
              l.textContent = ch;
              s.appendChild(l);
            });
          } else s.textContent = w;
          m.appendChild(s);
          lineEl.appendChild(m);
          if (wi < ln.length - 1) lineEl.appendChild(document.createTextNode(" "));
          wordEls.push({ el: s, t: g.t[k], letters: g.hero ? Array.from(s.children) : null });
          k++;
        });
        el.appendChild(lineEl);
      });
      container.appendChild(el);
      return { g, el, lines, wordEls, tilt: (R() - 0.5) * 3.2, fs: 0, start: g.t[0] - ANTICIPATE - 0.02, end: 0 };
    });
    // end times: explicit, else next group's start; a hero lasts as long as its sub line
    out.forEach((o, i) => {
      const nxt = out[i + 1];
      o.end = o.g.end != null ? o.g.end : nxt ? nxt.start : o.g.t[o.g.t.length - 1] + 1.2;
    });
    // second pass, once every end is known
    out.forEach((o, i) => {
      const nxt = out[i + 1];
      if (o.g.hero && nxt && nxt.g.sub) o.end = nxt.end;
    });
    return out;
  }

  // Font size so every line fits the frame (canvas measurement, layout-independent).
  function layout(items, ctx) {
    items.forEach((o) => {
      const probe = o.el.querySelector(".w");
      const font = o.g.hero ? "Archivo Black" : "League Gothic";
      const maxW = ctx.W * (ctx.PORTRAIT ? 0.84 : 0.78);
      const base = o.g.hero ? (ctx.PORTRAIT ? 210 : 300) : o.g.sub ? (ctx.PORTRAIT ? 150 : 170) : o.g.style === "title" ? (ctx.PORTRAIT ? 190 : 200) : ctx.PORTRAIT ? 230 : 240;
      const widest = Math.max(...o.lines.map((ln) => measure(ln.join(" "), font, o.g.hero)));
      let fs = Math.min(base, (maxW / widest) * 100);
      const maxH = ctx.H * (ctx.PORTRAIT ? 0.4 : 0.62);
      fs = Math.min(fs, maxH / (o.lines.length * 0.98));
      o.fs = Math.round(fs);
      o.el.style.fontSize = o.fs + "px";
      o.el.style.fontFamily = `"${font}", sans-serif`;
      void probe;
    });
    // vertical placement: hero line high, its sub line tucked under it, motif lines make room
    let hero = null;
    items.forEach((o) => {
      const g = o.g;
      let top = ctx.H * 0.47;
      const nxt = items[items.indexOf(o) + 1];
      if (g.hero) { top = ctx.H * (nxt && nxt.g.sub ? (ctx.PORTRAIT ? 0.42 : 0.4) : 0.45); hero = { top, fs: o.fs }; }
      else if (g.sub && hero) top = hero.top + hero.fs * 0.62 + o.fs * 0.55;
      else if (g.steps || g.house || g.jar || g.phone || g.card || g.snow || g.idea || g.bills || g.clock || g.tenpct) top = ctx.H * (ctx.PORTRAIT ? 0.32 : 0.3);
      else if (g.crown || g.clock) top = ctx.H * (ctx.PORTRAIT ? 0.56 : 0.6);
      if (!g.hero && !g.sub) hero = null;
      o.top = top;
      o.el.style.top = top.toFixed(1) + "px";
    });
  }
  const _cv = document.createElement("canvas").getContext("2d");
  function measure(text, family, hero) {
    _cv.font = `${hero ? 400 : 400} 100px "${family}"`;
    return _cv.measureText(text).width * (hero ? 1.0 : 1.04);
  }

  // Render one group at absolute time ta. Returns the group's slam impulse (for camera shake).
  function render(o, ta, ctx) {
    const on = ta >= o.start && ta < o.end + 0.2;
    o.el.style.display = on ? "block" : "none";
    if (!on) return;
    const style = o.g.style || "pop";
    const out = E.inCubic(prog(ta, o.end - 0.04, o.end + 0.14));
    o.el.style.opacity = String(1 - out);
    o.el.style.filter = out > 0.01 ? `blur(${(out * 14).toFixed(1)}px)` : "none";
    const drift = (ta - o.start) * 6; // slow push on the held line
    o.el.style.transform = `translate(-50%, -50%) rotate(${o.tilt.toFixed(2)}deg) scale(${(1 + out * 0.08 + Math.min(drift, 40) * 0.0008).toFixed(4)})`;
    o.wordEls.forEach((w) => {
      const t0 = w.t - ANTICIPATE;
      if (w.letters) {
        w.letters.forEach((l, i) => {
          const p = sp(ta, t0 + i * 0.035, 3.2, 0.62);
          l.style.transform = `translate3d(0, ${((1 - p) * 70).toFixed(1)}%, 0) scale(${(0.4 + 0.6 * clamp(p, 0, 1.25)).toFixed(3)})`;
          l.style.opacity = ta < t0 + i * 0.035 ? "0" : String(clamp(p * 2));
        });
        return;
      }
      if (ta < t0) {
        w.el.style.opacity = "0";
        return;
      }
      if (style === "slam") {
        const p = sp(ta, t0, 4.2, 0.5);
        w.el.style.opacity = "1";
        w.el.style.transform = `scale(${(2.3 - 1.3 * p).toFixed(4)})`;
        w.el.style.filter = p < 0.9 ? `blur(${((1 - clamp(p)) * 10).toFixed(1)}px)` : "none";
      } else if (style === "rise") {
        const p = sp(ta, t0, 2.8, 0.8);
        w.el.style.opacity = "1";
        w.el.style.transform = `translate3d(0, ${((1 - p) * 105).toFixed(1)}%, 0)`;
        w.el.style.filter = "none";
      } else {
        // pop: blur-in with a spring on size
        const p = sp(ta, t0, 3.6, 0.58);
        const f = clamp((ta - t0) / 0.1);
        w.el.style.opacity = String(f);
        w.el.style.transform = `translate3d(0, ${((1 - clamp(p)) * 30).toFixed(1)}%, 0) scale(${(0.72 + 0.28 * p).toFixed(4)})`;
        w.el.style.filter = f < 1 ? `blur(${((1 - f) * 10).toFixed(1)}px)` : "none";
      }
    });
  }

  // Sum of decaying impulses at the given times -> camera shake offset.
  function shake(ta, times, amp, seed = 1) {
    let x = 0, y = 0, r = 0;
    times.forEach((t0, i) => {
      const d = ta - t0;
      if (d < 0 || d > 0.5) return;
      const e = Math.exp(-d / 0.07);
      const ph = (i * 2.3 + seed) % 6.28;
      x += Math.sin(d * 70 + ph) * e * amp;
      y += Math.cos(d * 63 + ph * 1.7) * e * amp * 0.7;
      r += Math.sin(d * 55 + ph) * e * amp * 0.02;
    });
    return { x, y, r };
  }

  // Beat helpers
  function lastBeat(ta, beats) {
    let lo = 0, hi = beats.length - 1, ans = -1;
    while (lo <= hi) {
      const m = (lo + hi) >> 1;
      if (beats[m] <= ta) { ans = m; lo = m + 1; } else hi = m - 1;
    }
    return ans;
  }
  function pulse(ta, beats, decay = 0.11) {
    const i = lastBeat(ta, beats);
    if (i < 0) return { v: 0, i };
    return { v: Math.exp(-(ta - beats[i]) / decay), i };
  }

  return { build, layout, render, shake, pulse, lastBeat, ANTICIPATE };
})();
