"""Text as outlines, and the SVG wrapper. Standard library only: the nightly Action uses it."""
import html, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
GLYPHS = json.loads((ROOT / "scripts/glyphs.json").read_text())
# The six steps matplotlib gives for viridis(0..1). The page runs from the last one down to the first.
YELLOW, GREEN, TEAL, BLUE, INDIGO, PURPLE = "#fde725", "#7ad151", "#22a884", "#2a788e", "#414487", "#440154"
INK, W = "#2a0036", 1280

def num(v): return f"{v:.1f}".rstrip("0").rstrip(".").replace("-0.", "-.") or "0"

def width(s, size, font="text"): return sum(GLYPHS[font][c][0] for c in s) * size / 1000

def text(x, y, s, size, fill=INK, font="text", anchor="start", extra=""):
    k = size / 1000; px = -width(s, 1000, font) * {"start": 0, "middle": .5, "end": 1}[anchor]; o = ""
    for c in s:
        if c != " ": o += f'<use href="#{font[0]}{ord(c)}" x="{num(px)}"/>'
        px += GLYPHS[font][c][0]
    return f'<g fill="{fill}" {extra} transform="translate({num(x)} {num(y)}) scale({k:g} {-k:g})">{o}</g>'

def glyph(ref):
    ops = GLYPHS["wide" if ref[0] == "w" else "text"][chr(int(ref[1:]))][1]
    return f'<path id="{ref}" d="{"".join(o[0] + " ".join(map(str, o[1:])) for o in ops)}"/>'

def svg(name, h, ground, body, css, alt):
    defs = "".join(glyph(r) for r in sorted(set(re.findall(r'href="#([wt]\d+)"', body))))
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img"><title>{html.escape(alt)}</title>'
         f"<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
         f'<rect width="{W}" height="{h}" fill="{ground}"/><defs>{defs}</defs>{body}</svg>')
    (ROOT / "assets" / f"{name}.svg").write_text(s)
    print(name, len(s) // 1024, "KB")
