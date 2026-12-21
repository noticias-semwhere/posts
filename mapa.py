"""Mapa da página de ataques: contornos do mundo e um ponto por país atingido.
Contornos: world-atlas 2.0.2 (Natural Earth, domínio público), descarregados na geração do site e
verificados pelo sha256. Se o descarregamento falhar, o site é gerado sem os contornos."""
import hashlib
import json
import math
import re
import unicodedata
import urllib.request

URLS = ("https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-110m.json",
        "https://unpkg.com/world-atlas@2.0.2/countries-110m.json")
SHA = "2516c915867c7baf18ddec727aec46c315541a07cfb3d79a6559b05d5e94eee8"
CENTROS = {  # país -> (longitude, latitude). Um país que falte aqui aparece só na lista.
    "Angola": (17.5, -12.5), "África do Sul": (24, -30), "Moçambique": (36, -17), "Namíbia": (17, -22), "Zâmbia": (27.5, -14),
    "Zimbabué": (30, -19), "Botsuana": (24, -22), "RD Congo": (23.5, -3), "Congo": (15.5, -1), "Quénia": (37.8, .5), "Tanzânia": (35, -6.5),
    "Uganda": (32.4, 1.3), "Etiópia": (39.5, 8.5), "Nigéria": (8, 9.5), "Gana": (-1.2, 8), "Senegal": (-14.5, 14.5), "Cabo Verde": (-23.6, 15.1),
    "Guiné-Bissau": (-15, 12), "São Tomé e Príncipe": (6.7, .3), "Costa do Marfim": (-5.5, 7.5), "Camarões": (12.5, 5.5), "Egipto": (30, 26.5),
    "Marrocos": (-6.5, 32), "Argélia": (2.6, 28), "Tunísia": (9.5, 34), "Portugal": (-8, 39.6), "Espanha": (-3.7, 40), "França": (2.4, 46.6),
    "Reino Unido": (-1.8, 53), "Irlanda": (-8, 53.2), "Bélgica": (4.6, 50.6), "Europa": (12, 50), "União Europeia": (4.4, 50.8), "Países Baixos": (5.5, 52.3),
    "Alemanha": (10.3, 51), "Suíça": (8.2, 46.8), "Áustria": (14.2, 47.6), "Itália": (12.5, 42.8), "Chéquia": (15.4, 49.8), "Polónia": (19.3, 52),
    "Hungria": (19.4, 47.2), "Roménia": (25, 45.9), "Bulgária": (25.3, 42.7), "Grécia": (22, 39.3), "Dinamarca": (9.5, 56), "Noruega": (9, 61),
    "Suécia": (15.5, 61), "Finlândia": (26, 63), "Estónia": (25.8, 58.7), "Letónia": (25, 56.9), "Lituânia": (24, 55.3), "Ucrânia": (31.5, 49),
    "Rússia": (90, 62), "Turquia": (35, 39), "Israel": (35, 31.4), "Arábia Saudita": (44.5, 24), "Emirados Árabes Unidos": (54.3, 23.8),
    "Catar": (51.2, 25.3), "Irão": (53.5, 32.5), "Índia": (79, 22), "Paquistão": (69, 30), "Nepal": (84, 28.2), "China": (104, 35), "Hong Kong": (114.2, 22.3),
    "Taiwan": (121, 23.7), "Japão": (138, 36.5), "Coreia do Sul": (127.8, 36.4), "Vietname": (107, 15), "Tailândia": (101, 15.5), "Malásia": (102, 4),
    "Singapura": (103.8, 1.3), "Indonésia": (113, -1), "Filipinas": (122, 12), "Austrália": (134, -25), "Nova Zelândia": (172, -42),
    "Estados Unidos": (-98, 39), "Canadá": (-105, 56), "México": (-102, 23.5), "Brasil": (-52, -10), "Argentina": (-65, -35), "Chile": (-71, -31),
    "Colômbia": (-73, 4), "Peru": (-75, -10), "Venezuela": (-66, 7.5),
}


def slug(pais):
    s = unicodedata.normalize("NFD", pais.lower()).encode("ascii", "ignore").decode()
    return "pais-" + re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def ponto(lon, lat):
    """Projecção Natural Earth numa área de 1000 x 470."""
    l, p = math.radians(lon), math.radians(lat)
    a, b = p * p, p ** 4
    x = l * (0.8707 - 0.131979 * a + b * (-0.013791 + b * (0.003971 * a - 0.001529 * b)))
    y = p * (1.007226 + a * (0.015085 + b * (-0.044475 + 0.028874 * a - 0.005916 * b)))
    return x * 182 + 500, 262 - y * 182


def contornos():
    dados = None
    for url in URLS * 2:
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                bruto = r.read()
        except OSError as erro:
            print(f"Aviso: mapa: {url}: {erro}")
            continue
        if hashlib.sha256(bruto).hexdigest() == SHA:
            dados = json.loads(bruto)
            break
        print(f"Aviso: mapa: {url}: conteúdo diferente do esperado")
    if not dados:
        return ""
    (sx, sy), (tx, ty) = dados["transform"]["scale"], dados["transform"]["translate"]
    arcos = []
    for arco in dados["arcs"]:
        x = y = 0
        pts = []
        for i, (dx, dy) in enumerate(arco):
            x, y = x + dx, y + dy
            lon, lat = x * sx + tx, y * sy + ty
            if not pts or i == len(arco) - 1 or math.dist(pts[-1], (lon, lat)) > .7:
                pts.append((lon, lat))
        arcos.append(pts)
    d = []
    for g in dados["objects"]["countries"]["geometries"]:
        if g.get("id") == "010":  # Antárctida
            continue
        for pol in [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]:
            pts = []
            for i in pol[0]:
                pts += arcos[i] if i >= 0 else arcos[~i][::-1]
            volta, seguidos = 0, []
            for k, (lon, lat) in enumerate(pts):  # países que passam a linha de mudança de data
                if k and abs(lon - pts[k - 1][0]) > 180:
                    volta += 360 if lon < 0 else -360
                seguidos.append((lon + volta, lat))
            if min(p[0] for p in seguidos) < -180.5:
                seguidos = [(lon + 360, lat) for lon, lat in seguidos]
            if len(pts) > 4:
                d.append("M" + "L".join("{:.0f} {:.0f}".format(*(10 * c for c in ponto(*p))) for p in seguidos) + "z")
    return "".join(d)


def mapa(ataques):
    grupos = {}
    for a in ataques:
        g = grupos.setdefault(a["pais"], {"pais": a["pais"], "slug": slug(a["pais"]), "total": 0, "confirmados": 0,
                                          "europa": a.get("regiao") == "europa"})
        g["total"] += 1
        g["confirmados"] += str(a.get("confirmado", "")).lower() in ("sim", "parcialmente")
    paises = sorted(grupos.values(), key=lambda g: (-g["total"], g["pais"]))
    europa = [g for g in paises if g["europa"]]
    mundo = [g for g in paises if not g["europa"]]
    if europa:  # no mapa do mundo, a Europa é um só ponto; o detalhe está no mapa ao lado
        mundo.append({"pais": "Europa", "slug": "europa", "total": sum(g["total"] for g in europa),
                      "confirmados": sum(g["confirmados"] for g in europa)})
    for lista, base in ((mundo, 9), (europa, 4)):
        for g in lista:
            if g["pais"] in CENTROS:
                x, y = ponto(*CENTROS[g["pais"]])
                g.update(x=round(x, 1), y=round(y, 1), r=round(min(34, base * (.65 + .55 * math.sqrt(g["total"]))), 1))
            else:
                print(f"Aviso: mapa: falta a posição de {g['pais']!r} em mapa.py")
    return {"contornos": contornos() if paises else "", "paises": paises, "mundo": mundo, "europa": europa}
