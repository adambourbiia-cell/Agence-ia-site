"""Writes src/scenes/s2..s7.html (the five rules + outro) with the shared rule header."""
import json
H = json.load(open("tools/head.json"))
def scene(n, title, html, css, js):
    head = H["html"].format(n=n, title=title) if n else ""
    return f"""<div class="cam">
  {head}
{html}
</div>

<style>
{H['css']}
{css}
</style>

<script>
{H['js']}
{js}
</script>
"""
S = {}
S["s2"] = scene(1, "Paie-toi<br>en premier", """
  <div class="card pay"><div class="plabel">Ta paie</div><div class="bar"><i class="fill"></i><i class="seg"><b class="num">10&nbsp;%</b></i></div></div>
  <svg class="jar" viewBox="0 0 300 330"><path class="glass" d="M60 40 h180 v30 c30 20 40 60 40 110 v100 c0 25-20 45-45 45 H65 c-25 0-45-20-45-45 V180 c0-50 10-90 40-110z"/><rect class="lvl" x="24" y="300" width="252" height="0"/><rect class="lid" x="50" y="10" width="200" height="36" rx="10"/></svg>
  <div class="jlabel disp">Épargne</div>
  <div class="auto disp">Auto</div>""", """
.pay { left: 110px; right: 110px; top: 520px; height: 210px; padding: 26px 34px; }
.plabel { font-family: "Archivo Black", sans-serif; font-size: 40px; text-transform: uppercase; margin-bottom: 18px; }
.bar { position: relative; height: 92px; border-radius: 16px; background: #e8e1d3; overflow: visible; }
.fill { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 16px; background: var(--ink); transform-origin: 0 50%; display: block; }
.seg { position: absolute; left: 0; top: 0; height: 92px; width: 10%; border-radius: 16px 0 0 16px; background: var(--gold); display: block; }
.seg b { position: absolute; left: calc(100% + 20px); top: 14px; font-size: 54px; line-height: 64px; color: #ffffff; white-space: nowrap; }
.jar { position: absolute; left: 390px; top: 770px; width: 300px; height: 330px; overflow: visible; }
.glass { fill: rgba(255,255,255,0.6); stroke: var(--ink); stroke-width: 10; }
.lvl { fill: var(--gold); }
.lid { fill: var(--ink); }
.jlabel { position: absolute; left: 0; right: 0; top: 925px; text-align: center; font-size: 44px; }
.auto { position: absolute; left: 700px; top: 800px; font-size: 40px; color: #fff; background: var(--green); padding: 12px 22px; border-radius: 14px; }""", """
const fill = q(".fill"), seg = q(".seg"), lvl = q(".lvl"), auto = q(".auto"), jar = q(".jar"), jlabel = q(".jlabel");
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  VX.tf(fill, `scaleX(${VX.E.outCubic(VX.prog(ta, 8.3, 8.95)).toFixed(4)})`);
  const pseg = VX.sp(ta, 9.22, 3.5, 0.6);
  VX.op(seg, ta < 9.22 ? 0 : 1);
  // the 10 % slice detaches and drops into the jar
  const drop = VX.E.inOutCubic(VX.prog(ta, 10.1, 10.75));
  VX.tf(seg, `translate3d(${(drop * 345).toFixed(1)}px, ${(drop * 330).toFixed(1)}px, 0) scale(${(VX.clamp(pseg, 0, 1.15) * (1 - drop * 0.4)).toFixed(3)})`);
  if (drop >= 1) VX.op(seg, 0);
  const lv = VX.E.outCubic(VX.prog(ta, 10.7, 11.2)) * 90 + VX.E.outCubic(VX.prog(ta, 11.65, 12.4)) * 70;
  lvl.setAttribute("y", (318 - lv).toFixed(1)); lvl.setAttribute("height", lv.toFixed(1));
  const pj = VX.sp(ta, 9.6, 2.6, 0.75);
  VX.tf(jar, `translate3d(0, ${((1 - VX.clamp(pj)) * 120).toFixed(1)}px, 0)`); VX.op(jar, pj * 1.5); VX.op(jlabel, pj * 1.5);
  const pa = VX.sp(ta, 11.62, 4, 0.5);
  VX.tf(auto, `rotate(-8deg) scale(${(t < A(11.62) ? 0 : 2 - VX.clamp(pa, 0, 1.2)).toFixed(3)})`);
}""")

S["s3"] = scene(2, "Ton matelas<br>de sécurité", """
  <div class="months"></div>
  <div class="mlabel disp">3 à 6 mois de dépenses</div>
  <div class="hit disp">Imprévu</div>""", """
.months { position: absolute; left: 120px; right: 120px; top: 720px; height: 150px; display: flex; gap: 18px; }
.mo { flex: 1; height: 150px; border-radius: 18px; border: 4px solid var(--ink); background: var(--green2); color: #fff; font-family: "Archivo Black", sans-serif; font-size: 40px; display: flex; align-items: center; justify-content: center; box-shadow: 6px 7px 0 var(--ink); }
.mo.lt { background: #9fd8b6; color: var(--ink); }
.mlabel { position: absolute; left: 0; right: 0; top: 600px; text-align: center; font-size: 48px; }
.hit { position: absolute; left: 330px; top: 0; width: 420px; height: 130px; border-radius: 22px; background: var(--red); color: #fff; font-size: 52px; display: flex; align-items: center; justify-content: center; border: 4px solid var(--ink); }""", """
const months = q(".months"), mlabel = q(".mlabel"), hit = q(".hit");
const MO = [];
for (let i = 0; i < 6; i++) { const m = document.createElement("div"); m.className = "mo" + (i > 2 ? " lt" : ""); m.textContent = "M" + (i + 1); months.appendChild(m); MO.push(m); }
const HIT = 19.62;
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  MO.forEach((m, i) => {
    const t0 = i < 3 ? 15.8 + i * 0.09 : 16.12 + (i - 3) * 0.09;
    const p = VX.sp(ta, t0, 3.2, 0.62);
    VX.tf(m, `translate3d(0, ${((1 - p) * -380).toFixed(1)}px, 0)`);
    VX.op(m, ta < t0 ? 0 : 1);
  });
  const pl = VX.sp(ta, 16.8, 2.6, 0.8);
  VX.op(mlabel, pl * 1.5);
  // the setback falls on the cushion and bounces off: the wall holds
  const fall = VX.E.inCubic(VX.prog(ta, HIT - 0.45, HIT));
  const bounce = ta > HIT ? VX.E.outCubic(VX.prog(ta, HIT, HIT + 0.55)) : 0;
  const y = 330 + fall * 260 - bounce * 120;
  VX.tf(hit, `translate3d(${(bounce * 420).toFixed(1)}px, ${y.toFixed(1)}px, 0) rotate(${(bounce * 24).toFixed(2)}deg)`);
  VX.op(hit, ta < HIT - 0.45 ? 0 : 1 - VX.prog(ta, HIT + 0.3, HIT + 0.6));
  const sh = ta > HIT && ta < HIT + 0.4 ? Math.sin((ta - HIT) * 70) * 10 * Math.exp(-(ta - HIT) / 0.1) : 0;
  VX.tf(months, `translate3d(0, ${sh.toFixed(1)}px, 0)`);
}""")

S["s4"] = scene(3, "Fuis le<br>crédit conso", """
  <div class="cc"><div class="chip"></div><div class="ctxt disp">Crédit renouvelable</div><div class="cnum num">•••• •••• •••• 4021</div></div>
  <div class="rate"><span class="approx num">≈</span><span class="rv num">0</span><span class="pc num">&nbsp;%</span></div>
  <div class="per disp">par an</div>
  <svg class="cross" viewBox="0 0 200 200"><path pathLength="100" d="M20 20 L180 180"/><path pathLength="100" d="M180 20 L20 180"/></svg>""", """
.htitle { color: var(--red); }
.cc { position: absolute; left: 190px; top: 520px; width: 700px; height: 420px; border-radius: 34px; background: linear-gradient(135deg, #2a2722, #15130f); box-shadow: 12px 14px 0 rgba(21,19,15,0.25); padding: 44px 50px; color: #f4efe6; }
.chip { width: 110px; height: 82px; border-radius: 14px; background: linear-gradient(135deg, #e9c46a, #b8902f); }
.ctxt { font-size: 40px; margin-top: 70px; }
.cnum { font-size: 40px; font-weight: 600; margin-top: 30px; letter-spacing: 0.08em; }
.rate { position: absolute; left: 0; right: 0; top: 560px; text-align: center; color: var(--red); font-size: 300px; line-height: 1; }
.approx { font-size: 180px; vertical-align: 40px; }
.per { position: absolute; left: 0; right: 0; top: 890px; text-align: center; font-size: 60px; color: var(--red); }
.cross { position: absolute; left: 440px; top: 630px; width: 200px; height: 200px; overflow: visible; }
.cross path { stroke: var(--red); stroke-width: 26; stroke-linecap: round; fill: none; stroke-dasharray: 100 120; }""", """
const cc = q(".cc"), rate = q(".rate"), rv = q(".rv"), per = q(".per"), cross = qa(".cross path"), crossEl = q(".cross");
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  const pc = VX.sp(ta, 21.9, 2.4, 0.75);
  const away = VX.E.inOutCubic(VX.prog(ta, 24.55, 24.95));
  VX.tf(cc, `translate3d(${((1 - VX.clamp(pc)) * 900).toFixed(1)}px, ${(away * -40).toFixed(1)}px, 0) rotate(${((1 - VX.clamp(pc)) * 12 - 4 + away * -6).toFixed(2)}deg) scale(${(1 - away * 0.35).toFixed(3)})`);
  VX.op(cc, (ta < 21.9 ? 0 : 1) * (1 - away));
  // the rate is the biggest thing on screen
  const v = 20 * VX.E.outQuart(VX.prog(ta, 24.7, 25.55));
  rv.textContent = Math.round(v);
  VX.op(rate, VX.prog(ta, 24.6, 24.75));
  VX.tf(rate, `scale(${(0.7 + 0.3 * VX.E.outCubic(VX.prog(ta, 24.6, 25.55))).toFixed(4)})`);
  VX.op(per, VX.prog(ta, 25.5, 25.7));
  cross.forEach((p, i) => p.style.strokeDashoffset = (100 * (1 - VX.E.outCubic(VX.prog(ta, 26.0 + i * 0.1, 26.22 + i * 0.1)))).toFixed(2));
  VX.tf(crossEl, `scale(2.2)`);
}""")

S["s5"] = scene(4, "Investis<br>chaque mois", """
  <div class="chips"><span class="c1">200&nbsp;€/mois</span><span class="c2">7&nbsp;%/an*</span><span class="c3">30 ans</span></div>
  <div class="card chart">
    <div class="big num"><span class="bv">0</span>&nbsp;€</div>
    <svg class="plot" viewBox="0 0 800 380" preserveAspectRatio="none">
      <path class="area" d=""/><path class="inv" d=""/><path class="bal" d=""/>
      <line class="ax" x1="0" y1="380" x2="800" y2="380"/>
    </svg>
    <div class="lab l72 disp">72&nbsp;000&nbsp;€ versés</div>
    <div class="lab lint disp">+172&nbsp;000&nbsp;€ d'intérêts composés</div>
    <div class="yr y0">0</div><div class="yr y30">30 ans</div>
  </div>
  <div class="foot">*Hypothèse de rendement moyen, non garantie. Les marchés montent et baissent.</div>""", """
.chips { position: absolute; left: 110px; right: 80px; top: 460px; display: flex; gap: 18px; }
.chips span { font-family: "Archivo Black", sans-serif; font-size: 38px; padding: 12px 22px; border-radius: 14px; background: var(--ink); color: var(--paper); text-transform: uppercase; }
.chart { left: 90px; right: 90px; top: 570px; height: 470px; padding: 24px 30px; overflow: hidden; }
.big { font-size: 112px; color: var(--green); line-height: 1; }
.plot { position: absolute; left: 30px; right: 30px; bottom: 50px; height: 250px; width: calc(100% - 60px); overflow: visible; }
.area { fill: rgba(11,122,69,0.16); }
.inv { fill: none; stroke: #8b8478; stroke-width: 6; stroke-dasharray: 14 12; }
.bal { fill: none; stroke: var(--green); stroke-width: 10; stroke-linecap: round; }
.ax { stroke: var(--ink); stroke-width: 4; }
.lab { position: absolute; font-size: 30px; }
.l72 { right: 40px; bottom: 74px; color: var(--mute); }
.lint { right: 40px; top: 150px; color: var(--ink); background: var(--gold); padding: 8px 14px; border-radius: 10px; }
.yr { position: absolute; bottom: 12px; font-size: 26px; font-weight: 700; color: var(--mute); }
.y0 { left: 30px; } .y30 { right: 30px; }
.foot { position: absolute; left: 110px; right: 90px; top: 1052px; font-size: 22px; color: var(--mute); }""", """
// One data module drives every figure: 200 EUR a month, 7 %/yr compounded monthly, 30 years.
const N = 360, r = 0.07 / 12, M = 200;
const FV = (m) => M * (Math.pow(1 + r, m) - 1) / r;
const TOTAL = FV(N), PAID = M * N; // ~243 994 and 72 000
const chips = qa(".chips span"), bv = q(".bv"), area = q(".area"), inv = q(".inv"), bal = q(".bal");
const l72 = q(".l72"), lint = q(".lint"), foot = q(".foot"), chart = q(".chart");
const X = (m) => (m / N) * 800, Y = (v) => 380 - (v / TOTAL) * 360;
function path(k, f) { let d = ""; for (let m = 0; m <= k; m += 3) d += (m ? " L" : "M") + X(m).toFixed(1) + " " + Y(f(m)).toFixed(1); return d; }
const fmt = (v) => Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g, "\\u00a0");
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  [30.1, 31.6, 35.7].forEach((t0, i) => {
    const p = VX.sp(ta, t0, 3.4, 0.6);
    VX.tf(chips[i], `scale(${VX.clamp(p, 0, 1.15).toFixed(3)})`);
    VX.op(chips[i], ta < t0 ? 0 : 1);
  });
  const pc = VX.sp(ta, 28.4, 2.4, 0.8);
  VX.tf(chart, `translate3d(0, ${((1 - VX.clamp(pc)) * 200).toFixed(1)}px, 0)`); VX.op(chart, pc * 1.5);
  // the curve draws across 30 years while the total counts up, landing on "244 000"
  const g = VX.E.inOutSine(VX.prog(ta, 32.6, 34.25));
  const k = Math.round(g * N / 3) * 3;
  bal.setAttribute("d", path(k, FV));
  inv.setAttribute("d", path(k, (m) => M * m));
  area.setAttribute("d", k ? path(k, FV) + ` L${X(k).toFixed(1)} 380 L0 380 Z` : "");
  bv.textContent = fmt(FV(k));
  VX.op(l72, VX.prog(ta, 37.1, 37.4));
  const pi = VX.sp(ta, 37.85, 3.4, 0.6);
  VX.tf(lint, `scale(${(ta < 37.85 ? 0 : VX.clamp(pi, 0, 1.15)).toFixed(3)})`);
  VX.op(foot, VX.prog(ta, 31.7, 32.1));
}""")

S["s6"] = scene(5, "Augmente<br>tes revenus", """
  <div class="steps"></div>
  <svg class="arrow" viewBox="0 0 120 160"><path d="M60 150 V20 M20 60 L60 18 L100 60"/></svg>
  <div class="vs"><span class="sk disp">+ compétence</span><span class="gt disp">&gt;</span><span class="as disp">astuce</span></div>""", """
.steps { position: absolute; left: 120px; right: 260px; top: 560px; height: 420px; }
.st { position: absolute; bottom: 0; width: 150px; border-radius: 16px 16px 0 0; background: var(--green2); border: 4px solid var(--ink); box-shadow: 6px 0 0 var(--ink); transform-origin: 50% 100%; }
.st b { position: absolute; left: 0; right: 0; top: -58px; text-align: center; font-family: "Archivo Black", sans-serif; font-size: 30px; color: var(--ink); }
.arrow { position: absolute; left: 860px; top: 560px; width: 120px; height: 160px; overflow: visible; }
.arrow path { stroke: var(--green); stroke-width: 18; fill: none; stroke-linecap: round; stroke-linejoin: round; }
.vs { position: absolute; left: 0; right: 0; top: 1000px; display: flex; justify-content: center; align-items: center; gap: 26px; }
.sk { font-size: 46px; background: var(--green); color: #fff; padding: 12px 22px; border-radius: 14px; }
.gt { font-size: 60px; }
.as { font-size: 34px; color: var(--mute); border: 3px dashed var(--mute); padding: 8px 16px; border-radius: 12px; }""", """
const stepsEl = q(".steps"), arrow = q(".arrow"), vs = q(".vs"), sk = q(".sk"), as = q(".as");
const ST = [];
for (let i = 0; i < 4; i++) { const s = document.createElement("div"); s.className = "st"; s.style.left = (i * 172) + "px"; s.style.height = (110 + i * 95) + "px"; s.innerHTML = "<b>+1</b>"; stepsEl.appendChild(s); ST.push(s); }
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  // each new skill is one more step up
  ST.forEach((s, i) => {
    const t0 = 41.1 + i * 0.32;
    const p = VX.sp(ta, t0, 3, 0.62);
    VX.tf(s, `scaleY(${VX.clamp(p, 0, 1.08).toFixed(4)})`);
    VX.op(s, ta < t0 ? 0 : 1);
  });
  const pa = VX.sp(ta, 42.3, 3, 0.6);
  VX.tf(arrow, `translate3d(0, ${((1 - VX.clamp(pa)) * 80).toFixed(1)}px, 0)`); VX.op(arrow, ta < 42.3 ? 0 : VX.clamp(pa * 1.5));
  const pv = VX.sp(ta, 42.85, 2.8, 0.75);
  VX.op(vs, pv * 1.5);
  VX.tf(vs, `translate3d(0, ${((1 - VX.clamp(pv)) * 30).toFixed(1)}px, 0)`);
  const shrink = VX.E.outCubic(VX.prog(ta, 44.2, 44.55));
  VX.tf(as, `scale(${(1 - shrink * 0.25).toFixed(3)})`); VX.op(as, 1 - shrink * 0.5);
}""")

S["s7"] = scene(0, "", """
  <div class="nos disp"><span class="pas">Pas de</span><span class="rac">raccourci.</span></div>
  <svg class="sc" viewBox="0 0 400 200"><path pathLength="100" d="M20 170 C 120 170, 140 40, 380 30"/><path pathLength="100" class="x" d="M150 50 L250 150 M250 50 L150 150"/></svg>
  <div class="eq disp"><span class="e1">Temps</span><span class="op">+</span><span class="e2">Régularité</span></div>
  <div class="go disp">Commence aujourd'hui</div>
  <div class="sub"><svg class="bell" viewBox="0 0 24 24"><path d="M6 17V11a6 6 0 0 1 12 0v6l2 2H4z" fill="#15130f"/><circle cx="12" cy="21" r="2" fill="#15130f"/></svg><span class="sublbl disp">Abonne-toi</span></div>
  <div class="disc">Contenu éducatif, pas un conseil en investissement.</div>""", """
.nos { position: absolute; left: 0; right: 0; top: 330px; text-align: center; font-size: 120px; }
.nos span { display: block; }
.sc { position: absolute; left: 340px; top: 560px; width: 400px; height: 200px; overflow: visible; }
.sc path { fill: none; stroke: var(--ink); stroke-width: 12; stroke-linecap: round; stroke-dasharray: 100 120; }
.sc path.x { stroke: var(--red); stroke-width: 18; }
.eq { position: absolute; left: 0; right: 0; top: 600px; display: flex; justify-content: center; align-items: center; gap: 22px; font-size: 74px; }
.eq .op { color: var(--green); }
.go { position: absolute; left: 140px; right: 140px; top: 760px; height: 130px; border-radius: 26px; background: var(--green); color: #fff; font-size: 54px; display: flex; align-items: center; justify-content: center; border: 4px solid var(--ink); box-shadow: 8px 10px 0 var(--ink); }
.sub { position: absolute; left: 0; right: 0; top: 930px; display: flex; justify-content: center; align-items: center; gap: 16px; }
.bell { width: 64px; height: 64px; display: block; transform-origin: 50% 10%; }
.sublbl { font-size: 50px; background: var(--red); color: #fff; padding: 12px 26px; border-radius: 999px; }
.disc { position: absolute; left: 110px; right: 90px; top: 1052px; font-size: 22px; color: var(--mute); text-align: center; }""", """
const nos = q(".nos"), sc = qa(".sc path"), scEl = q(".sc"), eq = q(".eq"), e = qa(".eq span"), go = q(".go"), sub = q(".sub"), bell = q(".bell"), disc = q(".disc");
function render(t) {
  const ta = t + T0;
  const pin = VX.E.outCubic(VX.prog(t, 0, 0.35));
  VX.tf(cam, `translate3d(0, ${((1 - pin) * 420).toFixed(1)}px, 0)`); VX.op(cam, pin);
  const pn = VX.sp(ta, 45.0, 4.2, 0.55);
  VX.tf(nos, `scale(${(1.8 - 0.8 * pn).toFixed(4)})`); VX.op(nos, ta < 45.0 ? 0 : 1);
  sc[0].style.strokeDashoffset = (100 * (1 - VX.E.outCubic(VX.prog(ta, 45.3, 45.7)))).toFixed(2);
  sc[1].style.strokeDashoffset = (100 * (1 - VX.E.outCubic(VX.prog(ta, 45.75, 46.0)))).toFixed(2);
  VX.op(scEl, 1 - VX.prog(ta, 46.2, 46.45));
  const pe = [46.4, 46.95, 47.15].map((t0) => VX.sp(ta, t0, 3.4, 0.6));
  e.forEach((s, i) => { VX.tf(s, `scale(${VX.clamp(pe[i], 0, 1.12).toFixed(3)})`); VX.op(s, ta < [46.4, 46.95, 47.15][i] ? 0 : 1); });
  const pg = VX.sp(ta, 47.9, 3.4, 0.55);
  const press = ta > 48.6 && ta < 48.9 ? 0.94 : 1;
  VX.tf(go, `scale(${(VX.clamp(pg, 0, 1.12) * press).toFixed(4)})`); VX.op(go, ta < 47.9 ? 0 : 1);
  const ps = VX.sp(ta, 49.15, 3.4, 0.6);
  VX.tf(sub, `scale(${VX.clamp(ps, 0, 1.12).toFixed(3)})`); VX.op(sub, ta < 49.15 ? 0 : 1);
  const ring = ta > 49.3 && ta < 50.6 ? Math.sin((ta - 49.3) * 30) * 18 * Math.exp(-(ta - 49.3) / 0.6) : 0;
  VX.tf(bell, `rotate(${ring.toFixed(2)}deg)`);
  VX.op(disc, VX.prog(ta, 49.8, 50.2));
}""")
for k, v in S.items():
    open(f"src/scenes/{k}.html", "w").write(v)
print("written", list(S))
