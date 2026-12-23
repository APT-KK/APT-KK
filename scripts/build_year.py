"""Draw the last year of contributions as an isometric sea with islands. Standard library only."""
import datetime as dt, json, math, os, sys, urllib.request
from chart import svg
LOGIN = "APT-KK"
Q = '{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}}}}' % LOGIN

def fetch():
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": Q}).encode(),
                               {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
    with urllib.request.urlopen(r, timeout=30) as f: d = json.load(f)
    if d.get("errors"): sys.exit(str(d["errors"]))
    return d["data"]["user"]["contributionsCollection"]["contributionCalendar"]

cal = fetch()
weeks = [w["contributionDays"] for w in cal["weeks"]]
days = [d for w in weeks for d in w]
best = max(days, key=lambda d: d["contributionCount"])
active = sum(d["contributionCount"] > 0 for d in days)
run = streak = 0
for d in days:
    run = run + 1 if d["contributionCount"] else 0
    streak = max(streak, run)

WX, WY, DX, DY = 21, 3.7, -15, 9.4          # screen vectors for one week and one day
OX, OY = 122, 190
n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
out, months, seen = [], [], None
flag = ""
for i, w in enumerate(weeks):
    x, y = OX + i * WX, OY + i * WY
    a, b = w[0]["weekday"], w[-1]["weekday"] + 1
    p = lambda k, d: f"{n(x + k*WX + d*DX)} {n(y + k*WY + d*DY)}"
    g = [f'<path d="M{p(0,a)}L{p(1,a)}L{p(1,b)}L{p(0,b)}z" fill="{{{{s{1 + i % 2}}}}}"/>',
         f'<path d="M{p(0,b)}L{p(1,b)}v22L{n(x+b*DX)} {n(y+b*DY+22)}z" fill="{{{{s4}}}}"/>']
    if i == len(weeks) - 1: g.append(f'<path d="M{p(1,a)}L{p(1,b)}v22L{n(x+WX+a*DX)} {n(y+WY+a*DY+22)}z" fill="{{{{s3}}}}"/>')
    for d in w:
        c, k = d["contributionCount"], d["weekday"]
        if not c: continue
        h = 5 + 11 * math.sqrt(c)
        top, front, side = ("mag", "mag", "mag") if d is best else ("land", "landd", "landdd")
        bx, by = x + k * DX, y + k * DY
        dl = f"animation-delay:{i*.035 + k*.03:.2f}s"
        o = (' fill-opacity=".72"', ' fill-opacity=".5"') if d is best else ("", "")
        under = (f'<path d="M0-{n(h)}L{WX} {n(WY-h)}V{WY}L0 0z" fill="{{{{sea}}}}" transform="translate({n(bx+DX)} {n(by+DY)})"/>' if d is best else "")
        g.append(f'<g transform="matrix({WX} {WY} 0 1 {n(bx+DX)} {n(by+DY)})"><rect class="s" style="{dl}" y="-{n(h)}" width="1" height="{n(h)}" fill="{{{{{front}}}}}"/></g>'
                 f'<g transform="matrix({DX} {DY} 0 1 {n(bx+WX)} {n(by+WY)})"><rect class="s" style="{dl}" y="-{n(h)}" width="1" height="{n(h)}" fill="{{{{{side}}}}}"/></g>'
                 f'<path class="t" style="--h:{n(h)}px;{dl}" d="M{n(bx)} {n(by-h)}l{WX} {WY}l{DX} {DY}l{-WX} {-WY}z" fill="{{{{{top}}}}}"/>')
        if d is best:
            fx, fy = bx + (WX + DX) / 2, by + (WY + DY) / 2 - h
            day = dt.date.fromisoformat(d["date"])
            anchor = "end" if i > 30 else "start"; s = -1 if i > 30 else 1
            flag = (f'<g class="k" style="animation-delay:-{i*.13:.2f}s"><g class="f"><path d="M{n(fx)} {n(fy)}v-44" stroke="{{{{mag}}}}" stroke-width="3"/>'
                    f'<path class="p" d="M{n(fx)} {n(fy-44)}l{30*s} 9l{-30*s} 9z" fill="{{{{mag}}}}"/>'
                    f'<text x="{n(fx+s*42)}" y="{n(fy-34)}" font-size="23" text-anchor="{anchor}">{c} on {day.day} {day:%B}</text></g></g>')
    m = w[0]["date"][:7]
    if m != seen and i < len(weeks) - 2 and (seen or w[0]["date"][8:] < "15"):
        months.append(f'<text x="{n(x+7*DX-4)}" y="{n(y+7*DY+50)}" font-size="20" style="fill:{{{{soft}}}}">{dt.date.fromisoformat(w[0]["date"]):%b}</text>')
    seen = m
    out.append(f'<g class="k" style="animation-delay:-{i*.13:.2f}s">{"".join(g)}</g>')

stat = lambda x, v, l: f'<text class="w" x="{x}" y="82" font-size="44">{v}</text><text x="{x}" y="114" font-size="21" style="fill:{{{{soft}}}}">{l}</text>'
total = f'{cal["totalContributions"]:,}'
body = ("".join(out) + flag + "".join(months)
        + stat(420, total, "contributions in the last year") + stat(770, active, "days with at least one") + stat(1040, streak, "days, longest streak"))
css = """
.k{animation:swell 6.89s ease-in-out infinite}@keyframes swell{50%{transform:translateY(-7px)}}
.s{animation:grow .9s cubic-bezier(.2,1.3,.4,1) backwards}@keyframes grow{from{transform:scaleY(0)}}
.t{animation:rise .9s cubic-bezier(.2,1.3,.4,1) backwards}@keyframes rise{from{transform:translateY(var(--h))}}
.f{animation:in .5s 2.8s backwards}@keyframes in{from{opacity:0}}
.p{animation:flap 1.1s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:SIDE center}@keyframes flap{to{transform:scaleX(.72) skewY(7deg)}}
""".replace("SIDE", "right" if weeks.index(next(w for w in weeks if best in w)) > 30 else "left")
svg("year", 1280, 510, body, css, f"{total} contributions in the last year, drawn as islands rising from a moving sea. {active} active days, longest streak {streak} days.")
print(total, active, streak, best)
