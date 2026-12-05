#!/usr/bin/env python3
"""Dress the catalog in a brand: palette, font, the three text scenes and the tile names.

Usage: theme_catalog.py catalog.html brand.json out.html

brand.json (all keys optional):
{
 "name": "Acme",
 "font": "Space Grotesk",
 "colors": {"ink":"#0b0b0d","bg":"#f4f4f6","accent":"#cc4a26","tint":"#f3d9d0",
            "muted":"#6b6f7b","line":"#cfd2da","line2":"#e3e5ea","soft":"#eceef3"},
 "texts": [["Line one","line two"],["Second text"],["Third","text"]],   (kinetic, soft blur, scale in)
 "texts_masked": [["Line one"],["Second"],["Third"]],   (masked rise 2.4, falls back to texts)
 "ring_titles": {"w1": [["Line one"],["line two"]]},   (card ring 3.1, optional w2 and w3)
 "device_texts": {"phone":["Two short","lines."],"desktop":["Two short","lines."]},
 "x_texts": {"logo":[["Title line one"],["line two"]], "ring":[["Ring line one"],["line two"]], "name":"Acme", "url":"www.acme.com"}   (1.7, 11.4, the wordmark, the end-shot URL)
}
The scenes keep their motion. Only colours, font and words change.
"""
import json, re, sys
NEUTRAL = {"ink":"#14151A","bg":"#F3F3F6","accent":"#CC4A26","tint":"#F3D9D0",
           "muted":"#6B6F7B","line":"#CFD2DA","line2":"#E3E5EA","soft":"#ECEEF3"}
src, cfg_path, out = sys.argv[1:4]
s = open(src, encoding="utf-8").read()
cfg = json.load(open(cfg_path, encoding="utf-8"))
for k, new in cfg.get("colors", {}).items():
    if k in NEUTRAL and new.lower() != NEUTRAL[k].lower():
        s = re.sub(re.escape(NEUTRAL[k]), new, s, flags=re.I)
f = cfg.get("font")
if f:
    s = s.replace("family=Rubik:wght@300..900", "family=" + f.replace(" ", "+") + ":wght@300..700")
    s = re.sub(r"\bRubik\b", f, s)
t = cfg.get("texts")
if t:
    js = json.dumps(t, ensure_ascii=False).replace('"', "'")
    s, n1 = re.subn(r"const TXT=\[.*?\], WIN=", lambda m: "const TXT=" + js + ", WIN=", s, count=1, flags=re.S)
    jm = json.dumps(cfg.get("texts_masked", t), ensure_ascii=False).replace('"', "'")
    s, n2 = re.subn(r"const P=\[(?:\[(?:'[^']*',?)+\],?)+\],W4=", lambda m: "const P=" + jm + ",W4=", s, count=1, flags=re.S)
    if n1 != 1 or n2 != 1:
        sys.exit("text blocks not found: %d %d" % (n1, n2))
dt = cfg.get("device_texts")
if dt:
    old = "(phone?['Every detail','moves.']:['Brand in','motion.'])"
    if old not in s:
        sys.exit("device text block not found")
    s = s.replace(old, "(phone?" + json.dumps(dt["phone"]) + ":" + json.dumps(dt["desktop"]) + ")")
xt = cfg.get("x_texts") or {}
for key, const in (("logo", "XT_LOGO"), ("ring", "XT_RING")):
    if key in xt:
        s, nn = re.subn(r"const " + const + r"=\[\[.*?\]\]", lambda m, k=key, c=const: "const " + c + "=" + json.dumps(xt[k], ensure_ascii=False).replace('"', "'"), s, count=1, flags=re.S)
        if nn != 1:
            sys.exit("x_texts " + key + " not found")
if "name" in xt:
    s = s.replace("XT_NAME='Brand'", "XT_NAME=" + json.dumps(xt["name"], ensure_ascii=False).replace('"', "'"), 1)
if "url" in xt:
    s = s.replace("XT_URL=''", "XT_URL=" + json.dumps(xt["url"], ensure_ascii=False).replace('"', "'"), 1)
rt = cfg.get("ring_titles") or {}
for rid, lines in rt.items():
    s, nn = re.subn(r"(\{id:'" + re.escape(rid) + r"',lines:)\[\[.*?\]\](,kinds:)", lambda m: m.group(1) + json.dumps(lines, ensure_ascii=False).replace('"', "'") + m.group(2), s, count=1, flags=re.S)
    if nn != 1:
        sys.exit("ring title block not found: " + rid)
n = cfg.get("name")
if n:
    s = re.sub(r"\b(Brand|App|Web) ([A-H])\b", lambda m: n + " " + m.group(2), s)
    s = s.replace("Brand name", n)
open(out, "w", encoding="utf-8").write(s)
print("ok", out)
