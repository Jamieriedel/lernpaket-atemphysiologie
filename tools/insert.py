#!/usr/bin/env python3
"""Neue Zettel (und optional ein neues Kapitel, einen neuen Teil, neue Themen) in index.html einfügen.

Aufruf:  python3 tools/insert.py neu.json [index.html]

neu.json:
{
  "part":    {"id": "D", "name": "Teil D · ...", "who": "Seminar TT.MM. · Folien „...“"},      # optional, neuer Teil
  "topics":  {"schluessel": {"n": "Anzeigename", "c": "#rrggbb"}},                          # optional, neue Themen
  "chapter": {"id": "k11", "part": "D", "short": "Kurz", "title": "Titel",
              "src": ["Folien ... S. 1–10", "Meeting „...“"], "goals": ["..."]},           # optional, neues Kapitel
  "add_to":  "k10",                                                                          # optional, statt chapter: an bestehendes Kapitel anhängen
  "zettel": [
    {"id": "b11z1", "title": "...", "topic": "schluessel",
     "lines": ["Zeile mit ==Markierung==", "[Zusatz] eigene Ergänzung"],
     "merke": "optional", "sketch": "optional, Name aus SK",
     "open": "optional, Standard: Entwurf aus Folie + Transkript",
     "cards": [{"q": "Frage?", "a": "Antwort."}]}
  ]
}
Karten-IDs werden automatisch vergeben: <zettel-id>k1, k2, ...
Danach immer: node tools/check.js
"""
import json, re, sys

spec = json.load(open(sys.argv[1], encoding="utf-8"))
path = sys.argv[2] if len(sys.argv) > 2 else "index.html"
s = open(path, encoding="utf-8").read()
js = lambda x: json.dumps(x, ensure_ascii=False)

def once(old, new):
    global s
    if s.count(old) != 1:
        sys.exit(f"Ankerstelle nicht eindeutig gefunden ({s.count(old)}x): {old[:60]!r}")
    s = s.replace(old, new)

existing = set(re.findall(r'\{id:"(b\d+z\d+)"', s))
zs = spec.get("zettel", [])
for z in zs:
    if z["id"] in existing:
        sys.exit("Zettel-ID gibt es schon: " + z["id"])

# Themen
for key, t in (spec.get("topics") or {}).items():
    i = s.find("const TOPICS={"); j = s.find("}};", i)
    if f"{key}:{{" in s[i:j + 3]:
        sys.exit("Thema gibt es schon: " + key)
    s = s[:j + 1] + f",{key}:{{n:{js(t['n'])},c:{js(t['c'])}}}" + s[j + 1:]

# Zettel
out = []
for z in zs:
    o = f'  ,{{id:{js(z["id"])},title:{js(z["title"])},topic:{js(z["topic"])},'
    if z.get("sketch"): o += f'sketch:{js(z["sketch"])},'
    o += f'open:{js(z.get("open", "Entwurf aus Folie + Transkript"))},lines:{js(z["lines"])},'
    if z.get("merke"): o += f'\n   merke:{js(z["merke"])},'
    cards = ",".join(f'{{id:{js(z["id"] + "k" + str(n + 1))},q:{js(c["q"])},a:{js(c["a"])}}}' for n, c in enumerate(z["cards"]))
    out.append(o + f"\n   cards:[{cards}]}}")
if out:
    once(" ];\n/* Lernpfad", "\n".join(out) + "\n ];\n/* Lernpfad")

# Teil
if spec.get("part"):
    p = spec["part"]
    once("}];\nconst CHAP", f'}},\n {{id:{js(p["id"])},name:{js(p["name"])},who:{js(p["who"])}}}];\nconst CHAP')

ids = [z["id"] for z in zs]
# Kapitel
if spec.get("chapter"):
    c = spec["chapter"]
    entry = (f'{{id:{js(c["id"])},part:{js(c["part"])},short:{js(c["short"])},title:{js(c["title"])},ids:{js(ids)},\n'
             f'  src:{js(c.get("src", []))},goals:{js(c.get("goals", []))}}}')
    once("}];\nconst BLOCKS", "},\n " + entry + "];\nconst BLOCKS")
elif spec.get("add_to") and ids:
    m = re.search(r'\{id:"' + re.escape(spec["add_to"]) + r'",[^\n]*?ids:\[([^\]]*)\]', s)
    if not m: sys.exit("Kapitel nicht gefunden: " + spec["add_to"])
    inner = m.group(1) + ("," if m.group(1).strip() else "") + ",".join(js(i) for i in ids)
    s = s[:m.start(1)] + inner + s[m.end(1):]
elif ids:
    sys.exit("Bitte 'chapter' oder 'add_to' angeben, sonst hängen die Zettel in keinem Kapitel.")

open(path, "w", encoding="utf-8").write(s)
print(f"{len(zs)} Zettel eingefügt." + (" Neues Kapitel " + spec["chapter"]["id"] if spec.get("chapter") else ""))
