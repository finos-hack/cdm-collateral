#!/usr/bin/env python3
"""Infographic-style figures for the on-chain privacy design document.
Writes SVG and PNG files to the output directory given as argv[1]."""
import sys, os, subprocess, html

FONT = "Inter, Arial, Helvetica, sans-serif"
PAL = {
    "blue":   dict(d="#1F4E79", m="#2E75B6", t="#EAF2FA", l="#C9DDF0"),
    "green":  dict(d="#1B6E2F", m="#2E8B45", t="#EAF5EA", l="#CBE5CD"),
    "orange": dict(d="#B5560A", m="#E07B1A", t="#FDF1E2", l="#F7D9B5"),
    "red":    dict(d="#A3201A", m="#C8362E", t="#FCE9E8", l="#F3C6C3"),
    "grey":   dict(d="#374151", m="#6B7280", t="#F3F4F6", l="#D9DCE1"),
    "purple": dict(d="#4C3391", m="#6B4FB5", t="#F0ECF9", l="#D8CEF0"),
}
INK = "#111827"

ICONS = {
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14 9l2 2"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18M4.5 7.5h15M4.5 16.5h15"/>',
 "doc": '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h7"/>',
 "db": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM8.5 12l2.5 2.5 4.5-5"/>',
 "bank": '<path d="M3 10l9-6 9 6M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18M3 10h18"/>',
 "scales": '<path d="M12 3v18M7 21h10M4 7h16M4 7l-2.5 6h5zM20 7l-2.5 6h5z"/>',
 "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.5"/><path d="M16.5 14.2c2.7.4 4.5 2.7 4.5 5.8"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
 "network": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="18" r="2.5"/><circle cx="19" cy="18" r="2.5"/><path d="M10.8 7.2L6.3 15.8M13.2 7.2l4.5 8.6M7.5 18h9"/>',
 "pen": '<path d="M4 20l4-1L19 8l-3-3L5 16zM14 7l3 3"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
 "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
 "list": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 12.5h8M8 16h5"/>',
 "box": '<path d="M3 8l9-5 9 5v8l-9 5-9-5zM3 8l9 5 9-5M12 13v8"/>',
 "ban": '<circle cx="12" cy="12" r="9"/><path d="M5.8 5.8l12.4 12.4"/>',
 "x": '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>',
 "flag": '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "eyeoff": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><path d="M4 4l16 16"/>',
 "split": '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 12h3l4-5.2M11.5 12l4 5.2"/>',
 "handoff": '<path d="M4 8h13M13 4l4 4-4 4M20 16H7M11 12l-4 4 4 4"/>',
}

def esc(s): return html.escape(s, quote=False)

def icon(name, x, y, size, color, sw=1.8):
    s = size / 24.0
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')

def medallion(cx, cy, r, name, col):
    p = PAL[col]
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{p["l"]}"/>' +
            icon(name, cx - r * 0.6, cy - r * 0.6, r * 1.2, p["d"], 1.7))

def est(s, size, bold=False): return len(s) * size * (0.585 if bold else 0.535)

def wrap(s, maxw, size, bold=False):
    out = []
    for para in s.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w).strip()
            if est(t, size, bold) <= maxw or not line: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def text(x, y, s, size=18, weight=400, fill=INK, anchor="middle", italic=False, ls=None):
    st = ' font-style="italic"' if italic else ""
    sp = f' letter-spacing="{ls}"' if ls else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{st}{sp}>{esc(s)}</text>')

def mtext(x, y, s, maxw, size=18, weight=400, fill=INK, anchor="middle", lh=1.28, italic=False):
    lines = wrap(s, maxw, size, weight >= 600)
    out = "".join(text(x, y + i * size * lh, l, size, weight, fill, anchor, italic) for i, l in enumerate(lines))
    return out, len(lines) * size * lh

def rrect(x, y, w, h, r, fill, stroke=None, sw=1.5, dash=None):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{st}{da}/>'

def card(x, y, w, h, title, sub=None, ic=None, col="blue", tsize=19, ssize=14.5, filled=True):
    p = PAL[col]
    o = rrect(x, y, w, h, 12, p["t"] if filled else "#FFFFFF", p["m"], 1.8)
    tx = x + w / 2; pad = 14
    if ic:
        r = min(22, h / 2 - 10)
        o += medallion(x + pad + r, y + h / 2, r, ic, col)
        left = x + pad + 2 * r + 10; tw = w - (left - x) - pad; tx = left + tw / 2
    else:
        tw = w - 2 * pad
    tl = wrap(title, tw, tsize, True); sl = wrap(sub, tw, ssize) if sub else []
    th = len(tl) * tsize * 1.2 + (len(sl) * ssize * 1.3 + 4 if sl else 0)
    yy = y + h / 2 - th / 2 + tsize * 0.92
    for l in tl:
        o += text(tx, yy, l, tsize, 700, p["d"]); yy += tsize * 1.2
    yy += 2
    for l in sl:
        o += text(tx, yy, l, ssize, 400, "#374151"); yy += ssize * 1.3
    return o

def line(pts, col="#1F2937", sw=2.2, dash=None, arrow=True, mid="m"):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    mk = f' marker-end="url(#a{col[1:]})"' if arrow else ""
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"{da}{mk}/>'

def label(x, y, s, size=13.5, fill="#374151", bg="#FFFFFF", weight=500, maxw=400):
    lines = wrap(s, maxw, size, weight >= 600)
    w = max(est(l, size, weight >= 600) for l in lines) + 12; h = len(lines) * size * 1.25 + 6
    o = rrect(x - w / 2, y - h / 2, w, h, 5, bg)
    for i, l in enumerate(lines):
        o += text(x, y - h / 2 + 3 + size * 0.95 + i * size * 1.25, l, size, weight, fill)
    return o

def num(cx, cy, n, col="blue", r=14):
    p = PAL[col]
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{p["m"]}"/>' + text(cx, cy + 5.5, str(n), 15, 700, "#FFFFFF")

def doc(w, h, title, body):
    cols = set()
    import re
    for m in re.finditer(r'url\(#a([0-9A-Fa-f]{6})\)', body): cols.add(m.group(1))
    defs = "".join(f'<marker id="a{c}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" '
                   f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#{c}"/></marker>' for c in cols)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{defs}</defs><rect width="{w}" height="{h}" fill="#FFFFFF"/>'
            + text(w / 2, 62, title, 44, 800, INK) + body + '</svg>')

def frame(w, h, top=92, m=30):
    return rrect(m, top, w - 2 * m, h - top - m, 18, "#FFFFFF", "#4B5563", 2.2)

# ---------------------------------------------------------------- figure 1
def fig_record():
    W, H = 1400, 800
    b = ""
    cols = [("Canton", "grey", [("Party A node", "deal contracts in clear", "db"), ("Party B node", "deal contracts in clear", "db")],
             ("Synchronizer", "one operator or a fault-tolerant set: encrypted messages, signed confirmations, order. Retention set by its operators", "network"),
             "Other participants hold nothing"),
            ("Paladin on Besu", "orange", [("Member A", "deal state in clear", "db"), ("Member B", "deal state in clear", "db")],
             ("All validators", "commitments and member signatures only", "network"),
             "Deal content exists only at the members"),
            ("This design", "blue", [("Member A", "keys", "key"), ("Member B", "keys", "key")],
             ("All validators", "full ciphertext, commitments, proofs, acknowledgements", "network"),
             "Any key holder can rebuild the history from the chain")]
    pw = 420; gap = 25; x0 = (W - 3 * pw - 2 * gap) / 2
    for i, (name, col, mem, shared, note) in enumerate(cols):
        p = PAL[col]; x = x0 + i * (pw + gap); y = 100
        b += rrect(x, y, pw, 660, 16, p["t"], p["m"], 2)
        b += text(x + pw / 2, y + 48, name, 30, 800, p["d"])
        cw = (pw - 3 * 20) / 2
        for j, (t, s, ic) in enumerate(mem):
            cx = x + 20 + j * (cw + 20)
            b += rrect(cx, y + 80, cw, 150, 12, "#FFFFFF", p["m"], 1.8)
            b += medallion(cx + cw / 2, y + 122, 26, ic, col)
            b += text(cx + cw / 2, y + 176, t, 19, 700, p["d"])
            o, _ = mtext(cx + cw / 2, y + 200, s, cw - 16, 14.5, 400, "#374151"); b += o
            b += line([(cx + cw / 2, y + 232), (cx + cw / 2, y + 318)], p["d"], 2.2)
            b += line([(cx + cw / 2, y + 318), (cx + cw / 2, y + 236)], p["d"], 2.2)
        b += rrect(x + 20, y + 322, pw - 40, 210, 12, "#FFFFFF", p["m"], 1.8)
        b += medallion(x + pw / 2, y + 368, 28, shared[2], col)
        b += text(x + pw / 2, y + 426, shared[0], 22, 700, p["d"])
        o, _ = mtext(x + pw / 2, y + 454, shared[1], pw - 80, 15.5, 400, "#374151"); b += o
        b += rrect(x + 20, y + 556, pw - 40, 82, 10, p["l"])
        o, hh = mtext(x + pw / 2, y + 590, note, pw - 70, 16.5, 600, p["d"])
        b += o
    return doc(W, H, "Where the Deal Record Is Kept", b)

# ---------------------------------------------------------------- figure 2
def fig_components():
    W, H = 1400, 1760
    b = ""
    KC = {"root": "#B5560A", "hdr": "#1B6E2F", "body": "#A3201A", "sig": "#1F4E79", "arb": "#4C3391", "esc": "#374151"}
    def band(y, h, n, title, col, sub=None):
        p = PAL[col]; o = rrect(40, y, W - 80, h, 16, p["t"], p["l"], 2)
        o += num(78, y + 34, n, col, 17) + text(108, y + 42, title, 24, 800, p["d"], "start")
        if sub: o += text(W - 64, y + 42, sub, 14, 500, p["d"], "end")
        return o
    def chip(x, y, k, t, size=12.5):
        w = est(t, size) + 34
        o = rrect(x, y, w, 24, 12, "#FFFFFF", KC[k], 1.6)
        o += icon("key", x + 6, y + 3, 17, KC[k], 2) + text(x + 27, y + 17, t, size, 600, KC[k], "start")
        return o, w
    def node(x, y, w, h, title, ic, col, items, keys):
        p = PAL[col]
        o = rrect(x, y, w, h, 12, "#FFFFFF", p["m"], 1.8)
        o += medallion(x + 32, y + 32, 19, ic, col) + text(x + 60, y + 39, title, 16.5, 750, p["d"], "start")
        yy = y + 64
        for it in items:
            o += rrect(x + 12, yy, w - 24, 30, 7, p["t"], p["l"], 1.2) + text(x + w / 2, yy + 20, it, 12.8, 500, "#1F2937"); yy += 35
        o += rrect(x + 12, yy + 2, w - 24, 84, 8, "#FFFBF5", "#E5C9A8", 1.2, dash="4 3")
        o += text(x + 22, yy + 19, "HSM", 11.5, 700, "#7A4A12", "start")
        cx, cy = x + 20, yy + 26
        for k, t in keys:
            c, cw = chip(cx, cy, k, t, 11.5)
            if cx + cw > x + w - 14: cx, cy = x + 20, cy + 28; c, cw = chip(cx, cy, k, t, 11.5)
            o += c; cx += cw + 6
        return o
    def tile(x, y, w, h, title, sub, ic, col, ts=14.5, ss=12.2):
        p = PAL[col]
        o = rrect(x, y, w, h, 11, "#FFFFFF", p["m"], 1.5) + medallion(x + w / 2, y + 30, 18, ic, col)
        yy = y + 68
        for l in wrap(title, w - 12, ts, True): o += text(x + w / 2, yy, l, ts, 700, p["d"]); yy += 17
        yy += 2
        for l in wrap(sub, w - 12, ss): o += text(x + w / 2, yy, l, ss, 400, "#374151"); yy += 15
        return o
    # 1 participants
    b += band(92, 380, 1, "Deal participants", "blue", "one node each")
    nw = (W - 80 - 40 - 3 * 16) / 4
    xs = [60 + i * (nw + 16) for i in range(4)]
    mk = [("root", "deal root"), ("hdr", "header"), ("body", "body, epoch"), ("sig", "signing")]
    b += node(xs[0], 142, nw, 312, "Member bank A", "bank", "blue", ["CDM service", "Private EVMs: deal X, deal Y", "Gateway, selective prover"], mk)
    b += node(xs[1], 142, nw, 312, "Member bank B", "bank", "blue", ["CDM service", "Private EVM: deal X", "Gateway, selective prover"], mk)
    b += node(xs[2], 142, nw, 312, "Holder of record", "box", "orange", ["Private EVMs: deal X, deal Y", "Books, inventory commitment", "Nullifier derivation, gateway"], mk)
    b += node(xs[3], 142, nw, 312, "Oracle", "globe", "purple", ["Signed reference data", "Private EVM: deal Y", "Gateway"], mk)
    # 2 private EVMs
    b += band(502, 226, 2, "Private EVMs, one per deal", "purple", "each runs on every member's node; its steps travel in its stream on the shared chain")
    P = PAL["purple"]
    for i, (lab, who, x0, x1) in enumerate([("Deal X", "members: bank A, bank B, holder of record", xs[0], xs[2] + nw),
                                            ("Deal Y", "members: bank A, holder of record, oracle", xs[0], xs[3] + nw)]):
        y = 556 + i * 82
        b += rrect(x0, y, x1 - x0, 66, 10, "#FFFFFF", P["m"], 1.8)
        b += icon("chip", x0 + 14, y + 19, 28, P["d"], 1.8) + text(x0 + 54, y + 28, lab + " private EVM", 16, 750, P["d"], "start")
        b += text(x0 + 54, y + 50, "agreed contracts and private state; " + who, 12.8, 400, "#374151", "start")
        c, cw = chip(x1 - 260, y + 21, "body", "encrypted with deal " + lab[-1] + " keys", 12)
        b += c
    # 3 submission nodes
    b += band(758, 112, 3, "Submission nodes", "orange", "party to no deal")
    for i, t in enumerate(["Submission node 1 (market operator)", "Submission node 2 (independent operator)"]):
        x = 300 + i * 440
        b += rrect(x, 810, 380, 44, 10, "#FFFFFF", PAL["orange"]["m"], 1.6) + text(x + 190, 838, t, 14.5, 650, PAL["orange"]["d"])
    # 4 shared chain
    b += band(900, 440, 4, "Shared Besu network", "grey", "QBFT validators")
    G = PAL["grey"]
    b += rrect(60, 952, W - 120, 178, 12, "#FFFFFF", G["m"], 1.6)
    b += medallion(96, 988, 19, "mail", "grey") + text(126, 995, "Envelope log", 17, 750, G["d"], "start")
    b += text(270, 995, "order, hash chain, acknowledgements, deadlines, rulings; envelopes kept by every validator", 12.8, 400, "#374151", "start")
    for r, (lab, n) in enumerate([("stream X", 9), ("stream Y", 7)]):
        y = 1022 + r * 50
        b += text(80, y + 22, lab, 13.5, 700, P["d"], "start")
        x = 170
        for k in range(n):
            if k % 3 == 2:
                b += rrect(x, y + 6, 26, 26, 6, "#EAF5EA", PAL["green"]["m"], 1.3) + icon("check", x + 4, y + 10, 18, PAL["green"]["d"], 1.8); x += 34
            else:
                b += rrect(x, y + 2, 86, 34, 7, "#FCE9E8", PAL["red"]["m"], 1.3) + icon("lock", x + 8, y + 9, 18, PAL["red"]["d"], 1.8)
                b += text(x + 54, y + 24, "step", 12, 600, PAL["red"]["d"]); x += 96
        b += text(x + 6, y + 24, "…", 16, 700, "#6B7280", "start")
    b += text(W - 80, 1048, "encrypted step (EVM transaction)", 12, 600, PAL["red"]["d"], "end")
    b += text(W - 80, 1098, "acknowledgement (member signature)", 12, 600, PAL["green"]["d"], "end")
    tw = (W - 120 - 8 * 10) / 9
    tiles = [("Proof verifier", "encumbrance proof", "shield"), ("Nullifier set", "encumbered lots", "ban"),
             ("Inventory commitments", "daily, books-to-balance", "box"), ("Escrow release record", "one hash per recovery", "split"),
             ("Logic registry", "published releases", "list"), ("Reference data registry", "signed dataset hashes", "db"),
             ("TokenizedCollateral", "omnibus balances", "lock"), ("ProvenanceAnchors", "asset documents", "doc"), ("OracleFeed", "public prices", "globe")]
    for i, (t, su, ic) in enumerate(tiles): b += tile(60 + i * (tw + 10), 1146, tw, 174, t, su, ic, "grey", 12, 11.5)
    # 5 outside
    b += band(1370, 250, 5, "Outside the chain", "green")
    ow = (W - 120 - 4 * 14) / 5
    outs = [("Regulator", "reads headers; checks logic release hashes", "eye", ("hdr", "header key")),
            ("Arbitrator", "rules on contested and timed-out steps", "scales", ("arb", "network key")),
            ("Escrow holders", "release only on court order or insolvency", "split", ("esc", "2-of-3 shares")),
            ("Logic releases", "GitHub release, SLSA provenance", "list", None),
            ("Offline key exchange", "at agreement signing", "handoff", ("root", "deal root key"))]
    for i, (t, su, ic, k) in enumerate(outs):
        x = 60 + i * (ow + 14)
        b += tile(x, 1424, ow, 176, t, su, ic, "green")
        if k:
            c, cw = chip(x + (ow - est(k[1], 12) - 34) / 2, 1566, k[0], k[1], 12); b += c
    # arrows
    D = "#1F2937"
    b += line([(470, 728), (470, 808)], D, 2.4) + label(570, 743, "steps, acknowledgements", 12.5)
    b += line([(470, 856), (470, 950)], D, 2.4) + label(550, 885, "transactions", 12.5)
    b += line([(1170, 950), (1170, 730)], D, 2.4) + label(1170, 885, "ordered envelopes", 12.5)
    b += line([(441, 1340), (441, 1422)], D, 2.4) + label(250, 1355, "headers to the regulator; full stream to the arbitrator", 12.5)
    lx = 60 + 3 * (ow + 14) + ow / 2; rx = 60 + 4 * (tw + 10) + tw / 2
    b += line([(lx, 1422), (lx, 1352), (rx, 1352), (rx, 1322)], PAL["green"]["d"], 2, dash="6 5") + label(lx + 70, 1366, "release hashes", 12.5)
    # key legend
    ly = 1650
    b += text(60, ly + 18, "Keys:", 14.5, 750, INK, "start")
    leg = [("root", "deal root key: offline, all members"), ("hdr", "header key: members and regulator"),
           ("body", "body key in HSM, daily epoch keys: members"), ("sig", "per-deal signing keys: steps, acknowledgements"),
           ("arb", "network arbitrator key: rulings"), ("esc", "escrow shares: 2 of 3, body key")]
    cx, cy = 120, ly
    for k, t in leg:
        c, cw = chip(cx, cy, k, t, 12.3)
        if cx + cw > W - 50: cx, cy = 120, cy + 32; c, cw = chip(cx, cy, k, t, 12.3)
        b += c; cx += cw + 12
    return doc(W, H, "Architecture Overview", b)

# ---------------------------------------------------------------- figure 3
def fig_envelope():
    W, H = 1400, 1040
    b = frame(W, H)
    def panel(y, h, col, tag, tagicon, title, sub, items, ic, cols=1):
        p = PAL[col]; x = 50; w = W - 100
        o = rrect(x, y, w, h, 12, p["t"], p["l"], 2)
        o += icon(tagicon, x + 18, y + 16, 30, p["m"], 2.2) + text(x + 58, y + 39, tag, 20, 700, p["m"], "start", ls="0.5")
        o += text(W / 2, y + 52, title, 36, 800, p["d"])
        yy = y + 80
        if sub: o += text(W / 2, y + 82, sub, 20, 400, "#4B5563", italic=True); yy = y + 108
        per = (len(items) + cols - 1) // cols
        for i, it in enumerate(items):
            c = i // per; r = i % per
            ix = 330 + c * 360; iy = yy + 10 + r * 29
            o += f'<circle cx="{ix}" cy="{iy - 6}" r="3.6" fill="{INK}"/>' + text(ix + 14, iy, it, 19.5, 400, INK, "start")
        o += f'<circle cx="{W - 190}" cy="{y + h / 2}" r="62" fill="{p["l"]}"/>' + icon(ic, W - 190 - 38, y + h / 2 - 38, 76, p["d"], 1.5)
        return o
    def sep(y, s):
        return (f'<path d="M50 {y}H{W / 2 - 22}M{W / 2 + 22} {y}H{W - 50}" stroke="#374151" stroke-width="2" stroke-dasharray="8 6"/>'
                + icon("lock", W / 2 - 14, y - 15, 28, "#374151", 2) + text(W / 2, y + 30, s, 15.5, 600, "#374151", ls="0.8"))
    b += panel(106, 254, "green", "PUBLIC", "eye", "Public Fields", None,
               ["streamId (random)", "sequence number", "epoch number (business date)", "hash of previous envelope", "release hash (opening, amendment)",
                "new state commitment", "reference data commitments", "nullifier and proof (encumbrance steps)", "submitter signature",
                "regulator's encrypted header key (opening only)"], "globe", 2)
    b += sep(376, "ENCRYPTED WITH HEADER KEY")
    b += panel(418, 222, "orange", "ENCRYPTED", "lock", "Header Ciphertext", "(header key: members and regulator)",
               ["party identifiers", "agreement type", "CDM event type and date", "previous streamId (opening only)"], "doc")
    b += sep(656, "ENCRYPTED WITH EPOCH KEY")
    b += panel(698, 214, "red", "ENCRYPTED", "lock", "Body Ciphertext", "(epoch key: members only)",
               ["EVM transaction for the deal contracts", "CDM event document", "amounts, assets, state detail", "salt of the state commitment"], "db")
    p = PAL["blue"]
    b += rrect(50, 928, W - 100, 66, 12, p["t"], p["m"], 2)
    b += icon("check", 72, 945, 32, p["m"], 2.2)
    b += text(118, 958, "ACKNOWLEDGEMENTS", 18, 700, p["m"], "start", ls="0.5")
    b += text(118, 981, "posted after execution", 14.5, 400, "#4B5563", "start")
    b += text(W / 2 + 130, 969, "One per other member. The step is final only when every member has acknowledged.", 18.5, 500, p["d"])
    return doc(W, H, "Envelope Structure", b)

# ---------------------------------------------------------------- figure 4
def fig_keys():
    W, H = 1400, 960
    b = ""; K = "#111827"
    b += card(450, 100, 500, 76, "Deal Root Key", "exchanged offline at agreement signing", "key", "blue", 23, 15)
    b += card(40, 250, 220, 76, "Regulator", "header key only", "bank", "grey", 20, 14)
    b += card(330, 250, 280, 76, "Header Key", None, "eye", "blue", 22)
    b += card(690, 250, 320, 76, "Body Key", "stored wrapped under the key-encryption key", "lock", "blue", 22, 14)
    b += card(1090, 250, 270, 76, "Per-deal Signing Keys", "one pair per member", "pen", "blue", 18.5, 14)
    b += line([(700, 176), (700, 212), (470, 212), (470, 248)], K) + line([(700, 212), (850, 212), (850, 248)], K)
    b += line([(850, 212), (1225, 212), (1225, 248)], K)
    b += line([(330, 288), (262, 288)], K)
    # HSM boundary
    p = PAL["purple"]
    b += rrect(560, 376, 580, 230, 16, p["t"], p["m"], 2.2, "9 6")
    b += icon("chip", 578, 390, 30, p["m"], 2.2) + text(616, 413, "MEMBER HARDWARE SECURITY MODULE", 15, 700, p["m"], "start", ls="0.8")
    b += card(580, 436, 250, 84, "Key-encryption Key", "created here, never exported", "key", "purple", 18, 13.5)
    b += card(860, 436, 260, 84, "Unwrap and Derive", "HKDF(body key, streamId, business day)", "gear", "purple", 18, 13)
    b += line([(830, 478), (858, 478)], p["d"])
    b += line([(850, 326), (850, 380), (990, 380), (990, 434)], K)
    b += label(915, 365, "wrapped body key", 13, "#374151")
    b += text(850, 590, "The body key is in clear only here, for one derivation", 14.5, 600, p["d"])
    b += card(1170, 410, 200, 120, "Threshold Escrow", "shares of the unwrapped body key", "split", "green", 18, 13.5)
    b += line([(1010, 300), (1050, 300), (1050, 340), (1270, 340), (1270, 408)], PAL["green"]["d"], 2.2, "7 5")
    b += label(1160, 340, "split into shares", 13, PAL["green"]["d"])
    # epoch keys
    b += line([(990, 606), (990, 640)], K, arrow=False) + line([(555, 640), (1125, 640)], K, arrow=False)
    xs = [430, 715, 1000]
    labs = [("Today's Epoch Key", "online", "blue"), ("Yesterday's Epoch Key", "regenerated when needed", "grey"), ("Earlier Epoch Keys", "regenerated when needed", "grey")]
    for x, (t, s_, c) in zip(xs, labs):
        b += line([(x + 125, 640), (x + 125, 676)], K)
        b += card(x, 678, 250, 80, t, s_, "clock", c, 18, 13.5)
    b += card(40, 678, 300, 80, "Member Online Systems", "hold today's epoch key only", "users", "grey", 17.5, 13.5)
    b += line([(430, 718), (342, 718)], K)
    b += card(560, 840, 560, 84, "Arbitrator or Court", "one member releases the epoch keys for the disputed business days", "scales", "orange", 21, 14.5)
    b += line([(840, 758), (840, 838)], PAL["orange"]["d"], 2.2, "7 5")
    b += label(990, 798, "on dispute, released by one member", 13.5, PAL["orange"]["d"])
    b += text(60, 870, "A leaked epoch key exposes one business day.", 16, 500, "#374151", "start")
    b += text(60, 894, "A new member receives no earlier keys.", 16, 500, "#374151", "start")
    return doc(W, H, "Key Hierarchy and Distribution", b)

# ---------------------------------------------------------------- lanes
def lanes(title, actors, rows, W=1400, row_h=62, phases=None, note=None):
    """actors: [(name, icon, color)], rows: list of dict(kind='msg'|'self'|'phase', ...)"""
    n = len(actors); m = 60; lw = (W - 2 * m) / n
    cx = [m + lw * (i + 0.5) for i in range(n)]
    top = 100; hh = 84; y = top + hh + 30
    body = ""; ys = []
    for r in rows:
        ys.append(y)
        y += r.get("h", row_h)
    bottom = y + 10
    H = int(bottom + (70 if note else 30))
    b = ""
    for i, (name, ic, col) in enumerate(actors):
        p = PAL[col]
        b += f'<path d="M{cx[i]} {top + hh}V{bottom}" stroke="{p["l"]}" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>'
    k = 0
    for r, yy in zip(rows, ys):
        if r["kind"] == "phase":
            p = PAL[r.get("col", "grey")]
            b += rrect(m - 20, yy - 4, W - 2 * m + 40, 34, 8, p["l"])
            b += text(m, yy + 19, r["text"].upper(), 15, 700, p["d"], "start", ls="1")
            continue
        k += 1
        if r["kind"] == "self":
            a = r["at"]; p = PAL[actors[a][2]]
            opt = r.get("optional")
            lines = wrap(r["text"], r.get("w", 300), 15, False)
            bw = max(est(l, 15) for l in lines) + 62; bh = max(40, len(lines) * 19 + 14)
            bx = min(max(cx[a] - bw / 2, 12), W - bw - 12)
            b += rrect(bx, yy, bw, bh, 9, p["t"], p["m"], 1.6, "6 4" if opt else None)
            b += num(bx + 22, yy + bh / 2, k, actors[a][2], 13)
            for i, l in enumerate(lines):
                b += text(bx + 44, yy + bh / 2 - (len(lines) - 1) * 9.5 + 5 + i * 19, l, 15, 500, INK, "start")
        else:
            a = r["frm"]; col = actors[a][2]; p = PAL[col]
            tos = r["to"] if isinstance(r["to"], list) else [r["to"]]
            ay = yy + 34
            far = max(tos, key=lambda t: abs(cx[t] - cx[a]))
            for t in tos:
                d = 1 if cx[t] > cx[a] else -1
                b += line([(cx[a] + d * 15, ay), (cx[t] - d * 4, ay)], p["d"], 2.4, "7 5" if r.get("dashed") else None)
                b += f'<circle cx="{cx[t]}" cy="{ay}" r="4.5" fill="{p["d"]}"/>'
            b += num(cx[a], ay, k, col, 13)
            lx = (cx[a] + cx[min(tos, key=lambda t: abs(cx[t] - cx[a]))]) / 2
            b += text(lx, ay - 11, r["text"], 15, 500, INK)
    for i, (name, ic, col) in enumerate(actors):
        b += card(cx[i] - lw / 2 + 8, top, lw - 16, hh, name, None, ic, col, 17.5)
    if note:
        p = PAL["blue"]
        b += rrect(m, bottom + 8, W - 2 * m, 46, 10, p["t"], p["m"], 1.6)
        b += icon("shield", m + 14, bottom + 17, 28, p["m"], 2) + text(m + 54, bottom + 38, note, 16.5, 500, p["d"], "start")
    return doc(W, H, title, b)

def fig_sequence():
    A = [("Member A service", "gear", "blue"), ("Envelope log contract", "mail", "grey"), ("Validators", "network", "grey"),
         ("Member B service", "gear", "blue"), ("Holder of record", "box", "green"), ("Regulator", "bank", "orange")]
    R = [dict(kind="self", at=0, text="Build the step's transaction and CDM documents, execute it in the deal's private EVM, compute the new state commitment", w=420, h=80),
         dict(kind="self", at=0, text="If the step encumbers an asset lot: produce the encumbrance proof and nullifier", w=420, optional=True, h=74),
         dict(kind="msg", frm=0, to=1, text="encrypted envelope"),
         dict(kind="self", at=1, text="Check sequence, previous hash, signature, reference datasets; on encumbrance steps verify the proof and that the nullifier is unused", w=470, h=80),
         dict(kind="msg", frm=1, to=2, text="ordered in a QBFT block"),
         dict(kind="msg", frm=2, to=[3, 4], text="envelope"),
         dict(kind="self", at=3, text="Decrypt and execute in its own private EVM for the deal", w=220, h=70),
         dict(kind="self", at=4, text="Decrypt and execute in its own private EVM for the deal", w=220, h=70),
         dict(kind="msg", frm=3, to=1, text="acknowledgement"),
         dict(kind="msg", frm=4, to=1, text="acknowledgement"),
         dict(kind="self", at=1, text="Every member has acknowledged: mark the step final", w=420, h=58),
         dict(kind="msg", frm=2, to=5, text="envelope: the regulator decrypts the header only", dashed=True)]
    return lanes("Step Sequence", A, R, note="A step is final only when every other member has acknowledged it. Silence never counts as acceptance.")

def fig_encumbrance():
    A = [("Holder of record", "bank", "green"), ("Pledgor", "users", "blue"), ("Shared chain", "network", "grey")]
    R = [dict(kind="msg", frm=0, to=2, text="publish inventory commitment (each business day)"),
         dict(kind="msg", frm=1, to=0, text="request the lot's inventory path"),
         dict(kind="msg", frm=0, to=1, text="inventory path and nullifier for the lot", dashed=True),
         dict(kind="self", at=1, text="Produce the proof of derivation and inventory membership", w=420, h=78),
         dict(kind="msg", frm=1, to=2, text="envelope with nullifier and proof"),
         dict(kind="self", at=2, text="Verify the proof against the current or previous inventory commitment", w=420, h=58),
         dict(kind="self", at=2, text="Check the nullifier is not in the set, then insert it", w=400, h=58)]
    return lanes("Asset Encumbrance Flow", A, R, W=1400, row_h=66,
                 note="The circuit proves derivation only. The contract rejects a nullifier that is already in the set.")

def fig_dispute():
    A = [("Deal members", "users", "blue"), ("Shared chain", "network", "grey"), ("Regulator", "bank", "orange"),
         ("Escrow holders", "split", "green"), ("Arbitrator or court", "scales", "purple")]
    R = [dict(kind="phase", text="Deal setup", h=46),
         dict(kind="msg", frm=0, to=1, text="opening envelope + key"),
         dict(kind="msg", frm=0, to=3, text="shares of the body key, offline"),
         dict(kind="msg", frm=1, to=2, text="opening envelope", dashed=True),
         dict(kind="self", at=2, text="Decrypt the header key; escalate off-chain if it does not open", w=300, h=72),
         dict(kind="phase", text="Each step", h=46),
         dict(kind="msg", frm=1, to=2, text="envelope", dashed=True),
         dict(kind="self", at=2, text="Decrypt the header only", w=260, h=58),
         dict(kind="phase", text="Dispute", h=46, col="red"),
         dict(kind="msg", frm=0, to=1, text="rejection or dispute envelope"),
         dict(kind="msg", frm=0, to=4, text="epoch keys for the disputed period, regenerated from the body key"),
         dict(kind="msg", frm=4, to=1, text="read the stream in chain order"),
         dict(kind="self", at=4, text="Decrypt and execute the stream in a private EVM under the deal's logic release", w=250, h=72),
         dict(kind="msg", frm=4, to=1, text="ruling envelope, signed with the network arbitrator key")]
    return lanes("Regulator Access and Disputes", A, R, row_h=60,
                 note="One member can prove a deal's content alone. The regulator never receives body keys.")

# ---------------------------------------------------------------- figure 6
def fig_states():
    W, H = 1400, 760
    b = ""
    def pill(x, y, w, t, col, ic):
        p = PAL[col]
        return (rrect(x, y, w, 66, 33, p["t"], p["m"], 2.2) + medallion(x + 36, y + 33, 22, ic, col)
                + text(x + 36 + (w - 36) / 2 + 6, y + 41, t, 22, 700, p["d"]))
    G, R_, O, K, V = PAL["green"]["d"], PAL["red"]["d"], PAL["orange"]["d"], "#1F2937", PAL["purple"]["d"]
    b += line([(280, 163), (428, 163)], K) + label(354, 141, "contract checks pass", 13.5)
    b += line([(650, 163), (1118, 163)], G, 3) + label(884, 141, "every other member has acknowledged", 15, G, weight=700)
    b += line([(170, 196), (170, 398)], R_) + label(170, 296, "sequence, signature,\nproof or nullifier\ncheck fails", 13.5, R_)
    b += line([(490, 196), (490, 358)], O) + label(420, 280, "a member posts\na rejection", 13.5, O)
    b += line([(600, 196), (600, 290), (760, 290), (760, 358)], O) + label(730, 268, "acknowledgement deadline passes", 13.5, O)
    b += line([(875, 393), (998, 393)], V)
    b += line([(445, 426), (445, 490), (1070, 490), (1070, 428)], V)
    b += line([(1200, 358), (1200, 198)], G) + label(1262, 280, "ruling upholds the step\nor accepts a late\nacknowledgement", 13.5, G)
    b += line([(1180, 426), (1180, 548)], R_, 2.2, "7 5") + label(1262, 490, "ruling voids the step", 13.5, R_)
    b += pill(60, 130, 220, "Submitted", "grey", "mail") + pill(430, 130, 220, "Recorded", "blue", "list")
    b += pill(1120, 130, 220, "Final", "green", "check") + pill(60, 400, 220, "Rejected", "red", "x")
    b += pill(330, 360, 230, "Contested", "orange", "flag") + pill(645, 360, 230, "Timed out", "orange", "clock")
    b += pill(1000, 360, 260, "Ruling envelope", "purple", "scales") + pill(1070, 550, 220, "Voided", "red", "ban")
    p = PAL["blue"]
    b += rrect(60, 668, W - 120, 52, 10, p["t"], p["m"], 1.6) + icon("shield", 76, 680, 28, p["m"], 2)
    b += text(116, 701, "The next step of a stream is accepted only after the previous step is Final or Voided.", 17, 500, p["d"], "start")
    return doc(W, H, "Step States", b)

def fig_member_change():
    A = [("Continuing members", "users", "blue"), ("New member", "users", "green"), ("Shared chain", "network", "grey")]
    R = [dict(kind="msg", frm=0, to=2, text="closing envelope of the old stream"),
         dict(kind="msg", frm=0, to=1, text="new root key, exchanged offline", dashed=True),
         dict(kind="msg", frm=0, to=1, text="current deal state and its salt"),
         dict(kind="msg", frm=1, to=2, text="read the last state commitment of the old stream"),
         dict(kind="self", at=1, text="Check that the state and salt hash to that commitment", w=420, h=58),
         dict(kind="msg", frm=0, to=2, text="opening envelope of the new stream"),
         dict(kind="msg", frm=1, to=2, text="acknowledgement")]
    return lanes("Member Change", A, R, row_h=64,
                 note="The new member receives no earlier keys. Earlier envelopes stay on-chain and unreadable to it.")

# ---------------------------------------------------------------- figure 9
def fig_phases():
    W, H = 1400, 640
    b = ""
    ph = [("Phase 1", "Envelope log, private EVM, encumbrance proofs", "holder of record; one margin call flow", "Outsider inference; latency, proving time, throughput", "mail", "blue"),
          ("Phase 2", "Regulator header key; proof by one party", "with regenerated epoch keys", "Regulator model; key derivation", "key", "green"),
          ("Phase 3", "Threshold escrow, member change", "key destruction; release amendment", "Production nullifier set", "shield", "orange"),
          ("Phase 4", "Remaining flows", "retirement of the visible path", "Readiness for a wider trial", "users", "purple")]
    cw = 300; gap = 40; x0 = (W - 4 * cw - 3 * gap) / 2
    for i, (n, t, s, inf, ic, col) in enumerate(ph):
        p = PAL[col]; x = x0 + i * (cw + gap); y = 110
        b += rrect(x, y, cw, 460, 16, p["t"], p["m"], 2)
        b += medallion(x + cw / 2, y + 62, 36, ic, col)
        b += text(x + cw / 2, y + 138, n, 28, 800, p["d"])
        o, h1 = mtext(x + cw / 2, y + 178, t, cw - 36, 18, 600, INK); b += o
        o, h2 = mtext(x + cw / 2, y + 178 + h1 + 6, s, cw - 36, 15.5, 400, "#4B5563", italic=True); b += o
        b += rrect(x + 16, y + 330, cw - 32, 112, 10, "#FFFFFF", p["l"], 1.6)
        b += text(x + cw / 2, y + 356, "INFORMS", 13.5, 700, p["m"], ls="1.2")
        o, _ = mtext(x + cw / 2, y + 384, inf, cw - 60, 15.5, 500, p["d"]); b += o
        if i < 3: b += line([(x + cw + 6, y + 230), (x + cw + gap - 6, y + 230)], "#1F2937", 3)
    b += text(W / 2, 606, "Each phase ends with something that runs on the local Besu network. No requirement is claimed as met until its phase has run.", 16.5, 500, "#374151")
    return doc(W, H, "Prototype Phases", b)

FIGS = [fig_record, fig_components, fig_envelope, fig_keys, fig_member_change, fig_sequence, fig_states, fig_encumbrance, fig_dispute, fig_phases]

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for i, f in enumerate(FIGS, 1):
        svg = f(); p = os.path.join(out, f"fig-{i}.svg"); open(p, "w").write(svg)
        subprocess.check_call(["rsvg-convert", "-z", "2", "-o", os.path.join(out, f"fig-{i}.png"), p])
    print("ok", len(FIGS))
