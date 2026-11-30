"""Lyric timing for "Argent" (whisper medium on the demucs vocal stem, segment by segment, checked
against the official lyrics and the vocal energy). -> tools/lyrics.json"""
import json
B = json.load(open("beats.json"))
def g(text, times, **kw):
    return dict(text=text.replace(" !", " !"), t=times, **kw)
CH = lambda **k: k
S = {
 "s1": dict(start=0, end=15.0, groups=[
   g("ARGENT !",[6.9],style="hero",hero=True,end=7.4), g("ARGENT !",[7.45],style="hero",hero=True,end=10.3),
   g("PAS L'ARGENT/FACILE",[10.4,10.75,11.56],emph=[2],style="slam"),
   g("L'ARGENT/QU'ON MÉRITE",[13.08,13.7,14.12],emph=[2],end=14.95)]),
 "s2": dict(start=15.0, end=45.6, groups=[
   g("J'AI COMPTÉ/LES PIÈCES",[15.05,15.35,15.9,16.2],emph=[3]),
   g("AU FOND D'UN/VIEUX BOCAL",[16.8,17.1,17.6,18.1,18.71],emph=[4],jar=True),
   g("LES FINS DE MOIS/TENDUES",[19.2,19.43,19.9,20.2,20.52],emph=[4]),
   g("LE FRIGO/QUI FAIT MAL",[21.47,21.6,21.86,22.03,22.26],emph=[4]),
   g("ON M'A VENDU/DU RÊVE",[22.39,22.71,23.03,23.36,23.68],emph=[4]),
   g("EN TROIS CLICS/SUR L'ÉCRAN",[24.0,24.11,24.57,25.02,25.29],emph=[2],phone=True),
   g("DES VOITURES/DE LOCATION",[25.91,26.4,27.37,27.62],emph=[3]),
   g("DES SOURIRES/DE FIGURANTS",[28.78,28.98,29.55,29.69],emph=[3],end=30.3),
   g("MOI J'AI PRIS/LE TEMPS",[30.36,30.92,31.2,31.48,31.62],emph=[4]),
   g("J'AI PRIS/DES NOTES",[32.09,32.25,32.43,32.59],emph=[3]),
   g("J'AI PRIS/DES COUPS",[32.96,33.14,33.36,33.49],emph=[3]),
   g("J'AI APPRIS QUE/LE VRAI JEU",[33.76,34.0,34.67,34.87,35.04,35.3],emph=[5]),
   g("C'EST DE/TENIR DEBOUT",[35.6,36.08,36.25,36.68],emph=[3],end=37.5),
   g("DIX POUR CENT/DE CÔTÉ",[37.6,37.75,37.88,38.07,38.28],emph=[2],tenpct=True),
   g("AVANT MÊME/DE DÉPENSER",[38.73,39.29,39.74,39.96],emph=[3],end=41.0),
   g("JE ME PAIE/EN PREMIER",[41.13,41.17,41.34,41.68,41.85],emph=[4]),
   g("J'AI FINI/DE M'OUBLIER",[42.81,43.38,43.96,44.25],emph=[3],end=45.5)]),
 "s3": dict(start=45.6, end=58.45, chorus=1, groups=[
   g("ARGENT, ARGENT,/VIENS PAS TROP VITE",[45.71,46.3,46.87,47.11,47.33,47.63],emph=[0,1]),
   g("ARGENT, ARGENT,/CELUI QU'ON MÉRITE",[48.09,49.11,50.13,50.42,50.84],emph=[0,1],end=52.45),
   g("UN EURO, DEUX EUROS,/CHAQUE MOIS JE PLANTE",[52.51,52.63,53.01,53.28,53.77,54.04,54.31,54.44],emph=[7],plant=True,end=54.95),
   g("ARGENT, ARGENT",[55.01,56.09],style="hero",hero=True,end=56.95),
   g("LA PATIENCE/ME REND RICHE",[57.04,57.18,57.66,57.78,58.03],emph=[1,4],end=58.45)]),
 "s4": dict(start=58.45, end=86.95, groups=[
   g("ILS VEULENT TOUT/TOUT DE SUITE",[58.5,58.74,59.29,59.61,59.93,60.09],emph=[5]),
   g("CRÉDIT/SUR CRÉDIT",[60.64,60.97,61.14],emph=[0,2],card=True),
   g("VINGT POUR CENT/D'INTÉRÊTS",[61.5,61.7,61.85,62.03],emph=[0,1,2],card=True),
   g("POUR UN TRUC QU'ILS ONT/DÉJÀ OUBLIÉ",[62.7,63.0,63.17,63.5,63.82,64.04,64.4],emph=[6],end=64.95),
   g("MOI JE FUIS/LES PIÈGES",[65.0,65.33,65.55,65.99,66.32],emph=[4]),
   g("JE LIS LES/PETITES LIGNES",[67.3,67.48,67.78,68.02,68.57],emph=[4]),
   g("JE GARDE UN MATELAS",[69.08,69.25,69.67,69.84],emph=[3]),
   g("POUR QUAND LA VIE/ME FAIT DES SIGNES",[70.36,70.56,70.81,70.91,71.06,71.16,71.4,71.93],emph=[7],end=72.7),
   g("DEUX CENTS/PAR MOIS",[72.8,73.0,73.66,73.88],emph=[0,1]),
   g("ÇA PARAÎT RIEN,/JE SAIS",[74.31,74.45,74.89,75.32,75.46],emph=[2]),
   g("MAIS LE TEMPS/FAIT LA MAGIE",[75.79,76.09,76.23,76.6,76.89,77.03],emph=[2,5]),
   g("QUE L'IMPATIENCE/DÉFAIT",[77.39,77.62,78.49],emph=[1],end=78.95),
   g("INTÉRÊTS/COMPOSÉS",[79.0,79.67],emph=[0,1],style="slam"),
   g("LA BOULE DE NEIGE/QUI ROULE",[80.82,81.01,81.49,81.68,82.2,82.45],emph=[1,3],snow=True),
   g("PENDANT QU'ILS/FLAMBENT TOUT",[83.02,83.31,83.53,83.8],emph=[2]),
   g("MOI JE CONSTRUIS/SOUS LA FOULE",[84.22,84.55,84.78,85.76,86.21,86.42],emph=[2],end=86.9)]),
 "s5": dict(start=86.95, end=100.4, chorus=2, groups=[
   g("ARGENT, ARGENT,/VIENS PAS TROP VITE",[87.08,87.93,88.7,89.1,89.34,89.66],emph=[0,1]),
   g("ARGENT, ARGENT,/CELUI QU'ON MÉRITE",[90.06,90.91,91.68,92.08,92.46],emph=[0,1],end=92.95),
   g("ARGENT",[93.0],style="hero",hero=True,end=93.8),
   g("UN EURO, DEUX EUROS,/CHAQUE MOIS JE PLANTE",[93.85,94.15,94.45,94.88,95.32,95.92,96.12,96.27],emph=[7],plant=True,end=97.05),
   g("ARGENT, ARGENT",[97.14,97.81],style="hero",hero=True,end=98.4),
   g("LA PATIENCE/ME REND RICHE",[98.48,98.61,99.16,99.39,99.56],emph=[1,4],end=100.35)]),
 "s6": dict(start=100.4, end=119.35, groups=[
   g("LE VRAI TRÉSOR",[100.49,100.57,100.74],emph=[2],idea=True),
   g("C'EST CE QUE T'AS/DANS LA TÊTE",[100.98,101.19,101.27,101.4,101.56,101.73,101.81],emph=[6],idea=True),
   g("UNE COMPÉTENCE/DE PLUS",[102.06,102.23,102.61,102.69],emph=[1]),
   g("ET C'EST TON SALAIRE QUI/S'ARRÊTE PLUS DE MONTER",[102.86,102.95,103.15,103.28,103.58,103.71,104.05,104.22,104.3],emph=[3,8],end=104.95),
   g("APPRENDS,/RECOMMENCE",[105.0,105.4],emph=[0,1]),
   g("VENDS CE QUE/TU SAIS FAIRE",[106.08,106.36,106.47,106.64,106.75,106.98],emph=[5]),
   g("LA RICHESSE/C'EST PAS LA CHANCE",[107.44,107.56,108.01,108.28,108.45,108.62],emph=[1,5]),
   g("C'EST LA/RÉGULARITÉ",[108.9,109.17,109.28],emph=[2],style="slam",end=109.95),
   g("JE VEUX PAS DES BILLETS/POUR LES JETER EN L'AIR",[110.02,110.13,110.36,110.53,110.7,111.1,111.33,111.5,111.78,111.89],emph=[4,9],bills=True),
   g("JE VEUX LA LIBERTÉ/DE DIRE NON",[112.27,112.38,112.61,112.72,113.12,113.22,113.46],emph=[3,6]),
   g("QUAND ÇA ME PLAÎT PAS",[113.63,113.92,114.03,114.14,114.3],end=114.55),
   g("LE TEMPS/C'EST DE L'ARGENT",[114.59,114.7,114.93,115.27,115.38],emph=[1,4],clock=True),
   g("MAIS L'ARGENT/C'EST DU TEMPS",[115.87,116.05,116.54,116.76,116.87],emph=[1,4],clock=True),
   g("ET MOI JE VEUX LE MIEN",[117.16,117.27,117.44,117.55,117.78,117.89],emph=[5]),
   g("JE LE GAGNE/EN AVANÇANT",[118.18,118.29,118.4,118.68,118.79],emph=[4],end=119.3)]),
 "s7": dict(start=119.35, end=122.0, groups=[
   g("PAS DE RACCOURCI",[119.45,119.57,119.7],emph=[2]),
   g("PAS DE MAGIE",[120.3,120.47,120.58],emph=[2]),
   g("JUSTE DU TEMPS",[121.0,121.15,121.3],emph=[2]),
   g("ET DE L'ENVIE",[121.6,121.72,121.84],emph=[2],end=122.0)]),
 "s8": dict(start=122.0, end=136.0, chorus=3, groups=[
   g("ARGENT, ARGENT,/VIENS PAS TROP VITE",[122.05,122.56,123.3,123.51,123.64,123.81],emph=[0,1],end=125.95),
   g("ARGENT, ARGENT,/CELUI QU'ON MÉRITE",[126.05,126.49,126.98,127.29,127.59],emph=[0,1],end=129.95),
   g("UN EURO, DEUX EUROS,/CHAQUE MOIS JE PLANTE",[130.05,130.11,130.44,130.68,131.09,131.38,131.58,131.68],emph=[7],plant=True,end=133.95),
   g("LA PATIENCE/ME REND RICHE",[134.05,134.19,134.95,135.14,135.56],emph=[1,4],end=135.98)]),
 "s9": dict(start=136.0, end=150.864, groups=[
   g("COMMENCE/AUJOURD'HUI",[136.05,136.84],emph=[1],style="slam",end=138.4),
   g("L'ARGENT/SUIVRA",[138.5,139.3],emph=[1],end=142.9),
   g("ARGENT",[143.6],style="hero",hero=True,end=151)]),
}
for k, v in S.items():
    for gr in v["groups"]:
        n = len([w for w in gr["text"].replace("/", " ").split(" ") if w])
        assert n == len(gr["t"]), (k, gr["text"], n, len(gr["t"]))
json.dump(dict(beats=[round(b, 3) for b in B["beatTimes"]], bpm=B["bpm"], scenes=S), open("tools/lyrics.json", "w"), ensure_ascii=False, indent=1)
print("ok", sum(len(v["groups"]) for v in S.values()), "groups")
