"""Lyric timing data (curated from whisper word timings on the demucs vocal stem) -> tools/lyrics.json.
Each group: text ("/" = line break), t = start time of each word (absolute, seconds).
French typography: a non-breaking space before ! and ? keeps the mark with its word."""
import json
B = json.load(open("beats.json"))
def g(text, times, **kw):
    return dict(text=text.replace(" !", " !").replace(" ?", " ?"), t=times, **kw)
S = {
 "s1": dict(start=0, end=20.44, groups=[
   g("DEBOUT !",[2.6],style="slam"), g("DEBOUT !",[3.15],style="slam",end=4.4),
   g("LIBERTÉ,",[5.95],style="hero",hero=True), g("RÉVEILLE-TOI !",[7.0],style="rise",end=19.9,sub=True)]),
 "s2": dict(start=20.44, end=47.1, groups=[
   g("LE RÉVEIL SONNE",[20.44,20.54,20.90],emph=[1],clock=True),
   g("C'EST PAS L'HEURE/DE TRAÎNER",[21.28,21.48,21.60,21.88,21.96],emph=[4]),
   g("FAUT SE LEVER",[23.14,23.56,23.59],emph=[2]),
   g("FAUT Y ALLER",[24.09,24.29,24.41]),
   g("FAUT PLUS RIEN/LAISSER FILER",[24.68,24.85,25.02,25.28,25.49],emph=[4]),
   g("T'AS PLEURÉ",[26.86,27.28],emph=[1]),
   g("T'AS PLIÉ",[27.80,28.04],emph=[1]),
   g("T'AS PRIÉ",[28.58,28.84],emph=[1]),
   g("T'AS PILLÉ/TES PROPRES FORCES",[29.42,29.65,30.00,30.23,30.44],emph=[4]),
   g("À FORCE DE TE/SOUS-ESTIMER",[30.72,30.82,31.32,31.55,31.64],emph=[4],end=33.6),
   g("REGARDE-TOI",[34.30],style="slam"),
   g("T'ES DEBOUT",[35.26,35.57],emph=[1]),
   g("T'AS TENU",[36.16,36.48]),
   g("T'AS CONNU/LES COUPS",[36.86,37.04,37.40,37.56],emph=[3]),
   g("LES TROUS",[37.92,38.13],emph=[1]),
   g("LES NUITS/SANS ISSUE",[38.57,38.67,38.85,39.05],emph=[1]),
   g("SI T'ES LÀ",[40.38,40.48,40.69]),
   g("SI TU RESPIRES",[40.90,40.99,41.13],emph=[2]),
   g("C'EST QUE LE PIRE/T'A PAS EU",[41.58,41.82,42.00,42.09,42.35,42.51,42.67],emph=[3]),
   g("T'AS LE DROIT/DE REPARTIR",[43.74,44.00,44.16,44.55,44.70],emph=[4]),
   g("RIEN N'EST FOUTU",[45.38,45.85,46.46],style="slam",emph=[2],end=47.05)]),
 "s3": dict(start=47.1, end=61.9, chorus=1, groups=[
   g("LIBERTÉ,",[47.2],hero=True,style="hero"), g("RÉVEILLE-TOI",[47.9],sub=True,style="rise",end=50.7,brk=True),
   g("C'EST L'HEURE",[50.8,51.1]), g("LÈVE LA VOIX",[51.5,51.8,52.0],emph=[2],end=53.4),
   g("UN PAS",[53.5,53.75],steps=1), g("DEUX PAS",[54.05,54.3],steps=2), g("TROIS",[54.6],steps=3,style="slam",end=56.2),
   g("LIBERTÉ,",[56.3],hero=True,style="hero"), g("RÉVEILLE-TOI",[56.95],sub=True,style="rise",end=61.8,brk=True)]),
 "s4": dict(start=61.9, end=83.0, groups=[
   g("J'AVANCE",[61.96],style="slam"),
   g("JE FONCE",[62.70,62.85],emph=[1]),
   g("JE PENSE PLUS/AUX RONCES",[63.45,63.60,64.54,64.59,64.78],emph=[4]),
   g("JE LANCE/MA CHANCE",[65.43,65.59,66.03,66.25],emph=[3]),
   g("ET J'ATTENDS PAS/LA RÉPONSE",[66.75,66.95,67.61,67.93,67.98]),
   g("ILS DOUTENT",[68.56,68.79]),
   g("J'ÉCOUTE",[69.47]),
   g("MAIS JE TRACE/MA ROUTE",[70.22,70.53,70.68,71.15,71.22],emph=[4]),
   g("GOUTTE APRÈS GOUTTE",[71.76,72.19,72.52]),
   g("JE REMPLIS CE/QU'ILS REDOUTENT",[73.20,73.34,73.89,74.20,74.55],emph=[4]),
   g("PAS DE PISTON",[75.40,75.51,75.58]),
   g("PAS DE PONT",[75.87,75.98,76.05]),
   g("PAS DE NOM",[76.27,76.38,76.45]),
   g("J'AI DU FOND",[76.63,76.76,76.83],emph=[2]),
   g("QUAND ILS DISENT NON",[77.16,77.31,77.40,77.58],emph=[3]),
   g("JE CONSTRUIS/MA MAISON",[77.76,77.99,78.22,78.31],emph=[3],house=True),
   g("PETIT À PETIT",[78.80,79.08,79.13]),
   g("L'APPÉTIT GRANDIT",[79.52,80.01],emph=[1]),
   g("C'QUI ÉTAIT INTERDIT",[80.51,80.79,81.35],emph=[2]),
   g("AUJOURD'HUI/JE LE BÂTIS",[81.63,82.25,82.36,82.45],emph=[3],end=82.95)]),
 "s5": dict(start=83.0, end=93.6, chorus=2, groups=[
   g("LIBERTÉ,",[83.04],hero=True,style="hero"), g("RÉVEILLE-TOI",[83.7],sub=True,style="rise",end=86.5,brk=True),
   g("C'EST L'HEURE",[86.59,86.97]), g("LÈVE LA VOIX",[87.3,87.55,87.84],emph=[2],end=88.1),
   g("UN PAS",[88.20,88.32],steps=1), g("DEUX PAS",[88.62,88.86],steps=2), g("TROIS",[89.16],steps=3,style="slam",end=89.6),
   g("UN PAS",[89.65,89.77],steps=1), g("DEUX PAS",[90.07,90.31],steps=2), g("TROIS",[90.79],steps=3,style="slam",end=92.1),
   g("LIBERTÉ,",[92.18],hero=True,style="hero"), g("RÉVEILLE-TOI",[92.72],sub=True,style="rise",end=93.55,brk=True)]),
 "s6": dict(start=93.6, end=112.45, groups=[
   g("TOI",[93.62],style="slam",end=95.7),
   g("TOI QUI M'ÉCOUTES",[95.78,95.96,96.14],emph=[2]),
   g("TOI QUI CROIS QUE/C'EST TROP TARD",[96.74,96.92,97.23,97.40,97.58,97.88,98.12],emph=[6]),
   g("Y'A PAS D'ÂGE/POUR LA GARE",[98.48,98.60,98.78,99.02,99.26,99.38]),
   g("Y'A TOUJOURS/UN DÉPART",[99.74,99.86,100.35,100.47],emph=[3],end=101.4),
   g("PRENDS TON STYLO",[101.48,101.72,101.84],emph=[2]),
   g("TON VÉLO",[102.12,102.24],emph=[1]),
   g("TON BOULOT",[102.48,102.60],emph=[1]),
   g("TON CULOT",[102.92,103.04],emph=[1]),
   g("COMMENCE PETIT",[103.32,103.64]),
   g("MAIS COMMENCE",[103.84,104.07],emph=[1]),
   g("VISE LE HAUT",[104.32,104.48,104.60],emph=[2]),
   g("TOMBE/SEPT FOIS",[104.92,105.24,105.40],num=7),
   g("LÈVE-TOI/HUIT",[105.64,106.04],num=8,emph=[1]),
   g("LA PEUR/PREND LA FUITE",[106.32,106.40,106.64,106.89,106.97],emph=[4]),
   g("QUAND TU MARCHES/TOUT DE SUITE",[107.25,107.38,107.50,107.58,107.74,107.82]),
   g("TA LIMITE",[108.28,108.45],emph=[1]),
   g("TU L'ÉVITES",[108.99,109.08]),
   g("TU LA QUITTES",[109.52,109.61,109.70],emph=[2]),
   g("T'HÉRITES DE LA SUITE/QUE TU MÉRITES",[110.11,110.50,110.59,110.89,110.91,111.09,111.14],emph=[6],end=112.3)]),
 "s7": dict(start=112.45, end=125.6, groups=[
   g("RÉVEILLE TA FOI",[112.55,113.26,113.50],emph=[2]),
   g("RÉVEILLE TA VOIX",[114.24,115.20,115.44],emph=[2]),
   g("RÉVEILLE LE ROI",[116.17,117.02,117.23],emph=[2],crown=True),
   g("QUI DORT EN TOI",[117.6,118.1,118.6,119.1],emph=[3],end=125.3)]),
 "s8": dict(start=125.6, end=141.4, chorus=3, groups=[
   g("LIBERTÉ,",[125.71],hero=True,style="hero"), g("RÉVEILLE-TOI",[126.37],sub=True,style="rise",end=127.4,brk=True),
   g("LIBERTÉ,",[127.44],hero=True,style="hero"), g("RÉVEILLE-TOI",[128.14],sub=True,style="rise",end=129.25,brk=True),
   g("C'EST L'HEURE",[129.32,129.62]), g("LÈVE LA VOIX",[130.17,130.41,130.53],emph=[2],end=130.8),
   g("UN PAS",[130.86,131.05],steps=1), g("DEUX PAS",[131.52,131.92],steps=2), g("TROIS",[132.3],steps=3,style="slam",end=134.2),
   g("LIBERTÉ,",[134.31],hero=True,style="hero"), g("RÉVEILLE-TOI",[135.01],sub=True,style="rise",end=136.1,brk=True),
   g("LIBERTÉ,",[136.14],hero=True,style="hero"), g("RÉVEILLE-TOI",[136.86],sub=True,style="rise",end=137.9,brk=True),
   g("TOI",[137.98],style="slam",end=138.5), g("TOI",[138.54],style="slam",end=139.05), g("TOI",[139.10],style="slam",end=139.6),
   g("TOI",[139.66],style="slam",end=140.15), g("TOI",[140.22],style="slam",end=140.7), g("TOI",[140.78],style="slam",end=141.3)]),
 "s9": dict(start=141.4, end=156.024, groups=[
   g("T'ES LIBRE",[142.6,143.5],emph=[1],style="slam",end=146.1),
   g("ALORS AVANCE !",[146.3,146.8],emph=[1],end=149.6),
   g("LIBERTÉ,/RÉVEILLE-TOI",[150.2,150.6],style="title",emph=[0],end=156.1)]),
}
for k, v in S.items():
    for gr in v["groups"]:
        n = len([w for w in gr["text"].replace("/", " ").split(" ") if w])
        assert n == len(gr["t"]), (k, gr["text"], n, len(gr["t"]))
json.dump(dict(beats=[round(b, 3) for b in B["beatTimes"]], bpm=B["bpm"], scenes=S),
          open("tools/lyrics.json", "w"), ensure_ascii=False, indent=1)
print("ok", sum(len(v["groups"]) for v in S.values()), "groups")
