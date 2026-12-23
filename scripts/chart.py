"""Shared palette and SVG wrapper. Standard library only: the nightly Action uses it."""
import html, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
GLYPHS = json.loads((ROOT / "scripts/glyphs.json").read_text())
# Nautical chart colours: buff land, blue shallows, magenta annotations. Dark is the night chart.
THEMES = {
    "light": dict(sea="#e9f5fb", s1="#d3eaf6", s2="#b9ddf0", s3="#98cbe6", s4="#74b4d8", line="#2f7ba3", ink="#0f2f40",
                  soft="#41687c", land="#f6d981", landd="#d9b04b", landdd="#b98f30", landt="#0f2f40", green="#a9c77f", mag="#b80f7d", paper="#ffffff"),
    "dark": dict(sea="#06202f", s1="#0a2a3d", s2="#0e374e", s3="#134763", s4="#1b5c7d", line="#4c9cc2", ink="#e8f3f7",
                 soft="#93b7c7", land="#edcb6b", landd="#b98f35", landdd="#80611f", landt="#0f2f40", green="#6f9a5b", mag="#ff62bd", paper="#0f3247"),
}
def outline(m):
    """Turn one <text> element into a <path>."""
    a = dict(re.findall(r'([\w-]+)="([^"]*)"', m[1])); font = GLYPHS["wide" if a.get("class") == "w" else "text"]
    chars = [font[c] for c in html.unescape(m[2])]
    size = float(a["font-size"]) / 1000; width = sum(c[0] for c in chars)
    x = -width * {"start": 0, "middle": .5, "end": 1}[a.get("text-anchor", "start")]; d = []
    r = lambda v: f"{v * size:.1f}".rstrip("0").rstrip(".").replace("-0.", "-.") or "0"
    for adv, ops in chars:
        for op in ops: d.append(op[0] + " ".join(r(v + x) if i % 2 == 0 else r(-v) for i, v in enumerate(op[1:])))
        x += adv
    fill = a.get("style", "fill:{{ink}}").removeprefix("fill:")
    return f'<path transform="translate({a["x"]} {a["y"]})" fill="{fill}" d="{"".join(d)}"/>'
def svg(name, w, h, body, css="", alt="", rx=18):
    """body and css use {{token}} for palette colours; writes one file per theme."""
    body = re.sub(r"<text ([^>]*)>([^<]*)</text>", outline, body)
    for theme, pal in THEMES.items():
        s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
             f"<title>{html.escape(alt)}</title><style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>"
             f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#frame)">'
             f'<rect width="{w}" height="{h}" fill="{{{{sea}}}}"/>{body}</g></svg>')
        for k, v in pal.items(): s = s.replace("{{" + k + "}}", v)
        assert "{{" not in s, s[s.index("{{"):][:40]
        (ROOT / "assets" / f"{name}-{theme}.svg").write_text(s)
