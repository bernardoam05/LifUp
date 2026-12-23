"""Beasts and creatures. Each is one idea of its own, drawn from scratch."""
import math

from ink import INK, Figure, burst, dark, flip, light, mix, oval, pair, ribbon, spine

S, L = Figure.fill, Figure.stroke
NO = (0, 0)


def limb(path, widths, start=True, end=False):
    """A ribbon with rounded ends, for shoulders, hips and fingers that sit on top of a body."""
    pts = ribbon(path, widths)
    n = len(pts) // 2
    a, b = pts[:n], pts[n:][::-1]

    def cap(p, q, back):
        cx, cy, rx, ry = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, (p[0] - q[0]) / 2, (p[1] - q[1]) / 2
        k = 1 if back else -1
        return [(cx + rx * math.cos(t) + k * ry * math.sin(t), cy + ry * math.cos(t) - k * rx * math.sin(t), False) for t in (math.pi * i / 6 for i in range(1, 6))]
    out = [(x, y, False) for x, y, _ in a]
    out += cap(a[-1], b[-1], True) if end else []
    tail = [(x, y, False) for x, y, _ in b[::-1]]
    if not end:
        out[-1], tail[0] = (*out[-1][:2], True), (*tail[0][:2], True)
    out += tail
    if start:
        out += cap(a[0], b[0], False)[::-1]
    else:
        out[0], out[-1] = (*out[0][:2], True), (*out[-1][:2], True)
    return out


def nudge(f, dx, dy, k=1):
    """The finished figure moved and scaled, for the ones that outgrew the canvas."""
    for part in (f.back, f.body):
        part[:] = [f'<g transform="translate({dx} {dy}) scale({k})">', *part, "</g>"]
    return f


def void_moth():
    """It was told never to fly into the light, so it hugs it instead."""
    f = Figure()
    night, edge, fluff, cyan, bulb = "#4A369A", "#8E72E8", "#D9D2FA", "#7FF5FF", "#FFE79A"
    stars = [(92, 118, 4), (128, 150, 3), (70, 170, 5), (150, 196, 4), (104, 214, 3), (180, 160, 3)]
    fore = "232,206! 176,104 96,44 24,26! 34,70 8,104! 34,140 20,186! 60,206 66,252! 140,262 232,250!"
    hind = "236,236! 150,240 92,262 58,300! 86,328 78,366! 112,376 124,412! 150,400 172,430! 216,380 246,310!"
    for side in (False, True):
        fl = flip if side else (lambda s: s)
        f.shape(fl(hind), edge, shade=(7, 9), inner=S(fl("236,250! 160,262 108,292 98,318 118,346 148,374 180,390 226,330!"), night)
                + S(fl("150,300 176,296 186,320 168,344 142,334"), cyan) + S(fl("158,308 172,306 176,322 164,332 152,326"), night))
        inner = S(fl("232,216! 170,130 110,82 54,56! 60,86 42,108! 62,140 52,172! 88,190 92,228! 150,240 232,240!"), night)
        inner += "".join(S(oval(512 - x if side else x, y, r), "#FFFFFF", .85) for x, y, r in stars)
        inner += S(fl("112,152! 146,128 178,164 150,196! 158,172 144,152"), cyan)
        f.shape(fl(fore), edge, shade=(8, 10), inner=inner)
    f.shape("256,240 292,270 296,350 276,430 256,456 236,430 216,350 220,270", fluff, shade=(8, 9), inner="".join(L(f"210,{y} 256,{y + 12} 302,{y}", 8, edge) for y in (394, 416, 438)))
    # Feathered antennae.
    for w in pair("238,104 214,58 170,22 126,14"):
        for x, y in spine(w)[8::4]:
            k = -1 if x < 256 else 1
            f.ink(f"{x:.0f},{y:.0f} {x - 6 * k:.0f},{y + 26:.0f}", 9)
            f.ink(f"{x:.0f},{y:.0f} {x - 6 * k:.0f},{y + 26:.0f}", 4, fluff)
        f.shape(ribbon(w, [9, 9, 8, 5]), edge, shade=(2, 2), rim=NO, line=4)
    f.shape(burst(256, 224, 92, 70, 15, 6), fluff, shade=(9, 11))
    f.glow(256, 326, 130, bulb, .75)
    # The bulb, cable and all.
    f.ink("256,424 250,462 280,470 306,452 330,478", 13)
    f.ink("256,424 250,462 280,470 306,452 330,478", 5, "#8E8AA8")
    f.shape("232,378! 280,378! 276,424 256,432 236,424", "#B9BDD4", shade=(5, 5), inner="".join(L(f"226,{y} 286,{y - 6}", 4, "#6E6E92") for y in (394, 408, 422)))
    f.shape("256,252 306,270 322,316 304,352 284,384! 228,384! 208,352 190,316 206,270", bulb, shade=(9, 11), inner=S("256,276 284,300 280,340 256,356 232,340 228,300", "#FFFBE8") + L("240,382! 236,334! 248,316 256,334 264,316 276,334! 272,382!", 5, "#E8963A") + L("208,312 214,290 228,276", 7, "#FFFFFF"))
    for w in pair("186,254 178,292 206,322 236,322 238,304 214,298 212,262"):
        f.shape(w, fluff, shade=(4, 5), line=4.5)
    for w in pair("198,330 200,362 220,374 238,366 236,352 222,350 220,330"):
        f.shape(w, fluff, shade=(4, 5), line=4.5)
    # Face squashed happily against the glass.
    f.shape("256,96 304,108 330,150 322,204 288,236 256,240 224,236 190,204 182,150 208,108", fluff, shade=(9, 11))
    for w in pair("214,136 238,146 244,178 226,202 202,192 194,160"):
        f.shape(w, "#2B2360", shade=NO, rim=NO)
    for x in (216, 298):
        f.flat(oval(x - 4, 156, 8, 10), "#FFFFFF")
        f.flat(oval(x + 8, 182, 5, 5), cyan)
        f.flat(oval(x + (-20 if x < 256 else 20), 212, 13, 7), "#FF9CC8", .8)
    f.ink("244,206 252,214 256,208 260,214 268,206", 4.5)
    return f


def rat_king():
    """King of everything behind the skirting board; the throne gets smaller every evening."""
    f = Figure()
    fur, pink, cheese, gold, red = "#8A7C96", "#F2A9BC", "#FFC93F", "#E9B44C", "#C9404E"
    # Throne: a wedge of cheese, nibbled at the top.
    f.shape("312,96! 336,104 346,84! 366,90 376,66! 452,44! 484,92! 484,470! 118,470! 118,352! 312,340!", cheese, shade=(10, 12),
            inner=S("452,30! 500,60! 500,480! 440,480! 440,56!", dark(cheese, .3)) + L("118,356! 312,344! 440,336!", 5, dark(cheese, .55)))
    for x, y, a, b in ((396, 132, 22, 20), (412, 250, 15, 18), (354, 416, 28, 24), (240, 428, 18, 16), (152, 402, 14, 13), (420, 384, 13, 14)):
        f.shape(oval(x, y, a, b), dark(cheese, .38), shade=NO, rim=(-4, -5), line=4)
    f.shape(ribbon("330,344 390,350 436,322 462,362 446,424 476,456", [22, 20, 17, 14, 10, 5]), pink, shade=(4, 5))
    f.shape(ribbon("292,318 210,316 176,392", [48, 38, 26]), dark(fur, .25), rim=NO)
    f.shape("188,378 200,398 176,420 128,430 104,418 122,404 154,394", dark(pink, .25), shade=(3, 4), rim=NO)
    # Slumped little body.
    f.shape("258,170 316,196 344,262 342,328 300,356 238,350 216,312 226,244 230,198", fur, shade=(11, 12), inner=S("236,216 272,240 280,310 250,346 216,344 200,280", light(fur, .5)))
    f.shape("230,190! 276,176 330,204 372,262 392,346! 366,338 344,350! 334,290 296,240 236,224!", red, shade=(6, 8), inner=L("240,222 298,234 340,290 350,352", 8, "#FFF1D8"))
    f.shape("306,302 320,338 284,362 220,352 168,340 162,316 200,304 256,300", fur, shade=(7, 9))
    f.shape(limb("184,330 154,364 152,412", [34, 24, 22]), fur, shade=(4, 5))
    f.shape("140,404 168,404 168,424 142,438 92,444 72,432 90,420 122,416", pink, shade=(3, 4), inner=L("84,430 104,430", 3.5) + L("80,438 102,438", 3.5))
    # Fork for a sceptre.
    f.shape(ribbon("96,356 84,220 76,112", [11, 10, 10]), "#C9D2E8", shade=(3, 3), line=4)
    f.shape("50,30! 58,30! 60,72! 67,72! 68,28! 76,28! 78,72! 85,72! 86,26! 94,26! 98,92 78,118 62,114 50,92", "#C9D2E8", shade=(4, 4), line=4)
    f.shape(limb("250,216 196,264 112,244", [40, 32, 24]), fur, shade=(6, 7))
    f.shape("112,226 92,218 70,228 70,254 90,266 114,258", pink, shade=(3, 4), inner=L("72,238 88,238", 3.5) + L("72,250 88,250", 3.5))
    # Head, all nose.
    f.shape("286,132 272,84 300,48 344,58 354,106 324,142", fur, shade=(5, 6), inner=S("296,126 286,90 304,66 334,72 340,104 320,130", pink))
    f.shape("290,122 312,166 292,208 244,216 196,206 148,190 126,170 142,152 188,138 218,104 258,96", fur, shade=(8, 10), inner=S("120,176 190,186 260,190 296,180 270,230 180,220", light(fur, .5)))
    f.shape("232,108 206,76 218,42 256,44 270,80 258,112", fur, shade=(5, 6), inner=S("238,102 220,76 228,58 250,62 258,84 250,104", pink))
    f.shape(oval(130, 166, 15, 13), pink, shade=(3, 4))
    f.ink("150,192 188,198 226,190 236,178", 4.5)
    f.shape("152,194! 168,196! 166,216! 153,213!", "#FFF6DC", shade=NO, rim=NO, line=4)
    for s in ("166,174 116,196 84,226", "170,180 134,214 118,246", "160,166 110,150 80,132"):
        f.ink(s, 3)
    f.shape(oval(214, 148, 15, 13), "#FFE89A", shade=NO, rim=NO, inner=S(oval(208, 150, 6, 8), INK) + S("196,130! 232,130! 232,148! 196,140!", dark(fur, .3)) + L("196,141 232,149", 5))
    # Bottle cap worn upside down, which makes it a crown.
    f.turn(-10, 262, 70)
    f.shape(oval(258, 46, 46, 14), "#C9404E", shade=(0, 5), rim=NO)
    f.shape("208,34! 220,48! 232,40! 245,56! 258,46! 271,56! 284,40! 296,48! 308,34! 300,84 286,96 230,96 216,84", gold, shade=(6, 6), inner="".join(L(q, 4, dark(gold, .45)) for q in ("221,52 228,88", "245,60 246,94", "271,60 270,94", "295,52 288,88")))
    return f


def rust_hound():
    """A good boy welded from bad cars. Fetches the spanner; will not give it back."""
    f = Figure()
    rust, steel, teal, orange, hose = "#C0693A", "#A9B4CC", "#3F9A98", "#FFA62A", "#4C4668"
    # Spring tail with a brake light on the end.
    for k in range(6):
        x, y = 428 + 5 * k, 164 - 21 * k
        f.ink(oval(x, y, 21, 9), 15)
        f.ink(oval(x, y, 21, 9), 7, steel)
    f.glow(462, 26, 46, "#FF5A4A", .6)
    f.shape(oval(462, 26, 19), "#FF5A4A", shade=(5, 5), inner=S(oval(456, 19, 5), "#FFFFFF"))
    # Far legs.
    f.shape(ribbon("402,250 446,330 416,404 432,456", [54, 32, 24, 26]), dark(rust, .35), rim=NO)
    f.shape("398,450 446,444 452,474! 384,474!", dark(steel, .35), rim=NO)
    f.shape(ribbon("250,330 220,410 130,424", [44, 32, 28]), dark(rust, .35), rim=NO)
    f.shape("146,404 98,408 72,432! 148,440!", dark(steel, .35), rim=NO)
    # Barrel body, rump in the air.
    f.shape("226,238 318,166 404,144 446,190 446,256 404,304 330,342 268,390 210,378 188,320", rust, shade=(13, 15),
            inner=S("292,176! 354,142! 392,300! 330,350!", teal) + L("292,176 330,350", 5) + L("350,140 390,306", 5) + "".join(S(oval(x, y, 4.5), light(rust, .5)) for x, y in ((284, 206), (296, 262), (306, 316), (404, 180), (414, 226), (416, 270), (236, 330)))
            + S("214,286! 262,264! 272,318! 226,336!", steel) + L("214,286! 262,264! 272,318! 226,336! 214,286!", 4))
    for x, y in ((224, 288), (258, 273), (264, 314), (231, 328), (344, 172), (356, 230), (368, 286)):
        f.shape(oval(x, y, 5), "#FFE0A8", shade=NO, rim=NO, line=3)
    # Near hind leg: piston and all.
    f.shape(limb("394,256 378,334 410,372", [64, 46, 34]), rust, shade=(7, 8))
    f.shape(ribbon("406,366 372,432 372,462", [26, 24, 24]), steel, shade=(5, 5), inner=L("378,404 402,416", 5) + L("366,424 392,434", 5))
    f.shape(oval(408, 368, 20), orange, shade=(4, 5), inner=S("398,366! 418,366! 418,372! 398,372!", INK))
    f.shape("332,480! 336,458 356,446 396,448 402,480!", rust, shade=(5, 6), inner=L("354,464 354,480", 4) + L("374,464 374,480", 4))
    f.shape(oval(400, 256, 26), steel, shade=(5, 6), inner=S(burst(400, 256, 13, 13, 3), INK) + S(oval(400, 256, 5), steel))
    # Near foreleg stretched along the ground.
    f.shape(limb("250,334 262,422 190,452", [54, 40, 30]), rust, shade=(7, 8))
    f.shape(oval(256, 432, 20), orange, shade=(4, 5), inner=S("246,430! 266,430! 266,436! 246,436!", INK))
    f.shape(ribbon("240,446 150,456", [26, 26]), steel, shade=(5, 5), inner=L("214,430 214,470", 5) + L("192,430 192,470", 5))
    f.shape("162,436 118,434 84,456 82,480! 164,480!", rust, shade=(5, 6), inner=L("106,464 106,480", 4) + L("128,464 128,480", 4))
    # Neck hose, then the head.
    f.shape(ribbon("258,300 214,250 190,206", [84, 78, 74]), hose, shade=(8, 9), inner="".join(L(s, 6, light(hose, .3)) for s in ("196,320 266,250", "180,292 250,222", "164,262 234,196")))
    f.shape("214,130! 250,92 296,100! 300,150 268,190! 250,176! 238,190! 220,170!", hose, shade=(5, 6))
    f.shape("150,264 86,284 44,280 40,304 84,322 150,320 204,286", steel, shade=(6, 7))
    for x in (62, 86, 110):
        f.shape(f"{x - 11},292! {x},268! {x + 11},294!", "#FFF1D8", shade=NO, rim=NO, line=4)
    f.turn(14, 74, 262)
    f.shape("56,150! 66,150! 66,176! 86,176! 86,148! 98,152 108,176 100,200 88,212! 90,338! 104,352 108,374 96,392! 92,366! 66,366! 62,392! 48,374 50,352 66,338! 66,212! 48,196 44,170", "#DCE4F4", shade=(5, 6), inner=L("78,226 78,326", 5, "#8C9ABF"))
    f.turn()
    f.shape("236,112! 252,176 244,238 206,272 150,266 96,270 40,264! 24,240 36,212 80,204 116,190 134,128! 184,100", rust, shade=(10, 12),
            inner=S("40,150! 134,196! 140,280! 20,290!", steel) + L("132,180 142,274", 5) + "".join(S(oval(x, y, 4), INK) for x, y in ((122, 206), (128, 254), (156, 258), (228, 244), (236, 200))))
    for x in (48, 72, 96):
        f.shape(f"{x - 11},260! {x},286! {x + 11},262!", "#FFF1D8", shade=NO, rim=NO, line=4)
    f.shape("20,216 32,202 52,204 54,224 38,234 22,230", hose, shade=(3, 4))
    f.shape("142,136! 118,64! 132,40! 196,104!", rust, shade=(5, 7), inner=S("146,120! 132,72! 138,64! 178,110!", teal))
    f.glow(178, 176, 56, orange, .7)
    f.shape(oval(178, 178, 34), steel, shade=(4, 5))
    f.shape(oval(178, 178, 23), orange, shade=(5, 6), inner=S(oval(170, 180, 9, 12), INK) + S(oval(166, 174, 4), "#FFFFFF"))
    f.ink("138,144 172,128 212,138", 9)
    return f


def fire_salamander():
    """Lives in the campfire, carries the campfire, toasts marshmallows on the campfire."""
    f = Figure()
    red, belly, spot, hot = "#D8402A", "#FFD79A", "#FFB52E", "#FF7A2A"
    f.shape(ribbon("350,330 430,440 520,440 548,360 510,300 470,320", [96, 84, 66, 46, 30, 12]), red, shade=(9, 11), inner="".join(S(oval(x, y, a, b), spot) for x, y, a, b in ((440, 424, 17, 14), (500, 438, 13, 11), (538, 392, 10, 13), (536, 340, 7, 9))))
    # A proper campfire, on logs.
    f.glow(76, 330, 130, hot, .7)
    f.shape(ribbon("6,484 146,446", [32, 32]), "#8A5A3A", shade=(4, 6))
    f.shape(ribbon("150,486 8,446", [32, 32]), "#A06C44", shade=(4, 6))
    f.shape("76,456 28,440 10,392 32,340! 42,362! 58,312 56,262! 94,292 110,336! 124,326! 146,382 128,440", hot, shade=(6, 8), inner=S("76,456 40,430 40,388! 54,400! 76,336! 100,380 110,396! 114,430", spot) + S("76,452 58,432 74,388! 94,418 94,438", "#FFF6C8"))
    # Seated body, belly to the fire.
    f.shape(ribbon("240,330 214,300 186,286", [36, 30, 24]), dark(red, .3), rim=NO)
    f.shape("290,212 352,230 398,308 402,404 356,458 270,462 234,410 238,316 250,246", red, shade=(12, 14), inner=S("262,246 292,300 296,400 262,456 226,420 216,320 236,260", belly) + "".join(L(f"222,{y} 290,{y + 8}", 4, dark(belly, .4)) for y in (320, 352, 384, 416)) + "".join(S(oval(x, y, a, b), spot) for x, y, a, b in ((352, 286, 17, 21), (376, 350, 13, 18), (330, 340, 10, 13))))
    f.shape("388,356 398,420 350,470 262,472 210,476 204,454 240,440 286,430 296,372 340,340", red, shade=(9, 11), inner=S(oval(350, 392, 15, 18), spot))
    for x, y in ((206, 470), (216, 456), (230, 448)):
        f.shape(limb(f"{x + 34},{y + 2} {x + 8},{y + 2} {x - 14},{y + 6}", [14, 13, 18], end=True), red, shade=(2, 3), line=4)
    # Stick and marshmallow, one side already perfect.
    f.shape(ribbon("236,326 170,268 60,180", [11, 10, 8]), "#8A5A3A", shade=(2, 3), line=4)
    f.shape("74,160! 104,180 102,206 86,224! 50,196 52,172", "#FFF6EA", shade=(6, 7), inner=S("44,190! 90,232! 100,216! 54,176!", "#D98A3A"))
    f.shape(limb("308,268 262,342 204,312", [42, 36, 26]), red, shade=(6, 7))
    f.shape("214,290 192,276 172,290 178,312 198,330 218,322", red, shade=(4, 5), inner=L("176,296 194,302", 4) + L("184,314 200,312", 4))
    # Head: wide, flat and delighted.
    for s in ("352,96! 384,54 428,40! 414,76 444,92! 404,116 372,134!", "368,132! 414,124 458,142! 430,160 446,190! 406,184 366,172!", "356,164! 396,190 416,232! 384,226 376,248! 346,220 332,188!"):
        f.shape(s, hot, shade=(5, 6), inner=L(" ".join(p.strip("!") for p in (s.split()[0], s.split()[2])), 6, spot))
    f.shape("210,92 262,60 326,66 374,108 384,164 350,210 284,230 208,226 150,204 128,172 144,134", red, shade=(10, 12), inner=S("126,178 180,196 260,206 340,186 372,176 340,240 220,250 130,220", belly) + "".join(S(oval(x, y, a, b), spot) for x, y, a, b in ((320, 98, 20, 13), (352, 138, 11, 14), (288, 74, 9, 6))))
    f.ink("134,180 190,194 262,196 318,172 334,152", 6)
    f.ink("326,142 338,150 344,162", 5)
    f.flat(oval(152, 148, 4.5, 4), INK)
    f.flat(oval(166, 142, 4.5, 4), INK)
    f.shape("204,102 212,66 246,50 280,64 288,100 266,130 226,130", red, shade=(4, 5))
    f.eye(244, 94, 27, 26, "#FFD23A", "slit", (-7, 5), white="#FFF3D0", lid=(-.75, -.5), lid_col=dark(red, .1))
    f.flat(oval(296, 158, 16, 8), "#FF8A6A")
    return f


def swamp_troll():
    """Gone fishing in 1642. Third boot this century, and things are looking up."""
    f = Figure()
    skin, moss, wart, wood, water = "#7FA650", "#3F7F4A", "#C9DC7A", "#8A6244", "#3E8F94"
    f.shape("6,452 60,430 180,424 330,432 450,428 506,452 470,484 300,494 120,492 30,480", water, shade=(4, 8), inner=L("40,462 100,454 150,460", 5, light(water, .5)) + L("300,480 380,474 450,480", 5, light(water, .5)) + L("170,476 220,472", 5, light(water, .5)))
    f.shape("206,398 230,376 470,372 496,396 494,436 466,456 226,456 206,432", wood, shade=(7, 9), inner=L("260,396 420,392", 5, dark(wood, .5)) + L("300,430 470,424", 5, dark(wood, .5)))
    f.shape(oval(218, 416, 20, 36), light(wood, .35), shade=(4, 5), inner=L(oval(218, 416, 11, 22), 4, wood) + L(oval(218, 416, 4, 9), 4, wood))
    # A back like a hill, with a hill's vegetation.
    f.shape("282,108 370,84 446,140 490,242 494,350 456,398 330,408 250,386 228,320 240,220", skin, shade=(14, 16), inner="".join(S(oval(x, y, r), wart) for x, y, r in ((444, 262, 10), (462, 290, 6), (430, 300, 6), (396, 372, 7))))
    f.shape("280,120! 292,84 330,62! 344,78 366,52! 384,76 420,70! 430,102 466,116! 466,146 494,176! 486,200 504,236! 478,232 470,250! 450,214 430,216! 420,180 392,184! 376,150 344,160! 320,134 296,144!", moss, shade=(7, 9))
    f.shape(ribbon("408,64 404,34", [14, 12]), "#F3E7CF", shade=(3, 3), line=4)
    f.shape("372,38 384,10 410,0 436,14 444,40!", "#E0564E", shade=(5, 6), inner=S(oval(396, 22, 6), "#FFF3E0") + S(oval(418, 14, 5), "#FFF3E0") + S(oval(426, 32, 5), "#FFF3E0"))
    f.shape(ribbon("448,104 456,80", [10, 9]), "#F3E7CF", shade=(2, 2), line=4)
    f.shape("434,84 442,66 460,60 478,70 482,88!", "#E0564E", shade=(4, 5), inner=S(oval(456, 74, 5), "#FFF3E0"))
    # Legs over the log, feet in the pond.
    for a, b in (("330,380 250,392 216,442", 1), ("400,384 322,402 300,452", 0)):
        c = dark(skin, .28) if b else skin
        f.shape(limb(a, [76, 62, 46]), c, shade=(7, 9), rim=NO if b else (5, 6))
        x = 216 if b else 300
        f.shape(f"{x - 66},478 {x - 52},454 {x - 20},440 {x + 22},440 {x + 30},474! {x - 20},486", c, shade=(5, 6), rim=NO if b else (5, 6), inner=L(f"{x - 46},460 {x - 42},480", 4.5) + L(f"{x - 24},458 {x - 20},482", 4.5))
    # Rod and catch.
    f.shape(ribbon("290,362 170,236 54,46", [15, 12, 7]), wood, shade=(3, 4), line=4.5)
    f.ink("54,46 48,140 54,262", 3, "#E8F4F0")
    f.shape("36,258! 84,254! 86,306 96,334! 92,352! 8,360! 4,336 24,322 40,310", "#A8643A", shade=(6, 7), inner=L("36,272 86,268", 8, light("#A8643A", .4)) + L("44,292 60,288", 4) + L("40,308 58,302", 4) + S("0,346! 100,336! 100,366! 0,366!", "#4B3238"))
    for s in ("40,374 38,394", "66,370 66,384"):
        f.ink(s, 6, "#8FE0E0")
    f.shape("240,208 222,214 170,204 176,224 214,240 246,246", dark(skin, .1), shade=(4, 5))
    # Head slung low in front.
    f.shape("266,118 330,130 362,186 354,256 306,300 240,312 184,300 168,268 182,234 186,176 214,134", skin, shade=(10, 12), inner=S("176,264 220,282 300,276 350,240 330,320 200,330", light(skin, .25)))
    f.shape("340,184! 392,150 436,162! 420,184 432,204! 396,214 348,228!", skin, shade=(5, 6), inner=S("352,200 390,176 416,176 396,196 356,216", "#E8A79A"))
    f.shape("170,254! 200,272 256,274 300,252! 296,284 246,300 192,292", "#5A2438", shade=NO, rim=NO, line=4)
    for s in ("186,292! 190,254! 206,292!", "264,292! 274,246! 286,286!"):
        f.shape(s, "#FFF1C8", shade=(3, 3), rim=NO, line=4)
    f.shape("206,176 178,186 138,210 112,250 118,284 148,296 178,282 208,250 232,222 232,190", mix(skin, "#E88A6A", .28), shade=(7, 8), inner=S(oval(132, 252, 9), wart) + S(oval(154, 226, 5), wart))
    f.ink("140,284 152,276 164,280", 4.5)
    f.eye(214, 170, 13, 14, "#E8B52A", "round", (-3, 3), lid=(.1, -.1), lid_col=dark(skin, .15))
    f.eye(268, 172, 20, 19, "#E8B52A", "round", (-5, 4), lid=(0, .1), lid_col=dark(skin, .15))
    f.shape("186,154! 210,140 232,146 262,140 300,150 306,166! 266,156 236,164 208,156 190,166!", moss, shade=(3, 4), line=4.5)
    f.shape("220,130! 214,98 236,84! 246,98 262,78! 278,96 302,90! 310,112 340,120! 326,142 280,132 246,136", moss, shade=(5, 6))
    f.shape(limb("382,232 382,330 306,368", [80, 62, 44]), skin, shade=(9, 10), inner=S(oval(384, 290, 8), wart) + S(oval(370, 312, 5), wart))
    f.shape("318,340 288,334 258,344 256,370 274,390 312,390", skin, shade=(5, 6), inner="".join(L(s, 4.5) for s in ("260,352 284,356", "262,366 284,370", "272,380 288,380")))
    return f


def chained_minotaur():
    """Out of the gate a week early. The chain was the only thing holding this fight up."""
    f = Figure()
    hide, mane, horn, iron, red, gold = "#B5603A", "#7A3340", "#F3E3C0", "#AEB6CE", "#D8453A", "#F2B93F"

    def chain(path, n, r=12):
        p = spine(path)
        for k in range(n):
            x, y = p[round(k * (len(p) - 1) / (n - 1))]
            a, b = (r, r * .72) if k % 2 else (r * .72, r)
            f.ink(oval(x, y, a, b), 12)
            f.ink(oval(x, y, a, b), 5.5, iron)
    far = dark(hide, .33)
    # Far arm punching ahead, far knee coming up.
    chain("500,372 512,404 498,436 516,470", 5)
    f.shape(limb("352,212 402,322 486,336", [78, 58, 42]), far, rim=NO)
    f.shape("466,312! 494,312! 496,364! 466,362!", dark(iron, .3), shade=(4, 5), rim=NO)
    f.shape("490,306 522,304 540,322 540,350 520,366 492,362", far, shade=(5, 6), rim=NO, inner="".join(L(s, 4.5) for s in ("516,322 540,322", "516,336 542,336", "514,350 538,350")))
    f.shape(limb("222,330 296,344 312,384 290,428", [104, 84, 60, 44]), far, rim=NO)
    f.shape("264,418! 312,424! 330,452 334,474! 256,474!", dark(mane, .2), rim=NO)
    f.shape(ribbon("142,300 84,276 54,306 60,344", [18, 15, 12, 10]), hide, shade=(4, 5))
    f.shape("48,336! 72,336! 86,372 64,402! 38,372", mane, shade=(4, 5))
    # Near leg driving off.
    f.shape(limb("186,322 172,404 112,428 68,428", [116, 84, 48, 38]), hide, shade=(10, 12), inner=L("152,388 164,412", 5, dark(hide, .5)))
    f.shape("80,404! 84,452! 60,470 34,474! 24,398! 52,394", mane, shade=(5, 6), inner=L("28,436 50,434", 4.5))
    # Torso, thrown forward.
    f.shape("136,300 148,248 196,196 240,130 316,92 378,116 402,184 372,252 312,298 262,344 200,368 148,348", hide, shade=(14, 16), inner=L("318,196 352,212 376,204", 5, dark(hide, .5)) + L("262,272 290,286", 5, dark(hide, .5)) + L("240,296 268,310", 5, dark(hide, .5)))
    f.shape("126,290! 158,262! 266,328! 268,366! 238,358! 226,412! 196,376! 176,420! 152,378! 126,398! 128,344!", red, shade=(8, 10), inner=L("120,356 176,366 262,346", 7, gold))
    f.shape(ribbon("140,268 196,318 272,344", [32, 32, 32]), "#7A4A3A", shade=(5, 5), inner="".join(S(oval(x, y, 5), gold) for x, y in ((158, 284), (184, 308), (214, 324), (246, 336))))
    f.shape("184,204! 190,162! 214,164! 218,122! 248,124! 262,82! 292,92! 316,58! 342,80! 376,62! 392,96! 424,110! 404,160 330,140 250,150!", mane, shade=(8, 10))
    # Head low, horns first.
    f.shape("330,166! 294,164 286,190! 312,212 344,200!", hide, shade=(4, 5))
    f.shape("376,128 366,84 398,36! 410,70 436,96 428,130", dark(horn, .2), shade=(5, 6))
    f.shape("340,150 392,118 442,136 466,182 492,228 488,264 456,280 418,268 380,236 344,208", hide, shade=(9, 11), inner=S("438,212! 500,190! 510,300! 408,292! 418,244", light(hide, .45)))
    f.shape("330,166 336,124 388,112 436,96 470,52! 490,102 470,150 424,176 372,188 344,188", horn, shade=(6, 8), inner=L("370,116 380,182", 5, dark(horn, .4)) + L("392,112 404,176", 5, dark(horn, .4)))
    f.shape("388,204! 424,210 434,228! 412,234 392,222", "#FFE79A", shade=NO, rim=NO, inner=S(oval(417, 220, 5, 7), INK))
    f.ink("378,196 414,202 440,220", 10, mane)
    f.flat(oval(476, 236, 6, 8), INK)
    f.ink("428,256 448,250 480,258", 5)
    f.ink(oval(488, 260, 12, 14), 10)
    f.ink(oval(488, 260, 12, 14), 5, gold)
    # Near arm swung back, what is left of the chain behind it.
    chain("92,238 56,216 44,172 14,152", 7)
    f.shape(limb("286,190 206,164 154,180 124,224", [112, 82, 62, 46]), hide, shade=(10, 12), inner=L("236,196 218,186", 5, dark(hide, .5)))
    f.shape("122,184! 162,212! 142,238! 100,210!", iron, shade=(6, 6), inner=S(oval(120, 208, 4), INK) + S(oval(142, 222, 4), INK))
    f.shape("112,212 140,232 142,262 122,284 92,280 74,260 78,232 92,214", hide, shade=(6, 7), inner="".join(L(s, 4.5) for s in ("80,246 104,254", "88,262 108,266", "98,232 114,244")))
    return f


def venom_weaver():
    """Grandmother of the ceiling: knits you a scarf, and you will not be taking it off."""
    f = Figure()
    body, cherry, wool, hair, roller = "#8CC63F", "#8E2450", "#FF6F9C", "#F1ECE4", "#57C4E0"
    f.ink("256,-40 256,40", 9)
    f.ink("256,-40 256,40", 4, "#E6F7DA")
    for w in pair("208,268 124,236 72,120 46,196"):
        f.shape(ribbon(w, [26, 22, 18, 6]), dark(body, .3), shade=(5, 6), rim=NO, inner=L("66,120 96,136" if w[0] == "2" and w[1] == "0" else flip("66,120 96,136"), 14, cherry))
    for w in pair("206,284 100,284 40,232 8,330"):
        f.shape(ribbon(w, [28, 24, 20, 6]), body, shade=(5, 6), inner="".join(L(s if w[0:3] == "206" else flip(s), 14, cherry) for s in ("92,262 88,302", "26,226 54,252", "8,280 36,288")))
    f.shape("256,14 322,34 356,96 344,164 300,214 212,214 168,164 156,96 190,34", cherry, shade=(14, 15),
            inner=S("256,28! 280,56! 256,84! 232,56!", body) + S("256,84! 290,118! 256,152! 222,118!", body) + "".join(S(oval(x, y, r), body) for x, y, r in ((194, 82, 11), (318, 82, 11), (184, 122, 9), (328, 122, 9), (198, 158, 7), (314, 158, 7))))
    # The scarf so far.
    f.shape("206,398! 306,398! 312,440 300,476 330,520! 218,528! 200,486 212,440", wool, shade=(8, 8), inner="".join(L(f"{x},{y} {x + 9},{y + 9} {x + 18},{y}", 4, dark(wool, .5)) for y in range(408, 524, 17) for x in range(196, 330, 18)) + S("190,452! 330,446! 330,464! 190,470!", "#FFFFFF", .55))
    for x, y in ((228, 526), (252, 526), (276, 524), (300, 522), (322, 520)):
        f.ink(f"{x},{y} {x - 2},{y + 18}", 9)
        f.ink(f"{x},{y} {x - 2},{y + 18}", 4, wool)
    f.shape(ribbon("116,344 330,412", [10, 10]), "#DCE4F4", shade=(2, 3), rim=NO, line=4)
    f.shape(ribbon("396,344 182,412", [10, 10]), "#DCE4F4", shade=(2, 3), rim=NO, line=4)
    for x in (112, 400):
        f.shape(oval(x, 343, 12), roller, shade=(3, 4), line=4)
    # Head, hair in rollers: it is only Tuesday.
    f.shape("256,210 316,218 350,258 342,310 304,346 256,356 208,346 170,310 162,258 196,218", body, shade=(11, 12), inner=S("190,330 256,318 322,330 300,370 210,370", light(body, .35)))
    f.shape("160,270! 144,238 164,206 200,190 256,184 312,190 348,206 368,238 352,270! 330,240 292,232 256,238 220,232 182,240", hair, shade=(6, 7))
    for x, y, a in ((180, 212, -34), (228, 188, -10), (284, 188, 10), (332, 212, 34)):
        f.turn(a, x, y)
        f.shape(f"{x - 27},{y - 15}! {x - 20},{y - 20} {x + 20},{y - 20} {x + 27},{y - 15}! {x + 27},{y + 15}! {x + 20},{y + 20} {x - 20},{y + 20} {x - 27},{y + 15}!", roller, shade=(4, 6), line=4.5, inner=S(f"{x - 13},{y - 22}! {x + 13},{y - 22}! {x + 13},{y + 22}! {x - 13},{y + 22}!", hair) + "".join(L(f"{x + d},{y - 18} {x + d},{y + 18}", 3, dark(hair, .35)) for d in (-6, 0, 6)) + "".join(S(oval(x + a, y + b, 2.4), dark(roller, .5)) for a in (-20, 20) for b in (-9, 0, 9)))
        f.turn()
    # Eight eyes, all of them on your collar size.
    for x, y, r in ((190, 262, 9), (212, 248, 7), (300, 248, 7), (322, 262, 9), (184, 288, 6), (328, 288, 6)):
        f.shape(oval(x, y, r), cherry, shade=NO, rim=NO, line=4, inner=S(oval(x - 2, y - 2, r * .35), "#FFFFFF"))
    for x, k in ((226, 1), (286, -1)):
        f.shape(oval(x, 284, 25, 23), "#FFF3E4", shade=NO, rim=NO, line=5.5, inner=S(oval(x + 3 * k, 292, 12, 13), cherry) + S(oval(x + 3 * k, 293, 6, 7), INK) + S(oval(x + 3 * k - 4, 287, 3.5), "#FFFFFF") + S(f"{x - 27},255! {x + 27},255! {x + 27},{280 if k > 0 else 274} {x},272 {x - 27},{274 if k > 0 else 280}", dark(body, .15)))
        f.ink(f"{x - 25},{274 if k > 0 else 281} {x},272 {x + 25},{281 if k > 0 else 274}", 5)
        f.ink(f"{x - 14},314 {x},317 {x + 14},312", 3.5, dark(body, .5))
    for w in pair("222,326! 250,332! 244,358 230,380! 218,354"):
        f.shape(w, "#F6EFE0", shade=(3, 3), rim=NO, line=4.5)
    f.ink("228,326 256,336 284,326", 5)
    f.shape("282,382! 290,396 282,406 274,396", "#C8FF5A", shade=NO, rim=NO, line=4)
    # Working legs over the needles.
    for w in pair("196,326 150,350 128,382 148,398 172,382"):
        f.shape(limb(w, [30, 26, 22, 20, 16], end=True), body, shade=(5, 6), inner=L("132,352 154,372" if w[0:3] == "196" else flip("132,352 154,372"), 13, cherry))
    for w in pair("158,348 178,350 190,368 184,390 164,392 152,374"):
        f.shape(w, body, shade=(4, 5), inner=L("170,356 184,362" if w[0:3] == "158" else flip("170,356 184,362"), 4) + L("166,370 184,376" if w[0:3] == "158" else flip("166,370 184,376"), 4))
    return f


def ice_fox():
    """Heard one mouse under two metres of snow. The mouse heard the fox a little later."""
    f = Figure()
    fur, ice, deep, snow = "#DCEAF8", "#7FDFFF", "#4A8AB8", "#F4FAFF"
    # Tail of icicles, straight up.
    f.shape("150,196! 92,170 58,112! 78,116! 56,58! 84,72! 78,8! 108,40! 128,-22! 144,36! 176,16! 172,66! 200,70! 184,112 196,164!", ice, shade=(10, 10), inner=S("148,200! 110,160 92,118! 110,122! 104,82! 126,98! 132,58! 148,94! 164,84! 160,124 176,170!", fur) + L("128,-10 132,50", 4, "#FFFFFF") + L("66,72 92,110", 4, "#FFFFFF"))
    far = mix(fur, deep, .5)
    f.shape(limb("190,206 132,256 96,250 62,300", [66, 42, 26, 24]), far, rim=NO)
    f.shape("50,288 74,298 72,326 50,344 32,334 36,306", far, shade=(4, 5), rim=NO)
    f.shape(limb("346,206 398,262 438,330", [52, 34, 26]), far, rim=NO)
    f.shape("426,322 450,318 462,344 454,366 434,366", far, shade=(4, 5), rim=NO)
    # The dive.
    f.shape("146,152 200,96 278,76 346,104 394,172 404,250 350,290 306,240 262,198 212,216 166,238 132,206", fur, shade=(13, 15),
            inner=S("130,240 220,196 270,184 320,220 350,300 280,300 200,260", snow) + "".join(L(s, 6, ice) for s in ("214,106 226,124", "246,94 256,114", "280,92 286,112", "314,104 314,124", "344,124 340,144")))
    f.shape(limb("186,202 164,272 124,302 100,352", [82, 56, 32, 24]), fur, shade=(8, 9))
    f.shape("88,338 112,342 116,368 98,392 78,386 78,360", deep, shade=(4, 5), inner=L("88,374 92,386", 4) + L("100,370 102,382", 4))
    # Head straight down.
    f.shape("340,254! 302,206 246,184! 250,240 300,300!", fur, shade=(5, 6), inner=S("320,254 292,220 258,200 266,238 300,276", "#7FB8DE"))
    f.shape("394,242! 440,190 494,176! 486,232 432,292!", fur, shade=(5, 6), inner=S("408,248 446,206 482,190 474,228 428,276", "#7FB8DE"))
    f.shape("362,226 414,240 446,280! 440,306 460,336! 428,344 412,370 390,416 370,428 350,418 334,370 312,342! 280,338! 296,308 286,276! 316,240", fur, shade=(9, 11),
            inner=S("270,300! 320,316 346,350 350,430 330,420 260,350", snow) + S("460,290! 408,322 386,354 374,430 400,420 470,350", snow) + S("362,232! 376,262 366,304! 350,264", ice))
    f.shape("350,410 368,404 390,410 388,430 370,442 352,430", "#2F3E66", shade=(3, 4))
    f.shape("310,300! 336,302 350,328! 326,326", "#FFD36A", shade=NO, rim=NO, line=6, inner=S(oval(333, 317, 5, 8), INK))
    f.shape("424,302! 398,304 382,328! 406,326", "#FFD36A", shade=NO, rim=NO, line=6, inner=S(oval(401, 317, 5, 8), INK))
    f.ink("300,286 330,288 350,308", 5, deep)
    f.ink("434,288 402,290 384,308", 5, deep)
    f.shape(limb("312,176 268,268 228,346", [66, 40, 26]), fur, shade=(7, 8))
    f.shape("216,334 240,340 242,368 228,390 208,384 204,356", deep, shade=(4, 5), inner=L("216,372 220,384", 4) + L("228,368 230,380", 4))
    # Snow and mouse.
    f.shape("196,492 236,452 300,458 338,474! 352,466! 366,478! 384,464! 396,474 452,446 500,470 520,496 440,510 280,510", snow, shade=(6, 10), inner=S("190,500 300,484 420,490 520,480 520,520 190,520", ice, .5))
    f.shape("416,444 408,414 424,404 438,416 450,414 462,398 480,408 474,440 480,462 446,474 416,464", "#B98A6A", shade=(5, 6), inner=S(oval(424, 420, 6), "#F2A9BC") + S(oval(466, 414, 7), "#F2A9BC"))
    for x in (434, 458):
        f.shape(oval(x, 440, 7, 8), "#FFFFFF", shade=NO, rim=NO, line=3.5, inner=S(oval(x - 1, 437, 3), INK))
    f.flat(oval(446, 453, 4, 3), INK)
    f.ink(oval(446, 463, 3, 3), 3)
    return f


def highland_wendigo():
    """Eats everything in the glen and is still peckish: please, sir, some more."""
    f = Figure()
    hair, bone, wood, red, frost = "#A77A56", "#F1E8D2", "#7E6350", "#C23B45", "#8FE8FF"
    for main, tines in (("264,104 330,62 362,-10 338,-52", ("338,44 392,44 426,8", "358,10 398,-14 408,-46", "300,80 306,34 292,-2")), ("214,104 140,84 86,28 90,-26", ("120,68 66,82 28,58", "92,38 46,24 28,-14", "166,90 164,40 146,8"))):
        for t in tines:
            f.shape(ribbon(t, [15, 13, 4]), wood, shade=(3, 4))
        f.shape(ribbon(main, [26, 22, 16, 4]), wood, shade=(5, 5))
    far = dark(hair, .33)
    f.shape(limb("360,410 206,318 184,468", [70, 40, 28]), far, rim=NO)
    f.shape("170,454 200,454 202,486 120,488 128,470", far, shade=(4, 5), rim=NO)
    f.shape(limb("300,250 200,300 118,302", [56, 34, 24]), far, rim=NO)
    # Bent double, all spine.
    f.shape("250,186 322,172 392,214 428,300 432,400 402,462 330,470 302,420 300,340 250,276", hair, shade=(13, 14), inner="".join(L(s, 5, dark(hair, .5)) for s in ("312,330 350,322 380,330", "312,354 350,346 384,354", "316,378 352,370 386,378")))
    # Tartan blanket.
    f.shape("226,190! 300,152 372,176 424,240! 432,296! 408,284! 402,312! 380,294! 366,320! 346,296! 322,312! 306,286! 276,290! 240,250!", red, shade=(9, 11),
            inner="".join(L(s, w, c) for s, w, c in (("250,160 330,340", 12, "#2F6A5A"), ("300,140 390,330", 12, "#2F6A5A"), ("350,140 440,320", 12, "#2F6A5A"), ("220,236 310,196 440,240", 12, "#2F6A5A"), ("250,280 330,244 440,284", 12, "#2F6A5A"), ("274,150 356,330", 4, "#FFD36A"), ("326,140 414,320", 4, "#FFD36A"), ("230,258 320,220 440,262", 4, "#FFD36A"))))
    # Near leg folded up to the ear.
    f.shape(limb("372,416 250,316 262,398 236,470", [92, 48, 32, 28]), hair, shade=(8, 9), inner=L("254,302 272,320", 5, dark(hair, .5)))
    f.shape("222,456 256,458 260,490 160,492 168,474 200,470", hair, shade=(5, 6), inner=L("182,476 180,490", 4.5) + L("206,474 206,490", 4.5))
    # Head.
    f.shape("220,96! 260,72 312,104! 306,130 336,146! 318,164 334,200! 306,204 304,236! 280,226 262,258! 244,236 222,250! 214,220 190,216!", hair, shade=(7, 9))
    f.shape("268,130! 314,112 352,126! 326,154 280,162!", hair, shade=(4, 5), inner=S("284,138 314,124 334,130 316,146 288,152", "#E8A79A"))
    f.shape("250,104 280,130 278,176 250,204 212,226 170,262 128,276 110,256 126,226 162,190 180,142 208,108", bone, shade=(8, 10), inner=L("236,206 206,216 170,250", 5, dark(bone, .5)) + L("198,146 162,206 134,240", 4, dark(bone, .35)))
    f.shape("134,280! 170,266 216,232 246,212! 244,238 200,270 154,294", bone, shade=(5, 6), inner="".join(L(s, 4) for s in ("160,266 168,284", "178,256 188,272", "198,244 210,258")))
    f.shape("124,240 136,238 134,254 122,258", INK, shade=NO, rim=NO, line=2)
    f.shape(oval(228, 162, 24, 22), "#2B3A5E", shade=NO, rim=NO)
    f.glow(226, 166, 26, frost, .9)
    f.flat(oval(222, 168, 8, 8), "#F0FDFF")
    f.shape("180,96! 214,66 258,78 292,118! 268,116 266,144! 246,130 236,150! 222,128 206,140! 202,118 180,126!", hair, shade=(6, 7), inner=L("222,84 214,118", 4, dark(hair, .5)) + L("248,88 246,122", 4, dark(hair, .5)))
    # The bowl, held out.
    f.shape("20,300! 134,300! 128,342 100,360 56,360 28,342", "#4F9FB8", shade=(7, 8), inner=L("24,320 78,328 134,320", 6, "#FFF1D8"))
    f.shape(oval(77, 300, 57, 12), "#2B4A62", shade=NO, rim=NO, inner=S(oval(77, 308, 46, 9), "#3F6A82"))
    f.shape(limb("306,246 208,352 132,344", [64, 38, 26]), hair, shade=(7, 8))
    for y in (328, 342, 356):
        f.shape(limb(f"142,{y - 4} 112,{y - 8} 88,{y - 2}", [15, 13, 9], end=True), hair, shade=(3, 4), line=4.5)
    return f


def desert_manticore():
    """One bite, one sting, and one hour every morning on the mane."""
    f = Figure()
    fur, mane, wing, shell, sand = "#E0A048", "#B83A48", "#F0647A", "#7A3A58", "#F0D09A"
    f.shape("10,478 80,452 220,446 380,440 500,462 520,490 260,502 30,498", sand, shade=(4, 8), inner=L("60,476 160,466 240,474", 4, dark(sand, .3)) + L("360,470 440,464", 4, dark(sand, .3)))
    # Wing half open behind.
    f.shape("300,290! 330,196 396,120 470,96! 456,142 500,176! 468,208 492,252! 450,262 456,306! 404,304 384,346!", wing, shade=(8, 10), inner="".join(L(s, 5, dark(wing, .45)) for s in ("310,290 390,190 470,96", "320,300 420,226 500,176", "330,310 420,270 492,252")))
    # Sitting body.
    f.shape("236,230 312,238 370,300 410,384 400,452 330,470 220,466 206,380 200,300", fur, shade=(13, 14))
    f.shape("350,320 412,350 432,420 404,466 312,470 268,468 268,446 312,436 306,376", fur, shade=(10, 12), inner=L("286,452 286,468", 4.5) + L("304,450 304,468", 4.5))
    # Scorpion tail.
    seg = spine("410,440 474,400 488,300 452,196 376,112 300,64 240,58")
    n = 9
    for k in range(n):
        x, y = seg[round(k * (len(seg) - 1) / n)]
        x1, y1 = seg[round((k + 1.25) * (len(seg) - 1) / (n + .6))]
        w = 44 - 1.6 * k
        f.shape(limb(f"{x:.0f},{y:.0f} {(x + x1) / 2:.0f},{(y + y1) / 2:.0f} {x1:.0f},{y1:.0f}", [w * .8, w, w * .86], end=True), shell, shade=(6, 7), line=4.5)
    # Near foreleg planted, the other holds the mirror.
    f.shape(limb("268,300 262,390 254,452", [66, 48, 42]), fur, shade=(8, 9))
    f.shape("234,440 276,438 282,470 206,474 208,454", fur, shade=(4, 5), inner=L("226,456 224,472", 4.5) + L("246,456 246,472", 4.5))
    # Mane and head.
    f.shape("214,66! 256,72 292,62! 304,96 344,110! 332,146 360,180! 334,206 344,248! 308,256 296,296! 262,284 234,316! 210,286 174,304! 160,268 118,270! 122,232 86,208! 112,178 92,142! 128,130 134,92! 172,98", mane, shade=(12, 14),
            inner="".join(L(s, 5, dark(mane, .5)) for s in ("216,82 214,110", "284,84 270,112", "328,122 298,140", "340,182 306,186", "322,238 292,224", "284,274 268,250", "232,296 226,268", "174,284 182,256", "128,254 152,232", "104,206 136,198", "112,150 142,156", "146,108 164,128")))
    for w in pair("154,146! 138,112 160,98 190,120!", 222):
        f.shape(w, fur, shade=(4, 5), inner=S("162,138 152,116 162,110 180,124" if w[0:3] == "154" else flip("162,138 152,116 162,110 180,124", 222), "#8A3A4A"))
    f.shape("222,116 268,124 292,162 286,208 258,240 222,250 186,240 158,208 152,162 176,124", fur, shade=(9, 10), inner=S("212,116! 232,116! 238,190! 206,190!", light(fur, .4)))
    f.shape("222,196 252,200 266,224 246,244 222,240 198,244 178,224 192,200", "#FFE9C4", shade=(4, 5), line=4)
    f.shape("204,190! 240,190! 232,204 222,210 212,204", "#7A3A4A", shade=(2, 3), line=4)
    f.ink("222,210 222,220 206,228 194,220", 4.5)
    f.ink("222,220 238,228 254,214", 4.5)
    f.shape("204,226! 216,224! 211,240!", "#FFFFFF", shade=NO, rim=NO, line=3.5)
    # One eye on the mirror, one eyebrow on itself.
    f.shape("166,176! 180,164 202,172 206,184! 186,188", "#FFF6DC", shade=NO, rim=NO, inner=S(oval(181, 177, 8, 9), "#D8304E") + S(oval(180, 177, 3, 8), INK))
    f.shape("240,184! 246,170 266,164 280,176! 262,188", "#FFF6DC", shade=NO, rim=NO, inner=S(oval(256, 177, 8, 9), "#D8304E") + S(oval(255, 177, 3, 8), INK))
    f.flat("160,172! 180,156 204,166 208,180! 186,170", dark(fur, .3))
    f.ink("164,175 184,168 207,181", 5)
    f.ink("158,152 180,142 204,152", 7, mane)
    f.ink("240,152 262,132 288,146", 7, mane)
    f.ink("214,216 196,212 176,220", 3)
    # Stinger with a comb on it, doing the parting.
    f.shape("180,84! 296,66! 300,84! 292,86! 294,112! 284,113! 280,88! 272,89! 275,115! 265,116! 261,91! 253,92! 256,118! 246,119! 242,94! 234,95! 237,121! 227,122! 223,97! 215,98! 218,124! 208,125! 204,100! 183,103!", "#4FD0C0", shade=(4, 4), line=4.5)
    f.shape("282,38 252,18 214,24 196,50 204,72 216,104! 226,80 252,82 278,76", shell, shade=(6, 7), inner=S("190,58 214,56 232,74 226,110 196,110", "#FF6A8A"))
    # Mirror and paw.
    f.shape(limb("192,312 128,346 82,300", [54, 44, 36]), fur, shade=(7, 8))
    f.shape(ribbon("74,316 66,250", [15, 13]), "#F2B93F", shade=(3, 4))
    f.shape(oval(58, 194, 44, 56), "#F2B93F", shade=(6, 7))
    f.shape(oval(58, 194, 31, 42), "#A8E4F0", shade=NO, rim=NO, inner=L("40,206 70,166", 8, "#FFFFFF") + L("54,220 82,184", 5, "#FFFFFF"))
    f.shape("54,276 82,268 104,286 104,312 80,326 56,316 48,296", fur, shade=(5, 6), inner="".join(L(s, 4.5) for s in ("52,288 72,290", "52,302 72,304")))
    return f


def cerberus():
    """One wants to bite you, one wants to lick you, one wants five more minutes."""
    f = Figure()
    fur, tan, iron, fire, collar = "#8A64A0", "#F0C89A", "#C9D2E8", "#FF7A2A", "#D8453A"
    far = dark(fur, .35)
    for w in pair("120,330 88,380 92,440 72,478! 146,478! 150,400"):
        f.shape(w, far, rim=NO)
    f.shape(ribbon("404,350 464,336 492,280 478,226", [34, 30, 24, 6]), far, shade=(5, 6), rim=NO)
    f.shape("256,196 356,226 410,300 396,384 330,428 182,428 116,384 102,300 156,226", fur, shade=(15, 16), inner=S("200,250! 312,250! 326,310! 300,320 296,366! 276,360 256,404! 236,360 216,366! 212,320 186,310!", tan))
    for w in pair("124,308 196,300 218,352 204,420 220,462 214,486! 118,486! 124,454 132,410 112,360"):
        f.shape(w, fur, shade=(9, 11), inner="".join(L(s if w[0:3] == "124" else flip(s), 5) for s in ("148,464 146,486", "174,462 174,486", "198,464 202,486")))
        for x in (134, 160, 187, 208):
            x = x if w[0:3] == "124" else 512 - x
            f.shape(f"{x - 8},480! {x + 8},480! {x},496!", iron, shade=NO, rim=NO, line=4)

    def spikes(path, n):
        for i, (x, y) in enumerate(spine(path)[3::max(1, 26 // n)]):
            f.shape(f"{x - 10:.0f},{y - 4:.0f}! {x + 10:.0f},{y - 4:.0f}! {x:.0f},{y + 24:.0f}!", iron, shade=(3, 3), rim=NO, line=4)
    # Left head: furious, in profile.
    f.shape("210,238 176,316 110,300 76,238 110,176", fur, shade=(8, 9))
    f.shape(ribbon("88,262 136,300 204,282", [28, 30, 28]), collar, shade=(5, 5))
    spikes("92,276 136,314 200,296", 5)
    f.shape("150,122! 176,50 206,34! 214,96 196,150!", fur, shade=(5, 7), inner=S("164,116 184,64 198,56 200,100 188,136", "#E88A9A"))
    f.shape("150,240 88,266 34,256! 40,282 104,298 164,276", fur, shade=(5, 6))
    f.shape("36,228! 130,226! 144,252! 92,268 40,258!", "#7A1F3E", shade=NO, rim=NO, line=4)
    for x in (52, 74, 96):
        f.shape(f"{x - 9},262! {x},238! {x + 9},264!", "#FFFFFF", shade=NO, rim=NO, line=3.5)
    f.shape("198,122 214,186 196,244 150,254 122,232 70,236 20,232! 10,204 24,184 76,176 98,142 146,112", fur, shade=(10, 11), inner=S("0,196! 80,190 120,214 128,250! 0,250!", tan) + L("40,192 48,208 66,194 76,208 92,192", 4.5, dark(tan, .5)))
    for x in (34, 58, 82, 106):
        f.shape(f"{x - 9},232! {x},254! {x + 9},233!", "#FFFFFF", shade=NO, rim=NO, line=3.5)
    f.shape("8,196 18,178 42,180 44,198 26,208", "#3A2A4A", shade=(3, 4))
    f.shape("106,176! 142,176 146,158! 122,150", "#FFE27A", shade=NO, rim=NO, inner=S(oval(126, 168, 5, 6), INK))
    f.ink("96,158 124,162 152,144", 10)
    # Right head: asleep on its feet.
    f.shape("302,238 322,322 398,328 438,268 400,190", fur, shade=(8, 9))
    f.shape(ribbon("306,286 372,314 424,284", [28, 30, 28]), collar, shade=(5, 5))
    spikes("310,300 372,328 420,298", 5)
    f.shape("322,150 370,122 424,146 446,190 494,226 506,262 480,284 430,276 376,262 330,232 310,188", fur, shade=(10, 11), inner=S("440,170! 520,220! 520,300! 440,290! 412,268 420,224", tan))
    f.shape("482,232 504,236 512,256 494,264 480,250", "#3A2A4A", shade=(3, 4))
    f.ink("426,268 456,262 488,276", 5)
    f.shape("462,270! 476,274! 468,300 474,330 462,336 456,318", "#9FE4F4", shade=NO, rim=NO, line=4)
    f.ink("398,206 414,216 434,206", 6)
    f.ink("396,184 412,178 428,184", 6, dark(fur, .5))
    f.shape("346,142! 372,154 384,196 372,244! 340,226 330,180", dark(fur, .1), shade=(5, 6))
    # Middle head: thrilled to meet you.
    f.shape("256,120 332,166 336,264 296,296 216,296 176,264 180,166", fur, shade=(9, 10))
    f.shape(ribbon("178,250 256,280 334,250", [30, 34, 30]), collar, shade=(5, 5))
    spikes("188,266 256,296 330,264", 5)
    f.shape(oval(256, 312, 22), "#F2B93F", shade=(4, 5), inner=S("256,298! 262,312! 256,326! 250,312!", "#8A4A1E"))
    for w in pair("192,74! 160,20 168,-24! 214,2 240,44!"):
        f.shape(w, fur, shade=(6, 7), inner=S("194,60 174,18 178,-4 208,14 224,42" if w[0:3] == "192" else flip("194,60 174,18 178,-4 208,14 224,42"), "#E88A9A"))
    f.shape("256,24 320,44 346,100 336,160 300,214 256,228 212,214 176,160 166,100 192,44", fur, shade=(12, 13), inner=S("256,56! 270,110 316,150 312,220 256,240 200,220 196,150 242,110", tan))
    f.shape("204,168! 256,182 308,168! 300,206 256,222 212,206", "#7A1F3E", shade=NO, rim=NO)
    f.shape("230,196 256,188 282,196 288,240 272,268 246,266 230,238", "#FF8AA6", shade=(5, 6), inner=L("258,200 260,244", 4, "#C8456A"))
    for w in pair("212,172! 230,177! 220,196!"):
        f.shape(w, "#FFFFFF", shade=NO, rim=NO, line=3.5)
    f.shape("232,130! 280,130! 276,148 256,158 236,148", "#3A2A4A", shade=(4, 4))
    f.ink("256,158 256,178", 5)
    f.eye(212, 104, 18, 20, fire, "round", (3, 2))
    f.eye(300, 104, 18, 20, fire, "round", (-3, 2))
    for w in pair("196,70 210,62 226,68"):
        f.ink(w, 7, tan)
    return f


def moon_lynx():
    """The moon has been missing since Tuesday. It is up a tree, washing."""
    f = Figure()
    fur, moon, pale, bark, leaf = "#6E70BC", "#FFF0B8", "#C9C6F4", "#7A5648", "#4F9A8E"
    f.shape("-6,330 90,348 240,346 400,330 512,296 530,326 440,366 330,384 360,430! 330,420! 290,388 130,392 -8,372", bark, shade=(7, 10), inner=L("20,356 120,366 220,362", 5, dark(bark, .5)) + L("300,362 420,346", 5, dark(bark, .5)))
    for s in ("496,300! 506,250 548,236! 552,280 516,308!", "356,426! 390,420 414,446! 384,462 350,444!", "0,336! -30,300 -16,262! 16,290 14,332!"):
        f.shape(s, leaf, shade=(5, 6), inner=L(" ".join(p.strip("!") for p in (s.split()[0], s.split()[2])), 4, dark(leaf, .5)))
    # Stub of a tail, far hind leg dangling.
    f.shape(limb("446,252 484,216 492,176", [36, 32, 30], end=True), fur, inner=S("460,150! 530,150! 520,196! 466,192!", dark(fur, .55)))
    f.shape(limb("396,320 420,390 410,440", [52, 38, 32], end=True), dark(fur, .33), rim=NO)
    f.shape("188,226 260,200 340,196 414,206 460,248 460,304 420,340 300,348 210,344 168,300", fur, shade=(13, 15),
            inner=S("170,320 300,322 430,318 420,360 200,360", pale) + "".join(S(oval(x, y, r), moon) + S(oval(x + d, y - 2, r * .92), fur) for x, y, r, d in ((292, 232, 15, 9), (340, 222, 15, 5), (386, 238, 14, -6), (322, 272, 14, 7), (364, 276, 13, -8), (280, 286, 12, 6))))
    f.shape("376,262 436,250 474,290 462,340 416,354 340,358 326,342 346,326 376,320", fur, shade=(9, 10), inner=S(oval(424, 294, 14), moon) + S(oval(416, 291, 13), fur) + L("342,342 342,358", 4.5) + L("358,342 358,358", 4.5))
    # Paws: one tucked over the branch, one hanging.
    f.shape(limb("224,300 250,350 246,424", [60, 44, 36]), fur, shade=(8, 9), inner=L("232,378 260,384", 7, dark(fur, .5)) + L("230,398 260,404", 7, dark(fur, .5)))
    f.shape("226,412 266,412 274,440 258,462 232,462 218,438", pale, shade=(5, 6), inner=L("236,444 236,460", 4.5) + L("252,444 254,460", 4.5))
    f.shape("206,300 180,340 110,336 74,346 70,372 104,384 180,384 226,368", fur, shade=(7, 8))
    f.shape("126,334 88,334 62,350 66,376 96,388 130,384", pale, shade=(5, 6), inner=L("72,356 94,358", 4.5) + L("76,372 96,372", 4.5))
    # A full moon with ears.
    for w in pair("94,134! 62,64 58,18! 106,42 146,88!", 160):
        side = w[0:2] == "94"
        fl = (lambda s: s) if side else (lambda s: flip(s, 160))
        f.shape(fl("52,34! 38,-4 48,-46! 56,-18! 74,-40! 74,6 80,36!"), dark(fur, .5), shade=(3, 4))
        f.shape(w, fur, shade=(6, 7), inner=S(fl("98,112 76,64 74,40 104,58 128,88"), pale))
    f.shape("160,66! 196,80 236,76! 244,110 276,128! 262,160 286,196! 258,214 272,262! 230,262 212,306! 186,284 160,304! 134,284 108,306! 90,262 48,262! 62,214 34,196! 58,160 44,128! 76,110 84,76! 124,80", pale, shade=(10, 12))
    f.shape(oval(160, 180, 88, 86), moon, shade=(11, 12), inner="".join(S(oval(x, y, a, b), dark(moon, .2)) for x, y, a, b in ((112, 126, 15, 12), (212, 140, 11, 9), (224, 200, 13, 15), (100, 226, 10, 8), (164, 108, 8, 6), (196, 240, 9, 7))))
    f.shape("160,196 184,198 200,216 184,234 160,230 136,234 120,216 136,198", "#FFFBEA", shade=(3, 4), line=4)
    f.shape("146,192! 174,192! 168,204 160,208 152,204", "#8A6AC0", shade=(2, 3), line=4)
    f.ink("160,208 160,216 144,224", 4.5)
    f.ink("160,216 178,224", 4.5)
    for k in (1, -1):
        x = 160 - 40 * k
        f.shape(f"{x - 24 * k},{162}! {x - 4 * k},{152} {x + 20 * k},{178}! {x - 6 * k},{180}", "#4FD8D0", shade=NO, rim=NO, inner=S(oval(x - k, 168, 4.5, 12), INK) + S(oval(x - 7 * k, 162, 3.5), "#FFFFFF"))
        f.ink(f"{x - 32 * k},{158} {x - 4 * k},{150} {x + 24 * k},{178}", 7)
        f.ink(f"{x - 14 * k},{214} {x - 58 * k},{208}", 3)
        f.ink(f"{x - 14 * k},{222} {x - 54 * k},{230}", 3)
    return f


def cave_matriarch():
    """Three hundred children, all of them on her back, all of them asking if we are there yet."""
    f = Figure()
    rock, leg, amber, scarf, baby = "#A8784E", "#7A5238", "#FFB040", "#3E9A8C", "#E9A85A"
    far = dark(leg, .3)
    for s in ("190,330 150,290 40,340 24,470", "230,340 236,410 238,474", "290,340 380,400 398,474"):
        f.shape(ribbon(s, [30, 26, 22, 10]), far, shade=(4, 5), rim=NO)
    # The hill she carries.
    f.shape("196,300 206,214! 238,196 232,150! 262,158 286,108! 312,136 344,84! 366,120 400,98! 412,142 456,140! 450,184 494,204! 480,240 508,284 480,346 400,384 290,376 220,350", rock, shade=(16, 18),
            inner="".join(L(s, 5, dark(rock, .5)) for s in ("262,158! 268,206! 252,232!", "366,120! 360,170! 388,196!", "450,184! 424,214! 430,240!", "312,136! 322,176!"))
            + "".join(S(s, amber) for s in ("300,250! 326,226! 352,250! 326,276!", "372,268! 394,248! 416,268! 394,290!", "250,292! 270,274! 290,292! 270,312!", "326,316! 346,298! 366,316! 346,336!", "432,304! 448,290! 464,304! 448,320!")))

    def child(x, y, r, look, mood):
        for k in (-1, 1):
            for a, b in ((1.5, -.1), (1.6, .5), (1.3, .95)):
                f.ink(f"{x + .6 * r * k:.0f},{y + .3 * r:.0f} {x + r * (a - .1) * k:.0f},{y + r * (b - .4):.0f} {x + r * a * k:.0f},{y + r * (b + .3):.0f}", 6)
        f.shape(oval(x, y, r, r * .92), baby, shade=(4, 5), line=4.5)
        for k in (-1, 1):
            f.shape(oval(x + .4 * r * k, y - .05 * r, r * .32, r * .36), "#FFFFFF", shade=NO, rim=NO, line=3.5)
            f.flat(oval(x + .4 * r * k + look[0], y - .05 * r + look[1], r * .15), INK)
        if mood == "o":
            f.shape(oval(x, y + .58 * r, r * .17, r * .2), "#7A1F3E", shade=NO, rim=NO, line=3)
        else:
            f.ink(f"{x - .25 * r},{y + .5 * r} {x},{y + (.68 if mood == 'u' else .4) * r} {x + .25 * r},{y + .5 * r}", 3.5)
    child(222, 176, 22, (-3, 1), "u")
    child(300, 98, 27, (-2, -3), "o")
    child(380, 86, 21, (3, 0), "u")
    child(446, 124, 25, (2, 3), "n")
    child(500, 214, 20, (-3, -1), "u")
    # Head, headscarf, all the patience in the world.
    f.shape("214,256 258,300 262,352 224,384 160,388 104,372 78,330 92,280 140,248", leg, shade=(11, 12))
    f.shape("250,258! 286,236 306,244! 292,266 310,290! 278,296 250,284!", scarf, shade=(4, 5))
    f.shape("88,300! 92,250 136,214 194,212 244,240 264,290! 262,336! 236,300 190,272 140,274!", scarf, shade=(9, 10), inner="".join(S(oval(x, y, 7), "#FFF1D8") for x, y in ((118, 258), (152, 236), (188, 252), (216, 240), (228, 276), (166, 262), (250, 300))))
    for x, y, r in ((122, 312, 24), (176, 306, 20), (214, 322, 12), (92, 326, 9)):
        f.shape(oval(x, y, r), "#FFE6A8", shade=NO, rim=NO, inner=S(oval(x - r * .15, y + r * .25, r * .55), "#B8501E") + S(oval(x - r * .15, y + r * .25, r * .3), INK) + S(oval(x - r * .35, y, r * .16), "#FFFFFF") + S(f"{x - r - 3},{y - r - 4}! {x + r + 3},{y - r - 4}! {x + r + 3},{y - r * .05}! {x - r - 3},{y - r * .3}!", leg) + L(f"{x - r - 3},{y - r * .3}! {x + r + 3},{y - r * .05}!", 5))
    for s in ("104,336 116,344 130,342", "162,330 174,334 188,328"):
        f.ink(s, 3.5, dark(leg, .5))
    f.ink("112,360 136,368 164,358", 5)
    for s in ("112,364! 128,368! 114,394!", "146,368! 162,362! 162,390!"):
        f.shape(s, "#FFF1D8", shade=(2, 3), rim=NO, line=4)
    # Near legs, one keeping count of the youngest.
    for s in ("244,360 296,340 340,420 346,488", "262,342 350,320 440,390 462,488", "214,374 196,430 186,488"):
        f.shape(limb(s, [36, 32, 26, 12]), leg, shade=(6, 7))
    for x, y in ((330, 398), (424, 372), (199, 424)):
        f.shape(oval(x, y, 15), amber, shade=(4, 5), line=4.5)
    f.shape(limb("176,378 104,440 46,428", [34, 28, 14], end=True), leg, shade=(5, 6))
    f.shape(oval(110, 434, 14), amber, shade=(4, 5), line=4.5)
    f.ink("44,426 40,440", 4, "#FFF1D8")
    child(38, 462, 23, (3, -3), "u")
    return f


def imperial_tarantula():
    """Conquered most of the sideboard before breakfast. Very sensitive about his height."""
    f = Figure()
    pink, plum, gold, navy, white, boot = "#FF6AC8", "#7A3298", "#F2B93F", "#3F56BC", "#FFF3EA", "#6A3A50"

    def leg(path, widths, rim=(5, 6), col=pink):
        """A plump banded leg with bristles standing off the outside of the knee."""
        p = spine(path)
        n = len(p)
        for i in range(4, n - 6, 5):
            (x, y), (x1, y1) = p[i], p[i + 1]
            q = math.hypot(x1 - x, y1 - y) or 1
            k = -1 if x < 256 else 1
            nx, ny = (y1 - y) / q * k, -(x1 - x) / q * k
            w = widths[min(len(widths) - 1, i * len(widths) // n)] / 2
            f.shape(f"{x + nx * (w - 6) - (x1 - x) / q * 8:.0f},{y + ny * (w - 6) - (y1 - y) / q * 8:.0f}! {x + nx * (w + 26):.0f},{y + ny * (w + 26):.0f}! {x + nx * (w - 6) + (x1 - x) / q * 8:.0f},{y + ny * (w - 6) + (y1 - y) / q * 8:.0f}!", col, shade=NO, rim=NO, line=4)
        bands = ""
        for a, b in ((.22, .34), (.5, .62)):
            i, j = int(n * a), int(n * b)
            bands += S(ribbon(f"{p[i][0]:.0f},{p[i][1]:.0f} {p[j][0]:.0f},{p[j][1]:.0f}", [64, 64]), plum)
        f.shape(limb(path, widths), col, shade=(6, 7), rim=rim, inner=bands)

    def riding_boot(x, y, k):
        toe, heel = x + 34 * k, x - 17 * k
        f.shape(f"{x - 18 * k},{y - 46}! {x + 18 * k},{y - 46}! {x + 15 * k},{y - 12} {toe},{y - 2} {toe + 3 * k},{y + 14}! {heel},{y + 14}! {x - 15 * k},{y - 12}", boot, shade=(4, 5), line=4.5, inner=S(f"{x - 22},{y - 50}! {x + 22},{y - 50}! {x + 22},{y - 33}! {x - 22},{y - 33}!", gold))
    f.shape(burst(256, 226, 150, 134, 30), pink, shade=(14, 16))
    for k, fl in ((-1, lambda s: s), (1, flip)):
        for path, w, x, y, col in (("190,290 80,176 2,250 14,390", [46, 42, 36, 26], 14, 420, dark(pink, .22)), ("200,320 104,262 74,340 88,440", [46, 42, 36, 26], 88, 470, pink)):
            leg(fl(path), w, col=col)
            riding_boot(x if k < 0 else 512 - x, y, k)
        riding_boot(206 if k < 0 else 306, 488, k)
    # Tailcoat straining over a waistcoat.
    f.shape("256,250 336,268 372,330 362,398 316,440 256,450 196,440 150,398 140,330 176,268", navy, shade=(12, 13), inner=S("256,240! 300,270 312,350 290,460! 222,460! 200,350 212,270!", white) + L("210,262 200,350 222,450", 7, gold) + L("302,262 312,350 290,450", 7, gold) + "".join(S(oval(256, y, 6.5), gold) for y in (352, 380, 408, 434)))
    for w in pair("200,262 160,262 126,286 124,312! 206,312!"):
        for i in range(5):
            x = 134 + 16 * i if w[0:3] == "200" else 378 - 16 * i
            f.ink(f"{x},308 {x},328", 10)
            f.ink(f"{x},308 {x},328", 5, gold)
        f.shape(w, gold, shade=(4, 5))
    # Face.
    f.shape(burst(256, 206, 104, 92, 24, 4), pink, shade=(10, 11), inner=S("150,240! 200,214 256,226 312,214 362,240! 330,330 180,330", light(pink, .4)))
    for w in pair("252,234! 210,226 198,262 214,296 240,312! 254,280"):
        f.shape(w, plum, shade=(6, 7), inner="".join(L(s if w[0:2] == "25" else flip(s), 4, pink) for s in ("214,248 222,270", "230,244 234,268")))
    for w in pair("222,298! 242,308! 238,338 222,346! 216,320"):
        f.shape(w, white, shade=(3, 4), rim=NO, line=4.5)
    for x, k in ((216, 1), (296, -1)):
        f.shape(oval(x, 202, 30, 28), "#FFF8E0", shade=NO, rim=NO, line=5.5, inner=S(oval(x + 5 * k, 208, 15, 16), gold) + S(oval(x + 5 * k, 209, 8, 10), INK) + S(oval(x + 5 * k - 5, 202, 4), "#FFFFFF") + S(f"{x - 34 * k},160! {x + 34 * k},160! {x + 34 * k},204! {x - 34 * k},184!", plum))
        f.ink(f"{x - 33 * k},182! {x + 32 * k},205!", 8)
        f.shape(oval(x - 40 * k, 230, 10), "#FFF8E0", shade=NO, rim=NO, line=4, inner=S(oval(x - 39 * k, 231, 4.5), INK))
    # The hat, worn sideways like the great ones.
    f.shape("68,190! 84,150 132,120 170,60 216,28 256,18 296,28 342,60 380,120 428,150 444,190! 392,186 330,176 256,158 182,176 120,186", navy, shade=(10, 11), inner=L("74,184 150,170 200,158 256,142 312,158 362,170 438,184", 8, gold))
    f.shape("250,64! 232,20 254,-34! 282,-22 286,24 268,64!", white, shade=(5, 6), inner=L("260,58 264,-12", 4, dark(white, .4)))
    f.shape(oval(256, 90, 28), "#E9465A", shade=NO, rim=NO, inner=S(oval(256, 90, 19), white) + S(oval(256, 90, 9), "#4AA8E8"))
    # One hand in the waistcoat; the other has a plan.
    f.shape(limb("352,318 390,342 384,384 350,396 318,392", [52, 48, 42, 38, 36]), navy, shade=(7, 8))
    f.shape("336,370! 318,366! 312,414! 332,418!", gold, shade=(3, 4), line=4.5)
    f.shape("316,376! 298,374 288,392 296,412 314,410!", white, shade=(3, 4), line=4.5)
    f.ink("302,362 304,388 292,426", 8, gold)
    f.shape("-4,120! 14,108! 156,348! 138,360!", "#DCE4F4", shade=(4, 3), line=4.5)
    f.shape(limb("160,322 112,388 140,392", [52, 46, 38], end=True), navy, shade=(7, 8))
    f.shape("112,346! 164,318! 171,332! 119,360!", gold, shade=(3, 4), line=4.5)
    f.shape(ribbon("142,340 164,388", [13, 13]), gold, shade=(3, 4), line=4.5)
    f.shape("124,366! 168,350! 178,372 170,392 148,398 128,390", white, shade=(4, 5), inner="".join(L(s, 4) for s in ("152,364 174,362", "154,378 172,376")))
    return f


def worker_ant():
    """Carries fifty times her own weight and has never once taken the lift."""
    f = Figure()
    red, hat, icing, dough, vest = "#CE4A32", "#FFC83A", "#FF8FC4", "#E8B06A", "#FF8A2A"
    far = dark(red, .38)
    for s in ("214,330 172,300 136,400 104,470", "262,336 300,390 322,470"):
        f.shape(ribbon(s, [22, 20, 18, 14]), far, shade=(4, 5), rim=NO)
        x = int(s.split()[-1].split(",")[0])
        f.shape(f"{x - 12},460! {x + 12},460! {x + 26},484! {x - 14},484!", dark("#7A4A3A", .3), shade=(3, 4), rim=NO)
    f.shape(ribbon("262,292 352,260 356,178", [22, 20, 16]), far, shade=(4, 5), rim=NO)
    # Rear end and waist.
    f.shape("186,304 176,356 124,396 60,388 22,340 34,284 88,256 150,266", red, shade=(13, 14), inner="".join(L(s, 7, dark(red, .45)) for s in ("60,268 48,330 70,392", "104,254 96,326 116,398", "146,264 142,330 156,386")))
    f.shape(oval(196, 328, 19, 23), red, shade=(5, 6))
    f.shape("206,300 238,264 290,262 318,290 316,336 282,362 234,360 208,340", vest, shade=(8, 9), inner=L("252,250 246,370", 9, "#FFF3C0") + L("200,322 320,316", 9, "#FFF3C0"))
    # Head.
    f.shape(ribbon("398,226 430,186 484,206", [10, 9, 8]), red, shade=(2, 3), line=4)
    f.shape(ribbon("372,226 392,168 446,150", [10, 9, 8]), far, shade=(2, 3), rim=NO, line=4)
    f.shape("432,342! 474,332 498,350! 484,376! 462,366! 446,388! 428,368", "#7A3A34", shade=(4, 5))
    f.shape("306,296 330,238 394,220 446,248 466,300 452,346 410,374 352,366 316,336", red, shade=(11, 12), inner=S(oval(362, 338, 20, 12), "#FF9A7A"))
    f.shape("462,336! 498,322 516,344! 498,372! 478,358! 458,376! 444,356", "#8E463C", shade=(4, 5))
    f.eye(408, 296, 30, 33, "#8A4A1E", "round", (7, -5), lid=(-.45, -.6), lid_col=dark(red, .15))
    f.ink("376,252 404,240 436,250", 8)
    f.ink("398,352 420,344 440,350", 5)
    f.shape("304,268! 312,208 356,176 410,182 444,226 448,240! 474,248! 470,262! 420,254 360,262 306,284!", hat, shade=(8, 9), inner=L("356,178 352,210 354,262", 6, dark(hat, .4)) + L("326,196 318,240 320,276", 6, dark(hat, .4)))
    f.shape("406,196 428,194 440,212 430,228 408,226", "#FFFBE8", shade=(3, 4))
    for s in ("300,214 288,236 298,246 310,236", "286,168 276,186 284,194 294,186"):
        f.shape(s.replace("300,214", "300,214!").replace("286,168", "286,168!"), "#8FE0FF", shade=NO, rim=NO, line=4)
    # Legs in step.
    for s in ("222,346 184,400 214,466", "282,346 346,384 398,452", "250,352 254,410 268,470"):
        f.shape(limb(s, [26, 22, 17]), red, shade=(5, 6))
        x, y = (int(v) for v in s.split()[-1].split(","))
        f.shape(f"{x - 14},{y - 10}! {x + 12},{y - 12}! {x + 18},{y + 6} {x + 32},{y + 18}! {x - 14},{y + 18}!", "#8A5A44", shade=(3, 4), line=4.5)
    f.shape(ribbon("206,340 262,360 318,334", [18, 18, 18]), "#7A4A3A", shade=(3, 4))
    f.shape(ribbon("236,352 232,400", [10, 10]), "#C99A6A", shade=(2, 3), line=4)
    f.shape("210,394! 252,398! 250,416! 208,412!", "#C9D2E8", shade=(3, 4), line=4)
    # Lunch.
    f.turn(-7, 230, 96)
    f.shape("18,104 40,44 120,2 236,-12 352,2 432,44 454,104 430,156 352,190 236,202 120,190 42,156", dough, shade=(8, 14))
    f.shape("14,96 40,40 120,-2 236,-16 352,-2 432,40 456,96 440,132 412,122 392,154 356,138 326,170 286,150 246,174 210,152 170,170 138,140 104,156 80,124 44,138", icing, shade=(8, 10),
            inner="".join(L(f"{x - 9 * math.cos(a):.0f},{y - 9 * math.sin(a):.0f} {x + 9 * math.cos(a):.0f},{y + 9 * math.sin(a):.0f}", 7, c) for x, y, a, c in ((70, 70, .6, "#FFFFFF"), (118, 36, 2, "#7FE8FF"), (112, 104, 1.2, "#FFE27A"), (170, 12, .2, "#FFE27A"), (176, 128, 2.6, "#FFFFFF"), (240, 10, 1.4, "#FFFFFF"), (238, 134, .4, "#7FE8FF"), (312, 16, 2.4, "#7FE8FF"), (308, 122, 1.8, "#FFE27A"), (366, 44, .9, "#FFFFFF"), (378, 104, .1, "#7FE8FF"), (414, 80, 2, "#FFE27A"), (60, 108, 2.2, "#7FE8FF"))))
    f.shape("150,72 186,52 236,46 286,52 322,72 290,92 236,98 182,92", dark(dough, .5), shade=NO, rim=NO, inner=S("150,72 186,60 236,56 286,60 322,72 330,40 140,40", dark(icing, .35)))
    f.turn()
    f.shape(limb("240,292 160,262 168,192", [26, 22, 17]), red, shade=(5, 6))
    for x, y in ((168, 184), (356, 172)):
        f.shape(f"{x - 16},{y + 14} {x - 20},{y - 6} {x - 8},{y - 18} {x + 8},{y - 18} {x + 20},{y - 6} {x + 14},{y + 14}", red if x < 200 else dark(red, .2), shade=(3, 4), line=4.5, inner=L(f"{x - 6},{y - 16} {x - 6},{y - 2}", 4) + L(f"{x + 6},{y - 16} {x + 6},{y - 2}", 4))
    return f


def polyglot_sphinx():
    """Will accept your answer in any language, then correct the accent."""
    f = Figure()
    sand, blue, gold, cyan, stone = "#DDB067", "#3F6FC4", "#F2B93F", "#4AD8FF", "#9A8478"
    f.shape("-6,440! 506,440! 520,494! -20,494!", stone, shade=(6, 12), inner=L("-20,464 520,464", 4, dark(stone, .4)) + "".join(L(s, 5, dark(stone, .5)) for s in ("30,472! 44,488!", "80,488! 80,472! 96,472!", "130,480 146,480", "190,472! 206,488! 190,488!", "250,472 250,488", "300,488! 308,472! 316,488!", "360,480! 376,472! 376,488!", "430,472! 446,472! 446,488!")))
    f.shape(ribbon("470,410 512,370 500,300 456,300", [22, 20, 18, 16]), sand, shade=(4, 5))
    f.shape("444,286 470,278 484,300 466,322 440,316", blue, shade=(4, 5))
    # Lion at rest.
    f.shape("180,300 260,290 360,284 450,306 484,366 478,436 180,440", sand, shade=(12, 14))
    f.shape("346,344 406,314 466,340 486,400 474,440! 330,440! 318,424 344,414", sand, shade=(10, 12), inner=L("336,424 336,440", 4.5) + L("354,420 354,440", 4.5))
    f.shape("196,372 110,382 40,386 22,410 30,438! 220,438!", dark(sand, .22), rim=NO, shade=(6, 7))
    f.shape("170,268 246,262 284,320 282,392 246,420 170,416 146,340", sand, shade=(10, 12))
    f.shape("258,360 252,404 160,406 64,404 40,420 46,442! 262,442!", sand, shade=(7, 8), inner=L("60,420 60,440", 4.5) + L("80,416 80,440", 4.5) + L("148,400 148,442", 9, gold) + L("164,400 164,442", 9, blue))
    # Collar.
    f.shape("138,276 210,300 282,276 296,330 256,362 210,372 164,362 124,330", gold, shade=(6, 8), inner="".join(L(s, 8, c) for s, c in (("132,308 170,334 210,340 250,334 288,308", blue), ("134,330 170,354 210,360 250,354 290,330", "#4AC0D8"))))
    # Head and striped cloth.
    f.shape("210,72 276,84 310,130 324,210 338,296! 300,316 262,306! 262,240 158,240 158,306! 120,316 82,296! 96,210 110,130 144,84", blue, shade=(12, 13),
            inner="".join(L(s, 9, gold) for s in ("96,190 130,190", "92,218 134,216", "88,246 140,242", "84,274 150,268", "324,190 290,190", "328,218 286,216", "332,246 280,242", "336,274 270,268", "110,150 140,140", "310,150 280,140", "140,60 146,120", "280,60 274,120", "178,60 178,110", "242,60 242,110")))
    for w in pair("150,120! 132,66 150,42! 186,66 194,98!", 210):
        f.shape(w, sand, shade=(5, 6), inner=S("156,108 146,74 154,60 176,76 182,96" if w[0] == "1" else flip("156,108 146,74 154,60 176,76 182,96", 210), "#D87A6A"))
    f.shape("210,110 262,118 280,164 270,216 240,252 210,262 180,252 150,216 140,164 158,118", sand, shade=(9, 10), inner=S("210,112! 224,140 220,190 210,204 200,190 196,140", light(sand, .4)))
    f.shape("134,140! 150,102 210,90 270,102 286,140! 250,122 210,118 170,122", gold, shade=(5, 6))
    f.shape("198,112 202,80 192,64 208,44 228,54 226,72 216,82 222,112", gold, shade=(3, 4), line=4.5, inner=S(oval(208, 60, 4), INK))
    f.shape("198,196! 222,196! 216,208 210,212 204,208", "#8A4A3A", shade=(2, 3), line=4)
    f.shape("176,218! 194,218 210,212 226,218 246,210! 238,238 210,248 186,238", "#7A2A3E", shade=NO, rim=NO, line=4.5, inner=S("190,240 212,226 236,238 212,256", "#FF8A9A") + S("180,216! 240,212! 238,222! 184,224!", "#FFFFFF"))
    for x, k in ((178, 1), (242, -1)):
        f.shape(f"{x - 22 * k},{168}! {x},{154} {x + 20 * k},{172}! {x},{180}", "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(x + 2 * k - 2, 166, 9, 10), cyan) + S(oval(x + 2 * k - 2, 167, 4, 6), INK))
        f.ink(f"{x - 22 * k},{168} {x - 40 * k},{172}", 7, blue)
        f.ink(f"{x - 22 * k},{146} {x},{136} {x + 20 * k},{146 if k > 0 else 140}", 6, blue)
        f.shape(f"{x - 24},{178}! {x + 24},{178}! {x + 20},{198} {x},{204} {x - 20},{198}", "#DFF6FF", shade=NO, rim=NO, line=7)
        f.ink(f"{x - 24},{178}! {x + 24},{178}! {x + 20},{198} {x},{204} {x - 20},{198} {x - 24},{178}!", 3.5, gold)
    f.ink("202,180 210,176 218,180", 4.5)
    # Everything it just said.
    f.shape("8,70 28,34 74,24 116,44 124,84 104,114! 134,142! 84,126 36,120 12,100", "#FFF3D8", shade=(6, 7), inner=L("50,58 66,44 86,54 82,72 68,82 68,92", 9, "#D8453A") + S(oval(68, 107, 6), "#D8453A"))
    f.shape("-16,206 4,176 44,170 78,188! 116,184! 88,214 78,246 40,258 4,246", "#8FE8C8", shade=(6, 7), inner=L("22,238! 36,238! 24,218 30,196 46,192 58,204 58,222 48,238! 62,238!", 8, "#1F5A5A"))
    f.shape("312,62 338,26 392,18 434,38 446,78 426,112 376,124 340,118! 304,140! 316,104", "#FFB0D0", shade=(6, 7), inner=L("380,42! 380,100!", 9, "#7A2A6A") + L("350,46! 380,72! 350,98!", 9, "#7A2A6A") + L("410,46! 380,72! 410,98!", 9, "#7A2A6A"))
    f.shape("388,176 414,150 458,146 494,166 500,204 478,232 430,238 400,222! 362,226! 384,206", "#BFD4FF", shade=(6, 7), inner=L("420,214! 442,166! 464,214!", 9, "#2F3E8A") + L("428,198 456,198", 8, "#2F3E8A") + L(oval(442, 158, 5), 4, "#2F3E8A"))
    return f


def mind_palace_owl():
    """Never forgets a thing: it is in there, second drawer, just past the maze."""
    f = Figure()
    violet, pale, gold, cream, wood = "#6A54B4", "#B8A4F0", "#FFD24A", "#FFF1D0", "#A8683E"
    # Perch: the reading so far.
    for x, y, w, c in ((250, 470, 170, "#C8485A"), (266, 440, 140, "#3F9A98")):
        f.shape(f"{x - w},{y - 14}! {x + w},{y - 14}! {x + w},{y + 14}! {x - w},{y + 14}! {x - w - 10},{y}", c, shade=(4, 6), inner=S(f"{x - w + 26},{y - 8}! {x + w + 10},{y - 8}! {x + w + 10},{y + 8}! {x - w + 26},{y + 8}!", cream) + L(f"{x - w + 26},{y} {x + w},{y}", 3, dark(cream, .3)))
    f.shape("214,400! 298,400! 286,470 256,506! 226,470", violet, shade=(5, 6))
    # Body.
    f.shape("256,190 346,212 392,300 376,390 316,432 196,432 136,390 120,300 166,212", violet, shade=(14, 15))
    # Card-index stomach.
    f.shape("176,256! 336,256! 340,412! 172,412!", wood, shade=(6, 7))
    for r in range(3):
        for c in range(3):
            if (r, c) != (1, 1):
                x, y = 206 + 50 * c, 282 + 50 * r
                f.shape(f"{x - 21},{y - 20}! {x + 21},{y - 20}! {x + 21},{y + 20}! {x - 21},{y + 20}!", light(wood, .25), shade=(3, 4), line=4)
                f.shape(oval(x, y + 7, 6, 5), gold, shade=NO, rim=NO, line=3.5)
                f.ink(f"{x - 9},{y - 8} {x + 9},{y - 8}", 4, cream)
    f.shape("234,312! 278,312! 278,352! 234,352!", "#3A2030", shade=NO, rim=NO, line=4)
    for s, c in (("238,326! 246,290! 272,296! 268,330!", cream), ("246,330! 260,280! 286,290! 274,334!", "#9FE8FF"), ("236,330! 232,298! 256,296! 262,332!", "#FFB0C8")):
        f.shape(s, c, shade=(3, 3), line=4)
    f.shape("224,328! 292,328! 300,378! 216,378!", light(wood, .35), shade=(4, 5), line=4.5)
    f.shape(oval(258, 360, 8, 6), gold, shade=NO, rim=NO, line=3.5)
    f.ink("244,342 272,342", 5, cream)
    # Left wing folded, right wing offers the key.
    f.shape("164,220 112,250 78,330 84,400 116,436! 134,406 148,422! 164,380 182,386! 186,300", pale, shade=(9, 11), inner="".join(L(s, 5, dark(pale, .5)) for s in ("110,300 112,390", "136,290 142,390", "160,300 164,360")))
    f.shape("342,220 400,240 452,214 488,150! 500,190 484,214! 506,222 478,254! 494,268 452,294! 456,312 380,330 334,300", pale, shade=(9, 11), inner="".join(L(s, 5, dark(pale, .5)) for s in ("390,270 440,240 484,196", "392,292 440,276 474,248", "392,312 430,304")))
    for x in (222, 290):
        f.shape(f"{x - 24},440! {x - 20},420 {x},412 {x + 20},420 {x + 24},440! {x + 12},432! {x},446! {x - 12},432!", gold, shade=(3, 4), line=4.5)
    f.shape(oval(470, 104, 29), gold, shade=(5, 6), line=5)
    f.shape(oval(470, 104, 12), "#181B28", shade=NO, rim=NO, line=5)
    f.shape("463,132! 477,132! 477,226! 502,226! 502,212! 492,212! 492,204! 502,204! 502,194! 477,194! 477,226! 463,226!", gold, shade=(3, 3), line=4.5)
    f.shape(limb("452,206 470,184 492,176", [18, 16, 14], end=True), pale, shade=(3, 4), line=4.5)
    # Head with a labyrinth round each eye.
    f.turn(-9, 256, 200)
    f.shape("256,80 318,72 360,34 402,-8! 408,60 392,120 392,190 346,246 256,262 166,246 120,190 120,120 104,60 110,-8! 152,34 194,72", violet, shade=(12, 13), inner=S("256,70! 280,112 256,150! 232,112", pale) + "".join(L(s, 6, pale) for s in ("128,24 146,66", "384,24 366,66")))
    for x, k in ((192, 1), (320, -1)):
        f.shape(oval(x, 152, 66), cream, shade=(7, 8))
        for r, a, b in ((53, 40, 335), (40, 220, 520), (27, 300, 590)):
            pts = " ".join(f"{x + k * r * math.cos(math.radians(t)):.1f},{152 + r * math.sin(math.radians(t)):.1f}" for t in range(a, b, 12))
            f.ink(pts, 5.5, violet)
        for a, r, r2 in ((335, 53, 40), (220, 40, 27), (90, 66, 53)):
            t = math.radians(a)
            f.ink(f"{x + k * r * math.cos(t):.1f},{152 + r * math.sin(t):.1f} {x + k * r2 * math.cos(t):.1f},{152 + r2 * math.sin(t):.1f}", 5.5, violet)
        f.shape(oval(x, 152, 18), gold, shade=NO, rim=NO, inner=S(oval(x, 152, 9), INK) + S(oval(x - 5, 146, 4), "#FFFFFF"))
    f.shape("256,166 276,184 270,214 256,238! 242,214 236,184", gold, shade=(5, 6), inner=L("246,202 256,208 266,202", 4))
    f.ink("134,92 190,70 238,106", 11)
    f.ink("378,92 322,70 274,106", 11)
    return f


def frontier_griffin():
    """Every map ends somewhere. She takes that as an invitation."""
    f = Figure()
    lion, feather, white, gold, sky, rock = "#D8A45A", "#9A623E", "#FFF1D8", "#F2B93F", "#3F9AC8", "#7E84A0"
    f.shape("30,496! 66,440! 108,420! 170,392! 236,408! 320,396! 400,384! 440,410! 500,430! 530,496!", rock, shade=(10, 14), inner="".join(L(s, 5, dark(rock, .5)) for s in ("170,392! 196,440! 172,470!", "400,384! 386,430! 410,460!", "286,430 316,446", "90,456 120,464")))
    f.shape(ribbon("132,384 70,396 40,344 64,290", [22, 20, 17, 14]), lion, shade=(4, 5))
    f.shape("44,300! 40,262 72,232! 76,262! 98,264! 88,298 68,312", feather, shade=(4, 5))
    # Far wing, far haunch.
    f.shape("250,236! 178,150 128,60 120,-26! 146,8! 168,-20! 180,30! 210,16! 212,72! 240,70! 244,120 270,200!", dark(feather, .3), rim=NO, shade=(6, 7))
    # Near wing thrown up behind.
    f.shape("286,238! 252,276 196,280! 200,258! 142,266! 158,238! 86,232! 116,206! 38,180! 84,164! 14,108! 74,110! 24,36! 96,56 176,100 250,160", feather, shade=(12, 14),
            inner=S("286,240! 250,160 176,100 110,70! 130,120! 150,140! 160,180! 190,190! 200,230! 240,232!", gold) + "".join(L(s, 5, dark(feather, .5)) for s in ("60,72 150,130", "60,122 160,160", "80,176 176,192", "116,218 196,214")) + "".join(L(s, 5, dark(gold, .5)) for s in ("170,120 230,190", "160,156 226,212", "196,206 240,226")))
    # Haunches, then the feathered front.
    f.shape("250,230 200,268 142,310 116,372 150,408 252,412 300,360 310,280", lion, shade=(13, 14))
    f.shape("214,316 158,310 118,346 118,398 154,414 230,418 236,396 204,386 226,356", lion, shade=(9, 10), inner=L("210,398 208,416", 4.5) + L("192,396 190,416", 4.5))
    f.shape("262,150! 232,196 236,226! 252,232 246,270! 266,270 268,308! 290,300 304,334! 320,304 340,312! 342,274 360,266! 348,232 366,214! 350,180", white, shade=(10, 12), inner="".join(L(s, 5, dark(white, .35)) for s in ("282,240 292,252 304,242", "306,262 316,272 326,262", "296,212 306,222 318,212", "272,204 280,214 290,206")))
    f.shape(limb("286,290 300,356 290,398", [54, 38, 28]), white, shade=(7, 8), inner=S("260,340! 330,340! 330,420! 260,420!", gold))
    for s in ("292,392 316,400 330,416", "290,394 296,410 304,424", "286,394 272,406 264,420"):
        f.shape(limb(s, [15, 13, 6]), gold, shade=(2, 3), line=4.5)
    # Flag for wherever this turns out to be.
    f.shape(ribbon("468,440 464,250 460,56", [13, 13, 12]), "#8A5A3A", shade=(3, 4))
    f.shape("462,62! 500,48 528,70 574,58! 560,98 576,140! 532,146 504,124 464,140!", sky, shade=(7, 8), inner=S(burst(518, 96, 27, 9, 4), white) + S(burst(518, 96, 15, 7, 4, 45), gold))
    f.shape(oval(460, 52, 9), gold, shade=(2, 3), line=4)
    f.shape(limb("330,260 384,312 456,288", [46, 32, 22]), white, shade=(6, 7), inner=S("410,240! 480,240! 480,350! 424,350!", gold))
    for y in (268, 282, 296):
        f.shape(limb(f"448,{y + 2} 468,{y - 6} 482,{y + 2}", [14, 12, 7], end=True), gold, shade=(2, 3), line=4.5)
    # Head.
    f.shape("250,122! 212,96 178,104! 206,118 184,146! 216,144 206,178! 240,164!", white, shade=(4, 5))
    f.shape("296,52 350,64 378,104 376,146 346,186 296,200 254,184 238,136 252,80", white, shade=(10, 11))
    f.shape("262,72! 252,22 270,-6! 294,26 296,62!", white, shade=(4, 5), inner=S("268,62 262,28 270,12 284,34 286,58", "#E8A79A"))
    f.shape("346,110! 396,102 438,130 444,176! 426,196! 418,170 388,164 352,168!", gold, shade=(7, 8), inner=L("352,150 390,146 424,160", 5) + S(oval(384, 126, 6, 4), INK))
    f.shape("356,168! 388,164 414,172! 398,188 360,186!", dark(gold, .2), shade=(3, 4), line=4.5)
    f.shape("300,108! 330,100 352,124! 338,142 308,136", "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(334, 122, 12, 13), "#D8802A") + S(oval(337, 122, 6, 7), INK) + S(oval(332, 116, 3.5), "#FFFFFF"))
    f.ink("290,142 276,150", 4, dark(white, .4))
    f.ink("288,102 318,86 352,102", 9, feather)
    # Neckerchief.
    f.shape("246,176! 300,206 362,178! 358,206 312,228 262,216!", "#D8453A", shade=(4, 5), inner="".join(S(oval(x, y, 4), white) for x, y in ((272, 204), (300, 216), (332, 206))))
    f.shape("300,214! 322,216! 344,258! 318,248! 306,268!", "#D8453A", shade=(4, 5))
    return nudge(f, -24, 10)


def philosopher_yeti():
    """If a snowman melts and nobody is there, was it him? He has been on this one since the last ice age."""
    f = Figure()
    fur, shade, skin, ice, gold = "#EEF3FC", "#A9BEDD", "#7FA6D8", "#7FD4F4", "#F2B93F"
    # Seat: an iceberg with last year's lunch in it.
    f.shape("218,372! 300,344! 480,352! 506,400! 498,492! 214,492! 200,430!", ice, shade=(12, 14), inner=S("218,372! 300,344! 480,352! 506,400! 400,392! 250,398!", light(ice, .6)) + L("250,398! 262,492!", 4, "#FFFFFF", .8) + L("400,392! 412,440!", 4, "#FFFFFF", .8)
            + S("330,446 356,424 398,424 420,442! 446,424! 440,448 448,474! 420,456! 396,470 354,470", "#F08A5A") + S(oval(350, 442, 5), INK) + L("374,430 380,446 374,464", 4, "#B85A3A") + L("226,440 240,460", 4, "#FFFFFF", .8))
    # Far leg and the arm lying across it.
    f.shape("300,350! 210,334 142,344 122,372! 134,392! 116,410! 128,432! 112,452! 190,456! 190,430! 206,420! 200,400! 300,410!", shade, rim=NO)
    f.shape("104,446 152,440 190,452 192,486 84,488 74,472", dark(skin, .2), shade=(4, 5), rim=NO, inner=L("96,470 94,486", 4.5) + L("116,466 114,486", 4.5))
    # Mountain of a back.
    f.shape("226,196! 262,120 336,98! 344,112! 382,112! 384,130! 424,150! 420,168! 460,204! 448,220! 482,264! 466,276! 490,326! 470,334! 480,376! 440,386! 420,404! 380,392! 330,408! 290,390! 250,360 226,290", fur, shade=(16, 18),
            inner="".join(L(s, 5, shade) for s in ("400,190! 412,206! 424,196!", "424,260! 436,276! 448,264!", "360,160! 372,176! 384,164!", "410,320! 422,336! 434,324!", "350,240! 362,256! 374,244!")))
    # Near leg.
    f.shape("390,330 420,372 400,412! 360,420! 330,412! 300,424! 262,418! 270,436! 252,446! 258,470! 176,470! 184,448! 168,436! 180,416! 164,400! 176,362 230,336 310,326", fur, shade=(10, 12), inner="".join(L(s, 5, shade) for s in ("330,366! 340,380! 352,370!", "278,374! 288,388! 300,378!", "210,430! 218,444! 228,434!")))
    f.shape("154,464 210,456 262,464 266,494 136,494 128,480", skin, shade=(5, 6), inner="".join(L(f"{x},480 {x - 2},494", 4.5) for x in (150, 172, 194)))
    # Book, one finger keeping the page.
    f.shape("96,354! 150,330! 196,346! 190,368! 150,356! 104,378!", "#C8485A", shade=(3, 4), line=4.5)
    f.shape("104,346! 150,322! 190,338! 186,356! 150,342! 110,366!", "#FFF6E0", shade=(2, 3), line=4, inner=L("150,322 150,344", 4) + L("116,350 142,336", 3, "#8C9ABF") + L("160,332 182,342", 3, "#8C9ABF"))
    # Head: a brow you could shelter under.
    f.shape("192,48! 216,58 236,44! 246,64 274,60! 274,82 300,90! 292,110! 316,130! 300,146! 312,176! 290,184! 292,212! 264,214! 250,240! 220,228 180,240! 150,222! 126,214! 134,194! 108,180! 122,160! 104,138! 124,126! 122,100! 146,98! 150,70! 176,74!", fur, shade=(11, 13))
    f.shape("186,104 232,106 258,130 258,172 236,204 190,214 150,200 128,172 132,132 152,110", skin, shade=(8, 9))
    f.shape("124,138! 134,112 166,104! 178,112 196,102! 214,112 240,106! 266,124 270,146! 236,134 206,136 186,144 160,134!", fur, shade=(4, 5), inner=L("160,120 168,128", 4, shade) + L("226,120 232,128", 4, shade))
    for x, r in ((158, 23), (218, 25)):
        f.shape(oval(x, 160, r), "#DCF6FF", shade=NO, rim=NO, line=8, inner=S(oval(x - 6, 152, 9, 10), INK) + S(oval(x - 9, 148, 3), "#FFFFFF") + S(f"{x - 30},130! {x + 30},130! {x + 30},144! {x - 30},148!", dark(skin, .25)))
        f.ink(oval(x, 160, r), 3.5, gold)
    f.ink("181,158 187,154 193,158", 4.5, gold)
    f.ink("243,156 262,150", 4, gold)
    f.shape("180,166 196,168 202,184 188,192 174,186", dark(skin, .2), shade=(2, 3), line=4)
    f.ink("166,206 184,200 206,206", 5)
    # Beard gone to icicles.
    f.shape("132,188! 160,196 180,212 208,212 236,196 264,184! 268,214! 258,250! 248,222! 236,276! 224,232! 210,268! 196,232! 180,252! 172,226! 158,240! 150,212!", light(ice, .55), shade=(5, 7), line=4.5)
    # Elbow on knee, chin on fist.
    f.shape("342,186! 372,226 362,268! 346,276! 346,298! 322,304! 312,330! 286,332! 268,356! 232,362 204,344! 212,330! 192,316! 206,300! 192,282! 246,270! 252,284! 270,262 286,204", fur, shade=(9, 11), inner="".join(L(s, 5, shade) for s in ("316,236! 324,252! 336,242!", "282,288! 290,302! 302,292!", "230,322! 238,336! 250,326!")))
    f.shape("186,284 176,258 184,236 210,228 238,232 254,250 250,276 236,290 206,294", skin, shade=(5, 6), inner="".join(L(s, 4.5) for s in ("184,252 206,250", "182,266 206,264", "188,280 208,278")))
    return f


def titanic_ape():
    """Uproots mountains for a living. Has not breathed since the butterfly landed."""
    f = Figure()
    fur, skin, stone, rope, wing = "#7E729A", "#C9A896", "#B9B4AC", "#E0B45A", "#FF9A2E"
    # Short back legs.
    for w in pair("176,360 142,400 146,446 116,476! 224,480! 226,420"):
        f.shape(w, dark(fur, .3), rim=NO)
    for w in pair("112,484 118,458 150,450 214,456 230,474 226,492 122,492"):
        f.shape(w, dark(skin, .2), shade=(5, 6), rim=NO, inner=L("150,472 150,490", 4.5) + L("180,472 180,490", 4.5) + L("332,472 332,490", 4.5) + L("362,472 362,490", 4.5))
    # Far shoulder up, finger out.
    f.shape("330,120 392,140 414,190! 414,126! 476,126! 506,200 500,264 456,308 390,306 330,270", fur, shade=(12, 14), inner="".join(L(s, 5, dark(fur, .5)) for s in ("420,236! 432,250! 446,240!", "452,190! 460,202! 470,194!")))
    # Torso like a landslide.
    f.shape("120,130! 170,82 256,64 342,82 392,130! 402,200 376,300 344,384 300,424 212,424 168,384 136,300 110,200", fur, shade=(16, 18))
    f.shape("256,240 322,244 350,280 330,330 290,346 256,336 222,346 182,330 162,280 190,244", skin, shade=(10, 11), inner=L("256,250 256,334", 5, dark(skin, .5)))
    f.shape("256,350 296,354 308,390 286,412 226,412 204,390 216,354", dark(skin, .12), shade=(6, 7), rim=NO, line=4, inner=L("222,374 290,374", 4, dark(skin, .5)) + L("226,394 286,394", 4, dark(skin, .5)))
    f.ink("336,180 300,270 220,340 150,350", 18)
    f.ink("336,180 300,270 220,340 150,350", 9, rope)
    # Left arm: a pillar that ends in knuckles.
    f.shape("200,120 122,116 56,176 26,270 20,370 34,440! 140,444! 158,380 160,300 206,240 224,170", fur, shade=(15, 17), inner="".join(L(s, 5, dark(fur, .5)) for s in ("84,210! 96,226! 110,214!", "56,290! 68,306! 82,294!", "96,330! 108,346! 122,334!", "60,380! 72,396! 86,384!", "130,180! 142,196! 156,184!")))
    f.shape("24,432 60,420 118,422 152,436 160,470 142,492 32,492 12,470", skin, shade=(7, 8), inner="".join(L(s, 5) for s in ("50,462 48,492", "84,460 84,492", "118,462 120,492")))
    # Half a temple for shoulder armour.
    f.shape("40,214! 48,140! 84,100! 116,108! 150,82! 206,108! 214,160! 176,190! 168,226! 100,244!", stone, shade=(10, 12), inner=S("30,150! 80,90! 160,70! 220,110! 190,120! 170,146! 150,116! 120,140! 96,130! 70,168! 44,170!", "#6FAF5A") + L("60,220! 84,190! 78,160!", 5, dark(stone, .5)) + L("140,240! 146,200! 170,180!", 5, dark(stone, .5)))
    # Head sunk between the shoulders, eyes crossed.
    f.shape("256,22 306,52 334,104 340,164 318,214 256,234 194,214 172,164 178,104 206,52", fur, shade=(12, 14), inner="".join(L(s, 5, dark(fur, .5)) for s in ("240,52! 256,66! 272,52!", "228,74! 240,86! 252,76!", "262,76! 274,86! 286,74!")))
    for w in pair("180,120 160,112 150,132 160,154 180,152"):
        f.shape(w, skin, shade=(3, 4))
    f.shape("208,104 256,112 304,104 320,130 312,160 328,190 312,224 256,240 200,224 184,190 200,160 192,130", skin, shade=(8, 9))
    f.shape("186,130! 194,102 226,98 256,112 286,98 318,102 326,130! 290,122 256,132 222,122", dark(fur, .15), shade=(4, 5))
    for x, lx in ((228, 7), (284, 7)):
        f.shape(oval(x, 142, 17, 15), "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(x + lx, 138, 8, 9), "#8A4A1E") + S(oval(x + lx, 138, 4, 5), INK) + S(oval(x + lx - 3, 134, 2.5), "#FFFFFF"))
    f.flat("240,166 256,162 272,166 276,178 256,184 236,178", dark(skin, .35))
    f.flat(oval(247, 173, 5, 4), INK)
    f.flat(oval(265, 173, 5, 4), INK)
    f.ink("236,212 250,206 264,210 278,206", 5.5)
    for w in pair("204,196 216,206 214,216"):
        f.ink(w, 4, dark(skin, .5))
    # Hand and butterfly.
    f.shape("408,130 404,96 424,74 456,74 474,94 472,126 454,142 426,144", skin, shade=(6, 7), inner="".join(L(s, 4.5) for s in ("446,78 444,102", "460,88 456,108")))
    f.shape(limb("416,104 400,60 402,24", [26, 24, 20], end=True), skin, shade=(5, 6))
    for s in ("404,2! 370,-46 330,-50! 338,-18 356,4! 340,28 362,40! 392,26", "408,2! 432,-52 474,-64! 472,-30 456,-4! 478,14 460,32! 424,26"):
        f.shape(s, wing, shade=(5, 6), inner=S(oval(362 if s[0:3] == "404" else 448, -22, 9), "#FFF1C8") + S(oval(368 if s[0:3] == "404" else 446, 18, 6), "#FFF1C8"))
    f.shape(limb("408,-14 406,24", [11, 9], end=True), "#5A3A5E", shade=(2, 2), rim=NO, line=4)
    f.ink("406,-16 396,-36", 4)
    f.ink("410,-16 420,-38", 4)
    return nudge(f, 0, 24)


def stoic_gargoyle():
    """Two pigeons, eight centuries of rain. He has decided it is not up to him."""
    f = Figure()
    stone, copper, moss, bird, ledge = "#A4A2C4", "#5FC2A8", "#6FA04A", "#8FB0E0", "#C9B8A0"
    # Copper wings, gone green.
    for w in pair("196,250! 150,176 118,90 84,22! 74,70 46,96! 52,136 22,166! 40,206 20,250! 56,268 60,316! 104,304 128,344! 168,320 200,320!"):
        fl = (lambda s: s) if w[0:3] == "196" else flip
        f.shape(w, copper, shade=(10, 12), inner="".join(L(fl(s), 6, dark(copper, .45)) for s in ("190,256 120,170 80,60", "186,266 110,216 40,170", "186,280 120,262 44,256", "186,294 140,296 100,312")) + L(fl("64,100 66,130"), 7, light(copper, .5)) + L(fl("92,90 100,120"), 7, light(copper, .5)))
    # Ledge.
    f.shape("66,420! 446,420! 446,446! 420,452! 404,480! 404,504! 108,504! 108,480! 92,452! 66,446!", ledge, shade=(8, 12), inner=L("66,446! 446,446!", 5, dark(ledge, .45)) + L("108,482! 404,482!", 5, dark(ledge, .45)) + "".join(L(oval(x, 466, 9), 4, dark(ledge, .4)) for x in (146, 190, 234, 278, 322, 366)))
    # Crouch: knees above the ears, nearly.
    f.shape("256,210 320,226 346,290 340,380 310,424 202,424 172,380 166,290 192,226", stone, shade=(12, 14), inner=L("230,300 256,312 282,300", 5, dark(stone, .5)) + L("226,330 256,344 286,330", 5, dark(stone, .5)))
    for w in pair("196,330 176,264 134,246 98,276 92,340 110,392 104,420! 214,420! 206,382"):
        side = w[0:3] == "196"
        fl = (lambda s: s) if side else flip
        f.shape(w, stone, shade=(11, 13), inner=L(fl("112,300 130,288 150,292"), 5, dark(stone, .5)) + (L("148,340! 162,362! 152,382!", 4.5, dark(stone, .6)) if side else ""))
        f.shape(fl("88,424 104,398 140,394 184,398 200,424 192,436 96,436"), stone, shade=(5, 6), inner="".join(L(fl(s), 5) for s in ("118,412 116,434", "144,410 144,434", "170,412 172,434")))
    for w in pair("202,250 184,300 206,356 214,404", 256):
        f.shape(limb(w, [54, 46, 38, 34]), stone, shade=(8, 9))
    for w in pair("190,404 214,392 240,400 246,424 238,446! 228,432! 220,450! 210,434! 200,448! 188,428"):
        f.shape(w, stone, shade=(4, 5), inner="".join(L(s if w[0:3] == "190" else flip(s), 4.5) for s in ("208,412 208,428", "226,412 226,428")))
    # Face set in the thirteenth century.
    for w in pair("186,150! 128,142 92,170! 124,184 118,206! 160,206 192,200!"):
        f.shape(w, stone, shade=(5, 6), inner=S("176,160 136,154 112,168 138,178 150,194 180,190" if w[0] == "1" and w[1] == "8" else flip("176,160 136,154 112,168 138,178 150,194 180,190"), dark(stone, .35)))
    for w in pair("200,116! 164,96 154,48! 128,70 134,120 178,150!"):
        f.shape(w, ledge, shade=(5, 6), inner="".join(L(s if w[0:3] == "200" else flip(s), 4, dark(ledge, .5)) for s in ("134,92 158,82", "142,116 168,100")))
    f.shape("256,92 312,104 338,150 332,204 344,240 318,276 256,288 194,276 168,240 180,204 174,150 200,104", stone, shade=(12, 13), inner=L("300,112! 290,132! 304,146!", 4.5, dark(stone, .6)))
    f.shape("174,158! 196,136 256,150 316,136 338,158! 326,178 290,174 256,184 222,174 186,178", light(stone, .15), shade=(4, 6))
    for x in (218, 294):
        f.shape(f"{x - 24},{178}! {x + 24},{178}! {x + 20},{196} {x},{202} {x - 20},{196}", "#E8FFF6", shade=NO, rim=NO, line=5, inner=S(oval(x, 184, 9, 11), "#2F9A84") + S(oval(x, 184, 4, 6), INK))
        f.ink(f"{x - 18},212 {x},217 {x + 18},212", 4.5, dark(stone, .55))
    f.shape("238,186 274,186 286,214 270,226 242,226 226,214", stone, shade=(4, 5), line=4.5, inner=S(oval(244, 216, 5, 4), INK) + S(oval(268, 216, 5, 4), INK))
    f.shape("190,246! 256,242! 322,246! 318,272 256,282 194,272", light(stone, .1), shade=(5, 6))
    f.ink("188,246! 324,246!", 6)
    for w in pair("204,248! 212,222! 222,248!"):
        f.shape(w, "#FFF6E0", shade=(2, 3), rim=NO, line=4.5)
    # Tenants.
    f.shape("196,104! 206,82 230,88! 256,76 284,88! 308,82 318,104! 300,118 256,122 212,118", "#B07A4A", shade=(4, 5), inner="".join(L(s, 4, dark("#B07A4A", .5)) for s in ("204,100 240,92", "226,112 270,98", "262,112 308,96", "240,86 250,108")))
    f.shape("206,88 214,50 240,28 252,-4 280,-14 304,0 306,28 298,60 300,86 256,100", bird, shade=(7, 8), inner=S("250,6 270,20 308,20 300,40 250,34", "#6FD0A8") + S("212,80 226,50 262,48 282,74 250,92", light(bird, .35)) + L("236,66 264,62", 5, "#4A5A9A") + L("232,80 262,76", 5, "#4A5A9A"))
    f.shape("302,4! 328,14! 302,20!", "#F2B93F", shade=(2, 2), rim=NO, line=4)
    f.shape(oval(288, 6, 7), "#FF9A4A", shade=NO, rim=NO, line=3.5, inner=S(oval(289, 6, 3), INK))
    f.shape("358,258 350,226 366,206 368,180 390,166 410,178 412,204 432,226 452,262! 420,262 390,272", light(bird, .3), shade=(6, 7), inner=S("366,196 412,196 414,214 364,214", "#C88AD0") + L("396,230 424,246", 5, "#4A5A9A"))
    f.shape("370,182! 346,192! 370,198!", "#F2B93F", shade=(2, 2), rim=NO, line=4)
    f.shape(oval(384, 184, 6), "#FF9A4A", shade=NO, rim=NO, line=3.5, inner=S(oval(383, 184, 2.5), INK))
    for x in (384, 402):
        f.ink(f"{x},266 {x - 2},282", 6)
        f.ink(f"{x},266 {x - 2},282", 3, "#FF8A6A")
    f.shape("120,254! 132,240 160,244 172,262! 164,274 160,300! 150,276 142,288! 136,270", moss, shade=(3, 4), line=4.5)
    return f


def cauldron_ogre():
    """Needs salt. Everything needs salt. You look a bit salty."""
    f = Figure()
    skin, iron, soup, white, red = "#86AA48", "#5E6488", "#FF9F38", "#FBF6EC", "#D8453A"
    f.turn(dy=36)
    f.shape("150,500! 130,452 154,470! 170,430! 200,470! 226,440! 256,474! 286,440! 312,470! 342,430! 358,470! 384,452 362,500!", "#FF7A2A", shade=(4, 6), inner=S("170,506! 180,470! 206,490! 230,468! 256,492! 284,468! 306,490! 332,470! 342,506!", "#FFE27A"))
    f.turn()
    # Shoulders and apron.
    f.shape("256,170 350,188 408,250 410,340 370,400 142,400 102,340 104,250 162,188", skin, shade=(14, 16))
    f.shape("196,186! 316,186! 350,260! 354,390! 158,390! 162,260!", white, shade=(8, 9), inner="".join(S(oval(x, y, a, b), red, .75) for x, y, a, b in ((196, 292, 11, 8), (214, 272, 5, 5), (322, 268, 8, 10))))
    # Cauldron.
    f.shape(oval(256, 334, 178, 42), iron, shade=(6, 8))
    f.shape(oval(256, 332, 150, 29), soup, shade=NO, rim=NO, inner=S(oval(210, 336, 40, 10), light(soup, .5)) + S(oval(320, 326, 28, 7), light(soup, .5)))
    f.shape("306,332 312,292 330,274 350,292 346,334", "#FF7A2A", shade=(4, 5), line=4.5, inner=L("310,304 326,308", 4, "#B8501E") + L("330,290 346,296", 4, "#B8501E"))
    f.shape("322,278! 312,246! 328,258! 334,238! 342,260! 358,252! 344,280!", "#6FBF4A", shade=(3, 4), line=4.5)
    for x, y, r in ((196, 322, 15), (236, 338, 10), (270, 322, 8)):
        f.shape(oval(x, y, r), light(soup, .35), shade=(3, 4), line=4)
    f.shape("80,340! 140,362 256,372 372,362 432,340! 440,404 396,470 320,492 192,492 116,470 72,404", iron, shade=(16, 18), inner=L("90,380 180,404 330,404 424,380", 7, dark(iron, .4)) + "".join(S(oval(x, y, 6), light(iron, .4)) for x, y in ((112, 398), (184, 416), (256, 420), (328, 416), (400, 398))))
    for w in pair("120,462! 160,482! 146,512! 122,506!"):
        f.shape(w, iron, shade=(4, 5))
    # Head: chin first.
    f.shape("256,66 322,78 352,126 366,186 342,240 290,264 222,264 170,240 146,186 160,126 190,78", skin, shade=(12, 14), inner=S("150,190 210,214 302,214 362,190 350,280 160,280", light(skin, .22)))
    for w in pair("160,130! 116,108 82,124! 104,146 100,170! 134,174 160,172!"):
        f.shape(w, skin, shade=(5, 6), inner=S("150,138 118,122 100,130 120,146 122,160 150,162" if w[0:3] == "160" else flip("150,138 118,122 100,130 120,146 122,160 150,162"), "#D88A6A"))
    f.shape("180,90! 150,60 144,14 176,-14 208,-10! 236,-40 286,-38 306,-10! 344,-14 370,18 356,60 332,90! 256,78", white, shade=(9, 11), inner=L("208,-10 214,30", 5, dark(white, .35)) + L("306,-10 296,30", 5, dark(white, .35)))
    f.shape("176,62! 256,50 336,62! 340,96! 256,84 172,96!", white, shade=(4, 6), inner="".join(L(f"{x},50 {x + (x - 256) * .03:.0f},100", 4, dark(white, .3)) for x in (200, 228, 256, 284, 312)))
    # One eye judging, one eye shut in bliss.
    f.ink("188,150 206,138 226,148", 7)
    f.ink("182,124 206,112 232,122", 9, dark(skin, .55))
    f.eye(300, 146, 19, 18, "#FFB03A", "round", (-6, 4), lid=(-.5, -.8), lid_col=dark(skin, .2))
    f.ink("276,112 304,98 330,112", 9, dark(skin, .55))
    for w in pair("206,226! 200,196! 220,216!"):
        f.shape(w, "#FFF6DC", shade=(2, 3), rim=NO, line=4.5)
    f.shape("234,158 256,148 280,158 288,184 256,196 226,184", mix(skin, "#E88A5A", .4), shade=(5, 6))
    f.shape("256,196! 226,190 194,202 166,196 158,176! 146,206 170,226 210,226 256,206! 302,226 342,226 366,206 354,176! 346,196 318,202 286,190", "#7A3A2A", shade=(4, 5), line=4.5)
    f.ink("240,232 256,236 276,230", 5)
    f.shape("236,264! 276,264! 316,248! 306,290! 256,274! 206,290! 198,248!", red, shade=(4, 5))
    # Ladle at the lips, little finger out.
    f.shape(ribbon("262,246 200,264 120,300", [10, 11, 12]), "#C9D2E8", shade=(2, 3), line=4.5)
    f.shape("240,236! 290,228! 288,250 268,260 246,254", "#C9D2E8", shade=(3, 4), line=4.5, inner=S("240,236! 290,228! 290,238! 240,246!", soup))
    f.shape(limb("150,234 90,262 58,318", [84, 72, 62], end=True), skin, shade=(9, 10))
    f.shape(limb("62,322 110,312 160,284", [62, 56, 40]), skin, shade=(7, 8), inner=L("78,300 92,296", 4.5, dark(skin, .5)))
    f.shape(limb("172,256 160,228 166,206", [17, 15, 12], end=True), skin, shade=(3, 4), line=4.5)
    f.shape("148,284 150,258 172,246 198,250 206,270 196,294 172,304", skin, shade=(5, 6), inner="".join(L(s, 4.5) for s in ("180,254 180,272", "194,258 190,276")))
    # Salt from a great height.
    f.shape(limb("366,250 440,284 490,240 482,160", [84, 78, 64, 46]), skin, shade=(9, 10))
    f.shape("458,176 454,146 470,128 498,130 512,152 504,178 482,186", skin, shade=(5, 6))
    f.shape("490,148! 434,138! 438,102! 494,112!", "#9FE0F4", shade=(4, 5), line=4.5, inner=S("458,98! 498,106! 494,154! 454,146!", white))
    f.shape("434,140! 420,132 422,106 440,100!", "#C9D2E8", shade=(3, 3), line=4.5)
    for y in (132, 148, 164):
        f.shape(limb(f"494,{y + 6} 474,{y} 460,{y + 2}", [16, 15, 12], end=True), skin, shade=(2, 3), line=4.5)
    for x, y in ((408, 124), (396, 146), (412, 160), (396, 180), (414, 192), (400, 212)):
        f.shape(oval(x, y, 5), "#FFFFFF", shade=NO, rim=NO, line=3)
    return f


def siren_of_strings():
    """Lost her harp to a shipwreck, looked at her own tail, and thought: well, why not."""
    f = Figure()
    tail, scale, skin, shell, ivory, fin, top = "#EC6A4C", "#FFC56E", "#9DB6F2", "#FFF0D8", "#F6E3BC", "#FFDF9A", "#7C55C4"
    f.shape("40,470 90,430 170,420 230,440 300,470 270,500 70,500", "#5F86A0", shade=(8, 10), inner=L("90,456 130,446", 5, "#35566E") + L("170,470 210,476", 5, "#35566E"))
    # Fins down the spine instead of hair.
    f.shape("160,170! 112,166 74,190! 100,204 82,232! 108,240 94,270! 120,276 112,306! 150,310!", fin, shade=(6, 7), inner="".join(L(s, 4.5, dark(fin, .4)) for s in ("150,184 92,192", "146,220 100,230", "146,254 110,266", "150,288 124,300")))
    # Tail: the frame of a harp.
    path = "168,300 158,380 216,446 320,454 408,400 442,300 446,190 424,100"
    wide = [84, 92, 84, 70, 58, 46, 36, 24]
    f.shape("428,112! 392,70 338,58! 352,30 330,-6! 390,2 420,40! 442,-4 494,-24! 484,20 508,56! 462,72 444,114!", fin, shade=(8, 9), inner="".join(L(s, 4.5, dark(fin, .4)) for s in ("426,96 386,42 346,16", "430,96 430,56", "436,96 460,40 488,2")))
    neck = "214,176 262,128 318,118 370,132 428,118"
    n = spine(neck)
    t = [p for p in spine(path) if p[0] > 216 and p[1] > 200]
    for i in range(9):
        x = 236 + 21 * i
        y0 = min(n, key=lambda q: abs(q[0] - x))[1]
        y1 = min(t, key=lambda q: abs(q[0] - x))[1]
        f.ink(f"{x},{y0:.0f} {x},{y1 - 20:.0f}", 3.5, "#BFF6FF")
    f.shape(ribbon(path, wide), tail, shade=(12, 13),
            inner=S(ribbon(path, wide, -1.0, -.4), scale) + "".join(L(f"{x - 9},{y - 3} {x},{y + 8} {x + 9},{y - 3}", 4, scale) for x, y in ((150, 340), (174, 330), (156, 370), (180, 366), (172, 398), (196, 402), (210, 430), (236, 424), (252, 448), (280, 438), (310, 446), (340, 432), (370, 416), (396, 384), (414, 350), (430, 312), (436, 274), (440, 236), (440, 200), (434, 162))))
    f.shape("214,470! 230,506 270,526! 280,498 310,484!", fin, shade=(4, 5), inner=L("240,482 266,512", 4, dark(fin, .4)))
    f.shape(ribbon(neck, [22, 26, 24, 24, 20]), ivory, shade=(5, 6), inner="".join(S(oval(236 + 21 * i, min(n, key=lambda q: abs(q[0] - 236 - 21 * i))[1], 4), "#7A5A8A") for i in range(9)))
    f.shape("226,170 206,192 186,184 190,164 206,164", ivory, shade=(4, 5))
    # Body in a high-necked wrap.
    f.shape("164,186 208,194 226,226 218,272 216,318 176,334 128,318 130,270 122,226 134,196", top, shade=(9, 10), inner="".join(L(s, 5, light(top, .4)) for s in ("124,250 172,262 226,236", "126,276 172,290 224,264", "126,302 172,316 222,292")))
    f.shape("120,312! 172,326 224,308! 232,334! 206,330 196,352! 172,340 150,354! 142,334 112,338!", fin, shade=(4, 5))
    f.shape("150,160 190,162 196,202 172,212 146,202", skin, shade=(4, 6), rim=NO, inner="".join(L(s, 4, dark(skin, .5)) for s in ("156,176 168,180", "156,186 168,190")))
    f.shape("138,194 170,206 206,194 210,208 172,222 134,210", ivory, shade=(3, 4), line=4.5)
    # A nautilus for a hat, head thrown back in song.
    f.turn(-10, 176, 130)
    f.shape("204,72 186,14 128,-22 58,-14 10,34 6,102 44,156 104,172 156,150 172,110", shell, shade=(12, 13), inner="".join(S(q, "#C46A3E") for q in ("194,30! 170,4 150,-10! 150,14 164,32 172,56!", "134,-24! 112,-28 94,-24! 104,2 116,14 122,36!", "72,-22! 50,-12 36,0! 62,16 76,28 84,48!", "22,14! 8,34 0,56! 30,54 48,62 64,74!", "0,84! 4,108 14,130! 34,108 52,102 66,102!", "30,146! 48,162 74,172! 72,146 78,130 92,118!"))
            + L("166,104 164,58 130,32 88,38 66,72 78,110 110,122 136,104 134,76 112,64 94,78 102,96 116,94", 7, dark(shell, .62)))
    f.shape("180,66 222,80 234,116 242,134 232,146 230,164 206,182 172,182 142,160 132,120 144,84", skin, shade=(7, 8), rim=(3, 4), inner=S(oval(158, 92, 5, 4), light(skin, .6)) + S(oval(170, 84, 4, 3), light(skin, .6)) + S(oval(152, 106, 3, 3), light(skin, .6)))
    f.shape("206,140! 230,138! 226,162 210,162", "#5A2A6A", shade=NO, rim=NO, line=4.5, inner=S("206,156 220,152 230,160 214,168", "#FF9A9A"))
    f.ink("190,116 202,124 216,118", 5.5)
    f.ink("190,117 184,124", 4)
    f.ink("186,98 202,92 216,98", 5, dark(skin, .5))
    f.shape("190,46! 224,58 240,86! 236,98! 206,82 176,86 158,108! 150,84 164,58!", shell, shade=(5, 6), inner=L("184,72 204,64 226,78", 6, "#C46A3E"))
    f.shape("152,128! 128,104 92,102! 108,122 90,140! 112,146 108,166! 138,158 152,146!", fin, shade=(4, 5), line=4.5, inner=L("146,134 108,112", 4, dark(fin, .4)) + L("146,140 108,140", 4, dark(fin, .4)))
    f.turn()
    # Webbed hands on the strings.
    f.shape(limb("204,226 260,290 318,244", [34, 28, 20]), dark(skin, .2), shade=(4, 5), rim=NO)
    for s in ("314,250 334,238 346,226", "316,254 340,248 356,240", "312,258 334,260 350,258"):
        f.shape(limb(s, [13, 11, 7], end=True), dark(skin, .2), shade=(2, 3), rim=NO, line=4)
    f.shape(limb("148,226 186,322 272,322", [38, 32, 22]), skin, shade=(6, 7))
    f.shape("186,336! 214,342 236,338! 222,364 200,374!", fin, shade=(3, 4), line=4.5)
    for s in ("268,318 292,304 306,290", "270,324 296,316 314,306", "268,330 292,330 310,324"):
        f.shape(limb(s, [14, 12, 7], end=True), skin, shade=(2, 3), line=4)
    return f


def goblin_warlord():
    """Has conquered seven armies and stands on their helmets, or nobody would see him."""
    f = Figure()
    skin, iron, gold, red, steel, hide = "#7DB348", "#7C86A8", "#F2A93A", "#C8403E", "#D5DDF0", "#8A5E46"
    # The pile.
    for x, y, r, c, k in ((136, 448, 62, iron, -8), (376, 448, 62, "#B8763E", 9), (256, 430, 76, gold, 0)):
        f.turn(k, x, y)
        f.shape(f"{x - r},{y + 44}! {x - r},{y - 4} {x - r * .6:.0f},{y - r * .72:.0f} {x},{y - r * .9:.0f} {x + r * .6:.0f},{y - r * .72:.0f} {x + r},{y - 4} {x + r},{y + 44}!", c, shade=(8, 10), inner=S(f"{x - r * .62:.0f},{y + 6}! {x + r * .62:.0f},{y + 6}! {x + r * .5:.0f},{y + 24}! {x + 9},{y + 24}! {x + 9},{y + 50}! {x - 9},{y + 50}! {x - 9},{y + 24}! {x - r * .5:.0f},{y + 24}!", "#2A2440") + L(f"{x},{y - r} {x},{y + 2}", 7, dark(c, .45)))
        f.turn()
    f.shape("376,392! 366,356 392,330! 400,356 424,352! 412,384 392,396!", red, shade=(4, 5))
    # Banner for a cape.
    f.shape("214,226! 150,250 96,300 40,308! 62,334! 34,362! 84,366! 92,398! 140,372 200,370!", red, shade=(9, 11), inner="".join(L(s, 5, dark(red, .5)) for s in ("196,250 130,310 60,336", "204,290 150,340 96,378")) + S("112,310! 142,296! 150,326! 122,342!", gold) + L("108,306! 146,292! 154,328! 120,346! 108,306!", 4))
    # Legs.
    f.shape(limb("282,320 336,348 318,392", [54, 42, 32]), dark(skin, .3), rim=NO)
    f.shape(limb("232,322 206,358 222,378", [56, 44, 34]), skin, shade=(7, 8))
    for s in ("296,374! 334,374! 340,394 366,400 366,414! 292,414!", "198,356! 242,356! 246,374 278,380 278,396! 196,396!"):
        f.shape(s, hide, shade=(4, 5), inner=L(" ".join((s.split()[0], s.split()[1])), 14, "#F3E3C0"))
    # Far arm: that way.
    f.shape(limb("300,250 360,270 412,240", [44, 34, 26]), dark(skin, .22), shade=(5, 6), rim=NO)
    f.shape("350,250! 394,232! 402,262! 362,284!", iron, shade=(4, 5))
    f.shape("404,226 428,214 448,222 450,248 432,262 410,258", skin, shade=(4, 5), inner=L("432,240 448,240", 4.5) + L("428,252 444,252", 4.5))
    f.shape(limb("428,226 460,214 490,206", [18, 16, 10], end=True), skin, shade=(3, 4), line=4.5)
    # Mail and belt.
    f.shape("250,222 306,232 324,272 314,330 260,346 206,330 196,270 208,234", iron, shade=(9, 10), inner="".join(L(oval(x + (y // 18 % 2) * 9, y, 7, 6), 3.5, dark(iron, .45)) for y in range(244, 330, 18) for x in range(200, 330, 18)))
    f.shape("196,312! 258,328 322,310! 326,334! 258,352 194,336!", hide, shade=(4, 5))
    f.shape("240,318! 280,318! 284,352! 236,352!", gold, shade=(4, 5), inner=S(oval(251, 332, 5), INK) + S(oval(269, 332, 5), INK) + L("250,344 270,344", 4))
    # A cleaver built for someone else.
    f.shape(ribbon("128,340 142,250 154,150", [18, 17, 16]), hide, shade=(3, 4), inner="".join(L(s, 4, dark(hide, .5)) for s in ("120,320 144,314", "124,300 148,294", "126,280 150,274")))
    f.shape("132,166! 68,150! 34,60 56,-30! 98,-34 130,-50! 176,-30! 172,60! 182,168!", steel, shade=(8, 8), inner=S("60,140! 36,60 60,-30! 76,-26! 60,60 84,150!", "#FFFFFF") + L("130,-40! 140,-4! 166,0!", 5, "#6F7AA0") + S(oval(144, 16, 10), "#2A2440") + L("110,60! 122,80! 112,100!", 5, "#8C9ABF"))
    f.shape(limb("212,254 150,286 142,254", [50, 40, 30]), skin, shade=(7, 8))
    f.shape("128,262 118,240 130,222 156,220 168,236 164,262 146,270", skin, shade=(4, 5), inner="".join(L(s, 4.5) for s in ("122,238 144,240", "122,250 144,252")))
    f.shape("186,236! 200,210 240,206! 250,234! 226,266! 192,266!", iron, shade=(5, 6))
    f.shape("204,212! 196,180! 220,206!", steel, shade=(3, 4), line=4.5)
    # Head, mostly nose and shouting.
    f.shape("186,150! 128,120 82,132! 114,150 112,172! 150,176 192,182!", skin, shade=(5, 6), inner=S("176,156 130,132 104,138 132,152 134,166 178,172", "#D88A6A"))
    f.shape("344,140! 396,102 446,104! 420,126 428,148! 384,162 346,170!", dark(skin, .2), shade=(5, 6), rim=NO)
    f.shape("264,84 330,100 354,150 348,208 306,240 250,244 204,222 184,170 200,112", skin, shade=(10, 11))
    f.shape("250,196! 296,194 344,176! 344,214 308,240 266,230", "#7A1F3E", shade=NO, rim=NO, inner=S("270,222 304,206 336,214 300,242", "#FF7A8A"))
    for s in ("262,196! 280,194! 273,214!", "300,193! 316,188! 310,206!", "286,238! 292,218! 302,236!"):
        f.shape(s, "#FFF6DC", shade=NO, rim=NO, line=4)
    f.eye(328, 146, 18, 20, "#FF9A2E", "round", (5, 2), lid=(-1.4, -1.4), lid_col=skin)
    f.shape("298,166 326,160 380,172 398,192 378,202 340,196 306,188", mix(skin, "#E88A5A", .25), shade=(6, 7), inner=S(oval(360, 174, 6), "#C9DC7A") + S(oval(377, 193, 6, 4), INK))
    f.eye(270, 150, 24, 23, "#FF9A2E", "round", (7, 2), lid=(-1.4, -1.4), lid_col=skin)
    # The helmet that came with the job.
    f.shape("210,64! 152,52 124,4! 124,-32! 160,8 226,14!", "#F3E3C0", shade=(5, 7), inner=L("150,16 138,34", 4.5, "#B89A6A") + L("174,28 166,48", 4.5, "#B89A6A"))
    f.shape("328,44! 384,24 402,-32! 430,14 408,66 346,92!", "#F3E3C0", shade=(5, 7), inner=L("396,24 414,36", 4.5, "#B89A6A") + L("374,42 388,62", 4.5, "#B89A6A"))
    f.shape("176,150! 178,80 214,24 270,4 326,24 356,76 362,132! 352,118! 300,122! 236,130 232,156!", iron, shade=(10, 11), inner=L("270,0 276,130", 10, gold) + "".join(S(oval(x, y, 5), light(iron, .5)) for x, y in ((196, 132), (216, 128), (324, 116), (346, 112))) + L("176,112 260,98 360,96", 7, dark(iron, .4)))
    f.ink("240,130! 292,142!", 8)
    f.ink("350,126! 308,142!", 8)
    return f


def march_hare():
    """Hares box in March. This one paints the gloves first."""
    f = Figure()
    fur, belly, pink, gold, blue, mint = "#D9B6DA", "#FFF0F6", "#FF6FA8", "#FFD24A", "#5AA8F0", "#7FE0B8"
    far = dark(fur, .28)
    # Ears streaming back.
    f.shape("300,78 356,10 426,-34 478,-30 462,18 402,72 330,112", far, rim=NO, shade=(6, 7))
    # Back leg, dancing.
    f.shape(limb("316,352 384,372 392,412 412,462", [90, 60, 36, 26]), far, rim=NO)
    f.shape("394,444 420,440 436,462 420,486 338,490 330,476 370,466", far, shade=(4, 5), rim=NO, inner=L("350,472 346,488", 4.5))
    f.shape("290,322! 350,312! 420,362! 424,392! 372,412! 316,392!", dark(pink, .3), rim=NO)
    # Rear guard arm.
    f.shape(limb("312,216 372,276 422,250", [50, 42, 36]), far, rim=NO)
    f.turn(24, 215, 318, 222, -112)
    f.shape("276,318! 258,280 220,268 178,284 154,320 164,354 200,368 246,356!", mint, shade=(8, 9), inner="".join(S(oval(x, y, a), "#FFFFFF" if a > 7 else pink) for x, y, a in ((186, 310, 9), (212, 290, 7), (224, 324, 10), (194, 342, 7), (244, 300, 8), (246, 340, 6))))
    f.shape("236,300 210,294 190,308 194,326 220,328 240,320", mint, shade=(3, 4), line=4.5)
    f.turn()
    f.shape("384,240! 400,226! 432,262! 414,280!", "#FFFFFF", shade=(3, 4), line=4.5)
    f.shape(oval(372, 316, 24), belly, shade=(5, 6))
    f.shape("276,176 328,198 352,266 352,344 310,376 254,364 236,310 246,236", fur, shade=(11, 13), inner=S("252,190 290,220 296,300 270,370 230,360 230,250", belly))
    f.shape(limb("262,362 200,376 196,420 162,470", [80, 56, 34, 26]), fur, shade=(8, 9))
    f.shape("234,300! 288,316 356,296! 364,340 340,390 290,408 232,412! 224,430! 178,404! 188,350 214,330!", pink, shade=(8, 9), inner=S("228,296! 288,312 362,292! 362,316! 290,336 224,322!", gold) + L("176,400! 226,428!", 12, "#FFFFFF"))
    f.shape("180,452 184,476 170,490 70,492 62,476 84,464 130,464 152,446", fur, shade=(4, 5), inner=L("82,474 78,490", 4.5) + L("104,472 102,490", 4.5))
    # Head: all teeth and sleepless March.
    f.shape("196,70 190,10 206,-38 170,-54! 236,-58 272,-36 278,20 262,70", fur, shade=(8, 9), inner=S("214,56 208,10 224,-30 246,-36 258,-10 254,50", pink))
    f.shape("266,60 312,102 316,156 280,196 226,206 174,190 142,160 140,132 170,112 196,72 226,52", fur, shade=(10, 11), inner=S("130,130 190,146 230,160 270,190 220,220 130,190", belly))
    f.shape("136,124 152,114 164,124 156,138 142,138", pink, shade=(2, 3), line=4.5)
    f.shape("152,152! 184,170 226,162 250,142! 246,184 206,198 166,184", "#7A1F4E", shade=NO, rim=NO, line=4.5, inner=S("180,190 206,176 236,180 214,204", "#FF8AA6"))
    f.shape("158,154! 186,166! 182,190! 170,188! 168,184! 156,180!", "#FFFFFF", shade=(2, 2), rim=NO, line=4, inner=L("172,160 170,186", 3.5))
    f.ink("252,136 262,144 260,152", 4.5)
    f.shape(oval(188, 112, 17, 19), "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(182, 114, 5), INK))
    f.shape(oval(234, 104, 28, 30), "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(222, 108, 8), INK) + L("258,96 246,100", 3, pink) + L("258,112 246,110", 3, pink) + L("240,130 238,120", 3, pink))
    f.ink("170,88 184,80 200,86", 6, dark(fur, .5))
    f.ink("214,66 236,58 258,68", 6, dark(fur, .5))
    f.turn(-28, 284, 146)
    f.shape("262,138! 306,138! 306,156! 262,156!", "#FFE3B8", shade=(2, 3), line=4, inner=S("277,136! 291,136! 291,158! 277,158!", "#F0B98A"))
    f.turn()
    for s in ("148,142 100,140 70,152", "150,150 108,160 86,178"):
        f.ink(s, 3)
    # Gloves: one speckled, one striped, both hard-boiled.
    f.shape(limb("276,214 214,254 122,238", [48, 36, 28]), fur, shade=(6, 7))
    f.shape("124,212! 146,214! 144,268! 120,264!", "#FFFFFF", shade=(3, 4), line=4.5)
    f.shape("128,206! 100,176 44,168 -8,190 -32,232 -14,272 34,296 92,294 126,270!", blue, shade=(9, 10), inner=S("-40,200! 200,190! 200,206! -40,220!", "#FFFFFF") + S("-40,260! 200,262! 200,280! -40,276!", "#FFFFFF") + L("-30,248! -12,226! 8,248! 28,226! 48,248! 68,226! 88,248! 108,226! 128,248!", 10, gold))
    f.shape("96,212 70,204 50,216 54,236 80,240 104,232", blue, shade=(3, 4), line=4.5)
    return nudge(f, 10, 24)


def dawn_lark():
    """First one up, and by five past five so is everybody else."""
    f = Figure()
    coat, cream, cap, gold, teal, brown = "#F0994A", "#FFF0C4", "#7E6BD8", "#FFD24A", "#3FA8A8", "#A85A34"
    # Alarm clock, retired.
    f.shape("170,450! 186,484! 152,494! 146,466!", brown, shade=(3, 4), line=4.5)
    f.shape("306,450! 290,484! 324,494! 330,466!", brown, shade=(3, 4), line=4.5)
    f.shape(ribbon("176,312 238,274 300,312", [11, 11, 11]), gold, shade=(2, 3), line=4.5)
    for w in pair("124,344 128,300 164,284 200,304! 140,362!", 238):
        f.shape(w, gold, shade=(5, 6))
    f.shape(oval(238, 398, 92), teal, shade=(10, 11))
    f.shape(oval(238, 398, 70), cream, shade=NO, rim=NO, inner="".join(L(f"{238 + 60 * math.sin(math.tau * i / 12):.0f},{398 - 60 * math.cos(math.tau * i / 12):.0f} {238 + 50 * math.sin(math.tau * i / 12):.0f},{398 - 50 * math.cos(math.tau * i / 12):.0f}", 5, brown) for i in range(12)) + L("238,398! 262,438!", 8, brown) + L("238,398! 262,356!", 6, brown) + S(oval(238, 398, 8), "#E0504A"))
    # Tail and body, leaning into the high note.
    f.shape("140,214! 80,250 18,262! 34,280! 14,300! 50,304! 60,322! 126,304 184,270!", brown, shade=(6, 7), inner=L("60,276 140,250", 4.5, dark(brown, .5)) + L("66,298 150,272", 4.5, dark(brown, .5)))
    for x in (222, 258):
        f.shape(ribbon(f"{x},270 {x - 4},300", [13, 11]), gold, shade=(2, 2), rim=NO, line=4.5)
        f.shape(f"{x - 22},314! {x - 14},300 {x},296 {x + 16},300 {x + 26},314! {x + 10},308! {x + 2},318! {x - 8},308!", gold, shade=(2, 3), line=4.5)
    f.shape("188,96 246,74 304,86 326,124 326,186 304,250 246,290 176,282 130,240 134,178 158,130", coat, shade=(12, 14), inner=S("330,120 280,150 240,210 220,300 330,300", cream) + "".join(L(s, 6, brown) for s in ("284,170 280,184", "306,182 302,196", "266,206 262,220", "290,214 284,228", "252,240 248,254", "274,248 268,260")))
    f.shape("150,166 208,164 240,196 226,236 172,262 104,278! 116,256! 84,250! 112,228! 100,212! 128,200", brown, shade=(8, 9), inner="".join(L(s, 5, coat) for s in ("142,214 206,208", "144,234 200,228", "140,252 180,246")))
    # Beak wide open, eyes screwed shut.
    f.shape("288,82! 330,40 382,-6! 372,42 346,84! 380,86 424,106! 380,126 318,134! 296,112", gold, shade=(5, 6))
    f.shape("302,92! 332,62 362,28! 356,56 338,88! 366,96 392,104! 356,112 318,116!", "#B8304A", shade=NO, rim=NO, line=4.5, inner=S("316,110 336,92 368,98 372,110 330,120", "#FF8A9A"))
    f.ink("240,104! 262,110! 244,124!", 7)
    f.flat(oval(268, 138, 14, 9), "#FF7A6A", .85)
    # Nightcap.
    f.shape("180,112! 184,64 220,26 276,26 306,62! 250,64 210,86", cap, shade=(6, 8), inner=L("196,50 262,22", 10, light(cap, .5)))
    f.shape("194,60 218,24 254,14 210,2 156,18 118,66 100,120! 124,124! 146,86 176,68!", cap, shade=(6, 7), inner=L("140,30 164,60", 10, light(cap, .5)) + L("104,80 138,94", 10, light(cap, .5)))
    f.shape(oval(110, 134, 21), cream, shade=(4, 5))
    f.shape(ribbon("180,112 230,76 306,64", [22, 24, 22]), cream, shade=(3, 4))
    return f


def phoenix_chick():
    """Hatched this morning. Hiccuped. That was the curtains."""
    f = Figure()
    down, belly, gold, shell, speck, hot = "#F0683A", "#FFC36A", "#FFD23A", "#FFF3DC", "#D99A6A", "#FF8A2A"
    # Tail sparks out of a hole at the back.
    f.shape("356,372! 430,366 462,316! 474,346! 506,322! 498,372! 526,380! 484,420 400,424!", hot, shade=(6, 7), inner=S("380,396! 440,386 470,360! 480,392 430,410", gold))
    for x, k in ((206, -1), (296, 1)):
        f.shape(ribbon(f"{x},440 {x},470", [16, 14]), gold, shade=(2, 3), line=4.5)
        f.shape(f"{x - 36},490! {x - 22},470 {x},462 {x + 22},470 {x + 36},490! {x + 14},484! {x},498! {x - 14},484!", gold, shade=(3, 4))
    f.shape("250,132 332,152 384,226 392,310 340,380 250,396 160,380 112,310 118,226 168,152", down, shade=(14, 16), inner=S("250,250 320,270 330,350 250,390 170,350 180,270", belly))
    f.shape("150,246! 96,214 60,160! 50,190! 24,176! 34,212! 4,216! 28,242! 10,262! 60,290 132,310!", down, shade=(7, 8), inner=S("40,222! 80,250 130,280! 90,280 50,262!", gold))
    f.shape("352,246! 406,226 448,182! 454,212! 482,204! 468,238! 496,248! 468,266! 480,288! 430,306 372,312!", down, shade=(7, 8), inner=S("462,246! 420,268 376,290! 416,292 456,276!", gold))
    # Bottom half of the egg, worn as shorts.
    f.shape("100,320! 132,296! 160,330! 196,300! 230,334! 262,302! 298,336! 330,300! 362,330! 400,304! 398,380 354,436 296,458 206,458 146,436 104,380", shell, shade=(14, 15), inner="".join(S(oval(x, y, a, b), speck, .8) for x, y, a, b in ((140, 362, 9, 7), (180, 402, 12, 9), (228, 372, 7, 6), (270, 420, 10, 8), (318, 370, 11, 9), (354, 400, 7, 8), (222, 432, 6, 5))) + L("196,300! 206,340! 190,358!", 4, speck) + L("330,300! 322,334! 336,350!", 4, speck))
    # Face: cheeks full, extremely surprised.
    f.shape(oval(196, 216, 30, 34), "#FFFFFF", shade=NO, rim=NO, line=6, inner=S(oval(204, 220, 20, 24), "#5A2438") + S(oval(196, 208, 9), "#FFFFFF") + S(oval(212, 232, 5), "#FFFFFF"))
    f.shape(oval(296, 216, 30, 34), "#FFFFFF", shade=NO, rim=NO, line=6, inner=S(oval(290, 220, 20, 24), "#5A2438") + S(oval(282, 208, 9), "#FFFFFF") + S(oval(298, 232, 5), "#FFFFFF"))
    f.ink("164,172 184,160 206,168", 6, dark(down, .5))
    f.ink("286,168 308,160 328,172", 6, dark(down, .5))
    f.flat(oval(158, 262, 18, 11), "#FF9A8A")
    f.flat(oval(334, 262, 18, 11), "#FF9A8A")
    f.shape("222,238! 246,226 270,238! 272,264 246,276 220,264", gold, shade=(4, 5), inner=S(oval(246, 252, 14, 11), "#8A1F2E"))
    f.shape("232,258! 262,258! 280,296 314,336! 284,334 284,374! 258,350 238,390! 220,350 190,366! 200,336 172,330! 212,298", hot, shade=(5, 6), line=4.5, inner=S("236,258! 260,258! 270,300 282,330! 262,326 254,352! 236,330 212,342! 222,300", "#FFE27A") + S("240,258! 256,258! 260,290 248,312 234,290", "#FFFFFF"))
    # Lid of the egg, tuft burning straight through it.
    f.shape("228,60! 206,20 216,-26! 230,0! 246,-62! 268,-20! 286,-36! 296,14 276,60!", hot, shade=(6, 7), inner=S("236,60! 226,20! 240,30! 250,-20! 262,14! 276,4! 270,60!", gold))
    f.shape("150,160! 152,100 196,52 252,40 310,52 346,98 352,150! 326,132! 306,162! 278,134! 250,160! 224,136! 198,164! 176,140!", shell, shade=(10, 12), inner="".join(S(oval(x, y, a, b), speck, .8) for x, y, a, b in ((184, 104, 9, 8), (300, 84, 11, 9), (326, 118, 6, 6), (218, 116, 6, 5), (268, 112, 7, 6))) + S("222,66! 236,48! 252,62! 268,46! 284,66! 268,76 236,76", "#8A4A3A") + L("284,66! 296,86!", 4, speck))
    return nudge(f, 0, 24)


def ashen_phoenix():
    """Nine hundred lives, one coat, and the moths have been at it. The urn is for later."""
    f = Figure()
    ash, pale, hot, gold, clay, bone = "#8C7F9E", "#C2B6CC", "#FF7A2A", "#FFC94A", "#3F7F96", "#EBD6B4"

    def cinder(s, w=9):
        """A crack with the fire still in it."""
        return L(s, w, "#7A2A3E") + L(s, w * .62, hot) + L(s, w * .25, gold)
    # Tail plumes, singed at the ends, all the way to the floor.
    for path, w, e in (("340,330 420,350 476,430 470,520", 26, (470, 520)), ("330,340 392,380 424,460 408,536", 30, (408, 536)), ("350,310 452,310 524,372 536,460", 24, (536, 460))):
        x, y = e
        f.shape(ribbon(path, [w, w - 4, w - 6, 12]), ash, shade=(5, 6), inner=L(path, 4, dark(ash, .5)))
        f.shape(f"{x - 6},{y - 44}! {x + 24},{y - 26} {x + 22},{y + 10}! {x + 10},{y + 2}! {x + 2},{y + 34}! {x - 8},{y + 6}! {x - 24},{y + 18}! {x - 26},{y - 20}", pale, shade=(4, 5), inner=S(f"{x - 30},{y - 4}! {x - 12},{y - 14}! {x},{y}! {x + 12},{y - 16}! {x + 28},{y - 8}! {x + 20},{y + 40}! {x - 20},{y + 40}!", hot) + S(f"{x - 20},{y + 8}! {x},{y + 12}! {x + 18},{y + 4}! {x + 10},{y + 40}! {x - 10},{y + 40}!", gold) + S(oval(x - 1, y - 22, 7, 9), clay))
    # The urn, tally up to date.
    for w in pair("148,436 102,424 86,460 114,490 152,486! 148,470! 122,466 112,450 124,440 146,452!", 246):
        f.shape(w, gold, shade=(4, 5))
    f.shape("134,424! 358,424! 362,464 328,512 290,530! 202,530! 164,512 130,464", clay, shade=(14, 15), inner="".join(L(f"{x + d},450 {x + d - 1},480", 5, bone) for x in (176, 226, 276) for d in (0, 10, 20, 30)) + "".join(L(f"{x - 6},476 {x + 36},454", 5, bone) for x in (176, 226, 276)) + L("130,500 246,512 362,500", 7, gold))
    f.shape("118,404! 374,404! 382,432! 110,432!", gold, shade=(4, 7))
    f.shape("180,520! 312,520! 326,546! 166,546!", gold, shade=(4, 6))
    # Thin old legs, thin old chest.
    for x in (214, 268):
        f.shape(ribbon(f"{x + 6},350 {x},404", [20, 15]), bone, shade=(3, 4))
        for a in (-24, 0, 24):
            f.shape(limb(f"{x},400 {x + a * .7:.0f},408 {x + a},430", [15, 14, 5]), bone, shade=(2, 3), line=4.5)
    f.shape("240,196 306,186 366,240 386,312 350,366 282,386 214,372 180,320 186,250", ash, shade=(13, 14), inner="".join(L(f"{x - 11},{y} {x},{y + 11} {x + 11},{y}", 5, pale) for x, y in ((206, 268), (200, 296), (226, 288), (210, 324), (236, 316), (228, 346))) + cinder("190,262! 206,284! 196,308! 214,336! 208,360!"))
    f.shape(limb("264,264 204,224 184,156 214,88", [110, 78, 54, 50]), ash, shade=(9, 10), inner="".join(L(f"{x - 9},{y} {x},{y + 9} {x + 9},{y}", 5, pale) for x, y in ((186, 148), (182, 176), (206, 186), (196, 208), (220, 216))) + cinder("232,190! 216,206! 232,226! 226,250!"))
    # Moth-eaten wing, worn like an overcoat.
    f.shape("256,206 318,186 374,224 412,292 440,372 446,436! 420,416! 414,446! 392,414! 380,440! 362,404! 344,424! 334,384! 310,394! 306,358! 282,356! 270,306 246,256", pale, shade=(11, 13),
            inner="".join(L(s, 5, dark(pale, .45)) for s in ("300,250 372,330 426,424", "290,274 352,344 398,424", "284,300 326,350 356,412", "324,236 392,310 432,396", "270,232 296,226 322,240 344,226 368,244", "264,262 290,256 314,270"))
            + cinder("336,200! 346,232! 366,250! 366,282! 388,306!") + cinder("300,316! 318,330! 318,356!"))
    for s in ("336,296 352,290 360,304 350,318 336,314", "404,350 416,350 418,366 406,370", "292,250 304,248 306,260 294,264"):
        f.shape(s, "#3A3050", shade=NO, rim=NO, line=4)
    f.shape("262,276! 296,270! 302,302! 268,308!", "#C8606A", shade=(3, 4), line=4, inner="".join(L(s, 4, bone) for s in ("270,282 270,302", "282,278 284,302", "294,276 296,298")))
    # Head: beautiful once, and still knows it.
    for path, w in (("238,56 296,26 350,46 368,96", 17), ("234,44 278,-6 340,-14 390,20", 17)):
        x, y = (float(v) for v in path.split()[-1].split(","))
        f.shape(ribbon(path, [w, w - 3, w - 5, 8]), pale, shade=(3, 4), line=4.5)
        f.shape(oval(x, y, 15, 18), ash, shade=(4, 5), line=4.5, inner=S(oval(x, y + 3, 7, 9), hot))
    f.shape("222,48! 214,8 236,-26! 244,-6! 262,-52! 278,-20 268,10! 284,4! 272,34 246,58!", hot, shade=(6, 7), inner=S("230,48! 230,16! 242,18! 258,-20! 262,8! 254,30! 266,26! 246,52!", gold))
    f.shape("206,38 246,42 264,74 254,110 220,126 184,116 166,88 174,56", ash, shade=(8, 9))
    f.shape("176,58! 142,62 104,86 84,126! 114,112 150,112 186,112! 196,86", bone, shade=(6, 7), inner=L("110,102 150,94 184,96", 5, dark(bone, .5)) + S(oval(150, 80, 6, 3.5), INK))
    f.shape("196,68! 230,72 240,86! 220,96 202,90", "#FFF1C8", shade=NO, rim=NO, line=5, inner=S(oval(213, 84, 7, 8), hot) + S(oval(212, 84, 3.5, 5), INK))
    f.shape("186,66! 206,50 238,56 262,40! 258,64 270,74! 244,80 216,72!", pale, shade=(3, 4), line=4.5)
    f.ink("206,104 222,106 236,98", 4, dark(ash, .5))
    return nudge(f, 4, 16, .95)


def dice_imp():
    """Cheats at dice. It is not hard when you are one."""
    f = Figure()
    red, side, top, pip, plum, ivory = "#D83A56", "#A82A5A", "#F0647A", "#FFE27A", "#5A3E9A", "#FFF3DC"

    def die(x, y, r, tilt, n):
        """A little ivory die showing n."""
        f.turn(tilt, x, y)
        f.shape(f"{x - r},{y - r}! {x + r},{y - r}! {x + r},{y + r}! {x - r},{y + r}!", ivory, shade=(4, 5), line=4.5)
        spots = {1: ((0, 0),), 3: ((-.5, -.5), (0, 0), (.5, .5)), 6: ((-.5, -.55), (-.5, 0), (-.5, .55), (.5, -.55), (.5, 0), (.5, .55))}[n]
        for a, b in spots:
            f.flat(oval(x + a * r, y + b * r, r * .19), red)
        f.turn()
    # Tail, with the loaded one on the end.
    f.shape(ribbon("292,366 376,402 440,360 452,290", [20, 17, 14, 11]), red, shade=(3, 4))
    f.shape("452,304! 422,280 428,246 452,218! 476,246 482,280!", plum, shade=(5, 6))
    # Kicked-up leg, hopping leg.
    f.shape(limb("286,352 352,428 412,420", [48, 34, 24]), side, rim=NO)
    f.shape("398,406! 422,392 452,374! 456,404 442,436! 412,438!", plum, shade=(4, 5))
    f.shape(limb("240,360 190,404 226,460", [50, 36, 24]), red, shade=(6, 7))
    f.shape("208,450! 240,450! 246,470 254,494! 196,494! 160,500! 172,474", plum, shade=(4, 5))
    # Body.
    f.shape(limb("302,284 372,290 398,232", [36, 28, 22]), side, rim=NO)
    f.shape("236,262 300,262 318,310 306,360 266,378 228,362 218,310", red, shade=(9, 10), inner=S("250,270 284,270 290,350 246,350", top))
    f.shape("232,264! 214,300 214,350 226,376! 254,360! 256,310 250,270!", plum, shade=(5, 6), inner=L("246,274 248,310 246,356", 4, pip))
    f.shape("300,264! 322,300 324,346 316,374! 288,360! 286,310 288,270!", plum, shade=(5, 6), inner=L("292,274 292,310 294,356", 4, pip))
    # Head: a die, corner on, grinning on the four.
    f.shape("116,92! 84,50 92,-14! 122,30 178,62!", plum, shade=(5, 6))
    f.shape("350,62! 396,22 402,-42! 436,14 402,74!", plum, shade=(5, 6))
    f.shape("110,82! 246,22! 406,58! 280,126!", top, shade=NO, rim=(3, 4), inner="".join(S(oval(x, y, 17, 9), pip) for x, y in ((180, 78), (264, 74), (344, 66), (250, 46), (272, 102))))
    f.shape("280,126! 406,58! 394,196! 278,278!", side, shade=(6, 8), rim=NO, inner="".join(S(oval(x, y, 11, 16), pip) for x, y in ((306, 226), (338, 164), (370, 104))))
    f.shape("110,82! 280,126! 278,278! 124,228!", red, shade=(8, 9), rim=(4, 5))
    for x, y in ((162, 138), (228, 154)):
        f.shape(oval(x, y, 23, 25), pip, shade=NO, rim=NO, inner=S(oval(x + 5, y + 3, 5, 14), INK) + S(oval(x - 3, y - 8, 4), "#FFFFFF"))
    f.ink("130,100! 188,130!", 10)
    f.ink("208,136! 256,136!", 10)
    f.shape("134,186! 162,202 218,216 258,206! 250,248 214,256 162,238", "#5A1230", shade=NO, rim=NO, inner=S("130,180! 164,198 218,212 262,200! 258,220! 216,228 160,214!", "#FFFFFF") + "".join(L(s, 4) for s in ("162,196 160,220", "188,204 186,226", "214,210 212,230", "236,210 236,226")))
    # Throwing hand and catching hand.
    f.shape(limb("226,284 144,320 92,276", [38, 28, 22]), red, shade=(5, 6))
    f.shape("70,262! 110,252! 116,276! 82,290!", ivory, shade=(3, 4), line=4.5)
    f.shape("84,268 60,262 48,242 56,226 70,240 80,220 92,236 106,226 112,246 104,264", red, shade=(4, 5))
    f.shape("382,238! 420,238! 418,214! 384,212!", ivory, shade=(3, 4), line=4.5)
    f.shape("384,220 376,196 388,180 398,192 410,172 420,190 434,182 432,206 420,222", red, shade=(4, 5))
    die(34, 172, 25, -18, 6)
    die(80, 110, 20, 24, 3)
    die(432, 146, 22, 16, 1)
    return f


def will_o_the_wisp():
    """Knows a short cut. Everybody who took it is still taking it."""
    f = Figure()
    blue, cyan, white, wood, moss = "#4A54DC", "#7FF0FF", "#F0FFFF", "#A8744A", "#4F9A6A"
    f.glow(290, 260, 230, "#4A7AFF", .4)
    # The body is a flame leaning round the post.
    f.shape("300,464 220,440 180,370 190,300 226,240 232,170 206,110! 262,130 290,176! 304,110 280,40 296,-30! 356,20 384,100 380,160! 404,140 412,104! 452,170 462,270 450,370 396,444", blue, shade=(14, 16),
            inner=S("300,456 236,420 214,360 226,300 262,250 270,190! 300,230! 330,160 326,80! 362,140 366,210! 400,200! 424,280 414,360 370,430", "#5F9CFF") + S("302,450 254,420 240,370 254,320 290,280! 312,300! 340,250! 366,290 390,340 378,400 344,440", cyan))
    # Face: one wink, too many teeth.
    f.shape("262,300 282,284 304,296 304,326 284,340 264,326", white, shade=NO, rim=NO, line=6, inner=S(oval(278, 316, 9, 12), "#2A2A7A"))
    f.ink("336,318 356,302 380,314", 8)
    f.ink("256,272 280,260 302,268", 7)
    f.ink("336,280 358,268 382,280", 7)
    f.shape("262,352! 316,366 384,342! 376,392 324,410 278,392", "#2A2A7A", shade=NO, rim=NO, inner=S("256,346! 316,362 390,336! 386,360! 318,382 260,368!", white) + L("290,356 290,378", 4, "#2A2A7A") + L("318,360 318,384", 4, "#2A2A7A") + L("348,352 350,378", 4, "#2A2A7A"))
    # Signpost.
    f.shape("30,496 40,462! 62,476! 74,446! 92,470! 112,438! 128,468! 150,450! 158,476! 184,466! 196,496", moss, shade=(5, 6))
    f.shape("96,470! 100,150! 118,132! 136,150! 134,470!", wood, shade=(6, 7), inner=L("112,200 110,300", 4, dark(wood, .5)) + L("122,330 120,430", 4, dark(wood, .5)))
    f.shape("-6,226! 44,172! 210,180! 206,276! 40,282!", light(wood, .25), shade=(7, 8), inner=L("184,228 40,228", 12, "#C8405A") + L("76,200! 40,228! 76,256!", 12, "#C8405A"))
    for x, y in ((112, 190), (120, 266)):
        f.shape(oval(x, y, 5), "#C9D2E8", shade=NO, rim=NO, line=3.5)
    f.shape("20,500 40,476! 60,490! 76,470! 92,488! 116,466! 130,488! 150,472! 164,490! 190,480! 206,500 110,508", light(moss, .15), shade=(4, 5))
    # One hand on the sign, one finger crooked: come along.
    f.shape("232,346 206,330 180,300 184,262! 204,254! 212,282 232,300 256,316", blue, shade=(5, 6))
    for y in (194, 212, 230):
        f.shape(limb(f"216,{y + 4} 198,{y} 180,{y + 4}", [18, 17, 13], end=True), blue, shade=(3, 3), line=4.5)
    f.shape("188,268! 194,236 204,190 222,186 226,230 216,278!", blue, shade=(4, 5))
    f.shape("420,366 470,366 490,330 476,300! 500,300! 530,340 512,392 440,410", blue, shade=(6, 7))
    f.shape("474,316 460,290 470,264 498,260 518,278 516,306 496,322", blue, shade=(4, 5), inner=L("492,284 512,284", 4.5) + L("490,300 510,302", 4.5))
    f.shape(limb("474,274 446,252 454,226 472,230", [17, 16, 14, 11], end=True), blue, shade=(3, 4), line=4.5)
    return f


def lantern_wisp():
    """The light in the window, out for a walk. Always lifts its hat."""
    f = Figure()
    brass, glass, flame, core, ink2 = "#C08A42", "#BFE9E4", "#3FC9A8", "#FFE27A", "#1F4A4E"
    f.turn(-9, 256, 260)
    f.glow(250, 280, 240, "#7FFFD8", .4)
    # It has no legs, only a draught.
    f.shape("206,404 312,404 322,440 286,468 300,496 344,502 372,482! 366,520 322,544 268,532 240,498 246,470 204,446", flame, shade=(8, 9), inner=S("236,410 290,410 296,436 262,462 272,504 316,520 296,522 254,500 262,468 236,440", core))
    # Flame coming out where the lid was.
    f.shape("196,140! 168,96 190,44! 204,70! 214,16 252,-34! 256,18 282,40! 296,10! 324,60 318,100 304,140!", flame, shade=(8, 10), inner=S("212,146! 200,106! 220,96! 232,50 246,30! 254,66! 276,76! 292,64! 300,110 290,146!", core))
    # Wire guard and glass belly.
    f.ink("164,190 112,240 106,320 160,392", 17)
    f.ink("164,190 112,240 106,320 160,392", 7, brass)
    f.ink("348,190 400,240 406,320 352,392", 17)
    f.ink("348,190 400,240 406,320 352,392", 7, brass)
    f.shape("188,164 324,164 366,216 380,284 356,352 316,388 196,388 156,352 132,284 146,216", glass, shade=(12, 13),
            inner=S("256,150 316,186 344,250 342,320 306,374 206,374 170,320 168,250 196,186", flame) + S("256,160 296,200 316,262 312,326 286,366 226,366 200,326 196,262 216,200", core) + L("158,300 156,246 178,206", 11, "#FFFFFF", .85) + L("164,326 162,318", 11, "#FFFFFF", .85))
    # Its face is the wick.
    for x in (222, 290):
        f.flat(oval(x, 256, 12, 21), ink2)
        f.flat(oval(x - 3, 247, 4.5, 6), "#FFFFFF")
    f.ink("204,222 220,212 236,218", 6, ink2)
    f.ink("276,214 292,206 308,216", 6, ink2)
    f.shape("234,290! 256,296 280,290! 276,316 256,326 238,314", ink2, shade=NO, rim=NO, line=3, inner=S("240,320 256,306 276,318 256,332", "#FF8A6A"))
    f.flat(oval(198, 290, 13, 8), "#FF9A5A", .85)
    f.flat(oval(314, 290, 13, 8), "#FF9A5A", .85)
    for s in ("176,140! 336,140! 344,172! 168,172!", "184,376! 328,376! 352,414! 160,414!"):
        f.shape(s, brass, shade=(5, 7), inner=L("180,158 332,158", 5, dark(brass, .45)) + L("172,398 340,398", 5, dark(brass, .45)))
    # One hand with the lid, the other behind its back, as one was taught.
    f.shape(limb("366,248 442,226 440,132", [32, 28, 22]), flame, shade=(5, 6))
    f.shape("362,66! 384,18 430,-6! 446,-12 462,-6! 508,18 530,66!", brass, shade=(7, 8), inner=L("420,4 402,60", 5, dark(brass, .45)) + L("472,4 490,60", 5, dark(brass, .45)))
    f.ink("430,-10 426,-40 446,-54 466,-40 462,-10", 15)
    f.ink("430,-10 426,-40 446,-54 466,-40 462,-10", 6, brass)
    f.shape("352,62! 540,62! 548,84! 344,84!", brass, shade=(4, 5))
    f.shape("420,136 408,112 416,92 440,86 462,94 466,118 454,136", flame, shade=(4, 5), inner=L("430,90 430,108", 4.5) + L("446,90 446,108", 4.5))
    f.shape(limb("146,248 82,284 100,346 158,340", [32, 28, 24, 20], end=True), flame, shade=(5, 6))
    f.turn()
    return nudge(f, 8, 28, .97)


FIGURES = {
    "astral_moth": void_moth,
    "shadow_rat_king": rat_king,
    "rust_hound": rust_hound,
    "fire_salamander": fire_salamander,
    "swamp_troll": swamp_troll,
    "glad_minotaur": chained_minotaur,
    "venom_weaver": venom_weaver,
    "glacier_stalker": ice_fox,
    "wendigo": highland_wendigo,
    "manticore": desert_manticore,
    "cerberus": cerberus,
    "moonlit_stalker": moon_lynx,
    "quest_boss_cave_spider_matriarch": cave_matriarch,
    "quest_boss_tarantula": imperial_tarantula,
    "quest_boss_ant_worker_prime": worker_ant,
    "quest_boss_polyglot_trial": polyglot_sphinx,
    "quest_boss_memory_labyrinth": mind_palace_owl,
    "quest_boss_new_frontier": frontier_griffin,
    "quest_boss_cold_philosopher": philosopher_yeti,
    "quest_boss_titan_ape": titanic_ape,
    "quest_boss_stoic_challenge": stoic_gargoyle,
    "quest_boss_culinary_ritual": cauldron_ogre,
    "quest_boss_stringsinger": siren_of_strings,
    "quest_boss_goblin_warlord": goblin_warlord,
    "easter_hare_shadow": march_hare,
    "dawn_lark": dawn_lark,
    "phoenix_chick": phoenix_chick,
    "ashen_phoenix": ashen_phoenix,
    "dice_imp": dice_imp,
    "shadow_wisp": will_o_the_wisp,
    "lantern_wisp": lantern_wisp,
}
