"""Store Archivo outlines as plain numbers, so text in the SVGs is drawn as paths and never waits for a font.
usage: make_glyphs.py Archivo.ttf"""
import json, pathlib, sys
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
out = {}
for name, axes in {"wide": dict(wdth=125, wght=800), "text": dict(wdth=100, wght=550)}.items():
    f = instantiateVariableFont(TTFont(sys.argv[1]), axes); gs = f.getGlyphSet(); cm = f.getBestCmap(); k = 1000 / f["head"].unitsPerEm
    out[name] = {}
    for c in list(range(32, 127)) + [0xB0, 0x2013, 0x2019, 0x2192, 0xB7]:
        if c not in cm: continue
        pen = DecomposingRecordingPen(gs); gs[cm[c]].draw(pen); ops = []
        for op, a in pen.value:
            if op == "qCurveTo":
                assert a[-1] is not None
                for p in decomposeQuadraticSegment(a): ops.append(["Q", *[round(v * k) for q in p for v in q]])
            else: ops.append([{"moveTo": "M", "lineTo": "L", "closePath": "z"}[op], *[round(v * k) for q in a for v in q]])
        out[name][chr(c)] = [round(gs[cm[c]].width * k), ops]
pathlib.Path(__file__).with_name("glyphs.json").write_text(json.dumps(out, separators=(",", ":")))
