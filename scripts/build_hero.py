"""Render the name as islands on a nautical chart. Needs numpy, scipy, contourpy, pillow, fonttools.
usage: build_hero.py Archivo.ttf"""
import io, sys
import numpy as np
from contourpy import contour_generator
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter
from chart import svg

W, H, P = 1280, 600, 60
f = instantiateVariableFont(TTFont(sys.argv[1]), dict(wdth=100, wght=900)); b = io.BytesIO(); f.save(b); b.seek(0)
font = ImageFont.truetype(b, 224)
im = Image.new("L", (W + 2*P, H + 2*P)); d = ImageDraw.Draw(im)
for t, y in (("KABEER", 278), ("KHOSLA", 492)): d.text((P + 58, P + y), t, 255, font=font, anchor="ls")
d.ellipse((P + 1176, P + 478, P + 1236, P + 508), fill=255)          # lighthouse rock
a = np.asarray(im) / 255.
rng = np.random.default_rng(7)
def noise(s):
    z = gaussian_filter(rng.standard_normal(a.shape), s, mode="wrap"); return z / z.std()
coast = gaussian_filter(a, 1.5) + .035 * noise(5)                     # slightly eroded coastline
land = coast > .5
depth = distance_transform_edt(~land) - distance_transform_edt(land)
depth = gaussian_filter(depth, 1.3)
far = np.clip(depth / 60, 0, 1)
depth = np.maximum(depth + far * (11 * noise(26) + 9 * noise(60)), .6 * depth)   # noise must not raise new islands
gx = np.arange(W + 2*P) - P; gy = np.arange(H + 2*P) - P
cg = contour_generator(gx, gy, depth, fill_type="OuterCode")

def rdp(p, e):
    keep = np.zeros(len(p), bool); keep[[0, -1]] = True; st = [(0, len(p) - 1)]
    while st:
        i, j = st.pop()
        if j - i < 2: continue
        q = p[i+1:j] - p[i]; v = p[j] - p[i]; L = np.hypot(*v)
        dist = np.abs(v[0]*q[:, 1] - v[1]*q[:, 0]) / L if L > 1e-6 else np.hypot(*q.T)
        k = dist.argmax()
        if dist[k] > e: keep[i+1+k] = True; st += [(i, i+1+k), (i+1+k, j)]
    return p[keep]
def path(lines, e=.45, small=14):
    o = []
    for l in lines:
        if len(l) < small: continue
        q = np.rint(rdp(np.asarray(l), e) * 2).astype(int); dlt = np.diff(q, axis=0); g = lambda v: f"{v/2:g}"
        s = f"M{g(q[0][0])} {g(q[0][1])}l" + " ".join(f"{g(x)} {g(y)}" for x, y in dlt)
        o.append(s + ("z" if np.allclose(l[0], l[-1]) else ""))
    return "".join(o)

bands = ""
for lv, tok in ((58, "s1"), (34, "s2"), (15, "s3")):   # filled shallows, deepest first
    polys = cg.filled(-1e6, lv)[0]; rings = []
    for pts, codes in zip(*cg.filled(-1e6, lv)):
        idx = np.flatnonzero(codes == 1).tolist() + [len(pts)]
        rings += [pts[i:j] for i, j in zip(idx, idx[1:])]
    bands += f'<path d="{path(rings)}" fill="{{{{{tok}}}}}" fill-rule="evenodd"/>'
lines = ""
for i, lv in enumerate((8, 15, 24, 34, 46, 58, 72, 88, 106)):
    p = path(cg.lines(lv))
    if p: lines += f'<path class="c" style="animation-delay:{i*.42-4:.2f}s" d="{p}"/>'
isl = path(cg.lines(0), .3)

# soundings: depths in open water, spaced apart
S, pts = "", []
for x, y in rng.uniform((24, 24), (W - 60, H - 24), (4000, 2)):
    v = depth[int(y) + P, int(x) + P]
    if v < 24 or (x > 1070 and y < 260) or (x > 1110 and y > 370) or y > 530: continue
    if all((x-u)**2 + (y-w)**2 > 64**2 for u, w in pts): pts.append((x, y)); S += f'<text font-size="17" style="fill:{{{{soft}}}}" x="{x:.0f}" y="{y:.0f}">{v/4:.0f}</text>'

rose = "".join(f'<path d="M0 0L{r*.17:.1f} {-r*.17:.1f}L0 {-r}z" fill="{{{{ink}}}}" transform="rotate({t})"/><path d="M0 0L{-r*.17:.1f} {-r*.17:.1f}L0 {-r}z" fill="{{{{paper}}}}" stroke="{{{{ink}}}}" transform="rotate({t})"/>'
               for r, ts in ((56, (45, 135, 225, 315)), (84, (0, 90, 180, 270))) for t in ts)
ticks = "".join(f'<path d="M0-{104 if t%30 else 100}V-112" transform="rotate({t})"/>' for t in range(0, 360, 10))
route = "M-60 566C120 540 240 582 420 562S760 545 930 556S1118 540 1128 440S1190 320 1340 310"
body = f"""{bands}<g fill="none" stroke="{{{{line}}}}" stroke-width="1.5">{lines}</g><g class="n">{S}</g>
<path d="{isl}" fill="{{{{landdd}}}}" transform="translate(0 7)"/><path d="{isl}" fill="{{{{land}}}}" stroke="{{{{ink}}}}" stroke-width="2.5"/>
<g class="beam"><path d="M0 0L430-74V74z" fill="url(#b)"/><path d="M0 0L-430-74V74z" fill="url(#b2)"/></g>
<g transform="translate(1172 150) scale(.7)"><g stroke="{{{{mag}}}}" stroke-width="2" fill="none" class="ring"><circle r="112"/>{ticks}</g><g class="rose">{rose}</g></g>
<path d="{route}" fill="none" stroke="{{{{mag}}}}" stroke-width="3" stroke-dasharray="14 9" class="route"/>
<g transform="translate(1206 446)"><path d="M-9 46L-5 4H5L9 46z" fill="{{{{paper}}}}" stroke="{{{{ink}}}}" stroke-width="2"/><path d="M-7.500 28H7.500L6 16H-6z" fill="{{{{mag}}}}"/><circle r="7" fill="{{{{mag}}}}"/><circle r="7" class="lamp" fill="none" stroke="{{{{mag}}}}" stroke-width="2"/></g>
<g class="ship"><g class="bob"><path d="M-46-1L-30 0M-62 6L-34 5" stroke="{{{{paper}}}}" stroke-width="3" stroke-linecap="round"/><path d="M-27-7H29L19 9H-20z" fill="{{{{ink}}}}"/><path d="M-2-11V-52L24-11z" fill="{{{{mag}}}}"/><path d="M-6-11V-45L-24-11z" fill="{{{{paper}}}}" stroke="{{{{ink}}}}" stroke-width="1.500"/></g></g>
<rect x="9" y="9" width="{W-18}" height="{H-18}" rx="11" fill="none" stroke="{{{{ink}}}}" stroke-width="2"/>
<rect x="15" y="15" width="{W-30}" height="{H-30}" rx="7" fill="none" stroke="{{{{ink}}}}" stroke-width="5" stroke-dasharray="40 40"/>
<defs><linearGradient id="b"><stop stop-color="{{{{land}}}}" stop-opacity=".85"/><stop offset="1" stop-color="{{{{land}}}}" stop-opacity="0"/></linearGradient>
<linearGradient id="b2" x1="1" x2="0"><stop stop-color="{{{{land}}}}" stop-opacity=".85"/><stop offset="1" stop-color="{{{{land}}}}" stop-opacity="0"/></linearGradient></defs>"""
css = f"""
.c{{animation:pulse 3.8s linear infinite}}@keyframes pulse{{0%,60%,to{{stroke-opacity:.38;stroke-width:1.3px}}22%{{stroke-opacity:1;stroke-width:3px}}}}
.beam{{transform:translate(1206px,446px);animation:turn 9s linear infinite}}@keyframes turn{{from{{transform:translate(1206px,446px) rotate(0)}}to{{transform:translate(1206px,446px) rotate(360deg)}}}}
.lamp{{animation:lamp 2.2s ease-out infinite}}@keyframes lamp{{to{{transform:scale(4);opacity:0}}}}
.rose{{animation:needle 11s ease-in-out infinite}}@keyframes needle{{0%,to{{transform:rotate(-9deg)}}18%{{transform:rotate(14deg)}}34%{{transform:rotate(-4deg)}}52%{{transform:rotate(8deg)}}75%{{transform:rotate(-13deg)}}}}
.ring{{animation:spin 90s linear infinite}}@keyframes spin{{to{{transform:rotate(-360deg)}}}}
.route{{animation:dash 1.6s linear infinite}}@keyframes dash{{to{{stroke-dashoffset:-23}}}}
.ship{{offset-path:path("{route}");offset-rotate:0deg;offset-distance:46%;animation:sail 26s linear infinite}}@keyframes sail{{from{{offset-distance:0%}}to{{offset-distance:100%}}}}
.bob{{animation:bob 2.4s ease-in-out infinite alternate}}@keyframes bob{{from{{transform:rotate(-5deg) translateY(-2px)}}to{{transform:rotate(5deg) translateY(2px)}}}}
"""
svg("hero", W, H, body, css, "Kabeer Khosla, drawn as two rows of islands on a nautical chart, with a turning lighthouse beam and a small boat sailing past")
