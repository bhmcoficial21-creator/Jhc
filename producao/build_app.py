"""Monta app/index.html a partir de app/src.html, embutindo os cartões e as letras.
Uso: python3 producao/build_app.py
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "app/src.html"), encoding="utf-8").read()
cards_meta = json.load(open(os.path.join(ROOT, "producao/cartoes/cartoes.json"), encoding="utf-8"))
for c in cards_meta:
    c["svg"] = open(os.path.join(ROOT, f"producao/cartoes/svg/{c['fase']}-{c['id']}.svg"), encoding="utf-8").read()
md = open(os.path.join(ROOT, "producao/PROMPTS.md"), encoding="utf-8").read()
songs = []
for m in re.finditer(r'### (0[1-8]) · ([^\n(]+?)(?: \([^)]*\))?\n.*?```\n(.*?)```', md, re.S):
    lines = []
    for ln in m.group(3).split("\n"):
        ln = ln.strip()
        if ln.startswith("["):
            ln = re.sub(r"^\[[^\]]*\]\s*", "", ln)
            if not ln:
                if lines and lines[-1] != "": lines.append("")
                continue
        if not ln:
            if lines and lines[-1] != "": lines.append("")
            continue
        lines.append(ln)
    while lines and lines[-1] == "": lines.pop()
    songs.append({"n": m.group(1), "titulo": m.group(2).strip(), "letra": lines})
out = src.replace("/*CARDS_JSON*/[]", json.dumps(cards_meta, ensure_ascii=False).replace("</", "<\\/")).replace("/*LYRICS_JSON*/[]", json.dumps(songs, ensure_ascii=False))
open(os.path.join(ROOT, "app/index.html"), "w", encoding="utf-8").write(out)
print("app/index.html:", len(out) // 1024, "KB ·", len(cards_meta), "cartões ·", len(songs), "letras")
