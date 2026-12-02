"""Gera os 36 cartões de alto contraste da Canção de Acalanta (SVG) e uma página HTML para virar PDF.

Fases (o que a visão do bebê enxerga melhor em cada idade):
  0–3 meses : preto e branco, formas grandes
  3–6 meses : preto, branco e vermelho
  6–12 meses: cores fortes, objetos e bichinhos com nome

Uso: python3 gerar_cartoes.py   (cria svg/ e imprimir.html nesta pasta)
"""
import math, os, json

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "svg")
os.makedirs(OUT, exist_ok=True)

K, W, R = "#111111", "#FFFFFF", "#E32B2B"
Y, B, G, O, P, LB = "#FFC72C", "#1E5BD8", "#22A55B", "#FF8A1F", "#9B4DCA", "#4FC3F7"
S = 1000  # tamanho do cartão


def svg(body, bg=W):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">'
            f'<rect width="{S}" height="{S}" fill="{bg}"/>{body}</svg>')


def circle(cx, cy, r, f): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{f}"/>'
def rect(x, y, w, h, f, rx=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"/>'
def path(d, f, stroke=None, sw=0):
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{f}"{s}/>'
def ellipse(cx, cy, rx, ry, f, rot=0): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" transform="rotate({rot} {cx} {cy})"/>'


def star_d(cx, cy, ro, ri, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = ro if i % 2 == 0 else ri
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


def heart_d(cx, cy, s):
    return (f"M{cx},{cy + s * 0.9} C{cx - s * 1.6},{cy - s * 0.1} {cx - s * 0.9},{cy - s * 1.3} {cx},{cy - s * 0.45} "
            f"C{cx + s * 0.9},{cy - s * 1.3} {cx + s * 1.6},{cy - s * 0.1} {cx},{cy + s * 0.9} Z")


def crescent(cx, cy, r, f, bg):
    return circle(cx, cy, r, f) + circle(cx + r * 0.45, cy - r * 0.2, r * 0.85, bg)


def cloud(cx, cy, s, f):
    return (circle(cx - s * 0.9, cy, s * 0.6, f) + circle(cx, cy - s * 0.35, s * 0.85, f) +
            circle(cx + s * 0.9, cy, s * 0.65, f) + rect(cx - s * 0.9, cy, s * 1.8, s * 0.6, f))


def panda_face(cx, cy, s, bow=None):
    out = circle(cx - s * 0.75, cy - s * 0.75, s * 0.38, K) + circle(cx + s * 0.75, cy - s * 0.75, s * 0.38, K)
    out += circle(cx, cy, s, W) + f'<circle cx="{cx}" cy="{cy}" r="{s}" fill="none" stroke="{K}" stroke-width="{s * 0.06}"/>'
    out += ellipse(cx - s * 0.38, cy - s * 0.05, s * 0.22, s * 0.32, K, 25) + ellipse(cx + s * 0.38, cy - s * 0.05, s * 0.22, s * 0.32, K, -25)
    out += circle(cx - s * 0.35, cy - s * 0.1, s * 0.08, W) + circle(cx + s * 0.35, cy - s * 0.1, s * 0.08, W)
    out += ellipse(cx, cy + s * 0.3, s * 0.14, s * 0.1, K)
    out += path(f"M{cx - s * 0.18},{cy + s * 0.48} Q{cx},{cy + s * 0.62} {cx + s * 0.18},{cy + s * 0.48}", "none", K, s * 0.05)
    if bow:
        by = cy + s * 1.08
        out += path(f"M{cx},{by} L{cx - s * 0.4},{by - s * 0.22} L{cx - s * 0.4},{by + s * 0.22} Z", bow)
        out += path(f"M{cx},{by} L{cx + s * 0.4},{by - s * 0.22} L{cx + s * 0.4},{by + s * 0.22} Z", bow)
        out += circle(cx, by, s * 0.1, bow)
    return out


cards = []  # (fase, id, nome, canção, svg)


def add(phase, cid, name, song, body, bg=W):
    cards.append({"fase": phase, "id": cid, "nome": name, "cancao": song, "svg": svg(body, bg)})


C = S / 2
# ---------- Fase 1: 0–3 meses (preto e branco) ----------
add(1, "alvo", "Alvo", "Ninho de Estrelas", "".join(circle(C, C, r, K if i % 2 == 0 else W) for i, r in enumerate(range(440, 0, -80))))
add(1, "listras", "Listras", "Barquinho de Sono", "".join(rect(x, 0, 62, S, K) for x in range(31, S, 125)))
add(1, "xadrez", "Xadrez", "Boa Noite, Mundo", "".join(rect(x * 167, y * 167, 167, 167, K) for x in range(6) for y in range(6) if (x + y) % 2 == 0))
spiral = " ".join(f"{'M' if i == 0 else 'L'}{C + (8 + i * 1.6) * math.cos(i * 0.12):.1f},{C + (8 + i * 1.6) * math.sin(i * 0.12):.1f}" for i in range(260))
add(1, "espiral", "Espiral", "Lua de Algodão", path(spiral, "none", K, 46))
add(1, "lua", "Lua", "Lua de Algodão", crescent(C - 40, C, 330, K, W) + path(star_d(760, 240, 70, 30), K) + path(star_d(800, 720, 50, 22), K))
add(1, "estrela", "Estrela", "Ninho de Estrelas", path(star_d(C, C + 30, 430, 180), K))
add(1, "rosto", "Rostinho", "Colo de Mãe, Colo de Pai",
    f'<circle cx="{C}" cy="{C}" r="400" fill="none" stroke="{K}" stroke-width="40"/>' + circle(350, 400, 70, K) + circle(650, 400, 70, K) +
    path(f"M300,620 Q500,800 700,620", "none", K, 40))
add(1, "panda", "Panda Lalá", "Dorme, Pandinha", panda_face(C, C + 40, 330))
add(1, "ondas", "Ondas", "Barquinho de Sono", "".join(path(" ".join(f"{'M' if x == 0 else 'L'}{x},{y + 60 * math.sin(x / 80)}" for x in range(0, S + 20, 20)), "none", K, 42) for y in range(130, 1000, 150)))
add(1, "bolinhas", "Bolinhas", "Chuva Mansinha", "".join(circle(x, y, 55, K) for x in range(125, S, 250) for y in range(125, S, 250)) + "".join(circle(x, y, 25, K) for x in range(250, S - 100, 250) for y in range(250, S - 100, 250)))
add(1, "coracao", "Coração", "Colo de Mãe, Colo de Pai", path(heart_d(C, C + 40, 300), K))
add(1, "nuvem", "Nuvem", "Chuva Mansinha", cloud(C, 430, 240, K) + "".join(path(f"M{x},{650} q-25,60 0,90 q25,-30 0,-90", K) for x in (330, 500, 670)))

# ---------- Fase 2: 3–6 meses (preto, branco e vermelho) ----------
rays = "".join(rect(C - 22, 40, 44, 150, K, 22).replace("/>", f' transform="rotate({a} {C} {C})"/>') for a in range(0, 360, 30))
add(2, "sol", "Sol", "Boa Noite, Mundo", rays + circle(C, C, 260, R) + circle(C, C, 150, K))
add(2, "joaninha", "Joaninha", "Boa Noite, Mundo", circle(C, 280, 130, K) + ellipse(C, 560, 330, 360, R) + rect(C - 12, 220, 24, 700, K) +
    "".join(circle(x, y, 60, K) for x, y in [(330, 470), (670, 470), (300, 680), (700, 680), (420, 820), (580, 820)]))
add(2, "morango", "Morango", "Dança do Panda Lalá", path(f"M{C},900 C180,650 200,330 {C},330 C800,330 820,650 {C},900 Z", R) +
    path(star_d(C, 300, 200, 80, 6), K) + "".join(ellipse(x, y, 14, 24, W) for x, y in [(400, 450), (600, 450), (500, 550), (380, 620), (620, 620), (500, 720), (450, 820), (550, 820)]))
add(2, "peixe", "Peixinho", "Barquinho de Sono", ellipse(470, C, 330, 220, K) + path("M760,500 L930,340 L930,660 Z", R) +
    "".join(rect(x, 300, 50, 400, W) for x in (330, 450, 570)) + circle(260, 450, 50, W) + circle(260, 450, 24, K))
add(2, "borboleta", "Borboleta", "Estica a Girafa", ellipse(330, 380, 210, 250, R, -20) + ellipse(670, 380, 210, 250, R, 20) +
    ellipse(350, 700, 150, 170, K, 20) + ellipse(650, 700, 150, 170, K, -20) + ellipse(C, C + 40, 45, 300, K) +
    circle(330, 380, 70, W) + circle(670, 380, 70, W) + path("M480,250 Q420,120 360,110 M520,250 Q580,120 640,110", "none", K, 22))
add(2, "maca", "Maçã", "Dança do Panda Lalá", path("M500,330 C300,220 140,420 220,640 C280,820 420,900 500,840 C580,900 720,820 780,640 C860,420 700,220 500,330 Z", R) +
    rect(485, 170, 30, 170, K, 15) + ellipse(600, 220, 110, 55, K, -25) + ellipse(360, 480, 45, 90, W, 25))
add(2, "casinha", "Casinha", "Boa Noite, Mundo", path("M150,470 L500,160 L850,470 Z", R) + rect(220, 470, 560, 400, K) + rect(430, 640, 140, 230, W) + rect(280, 540, 110, 110, W) + rect(610, 540, 110, 110, W))
add(2, "balao", "Balão", "Estrela Guia", ellipse(C, 400, 260, 320, R) + ellipse(410, 290, 50, 100, W, 25) + path("M470,720 L530,720 L500,760 Z", K) + path("M500,760 Q440,840 520,900 Q580,950 500,990", "none", K, 16))
petals = "".join(f'<g transform="rotate({i * 45} {C} {C})">' + ellipse(C, 260, 110, 190, R if i % 2 == 0 else K) + "</g>" for i in range(8))
add(2, "flor", "Flor", "Chuva Mansinha", petals + circle(C, C, 150, W) + circle(C, C, 90, K))
add(2, "coracao-listrado", "Coração listrado", "Colo de Mãe, Colo de Pai",
    f'<defs><clipPath id="h"><path d="{heart_d(C, C + 40, 320)}"/></clipPath></defs><g clip-path="url(#h)">' + "".join(rect(0, y, S, 50, R if (y // 100) % 2 == 0 else K) for y in range(0, S, 50)) + "</g>")
add(2, "panda-laco", "Panda de laço", "Dorme, Pandinha", panda_face(C, C - 20, 300, bow=R))
add(2, "pirulito", "Pirulito", "Dança do Panda Lalá", rect(485, 560, 30, 400, K, 15) + circle(C, 380, 280, R) +
    path(" ".join(f"{'M' if i == 0 else 'L'}{C + (6 + i * 1.05) * math.cos(i * 0.13):.1f},{380 + (6 + i * 1.05) * math.sin(i * 0.13):.1f}" for i in range(250)), "none", W, 30))

# ---------- Fase 3: 6–12 meses (cores e nomes) ----------
add(3, "lua-cor", "Lua", "Lua de Algodão", crescent(C - 40, C, 330, Y, "#16318F") + path(star_d(770, 250, 70, 30), W) + path(star_d(790, 730, 45, 20), W), bg="#16318F")
add(3, "sol-cor", "Sol", "Boa Noite, Mundo", "".join(rect(C - 25, 50, 50, 140, O, 25).replace("/>", f' transform="rotate({a} {C} {C})"/>') for a in range(0, 360, 30)) + circle(C, C, 270, Y) + circle(410, 450, 30, K) + circle(590, 450, 30, K) + path("M400,580 Q500,670 600,580", "none", K, 26), bg=LB)
add(3, "peixe-cor", "Peixe", "Barquinho de Sono", ellipse(470, C, 320, 210, O) + path("M750,500 L920,340 L920,660 Z", O) + circle(270, 450, 50, W) + circle(270, 450, 25, K) + path("M560,330 Q620,500 560,670", "none", Y, 30), bg=B)
add(3, "passaro", "Passarinho", "Boa Noite, Mundo", circle(C, 540, 300, Y) + circle(650, 360, 170, Y) + path("M800,340 L920,380 L800,420 Z", O) + circle(690, 330, 30, K) + ellipse(420, 560, 190, 110, O, -20), bg=LB)
add(3, "arvore", "Árvore", "Chuva Mansinha", rect(450, 560, 100, 380, "#7A4A23", 20) + circle(500, 380, 260, G) + circle(330, 470, 160, G) + circle(670, 470, 160, G) + "".join(circle(x, y, 32, R) for x, y in [(420, 330), (600, 420), (500, 520), (320, 500), (680, 520)]), bg="#FFF6D8")
add(3, "barco", "Barquinho", "Barquinho de Sono", path("M170,620 L830,620 L700,800 L300,800 Z", R) + rect(490, 200, 20, 420, K) + path("M510,220 L510,580 L760,580 Z", W) + path("M490,260 L490,580 L280,580 Z", Y) +
    path(" ".join(f"{'M' if x == 0 else 'L'}{x},{860 + 25 * math.sin(x / 50)}" for x in range(0, S + 20, 20)) + " L1000,1000 L0,1000 Z", B), bg=LB)
add(3, "arco-iris", "Arco-íris", "Estrela Guia", "".join(f'<circle cx="{C}" cy="780" r="{r}" fill="none" stroke="{c}" stroke-width="60"/>' for r, c in zip(range(420, 100, -60), [R, O, Y, G, B, P])) + rect(0, 780, S, 220, "#FFF6D8") + cloud(250, 760, 110, W) + cloud(750, 760, 110, W), bg="#FFF6D8")
add(3, "bola", "Bola", "Pula Sapinho", circle(C, C, 380, W) + f'<defs><clipPath id="b"><circle cx="{C}" cy="{C}" r="380"/></clipPath></defs><g clip-path="url(#b)">' + rect(0, 120, S, 150, R) + rect(0, 425, S, 150, Y) + rect(0, 730, S, 150, B) + "</g>" + f'<circle cx="{C}" cy="{C}" r="380" fill="none" stroke="{K}" stroke-width="16"/>', bg=G)
add(3, "estrela-cor", "Estrela", "Ninho de Estrelas", path(star_d(C, C + 30, 420, 180), Y) + circle(420, 470, 30, K) + circle(580, 470, 30, K) + path("M430,580 Q500,640 570,580", "none", K, 22), bg=P)
add(3, "panda-cor", "Panda Lalá", "Dorme, Pandinha", panda_face(C, C + 30, 320, bow=G), bg="#BFE3C6")
add(3, "pato", "Patinho", "Pula Sapinho", ellipse(470, 620, 300, 200, Y) + circle(640, 380, 170, Y) + path("M780,370 L920,410 L780,450 Z", O) + circle(680, 340, 28, K) + ellipse(400, 600, 160, 90, "#F2B705", -15) +
    path(" ".join(f"{'M' if x == 0 else 'L'}{x},{860 + 20 * math.sin(x / 45)}" for x in range(0, S + 20, 20)) + " L1000,1000 L0,1000 Z", B), bg=LB)
add(3, "sapinho", "Sapinho", "Pula Sapinho", ellipse(C, 620, 330, 240, G) + circle(360, 380, 110, G) + circle(640, 380, 110, G) + circle(360, 370, 60, W) + circle(640, 370, 60, W) + circle(360, 380, 30, K) + circle(640, 380, 30, K) + path("M360,640 Q500,760 640,640", "none", K, 22), bg="#FFF6D8")

# ---------- Saída ----------
for c in cards:
    with open(os.path.join(OUT, f"{c['fase']}-{c['id']}.svg"), "w", encoding="utf-8") as f:
        f.write(c["svg"])

FASES = {1: "0 a 3 meses · preto e branco", 2: "3 a 6 meses · preto, branco e vermelho", 3: "6 a 12 meses · cores e nomes"}
pages = []
for c in cards:
    label = f'<div class="lab"><b>{c["nome"]}</b><span>Canção: {c["cancao"]} · Fase {c["fase"]} ({FASES[c["fase"]]})</span></div>'
    pages.append(f'<section class="page"><div class="card">{c["svg"]}</div>{label}</section>')
html = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Cartões de alto contraste · Canção de Acalanta</title>
<style>@page{size:A4;margin:0}body{margin:0;font-family:Fredoka,Nunito,Arial,sans-serif}
.page{width:210mm;height:297mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10mm;page-break-after:always}
.card{width:180mm;height:180mm;outline:1px dashed #bbb;outline-offset:3mm}.card svg{width:100%;height:100%;display:block}
.lab{text-align:center;color:#333}.lab b{display:block;font-size:22pt}.lab span{font-size:10pt;color:#777}
.cover{background:#16318F;color:#fff}.cover h1{font-size:40pt;margin:0}.cover p{font-size:13pt;max-width:150mm;text-align:center;line-height:1.5}</style></head><body>
<section class="page cover"><h1>Cartões de alto contraste</h1><p>Canção de Acalanta · 36 cartões em 3 fases.<br>Recorte na linha pontilhada. Mostre o cartão a uns 20–30 cm do rosto do bebê, por poucos minutos, sempre com você junto. Combine com a canção indicada no app.</p></section>
""" + "\n".join(pages) + "</body></html>"
with open(os.path.join(HERE, "imprimir.html"), "w", encoding="utf-8") as f:
    f.write(html)
with open(os.path.join(HERE, "cartoes.json"), "w", encoding="utf-8") as f:
    json.dump([{k: v for k, v in c.items() if k != "svg"} for c in cards], f, ensure_ascii=False, indent=1)
print(len(cards), "cartões gerados")
