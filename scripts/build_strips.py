"""The five project strips. Each one does what the project is about. Standard library only."""
import math, random
from draw import *

# Chakra: the address is made of blocks, and the editor's cursor keeps rearranging them
GAP, size, x, blocks = 14, 222, 40, []
pad = (W - 80 - 2 * GAP - sum(width(s, size, "wide") for s in ("iitr", ".ac", ".in"))) / 6
for s in ("iitr", ".ac", ".in"):
    w = width(s, size, "wide") + 2 * pad
    blocks.append((x, w, f'<rect x="{num(x)}" y="40" width="{num(w)}" height="236" fill="{INK}"/>' + text(x + pad, 231, s, size, YELLOW, "wide")))
    x += w + GAP
(_, _, a), (bx, bw, b), (cx, cw, c) = blocks
cursor = f'<path transform="translate({num(cx + cw * .56)} 214)" d="M0 0V74L18 58L30 86L44 80L32 53H56z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
svg("chakra", 440, YELLOW, f'{a}<g class="b">{b}</g><g class="c">{c}{cursor}</g>'
    + text(40, 346, "Chakra, the CMS that publishes it. I work on the", 41) + text(40, 398, "Scala transpiler, the Django API and the Next.js editor.", 41),
    f"""
.c{{animation:c 9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 50%}}
@keyframes c{{0%,14%{{transform:none}}19%{{transform:translateY(-16px) rotate(-2deg)}}31%{{transform:translate({num(-bw - GAP)}px,-16px) rotate(-2deg)}}35%,58%{{transform:translate({num(-bw - GAP)}px,0)}}63%{{transform:translate({num(-bw - GAP)}px,-16px) rotate(2deg)}}75%{{transform:translateY(-16px) rotate(2deg)}}79%,to{{transform:none}}}}
.b{{animation:b 9s ease-in-out infinite}}@keyframes b{{0%,23%{{transform:none}}32%,66%{{transform:translateX({num(cw + GAP)}px)}}75%,to{{transform:none}}}}""",
    "iitr.ac.in, set in blocks that a cursor drags around. Chakra is the CMS that publishes it. I work on the Scala transpiler, the Django API and the Next.js editor.")

# mini-harness: "done" runs into the tests twice before they let it through
size, wall = 330, 1010
dx = wall - width("done", size, "wide") - 4
svg("harness", 480, GREEN, f'<g class="d">{text(dx, 292, "done", size, INK, "wide")}</g>'
    f'<g class="g"><rect x="{wall}" y="-20" width="112" height="320" fill="{INK}"/><g transform="translate({wall + 80} 268) rotate(-90)">{text(0, 0, "tests", 76, GREEN, "wide")}</g></g>'
    f'<path d="M0 304H{W}" stroke="{INK}" stroke-width="8"/>'
    + text(40, 384, "mini-harness is a coding agent I built without a framework.", 41) + text(40, 436, "It can't finish until the tests pass.", 41),
    """
.d{animation:d 10s -1.5s infinite;transform-box:fill-box;transform-origin:100% 100%}
@keyframes d{0%{transform:translateX(-1010px);animation-timing-function:ease-in}14%{transform:none}15.5%{transform:scaleX(.9);animation-timing-function:ease-out}22%{transform:translateX(-170px);animation-timing-function:ease-in}30%{transform:none}31.5%{transform:scaleX(.9);animation-timing-function:ease-out}37%,50%{transform:translateX(-90px);animation-timing-function:ease-in}84%,to{transform:translateX(1330px)}}
.g{animation:g 10s -1.5s infinite}@keyframes g{0%,42%{transform:none}48%,86%{transform:translateY(-310px)}91%,to{transform:none}}""",
    "The word done runs into a wall marked tests, twice, before the wall lifts. mini-harness is a coding agent I built without a framework. It can't finish until the tests pass.")

# Feedback that backfires: every failed call from the 7B run, in order. 1 = made again within three calls.
# From data/7b/20261128-181217 in the repo; the gaps separate the runs.
KEPT = "0 011100 01111 0 0 1 0 00 1010 0110 00 0000 0 10 010 1110 01 110 00".split()
SWAPPED = "0 0 0 0 0 10 00 000 0 010 00 0 0000000 000000000 0 0 010000 1100 0 00 00 0 00 0000000 0".split()
def calls(runs, y):
    o, x = "", 40
    for r in runs:
        for v in r:
            o += (f'<path class="r" style="animation-delay:{num(x / 400)}s" d="M{num(x + 4)} {y}v-92" stroke-width="9"/>' if v == "1" else f'<path d="M{num(x + 4)} {y}v-22" stroke-width="4"/>'); x += 12
        x += 6
    return f'<g stroke="{INK}">{o}</g>'
def share(runs): s = "".join(runs); return f"{100 * s.count('1') / len(s):.0f}%"
svg("feedback", 640, TEAL, text(40, 86, "Show a small model the call it just got", 52, INK, "wide") + text(40, 148, "wrong, and it often makes it again.", 52, INK, "wide")
    + text(40, 224, "failed call left in the context", 34) + calls(KEPT, 344) + text(1240, 344, share(KEPT), 122, INK, "wide", "end")
    + text(40, 408, "failed call swapped for a description of it", 34) + calls(SWAPPED, 528) + text(1240, 528, share(SWAPPED), 122, INK, "wide", "end")
    + text(40, 596, "One line per failed call; tall if repeated within three. My replication on Qwen2.5-Coder-7B.", 28),
    ".r{animation:r 7s infinite}@keyframes r{0%,88%,to{transform:none}92%{transform:translateY(-14px)}}",
    f"Show a small model the call it just got wrong, and it often makes it again: {share(KEPT)} of failed calls were repeated within three calls when left in the context, {share(SWAPPED)} when swapped for a description. My replication on Qwen2.5-Coder-7B.")

# GNSS spoofing: eight signals drift separately until one transmitter fakes all eight
random.seed(11)
def wander(n, amp):
    ps = [(amp / k ** .7 * random.uniform(.6, 1), k * random.uniform(.8, 1.2), random.uniform(0, 6.28)) for k in range(1, n)]
    return lambda t: sum(a * math.sin(f * t * 6.28 + p) for a, f, p in ps)
same, SW, sig = wander(9, 5), 770, ""
for i in range(8):
    own, y0 = wander(7, 13), 44 + i * 31
    pts = []
    for x in range(-10, 1300, 10):
        k = min(1, max(0, (x - SW + 14) / 28))
        pts.append(f"{x} {num(y0 + (1 - k) * own(x / 800) + k * same(x / 420))}")
    sig += f'<path d="M{"L".join(pts)}"/>'
svg("gnss", 540, BLUE, f'<clipPath id="s"><rect class="s" width="{W}" height="350"/></clipPath><rect x="{SW}" width="{W - SW}" height="336" fill="{INK}"/>'
    f'<g clip-path="url(#s)" fill="none" stroke="{YELLOW}" stroke-width="5" stroke-linejoin="round">{sig}</g>'
    + text(SW - 20, 326, "eight satellites", 30, "#fff", anchor="end") + text(1240, 326, "one transmitter", 30, "#fff", anchor="end")
    + text(40, 404, "Real satellites each fade on their own. Faked ones move together,", 40, "#fff")
    + text(40, 456, "and a transformer can tell. Best-fold F1 0.98.", 40, "#fff")
    + text(40, 506, "GNSS spoofing detector, for the ARIES hackathon at IIT Delhi. The signals here are a sketch.", 26, "#fff"),
    ".s{animation:s 11s -6.6s linear infinite}@keyframes s{0%{transform:scaleX(0)}60%,to{transform:none}}",
    "Eight satellite signals drift separately, then lock together when one transmitter fakes them all. My GNSS spoofing detector is a transformer built for the ARIES hackathon at IIT Delhi, best-fold F1 0.98. The signals are a sketch.")

# Android malware: the permissions the pipeline kept, sized by their weight in final_feature_plot.png
PERMS = """READ_SETTINGS 2.29 WRITE_MEDIA_STORAGE 2.17 NFC 1.69 BLUETOOTH 1.69 BLUETOOTH_ADMIN 1.69 PROCESS_OUTGOING_CALLS 1.65 CLEAR_APP_CACHE 1.44
ACCESS_COARSE_LOCATION 1.4 READ_HISTORY_BOOKMARKS 1.4 DEVICE_POWER 1.33 ACCESS_FINE_LOCATION 1.3 CAPTURE_SECURE_VIDEO_OUTPUT 1.25 CAPTURE_VIDEO_OUTPUT 1.25
WRITE_SYNC_SETTINGS 1.21 MODIFY_AUDIO_SETTINGS 1.2 MANAGE_ACCOUNTS 1.04 RECEIVE_MMS .97 BROADCAST_STICKY .96 CAPTURE_AUDIO_OUTPUT .92
ACCESS_DOWNLOAD_MANAGER_ADVANCED .9 ACCESS_ALL_DOWNLOADS .9 INSTALL_SHORTCUT .86 READ_SYNC_SETTINGS .8 MODIFY_PHONE_STATE .79 READ_CALENDAR .79
READ_USER_DICTIONARY .77 READ_CONTACTS .77 CHANGE_CONFIGURATION .75 READ_EXTERNAL_STORAGE .73""".split()
x, y, o = 40, 84, ""
for i, (p, v) in enumerate(zip(PERMS[::2], map(float, PERMS[1::2]))):
    s = v * 31; p = p.replace("_", " ").lower(); w = width(p, s, "wide")
    if x + w > 1246: x = 40; y += s * 1.12
    o += text(x, y, p, s, YELLOW, "wide", extra=f'class="p" style="animation-delay:{num(i * .22)}s"'); x += w + s * .55
end = int(y)
svg("android", end + 176, INDIGO, o + text(40, end + 84, "Finds Android malware from the permissions an app asks for.", 41, "#fff")
    + text(40, end + 134, "Bigger ones weighed more. PyTorch, with every training stage logged on a blockchain.", 29, "#fff"),
    ".p{animation:p 9s infinite}@keyframes p{0%,8%,to{fill:#fde725}3%{fill:#fff}}",
    "Names of Android permissions, sized by how much each weighed: read settings and write media storage are the biggest. Finds Android malware from the permissions an app asks for. PyTorch, with every training stage logged on a blockchain.")
