"""Writes src/scenes/s1..s7.html for part 2 (5 real ways to earn more)."""
import json
H = json.load(open("tools/head.json"))
def scene(n, title, html, css, js, head=True):
    hh = H["html"].format(n=n, title=title) if head else ""
    return f"""<div class="cam">
  {hh}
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
POP = """
function pop(el, ta, t0, f = 3.4, z = 0.6) {
  const p = VX.sp(ta, t0, f, z);
  VX.tf(el, `scale(${(ta < t0 ? 0 : VX.clamp(p, 0, 1.15)).toFixed(3)})`);
  VX.op(el, ta < t0 ? 0 : 1);
}"""
S = {}
S["s1"] = scene(0, "", """
  <div class="part disp">Partie 2</div>
  <div class="hook disp"><span>Gagner</span><span class="acc">plus</span></div>
  <div class="rules"><span>1</span><span>2</span><span>3</span><span>4</span><span>5</span></div>
  <div class="rlabel disp">5 vraies façons</div>
  <div class="stamp disp">Sans arnaque ✓</div>""", """
.part { position: absolute; left: 0; right: 0; top: 330px; text-align: center; }
.part { font-size: 48px; }
.part::before { content: ""; }
.hook { position: absolute; left: 0; right: 0; top: 420px; text-align: center; font-size: 190px; }
.hook span { display: block; }
.hook .acc { color: var(--green); }
.rules { position: absolute; left: 0; right: 0; top: 900px; display: flex; justify-content: center; gap: 22px; }
.rules span { width: 96px; height: 96px; border-radius: 24px; background: var(--ink); color: var(--paper); font-family: "Archivo Black", sans-serif; font-size: 56px; display: flex; align-items: center; justify-content: center; }
.rlabel { position: absolute; left: 0; right: 0; top: 820px; text-align: center; font-size: 46px; color: var(--mute); }
.stamp { position: absolute; left: 260px; top: 1020px; font-size: 46px; color: #fff; background: var(--green); padding: 12px 26px; border-radius: 16px; border: 4px solid var(--ink); }""", POP + """
const part = q(".part"), hook = q(".hook"), chips = qa(".rules span"), rlabel = q(".rlabel"), stamp = q(".stamp");
function render(t) {
  // frame 0 already reads "PARTIE 2 · GAGNER PLUS" (the thumbnail and the hook)
  const s = VX.sp(t, -0.15, 3, 0.75);
  VX.tf(hook, `translate3d(0, ${((1 - s) * 30).toFixed(1)}px, 0)`);
  const hit = VX.sp(t, 3.55, 4, 0.5);
  VX.tf(q(".hook .acc"), `scale(${(t < 3.55 ? 1 : 0.9 + 0.1 * VX.clamp(hit, 0, 1.2)).toFixed(3)})`);
  const lift = VX.E.inOutCubic(VX.prog(t, 4.6, 5.0));
  VX.tf(hook, hook.style.transform + ` translate3d(0, ${(-lift * 60).toFixed(1)}px, 0) scale(${(1 - lift * 0.12).toFixed(3)})`);
  chips.forEach((c, i) => pop(c, t, 5.3 + i * 0.07));
  VX.op(rlabel, VX.prog(t, 5.2, 5.5));
  const ps = VX.sp(t, 6.34, 4.5, 0.5);
  VX.tf(stamp, `rotate(-4deg) scale(${(t < 6.34 ? 0 : 2 - VX.clamp(ps, 0, 1.15)).toFixed(3)})`);
  VX.op(stamp, t < 6.34 ? 0 : 1);
  const out = VX.E.inCubic(VX.prog(t, DUR - 0.28, DUR));
  VX.tf(cam, `translate3d(0, ${(-out * 520).toFixed(1)}px, 0)`); VX.op(cam, 1 - out);
}""", head=False)

S["s2"] = scene(1, "Négocie<br>ton salaire", """
  <div class="card list">
    <div class="row"><i class="box"><b>✓</b></i>Tes résultats</div>
    <div class="row"><i class="box"><b>✓</b></i>Salaires du métier</div>
    <div class="row"><i class="box"><b>✓</b></i>Un rendez-vous</div>
  </div>
  <div class="bubble">« Je voudrais parler<br>de mon salaire. »</div>""", """
.list { left: 110px; right: 110px; top: 500px; padding: 30px 40px; }
.row { display: flex; align-items: center; gap: 26px; height: 100px; font-family: "Archivo Black", sans-serif; font-size: 44px; text-transform: uppercase; }
.box { width: 64px; height: 64px; border-radius: 14px; border: 5px solid var(--ink); display: flex; align-items: center; justify-content: center; font-style: normal; }
.box b { color: var(--green); font-size: 54px; line-height: 1; }
.bubble { position: absolute; left: 150px; right: 150px; top: 880px; background: var(--green); color: #fff; font-family: "Archivo Black", sans-serif; font-size: 42px; text-align: center; padding: 26px 30px; border-radius: 30px; border: 4px solid var(--ink); }""", POP + """
const ticks = qa(".box b"), rows = qa(".row"), list = q(".list"), bubble = q(".bubble");
const TT = [9.94, 11.87, 13.03];
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  const pl = VX.sp(ta, 9.4, 2.6, 0.78);
  VX.tf(list, `translate3d(0, ${((1 - VX.clamp(pl)) * 160).toFixed(1)}px, 0)`); VX.op(list, pl * 1.5);
  ticks.forEach((b, i) => pop(b, ta, TT[i], 4.5, 0.5));
  rows.forEach((r, i) => VX.op(r, ta < TT[i] - 0.4 ? 0.35 : 1));
  pop(bubble, ta, 14.1, 3, 0.62);
}""")

ICON = {
 "book": '<path d="M6 8h22a8 8 0 0 1 8 8v34a6 6 0 0 0-6-6H6zM58 8H36a8 8 0 0 0-8 8v34a6 6 0 0 1 6-6h24z"/>',
 "tool": '<path d="M44 6a14 14 0 0 0-13 19L8 48l8 8 23-23A14 14 0 0 0 58 20l-9 9-8-8 9-9a14 14 0 0 0-6-6z"/>',
 "leaf": '<path d="M54 8C24 8 8 24 8 46c0 4 1 7 2 10 4-14 14-24 28-30-12 8-20 18-24 32 6 2 12 2 18 0 20-6 26-28 22-50z"/>',
 "paw": '<circle cx="20" cy="22" r="7"/><circle cx="44" cy="22" r="7"/><circle cx="10" cy="38" r="6"/><circle cx="54" cy="38" r="6"/><path d="M32 32c10 0 18 10 18 18 0 6-6 8-18 8s-18-2-18-8c0-8 8-18 18-18z"/>',
}
cards = "".join(f'<div class="svc"><svg viewBox="0 0 64 64">{ICON[k]}</svg><span>{lbl}</span></div>' for k, lbl in [("book", "Cours"), ("tool", "Bricolage"), ("leaf", "Jardinage"), ("paw", "Animaux")])
S["s3"] = scene(2, "Vends ce que<br>tu sais faire", f"""
  <div class="grid4">{cards}</div>
  <div class="hood"><i></i><i></i><i></i><span class="disp">Tes voisins</span></div>""", """
.grid4 { position: absolute; left: 110px; right: 110px; top: 480px; display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
.svc { height: 180px; border-radius: 26px; background: #fffdf8; border: 4px solid var(--ink); box-shadow: 8px 9px 0 var(--ink); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; }
.svc svg { width: 74px; height: 74px; fill: var(--green); }
.svc span { font-family: "Archivo Black", sans-serif; font-size: 38px; text-transform: uppercase; }
.hood { position: absolute; left: 0; right: 0; top: 920px; display: flex; justify-content: center; align-items: flex-end; gap: 18px; }
.hood i { width: 90px; height: 80px; background: var(--ink); clip-path: polygon(50% 0, 100% 40%, 100% 100%, 0 100%, 0 40%); display: block; }
.hood span { font-size: 44px; margin-left: 16px; color: var(--green); }""", POP + """
const svc = qa(".svc"), hood = q(".hood"), houses = qa(".hood i");
const TS = [19.25, 21.0, 21.85, 22.81];
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  svc.forEach((s, i) => pop(s, ta, TS[i], 3.4, 0.6));
  houses.forEach((h, i) => pop(h, ta, 24.0 + i * 0.08, 3.6, 0.55));
  VX.op(q(".hood span"), VX.prog(ta, 24.1, 24.35));
}""")

S["s4"] = scene(3, "Une compétence<br>qui paie", """
  <div class="laptop"><div class="lscr"><div class="stack"></div></div><div class="lbase"></div></div>
  <div class="prog"><i class="pf"></i><span class="disp">Quelques mois</span></div>
  <div class="up disp">Revenus ↑</div>""", """
.laptop { position: absolute; left: 190px; top: 470px; width: 700px; }
.lscr { height: 360px; border-radius: 22px 22px 6px 6px; background: #1d1b17; border: 6px solid var(--ink); padding: 22px; position: relative; overflow: hidden; }
.lbase { height: 30px; margin: 0 -40px; border-radius: 0 0 20px 20px; background: var(--ink); }
.stack { display: flex; flex-wrap: wrap; gap: 14px; align-content: flex-start; }
.stack span { font-family: "Archivo Black", sans-serif; font-size: 34px; text-transform: uppercase; background: var(--green2); color: #fff; padding: 12px 18px; border-radius: 12px; }
.prog { position: absolute; left: 140px; right: 140px; top: 920px; height: 64px; border-radius: 32px; border: 4px solid var(--ink); background: #fffdf8; overflow: hidden; }
.pf { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; background: var(--gold); transform-origin: 0 50%; display: block; }
.prog span { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-size: 32px; }
.up { position: absolute; left: 0; right: 0; top: 1000px; text-align: center; font-size: 52px; color: var(--green); }""", POP + """
const stack = q(".stack"), laptop = q(".laptop"), pf = q(".pf"), prog = q(".prog"), up = q(".up");
const SK = [["Montage vidéo", 28.61], ["Design", 29.57], ["Code", 30.27], ["Rédaction", 30.73]].map(([l, t0]) => { const s = document.createElement("span"); s.textContent = l; stack.appendChild(s); return { s, t0 }; });
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  const pl = VX.sp(ta, 27.6, 2.6, 0.78);
  VX.tf(laptop, `translate3d(0, ${((1 - VX.clamp(pl)) * 160).toFixed(1)}px, 0)`); VX.op(laptop, pl * 1.5);
  SK.forEach(({ s, t0 }) => pop(s, ta, t0, 3.8, 0.55));
  VX.op(prog, VX.prog(ta, 31.5, 31.75));
  VX.tf(pf, `scaleX(${VX.E.inOutSine(VX.prog(ta, 31.7, 33.2)).toFixed(4)})`);
  pop(up, ta, 33.5, 3.4, 0.55);
}""")

S["s5"] = scene(4, "Revends ce qui<br>dort chez toi", """
  <div class="boxc"><div class="lid1"></div><div class="lid2"></div></div>
  <div class="items"><div class="it"><b class="disp">T-shirt</b><span class="tag">€</span></div><div class="it"><b class="disp">Objets</b><span class="tag">€</span></div><div class="it"><b class="disp">Téléphone</b><span class="tag">€</span></div></div>
  <div class="coins"></div>""", """
.boxc { position: absolute; left: 340px; top: 800px; width: 400px; height: 230px; background: #c79a5b; border: 5px solid var(--ink); border-radius: 10px; }
.lid1, .lid2 { position: absolute; top: -8px; width: 200px; height: 60px; background: #b9894a; border: 5px solid var(--ink); }
.lid1 { left: -5px; transform-origin: 0 100%; } .lid2 { right: -5px; transform-origin: 100% 100%; }
.items { position: absolute; left: 90px; right: 90px; top: 480px; display: flex; justify-content: space-between; }
.it { position: relative; width: 270px; height: 200px; border-radius: 24px; background: #fffdf8; border: 4px solid var(--ink); box-shadow: 7px 8px 0 var(--ink); display: flex; align-items: center; justify-content: center; }
.it b { font-size: 34px; }
.tag { position: absolute; right: -14px; top: -20px; width: 64px; height: 64px; border-radius: 50%; background: var(--gold); border: 4px solid var(--ink); font-family: "Archivo Black", sans-serif; font-size: 34px; display: flex; align-items: center; justify-content: center; }
.coins i { position: absolute; left: 0; top: 0; width: 70px; height: 70px; margin: -35px 0 0 -35px; border-radius: 50%; background: var(--gold); border: 4px solid var(--ink); display: block; }""", POP + """
const box = q(".boxc"), l1 = q(".lid1"), l2 = q(".lid2"), its = qa(".it"), tags = qa(".tag"), coinsEl = q(".coins");
const TI = [36.65, 37.94, 38.38];
const R = VX.rng(8), CO = [];
for (let i = 0; i < 9; i++) { const c = document.createElement("i"); coinsEl.appendChild(c); CO.push({ c, vx: (R() - 0.5) * 900, vy: -900 - R() * 400 }); }
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  pop(box, ta, 35.3, 3, 0.7);
  const o = VX.E.outCubic(VX.prog(ta, 35.85, 36.3));
  VX.tf(l1, `rotate(${(-o * 120).toFixed(1)}deg)`); VX.tf(l2, `rotate(${(o * 120).toFixed(1)}deg)`);
  its.forEach((el, i) => {
    const p = VX.sp(ta, TI[i] - 0.05, 3, 0.62);
    VX.tf(el, `translate3d(0, ${((1 - VX.clamp(p)) * 330).toFixed(1)}px, 0) scale(${(0.4 + 0.6 * VX.clamp(p, 0, 1.1)).toFixed(3)})`);
    VX.op(el, ta < TI[i] - 0.05 ? 0 : 1);
  });
  tags.forEach((tg, i) => pop(tg, ta, 39.84 + i * 0.1, 4.5, 0.5));
  CO.forEach((o2, i) => {
    const tt = ta - 39.84 - i * 0.02;
    const on = tt > 0 && tt < 1.4;
    o2.c.style.opacity = on ? (1 - VX.prog(tt, 1.0, 1.4)).toFixed(3) : "0";
    if (on) VX.tf(o2.c, `translate3d(${(540 + o2.vx * tt).toFixed(1)}px, ${(820 + o2.vy * tt + 1500 * tt * tt).toFixed(1)}px, 0)`);
  });
}""")

S["s6"] = scene(5, "Fuis l'argent<br>facile", """
  <div class="phone"><div class="scr" data-layout-allow-overlap><b class="disp">Gagne 10&nbsp;000&nbsp;€<br>par mois</b><span>sans rien faire !</span><i class="btn disp">Clique ici</i></div></div>
  <div class="stamp disp" data-layout-allow-overlap>Arnaque</div>""", """
.htitle { color: var(--red); }
.phone { position: absolute; left: 290px; top: 470px; width: 500px; height: 560px; border-radius: 50px; background: var(--ink); padding: 22px; }
.scr { height: 100%; border-radius: 32px; background: linear-gradient(160deg, #ffe36b, #ff9f1c); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px; text-align: center; padding: 24px; }
.scr b { font-size: 50px; color: var(--ink); line-height: 1.05; }
.scr span { font-size: 32px; font-weight: 800; }
.btn { font-style: normal; background: var(--ink); color: #fff; font-size: 30px; padding: 14px 24px; border-radius: 14px; }
.stamp { position: absolute; left: 200px; top: 640px; width: 680px; text-align: center; font-size: 110px; color: var(--red); border: 12px solid var(--red); border-radius: 24px; background: rgba(244,239,230,0.85); }""", POP + """
const phone = q(".phone"), stamp = q(".stamp");
function render(t) {
  const ta = t + T0;
  headIn(t, 0.1); camIO(t, DUR);
  const pp = VX.sp(ta, 44.8, 2.6, 0.75);
  VX.tf(phone, `translate3d(${((1 - VX.clamp(pp)) * 700).toFixed(1)}px, 0, 0) rotate(${((1 - VX.clamp(pp)) * 14 + 3).toFixed(2)}deg)`);
  VX.op(phone, ta < 44.8 ? 0 : 1);
  const ps = VX.sp(ta, 46.27, 4.5, 0.5);
  VX.tf(stamp, `rotate(-12deg) scale(${(ta < 46.27 ? 0 : 2.2 - 1.2 * VX.clamp(ps, 0, 1.15)).toFixed(3)})`);
  VX.op(stamp, ta < 46.27 ? 0 : 1);
}""")

S["s7"] = scene(0, "", """
  <div class="plan"><div class="st"><span class="n">1</span><b class="disp">Gagner plus</b></div><i class="ar">↓</i><div class="st"><span class="n">2</span><b class="disp">Épargner</b></div><i class="ar">↓</i><div class="st"><span class="n">3</span><b class="disp">Investir</b></div></div>
  <div class="done disp">Plan complet ✓</div>
  <div class="sub"><span class="sublbl disp">Abonne-toi · Partie 3</span></div>
  <div class="disc">Contenu éducatif, pas un conseil financier.</div>""", """
.plan { position: absolute; left: 160px; right: 160px; top: 330px; display: flex; flex-direction: column; align-items: stretch; gap: 8px; }
.st { height: 130px; border-radius: 24px; background: #fffdf8; border: 4px solid var(--ink); box-shadow: 8px 9px 0 var(--ink); display: flex; align-items: center; gap: 26px; padding: 0 30px; }
.st .n { width: 76px; height: 76px; border-radius: 18px; background: var(--green); color: #fff; font-family: "Archivo Black", sans-serif; font-size: 46px; display: flex; align-items: center; justify-content: center; }
.st b { font-size: 54px; }
.ar { text-align: center; font-style: normal; font-size: 46px; font-weight: 900; color: var(--green); height: 52px; }
.done { position: absolute; left: 0; right: 0; top: 880px; text-align: center; font-size: 56px; color: var(--green); }
.sub { position: absolute; left: 0; right: 0; top: 965px; display: flex; justify-content: center; }
.sublbl { font-size: 46px; background: var(--red); color: #fff; padding: 12px 28px; border-radius: 999px; }
.disc { position: absolute; left: 110px; right: 90px; top: 1060px; font-size: 22px; color: var(--mute); text-align: center; }""", POP + """
const sts = qa(".st"), ars = qa(".ar"), done = q(".done"), sub = q(".sub"), disc = q(".disc");
const TS = [48.85, 49.89, 50.73];
function render(t) {
  const ta = t + T0;
  const pin = VX.E.outCubic(VX.prog(t, 0, 0.35));
  VX.tf(cam, `translate3d(0, ${((1 - pin) * 420).toFixed(1)}px, 0)`); VX.op(cam, pin);
  sts.forEach((s, i) => {
    const p = VX.sp(ta, TS[i], 3, 0.65);
    VX.tf(s, `translate3d(${((1 - VX.clamp(p)) * -500).toFixed(1)}px, 0, 0)`); VX.op(s, ta < TS[i] ? 0 : 1);
  });
  ars.forEach((a, i) => VX.op(a, VX.prog(ta, TS[i + 1] - 0.2, TS[i + 1])));
  pop(done, ta, 52.6, 4, 0.55);
  pop(sub, ta, 53.3, 3.4, 0.6);
  VX.op(disc, VX.prog(ta, 54.0, 54.4));
}""", head=False)
for k, v in S.items():
    open(f"src/scenes/{k}.html", "w").write(v)
print("ok")
