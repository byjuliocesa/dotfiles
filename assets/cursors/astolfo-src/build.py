#!/usr/bin/env python3
"""Gera o tema de cursor astolfo-cursor (Xcursor) a partir dos sprites deste arquivo.

Uso: build.py <pasta de saída>      cria <saída>/astolfo-cursor
"""
import os
import struct
import sys

N = 32
SIZES = (32, 48, 64, 96)
PAL = {
    "K": "2b1a2e", "P": "f08fb0", "L": "fcbdd0", "D": "c9618c", "W": "ffffff", "g": "cfc6dc",
    "S": "ffe6d8", "s": "f7bda9", "E": "6a3fb5", "e": "b48cf0", "M": "a82c48", "B": "43364c",
    "A": "5d5270", "R": "c8324c", "r": "8f1f3a", "G": "f2c14e", "Y": "ffe9a0", "O": "b5762a",
    "V": "7a4fd0", "H": "ff5c8a",
}

STAND = """
......KKKKKKK.......
....KKPPLLLPPKK.....
...KPPPLLLPPPPPK....
..KPPPLLPPPPPPPPK...
..KPPLPPPPWWPPPPK...
..KPPPPPPPWWPPPPK...
..KPPPPDPPWWPDPPK...
..KPPPDPPPWPPPPPK...
..KPPDPPDPWPDPPPK...
..KPPDPDSDWDSDPPK...
..KPDSKKSSSSKKDPK...
..KPDSEESSSSEEDPK...
..KPDSEWSSSSEWDPK...
..KPDsEeSSSSEesDPK..
..KPPDSSMMMMSSDPPK..
...KPPDSSMMSSDPPK...
...KPKKDssssDKKPK...
....KgWWWGGWWWgK....
....KWWAAGGAAWWK....
...KWSKAAAAAAKSWK...
...KWKRAGGGGARKWK...
...KRRRAAAAAARRRK...
...KRRKSSKKSSKRRK...
....KKKAAKKAAKKK....
......KKK..KKK......
""".strip().split("\n")

BOW = """
KK....
KBKK..
KABBK.
.KBBBK
KABBK.
KBKK..
KK....
""".strip().split("\n")

BRAID = """
.KKK.
KLPPK
KPPDK
.KDK.
KLPPK
KPPDK
.KDK.
KBBBK
.KLK.
KLPDK
.KKK.
""".strip().split("\n")

# Deitado sobre os braços, com as luvas de armadura: acompanha as mãos.
REST = STAND[:15] + [
    "..KKKKDSSMMSSDKKKK..",
    ".KWWGWKKKKKKKWGWWK..",
    "KWWgGWWWKKWWWWGgWWK.",
    "KgWgGggWKKWggGWgWgK.",
    ".KKKKKKKKKKKKKKKKKK.",
]

EYES = {
    "open": None,
    "blink": ["SS....SS", "SS....SS", "KK....KK", "SS....SS"],
    "happy": ["SS....SS", "KK....KK", "KS....SK", "SS....SS"],
    "sad": ["KS....SK", "SK....KS", "KS....SK", "eS....Se"],
}
MOUTH = {
    "smile": None,
    "wide": ["SMMMMS", "SMHHMS"],
    "sad": ["SSMMSS", "SMSSMS"],
    "small": ["SSSSSS", "SSMMSS"],
}

ARROW = """
KK.........
KYKK.......
KYGGKK.....
.KYGGGKK...
.KYGGGOOKK.
..KYGGOOOOK
..KYGOOOKK.
...KGOOK...
...KGOK....
....KOK....
....KK.....
""".strip().split("\n")
OPEN = """
...KK.KK...
..KWKKWKKK.
..KWKKWKWK.
..KWKKWKWK.
KKKWWWWWWK.
KWKWWWWWWK.
KWWWWWWWgK.
.KWWWWWgK..
..KGYGGK...
..KOGGOK...
..KKKKKK...
""".strip().split("\n")
POINT = """
..KK.......
.KWWK......
.KWWK......
.KWWKKK....
.KWWKWKKK..
KKWWWWWWK..
KWWWWWWWK..
KWWWWWWgK..
.KWWWWgK...
..KGYGK....
..KKKKK....
""".strip().split("\n")
FIST = """
...........
..KKKKKKK..
.KWKWKWKWK.
.KWKWKWKWK.
KKWWWWWWWK.
KWKWWWWWWK.
KWWWWWWWgK.
.KWWWWWgK..
..KGYGGK...
..KOGGOK...
..KKKKKK...
""".strip().split("\n")
QUESTION = """
..KKKKK..
.KHHHHHK.
KHHKKKHHK
KHHK.KHHK
.KK.KHHK.
...KHHK..
...KHHK..
....KK...
...KHHK..
...KHHK..
....KK...
""".strip().split("\n")
FORBID = """
...KKKKK...
.KKRRRRRKK.
.KRRKKKRRK.
KRRRRK.KKRK
KRKRRRK.KRK
KRK.KRRRKRK
KRK..KRRRRK
KRKK..KRRRK
.KRRKKKRRK.
.KKRRRRRKK.
...KKKKK...
""".strip().split("\n")
HEART = """
.KK.KK.
KHHKHHK
KHWHHHK
KHHHHHK
.KHHHK.
..KHK..
...K...
""".strip().split("\n")
PLUS = """
.KKKKK.
KWWVWWK
KWWVWWK
KVVVVVK
KWWVWWK
KWWVWWK
.KKKKK.
""".strip().split("\n")
LINK = """
.KKKKK.
KWVVVWK
KWWWVWK
KWWVWVK
KWVWWWK
KVWWWWK
.KKKKK.
""".strip().split("\n")


def lens(minus):
    grid = [list(r) for r in """
..KKKKK....
.KGGGGGK...
KGWWWWWGK..
KGWWVWWGK..
KGWVVVWGK..
KGWWVWWGK..
KGWWWWWGK..
.KGGGGGKKK.
..KKKKKKOOK
.......KOOK
........KK.
""".strip().split("\n")]
    if minus:
        grid[3][4] = grid[5][4] = "W"
    return ["".join(r) for r in grid]


def blank():
    return [["."] * N for _ in range(N)]


def put(canvas, sprite, x, y):
    for j, row in enumerate(sprite):
        for i, c in enumerate(row):
            if c != "." and 0 <= x + i < N and 0 <= y + j < N:
                canvas[y + j][x + i] = c


def sticker(canvas):
    """Contorno branco, para o boneco aparecer em fundo escuro."""
    out = [r[:] for r in canvas]
    for y in range(N):
        for x in range(N):
            if canvas[y][x] == "." and any(
                0 <= y + b < N and 0 <= x + a < N and canvas[y + b][x + a] != "."
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))
            ):
                out[y][x] = "W"
    return out


def overlay(rows, sprite, x, y):
    for j, line in enumerate(sprite):
        for i, c in enumerate(line):
            if c != "." and y + j < len(rows) and x + i < len(rows[0]):
                rows[y + j][x + i] = c


def astolfo(pose="stand", eyes="open", mouth="smile", sway=0, wave=None):
    rows = [list(r) for r in (STAND if pose == "stand" else REST)]
    if EYES[eyes]:
        for j, line in enumerate(EYES[eyes]):
            for i, c in enumerate(line):
                if c != ".":
                    rows[10 + j][6 + i] = c
    if MOUTH[mouth]:
        for j, line in enumerate(MOUTH[mouth]):
            rows[14 + j][7:13] = list(line)
    overlay(rows, BOW, 0, 2)
    overlay(rows, [row[::-1] for row in BOW], 13, 2)
    if pose == "stand":
        overlay(rows, BRAID[:4], 15, 13)
        overlay(rows, BRAID[4:], 15 - sway, 17)
    else:
        overlay(rows, BRAID[:7], 15, 12)
    if wave is not None:
        arm = [".KKK.", "KWWWK", "KWWgK", ".KGGK", "..KAK"] if wave else ["KKK..", "KWWK.", "KWWWK", ".KGGK", "..KAK"]
        for j, line in enumerate(arm):
            for i, c in enumerate(line):
                if c != ".":
                    rows[15 + j][i] = c
    return ["".join(r) for r in rows]


def scene(tool, badge=None, badge_at=(0, 0), extra=(), **pose):
    canvas = blank()
    sprite = astolfo(**pose)
    put(canvas, sprite, 11, N - 1 - len(sprite))
    canvas = sticker(canvas)
    if tool:
        put(canvas, tool, 0, 0)
    if badge:
        put(canvas, badge, *badge_at)
    for item, x, y in extra:
        put(canvas, item, x, y)
    return canvas


def idle(tool, mouth="smile", eyes="open", **kw):
    """Trança balançando e uma piscada por ciclo."""
    frames = []
    for i in range(16):
        e = "blink" if eyes == "open" and i == 12 else eyes
        frames.append(scene(tool, mouth=mouth, eyes=e, sway=1 if (i // 4) % 2 else 0, **kw))
    return frames


def resting(tool, **kw):
    return [scene(tool, pose="rest", eyes="blink" if i == 12 else "open", mouth="smile", **kw) for i in range(16)]


def waving(tool):
    frames = []
    for i in range(12):
        heart = [(HEART, 0, 20 - i)] if i < 10 else []
        frames.append(scene(tool, eyes="happy", mouth="wide", wave=(i // 2) % 2, sway=(i // 3) % 2, extra=heart))
    return frames


def lines(*segments, heads=()):
    """Haste dourada com contorno; heads são pontas (x, y, dx, dy)."""
    gold = {}
    for (x0, y0), (x1, y1) in segments:
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for t in range(steps + 1):
            x, y = round(x0 + (x1 - x0) * t / steps), round(y0 + (y1 - y0) * t / steps)
            gold[x, y] = "G"
            if abs(x1 - x0) >= abs(y1 - y0):
                gold[x, y + 1] = "O"
            else:
                gold[x + 1, y] = "O"
    for x, y, dx, dy in heads:
        for d in range(5):
            if dx and dy:
                for k in range(5 - d):
                    gold[x - dx * d, y - dy * k] = "P" if d + k else "L"
            else:
                for k in range(-d, d + 1):
                    for w in (0, 1):
                        gold[(x - dx * d, y + k + (w if k >= 0 else 0)) if dx else (x + k + (w if k >= 0 else 0), y - dy * d)] = "L" if k < 0 else "P"
    canvas = blank()
    for (x, y), c in gold.items():
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                if 0 <= x + a < N and 0 <= y + b < N and canvas[y + b][x + a] == ".":
                    canvas[y + b][x + a] = "K"
    for (x, y), c in gold.items():
        if 0 <= x < N and 0 <= y < N:
            canvas[y][x] = c
    return [canvas]


def center(sprite):
    canvas = blank()
    big = ["".join(c * 2 for c in row) for row in sprite for _ in (0, 1)]
    put(canvas, big, (N - len(big[0])) // 2, (N - len(big)) // 2)
    return [canvas]


H = lines(((8, 15), (23, 15)), heads=((4, 15, -1, 0), (27, 15, 1, 0)))
VERT = lines(((15, 8), (15, 23)), heads=((15, 4, 0, -1), (15, 27, 0, 1)))
D1 = lines(((8, 8), (23, 23)), heads=((6, 6, -1, -1), (25, 25, 1, 1)))
D2 = lines(((23, 8), (8, 23)), heads=((25, 6, 1, -1), (6, 25, -1, 1)))
MOVE = lines(((8, 15), (23, 15)), ((15, 8), (15, 23)),
             heads=((3, 15, -1, 0), (28, 15, 1, 0), (15, 3, 0, -1), (15, 28, 0, 1)))
SCROLL = lines(((15, 15), (15, 15)),
               heads=((3, 15, -1, 0), (28, 15, 1, 0), (15, 3, 0, -1), (15, 28, 0, 1)))
CROSS = lines(((5, 15), (26, 15)), ((15, 5), (15, 26)))
CROSSHAIR = lines(((5, 15), (11, 15)), ((20, 15), (26, 15)), ((15, 5), (15, 11)), ((15, 20), (15, 26)))
IBEAM = lines(((15, 7), (15, 24)), ((11, 6), (20, 6)), ((11, 25), (20, 25)))
VTEXT = lines(((7, 15), (24, 15)), ((6, 11), (6, 20)), ((25, 11), (25, 20)))
BOX = lines(((6, 6), (25, 6)), ((6, 25), (25, 25)), ((6, 6), (6, 25)), ((25, 6), (25, 25)))
# Pena: escreve pela ponta, no canto de cima.
QUILL = [blank()]
put(QUILL[0], """
KK...........
KOK..........
.KOKKK.......
..KOPLKK.....
..KPOPLLKK...
..KLPOPLLLK..
...KLPOPLLLK.
...KLLPOPPLLK
....KLLPDPPLK
.....KLLPDPPK
......KKLPDPK
........KKKDK
...........KK
""".strip().split("\n"), 0, 0)

ARROW_IDLE = idle(ARROW)
REST_AT = (2, 12)
# desenho -> (quadros, ponto de clique, ms por quadro)
ART = {
    "arrow": (ARROW_IDLE, (0, 0), 130),
    "alias": (idle(ARROW, badge=LINK, badge_at=(2, 14)), (0, 0), 130),
    "copy": (idle(ARROW, badge=PLUS, badge_at=(2, 14)), (0, 0), 130),
    "link": (idle(ARROW, badge=LINK, badge_at=(2, 14)), (0, 0), 130),
    "forbidden": (idle(FORBID, eyes="sad", mouth="sad"), (5, 5), 130),
    "help": (idle(QUESTION, mouth="small"), (4, 5), 130),
    "pointer": (resting(POINT), (2, 0), 130),
    "grab": (resting(OPEN), (5, 5), 130),
    "grabbing": (resting(FIST), (5, 5), 130),
    "ask": (resting(FIST, badge=HEART, badge_at=(11, 0)), (5, 5), 130),
    "wait": (waving(None), (16, 16), 100),
    "progress": (waving(ARROW), (0, 0), 100),
    "zoom_in": (idle(lens(False)), (4, 4), 130),
    "zoom_out": (idle(lens(True)), (4, 4), 130),
    "h": (H, (15, 15), 0), "v": (VERT, (15, 15), 0), "d1": (D1, (15, 15), 0), "d2": (D2, (15, 15), 0),
    "move": (MOVE, (15, 15), 0), "scroll": (SCROLL, (15, 15), 0), "cross": (CROSS, (15, 15), 0),
    "crosshair": (CROSSHAIR, (15, 15), 0), "ibeam": (IBEAM, (15, 15), 0), "vtext": (VTEXT, (15, 15), 0),
    "box": (BOX, (15, 15), 0), "pencil": (QUILL, (0, 0), 0), "circle": (center(FORBID), (16, 16), 0),
}

NAMES = {
    "arrow": "default left_ptr arrow top_left_arrow right_ptr context-menu wayland-cursor X_cursor x-cursor dnd-move dnd-none "
             "center_ptr pirate",
    "alias": "alias",
    "copy": "copy dnd-copy 1081e37283d90000800003c07f3ef6bf 6407b0e94181790501fd1e167b474872 b66166c04f8c3109214a4fbd64a50fc8",
    "link": "link dnd-link 3085a0e285430894940527032f8b26df 640fb0e74195791501fd1ed57b41487f a2a266d0498c3104214a47bd64ab0fc8",
    "forbidden": "not-allowed no-drop forbidden dnd-no-drop 03b6e0fcb3499374a867c041f52298f0",
    "circle": "circle crossed_circle",
    "help": "help question_arrow whats_this left_ptr_help 5c6cd98b3f3ebcb1f9c7f1c204630408 d9ce0ab605698f320427677b458ad60b",
    "pointer": "pointer hand hand2 pointing_hand 9d800788f1b08800ae810202380a0822 e29285e634086352946a0e7090d73106",
    "grab": "grab openhand hand1 5aca4d189052212118709018842178c0",
    "grabbing": "grabbing closedhand 208530c400c041818281048008011002 fcf21c00b30f7e3f83fe0dfd12e71cff",
    "ask": "dnd-ask dnd_ask",
    "wait": "wait watch",
    "progress": "progress left_ptr_watch half-busy 00000000000000020006000e7e9ffc3f 08e8e1c95fe2fc01f976f1e063a24ccd "
                "3ecb610c1bf2410f44200f48c40d3599",
    "zoom_in": "zoom-in zoom_in", "zoom_out": "zoom-out zoom_out",
    "h": "ew-resize e-resize w-resize col-resize size_hor sb_h_double_arrow h_double_arrow split_h left_side right_side "
         "left-arrow right-arrow sb_left_arrow sb_right_arrow left_tee right_tee 028006030e0e7ebffc7f7070c0600140 "
         "14fef782d02440884392942c11205230",
    "v": "ns-resize n-resize s-resize row-resize size_ver sb_v_double_arrow v_double_arrow double_arrow split_v top_side "
         "bottom_side up-arrow down-arrow sb_up_arrow sb_down_arrow top_tee bottom_tee 00008160000006810000408080010102 "
         "2870a09082c103050810ffdffffe0204",
    "d1": "nwse-resize nw-resize se-resize size_fdiag bd_double_arrow top_left_corner bottom_right_corner ul_angle lr_angle "
          "c7088f0f3e6c8088236ef8e1e3e70000",
    "d2": "nesw-resize ne-resize sw-resize size_bdiag fd_double_arrow top_right_corner bottom_left_corner ur_angle ll_angle "
          "fcf1c3c7cd4491d801f1e1c78f100000",
    "move": "move fleur size_all size-all pointer-move 4498f0e0c1937ffe01fd06f973665830 9081237383d90e509aa00f00170e968f",
    "scroll": "all-scroll", "cross": "cross plus cell", "crosshair": "crosshair tcross cross_reverse diamond_cross target",
    "ibeam": "text xterm ibeam", "vtext": "vertical-text", "box": "dotbox dotbox_mask dot_box_mask draped_box icon color-picker",
    "pencil": "pencil draft draft_large draft_small",
}


def scaled(canvas, size):
    """32, 64 e 96 são múltiplos exatos; 48 faz a média de blocos de 3 px reduzidos por 2."""
    rgb = {c: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for c, h in PAL.items()}
    out = bytearray()
    for y in range(size):
        for x in range(size):
            spots = [canvas[int((y + b) * N / size)][int((x + a) * N / size)] for a in (.25, .75) for b in (.25, .75)]
            solid = [rgb[c] for c in spots if c != "."]
            alpha = 255 * len(solid) // 4
            # O Xcursor guarda a cor já multiplicada pela transparência.
            r, g, b = (sum(p[i] for p in solid) // 4 for i in range(3))
            out += bytes((b, g, r, alpha))
    return bytes(out)


def xcursor(frames, hot, delay):
    chunks = [(s, scaled(f, s)) for s in SIZES for f in frames]
    pos = 16 + 12 * len(chunks)
    toc, body = b"", b""
    for size, pixels in chunks:
        toc += struct.pack("<III", 0xFFFD0002, size, pos + len(body))
        hx, hy = hot[0] * size // N, hot[1] * size // N
        body += struct.pack("<9I", 36, 0xFFFD0002, size, 1, size, size, hx, hy, delay) + pixels
    return struct.pack("<4sIII", b"Xcur", 16, 0x10000, len(chunks)) + toc + body


def main(out):
    theme = os.path.join(out, "astolfo-cursor")
    cursors = os.path.join(theme, "cursors")
    os.makedirs(cursors, exist_ok=True)
    for art, (frames, hot, delay) in ART.items():
        first, *aliases = NAMES[art].split()
        with open(os.path.join(cursors, first), "wb") as f:
            f.write(xcursor(frames, hot, delay))
        for alias in aliases:
            path = os.path.join(cursors, alias)
            if os.path.lexists(path):
                os.remove(path)
            os.symlink(first, path)
    with open(os.path.join(theme, "index.theme"), "w") as f:
        f.write("[Icon Theme]\nName=Astolfo Cursor\nComment=Astolfo em pixel art\nInherits=breeze_cursors\n")


if __name__ == "__main__":
    main(sys.argv[1])
