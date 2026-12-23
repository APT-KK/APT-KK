"""Project cards, flag line and footer. Standard library only."""
import math, random
from chart import svg
random.seed(4)
T = lambda x, y, s, size=22, cls="", col="ink", anchor="start": f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" style="fill:{{{{{col}}}}}">{s}</text>'
def card(name, title, l1, l2, art, css, alt):
    b = (f'<rect width="640" height="272" fill="{{{{s1}}}}"/>{art}<rect y="272" width="640" height="168" fill="{{{{paper}}}}"/>'
         + T(32, 324, title, 35, "w") + T(32, 364, l1, 24, col="soft") + T(32, 396, l2, 24, col="soft"))
    svg(name, 640, 440, b, css, alt)

# Naksha: a campus map, a route drawing itself, a pin landing
blocks = [(40,30,96,58),(160,24,70,70),(256,34,120,50),(410,26,80,66),(520,36,90,52),(36,128,70,50),(134,122,100,64),(270,124,84,58),(394,130,92,54),(522,124,84,66),(44,214,110,60),(190,220,90,60),(320,216,120,60),(480,222,110,60)]
art = ('<rect width="640" height="272" fill="{{green}}" fill-opacity=".45"/><g stroke="{{paper}}" stroke-width="15" fill="none"><path d="M-10 108H650M-10 200H650M144-10V108M118 108V200M245-10V290M374 108V290M500-10V290"/></g>'
       + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{{{{landd}}}}" transform="translate(3 5)"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{{{{land}}}}"/>' for x, y, w, h in blocks)
       + '<path class="r" pathLength="100" d="M70 200H245V108H500V84" fill="none" stroke="{{mag}}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/><circle cx="70" cy="200" r="11" fill="{{paper}}" stroke="{{mag}}" stroke-width="6"/>'
       '<ellipse class="sh" cx="500" cy="84" rx="13" ry="5" fill="#000" fill-opacity=".4"/><g transform="translate(0 24)"><g class="pin"><path d="M500 60C484 36 478 28 478 15a22 22 0 0 1 44 0C522 28 516 36 500 60z" fill="{{mag}}"/><circle cx="500" cy="15" r="8" fill="{{paper}}"/></g></g>')
card("naksha", "Naksha", "An open map of the IIT Roorkee campus.", "I maintain it. TypeScript and MapLibre.", art,
     ".r{stroke-dasharray:100 100;animation:r 7s ease-in-out infinite}@keyframes r{0%{stroke-dashoffset:100}45%,92%{stroke-dashoffset:0;opacity:1}98%,to{stroke-dashoffset:0;opacity:0}}"
     ".pin{animation:pin 7s infinite}@keyframes pin{0%,43%{transform:translateY(-90px);animation-timing-function:ease-in}50%{transform:none;animation-timing-function:ease-out}54%{transform:translateY(-14px);animation-timing-function:ease-in}58%,92%{transform:none;opacity:1}98%,to{transform:none;opacity:0}}"
     ".sh{transform-box:fill-box;transform-origin:center;animation:sh 7s infinite}@keyframes sh{0%,42%{transform:scale(0)}50%,92%{transform:none}98%,to{transform:scale(0)}}",
     "Naksha: an open map of the IIT Roorkee campus, which I maintain. TypeScript and MapLibre.")

# Chakra: page XML goes into the wheel, built pages come out
spokes = "".join(f'<path d="M0-20V-80" transform="rotate({i*15})"/>' for i in range(24))
xml = "".join(f'<g class="x" style="animation-delay:-{i*2}s"><rect x="-62" y="-19" width="124" height="38" rx="6" fill="{{{{paper}}}}" stroke="{{{{line}}}}" stroke-width="2"/>{T(0,7,t,20,anchor="middle")}</g>' for i, t in enumerate(("&lt;Page/&gt;", "&lt;Menu/&gt;", "&lt;Table/&gt;")))
pg = "".join(f'<g class="h" style="animation-delay:-{i*2}s"><rect x="-42" y="-52" width="84" height="104" rx="5" fill="{{{{paper}}}}" stroke="{{{{ink}}}}" stroke-width="2.5"/><path d="M-42-47a5 5 0 0 1 5-5h74a5 5 0 0 1 5 5v13h-84z" fill="{{{{ink}}}}"/><rect x="-32" y="-24" width="64" height="26" fill="{{{{{c}}}}}"/><path d="M-32 14h64M-32 26h64M-32 38h38" stroke="{{{{soft}}}}" stroke-width="4"/></g>' for i, c in enumerate(("land", "mag", "s4")))
card("chakra", "Chakra", "The CMS that publishes iitr.ac.in. I work on its", "Scala transpiler, Django API and Next.js editor.",
     f'<path d="M0 136H640" stroke="{{{{line}}}}" stroke-width="3" stroke-dasharray="3 12" stroke-linecap="round" class="belt"/>{xml}{pg}<g transform="translate(320 136)"><circle r="104" fill="{{{{s1}}}}"/><g class="wheel" stroke="{{{{ink}}}}" stroke-width="5" fill="none"><circle r="88" stroke-width="14" fill="{{{{land}}}}"/>{spokes}<circle r="20" fill="{{{{ink}}}}"/></g></g>',
     ".wheel{animation:wh 12s linear infinite}@keyframes wh{to{transform:rotate(360deg)}}.belt{animation:be .9s linear infinite}@keyframes be{to{stroke-dashoffset:-15}}"
     ".x{transform:translate(120px,136px);animation:xx 6s linear infinite}@keyframes xx{from{transform:translate(-70px,136px)}to{transform:translate(320px,136px)}}"
     ".h{transform:translate(520px,136px);animation:hh 6s linear infinite}@keyframes hh{from{transform:translate(320px,136px)}to{transform:translate(700px,136px)}}",
     "Chakra: the CMS that publishes iitr.ac.in. I work on its Scala transpiler, Django API and Next.js editor.")

# mini-harness: the agent says done, the gate runs the tests, sends it back once, then lets it through
loop = "M112 136C112 60 220 50 300 90C340 110 360 136 402 136"
back = "M402 136C360 136 340 200 260 214C180 226 112 200 112 136"
full = loop + back[len("M402 136"):] + loop[len("M112 136"):] + "H560"
card("harness", "mini-harness", "A coding agent built without a framework.", "It can't say it's done until the tests pass.",
     f'<path d="{loop}M402 136H560" fill="none" stroke="{{{{line}}}}" stroke-width="4"/><path d="{back}" fill="none" stroke="{{{{line}}}}" stroke-width="4" stroke-dasharray="4 11" stroke-linecap="round"/>'
     f'<circle class="tok" r="14" fill="{{{{land}}}}" stroke="{{{{ink}}}}" stroke-width="4"/>'
     f'<circle cx="112" cy="136" r="50" fill="{{{{ink}}}}"/><text x="112" y="144" font-size="23" text-anchor="middle" style="fill:{{{{paper}}}}">agent</text>'
     f'<g fill="{{{{paper}}}}" stroke="{{{{ink}}}}" stroke-width="3"><rect x="188" y="38" width="100" height="46" rx="8"/></g>{T(238,69,"tools",23,anchor="middle")}'
     f'<rect class="gate" x="396" y="92" width="14" height="88" rx="4" fill="{{{{mag}}}}"/><rect x="386" y="78" width="34" height="16" rx="4" fill="{{{{ink}}}}"/><rect x="386" y="178" width="34" height="16" rx="4" fill="{{{{ink}}}}"/>'
     f'<path d="M560 176V88" stroke="{{{{ink}}}}" stroke-width="5"/><path d="M560 88h52l-12 17 12 17h-52z" fill="{{{{land}}}}"/>'
     f'<g class="no">{T(403,62,"tests fail",24,col="mag",anchor="middle")}</g><g class="yes">{T(403,62,"tests pass",24,anchor="middle")}</g>',
     f'.tok{{offset-path:path("{full}");offset-distance:100%;animation:tok 8s infinite}}@keyframes tok{{0%{{offset-distance:0%;animation-timing-function:ease-in-out}}26%,34%{{offset-distance:27.500%;animation-timing-function:ease-in-out}}60%{{offset-distance:58%;animation-timing-function:ease-in-out}}80%{{offset-distance:84%}}90%,to{{offset-distance:100%}}}}'
     ".no{opacity:0;animation:no 8s infinite}@keyframes no{0%,25%{opacity:0}27%,40%{opacity:1}43%,to{opacity:0}}.yes{animation:yes 8s infinite}@keyframes yes{0%,73%{opacity:0}76%,96%{opacity:1}to{opacity:0}}"
     ".gate{transform-origin:403px 92px;transform:scaleY(.08);animation:gate 8s infinite}@keyframes gate{0%,75%{transform:none}79%,96%{transform:scaleY(.08)}to{transform:none}}",
     "mini-harness: a coding agent built without a framework. It cannot say it is done until the tests pass.")

# Feedback that backfires: measured repeat rates
def row(y, lab, pct, col, cid):
    return T(32, y - 14, lab, 23) + f'<rect x="32" y="{y}" width="430" height="44" rx="4" fill="{{{{s2}}}}"/><rect class="bar" x="32" y="{y}" width="{430*pct/100:.0f}" height="44" rx="4" fill="{{{{{col}}}}}"/>' + T(608, y + 38, f"{pct}%", 44, "w", anchor="end")
card("feedback", "Feedback that backfires", "Replicating a paper on Qwen2.5-Coder-7B: how", "often it repeats a failed call within 3 calls.",
     row(66, "Failed call left in the context", 41, "mag", 1) + row(186, "Failed call replaced by a description", 8, "landd", 2),
     ".bar{transform-origin:32px 0;animation:bar 6s cubic-bezier(.2,.9,.3,1) infinite}@keyframes bar{0%{transform:scaleX(0)}28%,90%{transform:none;opacity:1}98%,to{transform:none;opacity:0}}",
     "Feedback that backfires: a replication on Qwen2.5-Coder-7B. The model repeats a failed call within 3 calls 41% of the time when the call stays in context, and 8% when it is replaced by a description.")

# GNSS: true satellites overhead, one fake transmitter on the ground
sats, sig = "", ""
for i, (x, y) in enumerate(((110, 62), (300, 38), (480, 74))):
    sig += f'<path class="sig" d="M{x} {y}L330 212" stroke="{{{{line}}}}" stroke-width="4" stroke-dasharray="5 15" stroke-linecap="round"/>'
    sats += f'<g class="sat" style="animation-delay:-{i*1.3}s"><g transform="translate({x} {y}) rotate({(-24,0,22)[i]})"><path d="M-46-11h28v22h-28zM18-11h28v22h-28z" fill="{{{{s4}}}}" stroke="{{{{ink}}}}" stroke-width="2.500"/><path d="M-18 0h36" stroke="{{{{ink}}}}" stroke-width="4"/><rect x="-12" y="-14" width="24" height="28" rx="4" fill="{{{{land}}}}" stroke="{{{{ink}}}}" stroke-width="2.500"/></g></g>'
card("gnss", "GNSS spoofing detector", "A transformer that spots fake GPS signals.", "ARIES hackathon, IIT Delhi. Best-fold F1 0.98.",
     f'{sig}<path d="M-20 290Q320 176 660 290z" fill="{{{{green}}}}"/><path class="sig bad" d="M546 226L330 212" stroke="{{{{mag}}}}" stroke-width="6" stroke-dasharray="5 15" stroke-linecap="round"/>{sats}'
     f'<g fill="none" stroke="{{{{mag}}}}" stroke-width="4"><circle class="wv" cx="546" cy="200" r="16"/><circle class="wv" style="animation-delay:-1s" cx="546" cy="200" r="16"/></g><path d="M530 256L546 200L562 256M536 236h20" fill="none" stroke="{{{{mag}}}}" stroke-width="5"/>'
     f'<path d="M330 236C318 220 312 212 312 203a18 18 0 0 1 36 0C348 212 342 220 330 236z" fill="{{{{ink}}}}"/><circle cx="330" cy="203" r="7" fill="{{{{paper}}}}"/><g class="gho"><path d="M330 236C318 220 312 212 312 203a18 18 0 0 1 36 0C348 212 342 220 330 236z" fill="none" stroke="{{{{mag}}}}" stroke-width="3.500" stroke-dasharray="6 4"/></g>',
     ".sig{animation:sg 1s linear infinite}@keyframes sg{to{stroke-dashoffset:-20}}.bad{animation-duration:.5s}.sat{animation:sat 5s ease-in-out infinite alternate}@keyframes sat{from{transform:translateX(-14px)}to{transform:translateX(14px)}}"
     ".wv{transform-box:fill-box;transform-origin:center;animation:wv 2s ease-out infinite}@keyframes wv{from{transform:scale(.3);opacity:1}to{transform:scale(3);opacity:0}}"
     ".gho{transform:translate(-96px,8px);animation:gh 5s ease-in-out infinite}@keyframes gh{0%,20%{transform:none;opacity:0}30%{opacity:1}70%,85%{transform:translate(-110px,10px);opacity:1}to{transform:translate(-110px,10px);opacity:0}}",
     "GNSS spoofing detector: a transformer that spots fake GPS signals, built for the ARIES hackathon at IIT Delhi. Best-fold validation F1 0.98.")

# MemoRise: loose photos fall into albums
ph, css = "", ""
cols = ["land", "s4", "mag", "green", "landd", "s3"]
for i in range(9):
    ax = (136, 320, 504)[i % 3]; sx, r, r2 = random.randint(60, 580), random.randint(-70, 70), (-7, 3, 8)[i // 3]
    c, c2 = cols[i % 6], cols[(i + 2) % 6]
    ph += f'<g class="p{i} ph"><rect x="-54" y="-44" width="108" height="88" rx="3" fill="{{{{paper}}}}" stroke="{{{{ink}}}}" stroke-width="2"/><rect x="-46" y="-36" width="92" height="64" fill="{{{{{c}}}}}"/><path d="M-46 28L-14-8L8 14L22 0L46 28z" fill="{{{{ink}}}}" fill-opacity=".55"/><circle cx="24" cy="-18" r="8" fill="{{{{paper}}}}"/></g>'
    t = i * 6
    css += f".p{i}{{transform:translate({ax}px,136px) rotate({r2}deg);animation:p{i} 9s infinite}}@keyframes p{i}{{0%,{t}%{{transform:translate({sx}px,-80px) rotate({r}deg);opacity:1;animation-timing-function:cubic-bezier(.3,0,.2,1)}}{t+16}%,90%{{transform:translate({ax}px,136px) rotate({r2}deg);opacity:1}}97%,to{{transform:translate({ax}px,150px) rotate({r2}deg);opacity:0}}}}"
alb = "".join(f'<path d="M{x-74} 214h148v34a6 6 0 0 1-6 6h-136a6 6 0 0 1-6-6z" fill="{{{{ink}}}}"/><text x="{x}" y="242" font-size="22" text-anchor="middle" style="fill:{{{{paper}}}}">{t}</text>' for x, t in ((136, "Ceremony"), (320, "Reception"), (504, "After party")))
card("memorise", "MemoRise", "Event photos sorted into albums, with AI tags", "and role-based access. Django and React.", ph + alb, css,
     "MemoRise: event photos sorted into albums, with AI tags and role-based access. Django and React.")

# Flag line: the tools, flying from a rope
names = ["Python", "TypeScript", "React", "Next.js", "Django", "Scala", "PyTorch", "Docker", "Go", "C++"]
fl = ""; W = 1280; rope = lambda x: 26 + 34 * (1 - ((x - 640) / 640) ** 2)
fills = [("mag", "paper"), ("land", "ink"), ("s4", "ink"), ("paper", "ink")]
for i, s in enumerate(names):
    x = 20 + i * 124.5; y = rope(x + 58); a, b = fills[i % 4]
    fc = "{{sea}}" if a == "mag" else "#0f2f40" if a == "land" else "{{ink}}"
    shape = "M0 0H116V74L58 58L0 74z" if i % 2 else "M0 0H116L104 64H12z"
    fl += (f'<g transform="translate({x} {y:.1f}) rotate({math.degrees(math.atan(-68*(x+58-640)/640**2)):.1f})"><g class="fl" style="animation-delay:-{i*.37:.2f}s"><path d="{shape}" fill="{{{{{a}}}}}" stroke="{{{{ink}}}}" stroke-width="2"/>'
           f'<text x="58" y="37" font-size="21" text-anchor="middle" style="fill:{fc}">{s}</text></g></g>')
svg("flags", W, 150, f'<path d="M0 26Q640 94 1280 26" fill="none" stroke="{{{{ink}}}}" stroke-width="4"/>{fl}',
    ".fl{animation:fl 2.6s ease-in-out infinite alternate}@keyframes fl{from{transform:skewX(-9deg) scaleY(.94)}to{transform:skewX(9deg) scaleY(1.05)}}",
    "Tools I use: " + ", ".join(names))

# Footer: rowing under a private rain cloud
def wave(y, amp, L, tok, dur, op=1):
    d = f"M{-L} {y}" + "".join(f"q{L/4} {-amp} {L/2} 0t{L/2} 0" for _ in range(int(1280 / L) + 3)) + f"V420H{-L}z"
    return f'<path class="wa" style="--l:{-L}px;animation-duration:{dur}s" d="{d}" fill="{{{{{tok}}}}}" fill-opacity="{op}"/>'
rain = "".join(f'<path class="ra" style="animation-delay:-{random.random():.2f}s" d="M{x} 128l-7 20" />' for x in range(545, 750, 12))
boat = ('<g class="boat"><path d="M538 262H742C734 300 712 312 690 312H588C562 312 544 294 538 262z" fill="{{mag}}" stroke="{{ink}}" stroke-width="4"/><path d="M548 276H735" stroke="{{ink}}" stroke-width="3"/>'
        '<g class="man"><path d="M640 264L648 214" stroke="{{ink}}" stroke-width="20" stroke-linecap="round"/><circle cx="652" cy="186" r="16" fill="{{land}}" stroke="{{ink}}" stroke-width="4"/><path d="M636 182a17 17 0 0 1 33-3z" fill="{{ink}}"/><path d="M648 220L612 240" stroke="{{ink}}" stroke-width="9" stroke-linecap="round"/></g>'
        '<g class="oar"><path d="M640 226L560 322" stroke="{{landdd}}" stroke-width="7" stroke-linecap="round"/><path d="M566 306l-24 36 14 9 22-36z" fill="{{landd}}" stroke="{{ink}}" stroke-width="2.500"/></g></g>')
svg("misery", 1280, 400,
    f'{wave(262, 22, 320, "s1", 13)}{wave(280, 26, 256, "s2", 9)}'
    f'<g stroke="{{{{line}}}}" stroke-width="3.500" stroke-linecap="round">{rain}</g><path class="bolt" d="M668 118l-26 42h20l-16 40 44-54h-22l18-28z" fill="{{{{land}}}}" stroke="{{{{ink}}}}" stroke-width="2.500"/>'
    f'<g class="cl"><path d="M560 128a34 34 0 0 1-2-68a52 52 0 0 1 96-22a42 42 0 0 1 72 24a33 33 0 0 1 4 66z" fill="{{{{soft}}}}" stroke="{{{{ink}}}}" stroke-width="4"/></g>'
    f'{boat}{wave(306, 24, 320, "s3", 7)}{wave(340, 20, 256, "s4", 5)}'
    + T(48, 84, "everyday is a", 44, "w") + T(48, 132, "misery", 44, "w") + T(1232, 84, "keep rowing", 44, "w", anchor="end"),
    ".wa{animation:wa linear infinite}@keyframes wa{to{transform:translateX(var(--l))}}"
    ".ra{animation:ra .7s linear infinite}@keyframes ra{from{transform:none;opacity:1}85%{opacity:1}to{transform:translate(-44px,126px);opacity:0}}"
    ".boat{transform-origin:640px 300px;animation:bt 3.500s ease-in-out infinite alternate}@keyframes bt{from{transform:rotate(-5deg) translateY(5px)}to{transform:rotate(5deg) translateY(-7px)}}"
    ".man{transform-origin:640px 264px;animation:mn 2.4s ease-in-out infinite}@keyframes mn{0%,to{transform:rotate(-16deg)}50%{transform:rotate(16deg)}}"
    ".oar{transform-origin:622px 248px;animation:oa 2.4s ease-in-out infinite}@keyframes oa{0%,to{transform:rotate(34deg)}25%{transform:rotate(8deg) translateY(-10px)}50%{transform:rotate(-30deg)}75%{transform:rotate(4deg) translateY(8px)}}"
    ".cl{animation:cl 6s ease-in-out infinite alternate}@keyframes cl{from{transform:translateX(-9px)}to{transform:translateX(9px)}}"
    ".bolt{opacity:0;animation:bo 7s infinite}@keyframes bo{0%,90%{opacity:0}91%,93%{opacity:1}94%{opacity:0}95%,97%{opacity:1}98%,to{opacity:0}}",
    "A small rower crossing a rough sea under their own rain cloud. Everyday is a misery, keep rowing.")
