"""Keep rowing: one wandering line per contribution in the last year. Each one drifts until it
hits a letter and stops there, so the words are drawn by what ran into them. Standard library only."""
import json, math, os, random, sys, urllib.request
from draw import *
LOGIN, H = "APT-KK", 880
Q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}' % LOGIN

def fetch():
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": Q}).encode(),
                               {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
    with urllib.request.urlopen(r, timeout=30) as f: d = json.load(f)
    if d.get("errors"): sys.exit(str(d["errors"]))
    return d["data"]["user"]["contributionsCollection"]["contributionCalendar"]

cal = fetch()
days = [d for w in cal["weeks"] for d in w["contributionDays"]]
total = sum(d["contributionCount"] for d in days)
random.seed(days[-1]["date"])                 # a new sea every night, the same one if it is redrawn

# the letters, as edges, then as rows of a grid
def edges(s, x, y, size):
    out, k = [], size / 1000
    for c in s:
        adv, ops = GLYPHS["wide"][c]
        for op in ops:
            p = [(x + op[i] * k, y - op[i + 1] * k) for i in range(1, len(op), 2)]
            if op[0] == "M": start = cur = p[0]
            elif op[0] == "L": out.append((cur, p[0])); cur = p[0]
            elif op[0] == "Q":
                a = cur
                for t in (.25, .5, .75, 1):
                    q = tuple((1-t)**2 * a[j] + 2*t*(1-t) * p[0][j] + t*t * p[1][j] for j in (0, 1)); out.append((cur, q)); cur = q
            else: out.append((cur, start)); cur = start
        x += adv * k
    return out
def fit(s): return 1200 * 1000 / width(s, 1000, "wide")
K, R = min(330, fit("keep")), fit("rowing")
WORDS = (("keep", 34, 392, K), ("rowing", 34, 674, R))
E = [e for w in WORDS for e in edges(*w)]
G = 2
grid = [bytearray(W // G + 1) for _ in range(H // G + 1)]
for j, row in enumerate(grid):
    y, xs = j * G + .01, []
    for (x1, y1), (x2, y2) in E:
        if (y1 > y) != (y2 > y): xs.append((x1 + (y - y1) * (x2 - x1) / (y2 - y1), 1 if y2 > y1 else -1))
    n, xs = 0, sorted(xs)
    for (a, d), (b, _) in zip(xs, xs[1:]):
        n += d
        if n:
            for i in range(max(0, math.ceil(a / G)), min(W // G, int(b / G)) + 1): row[i] = 1
TOP, SEA = 104, 800                            # the captions sit outside these lines
def rock(x, y): return 0 <= x < W and TOP <= y < SEA and grid[int(y / G)][int(x / G)]

def row():
    """Set off from open water, wander, stop at the first letter. Try again if it leaves the page."""
    while True:
        x, y = random.uniform(-20, W + 20), random.uniform(TOP, SEA)
        if rock(x, y): continue
        a, turn, trail = random.uniform(0, 6.283), 0, []
        for _ in range(160):
            turn = .85 * turn + random.gauss(0, .035); a += turn
            trail.append((x, y)); x += 3 * math.cos(a); y += 3 * math.sin(a)
            if not (-30 < x < W + 30 and TOP < y < SEA): break
            if rock(x, y):
                if len(trail) < 5: break
                return trail[-random.randint(7, 17):]

VIRIDIS = [(68, 1, 84), (65, 68, 135), (42, 120, 142), (34, 168, 132), (122, 209, 81), (253, 231, 37)]
def viridis(t):
    i = min(4, int(t * 5)); f = t * 5 - i
    return "#%02x%02x%02x" % tuple(round(a + (b - a) * f) for a, b in zip(VIRIDIS[i], VIRIDIS[i + 1]))
B = 26                                         # oldest contributions blue, newest yellow
tails, heads = [""] * B, [""] * B
for i in range(total):
    b = i * B // total
    t = row(); (x0, y0), (x1, y1), (x2, y2) = t[0], t[len(t) // 2], t[-1]
    tails[b] += f"M{num(x0)} {num(y0)}Q{num(2*x1 - (x0+x2)/2)} {num(2*y1 - (y0+y2)/2)} {num(x2)} {num(y2)}"
    heads[b] += f"M{num(x2)} {num(y2)}h0"
sea = "".join(f'<g stroke="{viridis(.3 + .7 * b / (B - 1))}"><path class="t" style="animation-delay:{num(b * .45)}s" stroke-width="2.6" d="{tails[b]}"/><path stroke-width="8" d="{heads[b]}"/></g>'
              for b in range(B) if tails[b])
words = "".join(text(x, y, s, size, "#2a0036", "wide") for s, x, y, size in WORDS)
svg("rowing", H, PURPLE, f'{words}<g fill="none" stroke-linecap="round">{sea}</g>'
    + text(40, 76, "everyday is a misery", 44, YELLOW, "wide")
    + text(40, 842, f"{total:,} contributions in the last year. Each line is one of them, stopped where it hit a letter.", 28, "#fff"),
    ".t{stroke-dasharray:70;animation:t 13s infinite}@keyframes t{0%{stroke-dashoffset:70}7%,to{stroke-dashoffset:0}}",
    f"Everyday is a misery, keep rowing. The words are drawn by {total:,} short lines, one for each of my contributions in the last year, each stopped where it ran into a letter.")
