"""Bosses, beasts and creatures: the Echo you win, before it calmed down."""
import math

from beasts import limb, nudge
from ink import INK, Figure, burst, dark, flip, light, oval, pair, ribbon, spine

S, L = Figure.fill, Figure.stroke
NO = (0, 0)


def scaled(f, k, x, y, dy=0):
    """Everything drawn from here on is k times its size around (x, y); f.turn() goes back."""
    f.tf = f'transform="translate({x * (1 - k):.1f} {y * (1 - k) + dy:.1f}) scale({k})"'


def cave_matriarch():
    """You trod on one of the three hundred. She felt it from the other end of the cave."""
    f = Figure()
    rock, leg, amber, scarf, baby = "#A8784E", "#8A5C3E", "#FFB040", "#3E9A8C", "#E9A85A"
    # The hill rises behind her.
    f.shape("60,300! 34,214 76,150! 66,92! 112,104 128,34! 164,62 190,-20! 226,28 262,-44! 292,20 330,-14! 346,54 396,30! 398,96 452,88! 436,150 480,214 452,300! 380,360 130,360", rock, shade=(16, 18),
            inner="".join(L(s, 6, dark(rock, .5)) for s in ("128,34! 142,96! 120,140!", "262,-44! 250,50! 274,100!", "396,30! 370,100! 392,150!", "76,150! 104,190!")) + "".join(S(s, amber) for s in ("180,90! 206,60! 226,100! 200,130!", "306,80! 330,50! 350,92! 324,124!", "100,220! 118,190! 138,224! 116,250!", "374,224! 396,190! 412,220! 394,250!")))

    def child(x, y, r, k):
        for q in (-1, 1):
            for a, b in ((1.5, -.2), (1.6, .4), (1.3, .9)):
                f.ink(f"{x + .6 * r * q:.0f},{y + .3 * r:.0f} {x + r * (a - .1) * q:.0f},{y + r * (b - .4):.0f} {x + r * a * q:.0f},{y + r * (b + .3):.0f}", 6)
        f.shape(oval(x, y, r, r * .92), baby, shade=(4, 5), line=4.5)
        for q in (-1, 1):
            f.shape(f"{x + .12 * r * q},{y - .05 * r}! {x + .75 * r * q},{y - .5 * r}! {x + .7 * r * q},{y + .1 * r}", "#FFF1C8", shade=NO, rim=NO, line=3.5, inner=S(oval(x + (.42 * q + .05 * k) * r, y - .1 * r, r * .13), INK))
        f.shape(f"{x - .5 * r},{y + .3 * r}! {x + .5 * r},{y + .3 * r}! {x},{y + .75 * r}", "#7A1F3E", shade=NO, rim=NO, line=3.5, inner=S(f"{x - .3 * r},{y + .28 * r}! {x - .05 * r},{y + .28 * r}! {x - .17 * r},{y + .55 * r}!", "#FFFFFF") + S(f"{x + .3 * r},{y + .28 * r}! {x + .05 * r},{y + .28 * r}! {x + .17 * r},{y + .55 * r}!", "#FFFFFF"))
    for a in ((112, 88, 25, 1), (192, -4, 23, 1), (328, 4, 25, -1), (414, 74, 23, -1), (262, -34, 20, 0)):
        child(*a)
    # Hind legs braced, front legs come down like pickaxes.
    for w in pair("170,340 90,330 70,410 86,486"):
        f.shape(ribbon(w, [44, 36, 28, 8]), dark(leg, .32), shade=(6, 7), rim=NO)
    for w in pair("176,310 96,250 20,250 -20,440"):
        fl = (lambda s: s) if w[0:3] == "176" else flip
        f.shape(ribbon(w, [48, 42, 34, 8]), dark(leg, .12), shade=(7, 8))
        f.shape(fl(oval(22, 262, 20)) if fl is not flip else oval(490, 262, 20), amber, shade=(5, 6))
    # Headscarf, ends flying.
    f.shape("352,236! 430,226 470,190! 474,236 506,254! 456,268 440,302! 400,276 354,278!", scarf, shade=(6, 7), inner="".join(S(oval(x, y, 7), "#FFF1D8") for x, y in ((400, 246), (440, 242), (430, 268))))
    f.shape("256,190 340,206 396,262 402,336 366,398 306,428 206,428 146,398 110,336 116,262 172,206", leg, shade=(15, 16))
    f.shape("112,300! 110,232 170,180 256,166 342,180 402,232 400,300! 372,248 320,226 256,238 192,226 140,248!", scarf, shade=(9, 10), inner="".join(S(oval(x, y, 9), "#FFF1D8") for x, y in ((146, 230), (186, 206), (226, 192), (270, 190), (312, 200), (350, 218), (380, 252), (206, 224), (300, 222), (128, 262))) + L("256,166! 246,190! 262,204! 254,238!", 5, dark(scarf, .5)))
    # All eight eyes.
    for x, y, a, b, tilt in ((206, 288, 36, 26, 1), (306, 288, 36, 26, -1), (152, 296, 17, 14, 1), (360, 296, 17, 14, -1), (232, 252, 11, 9, 1), (280, 252, 11, 9, -1), (146, 328, 10, 9, 1), (366, 328, 10, 9, -1)):
        f.shape(f"{x - a * tilt},{y - b}! {x + a * .5 * tilt},{y - b * .5} {x + a * tilt},{y + b * .5}! {x},{y + b} {x - a * .9 * tilt},{y + b * .4}", "#FFE08A", shade=NO, rim=NO, inner=S(oval(x + a * .1 * tilt, y + b * .1, b * .55), "#D8501E") + S(oval(x + a * .1 * tilt, y + b * .1, b * .22, b * .5), INK))
        if a > 12:
            f.ink(f"{x - a * 1.15 * tilt},{y - b * 1.1} {x + a * .5 * tilt},{y - b * .55} {x + a * 1.15 * tilt},{y + b * .5}", 9 if a > 20 else 6)
    # The mouth.
    f.shape("166,342! 206,356 256,348 306,356 346,342! 352,400 314,450 256,464 198,450 160,400", "#5A1430", shade=NO, rim=NO, inner=S("200,462 220,420 256,410 292,420 312,462", "#C83A5A"))
    for x, h in ((230, 28), (256, 24), (282, 28)):
        f.shape(f"{x - 12},349! {x + 12},349! {x},{349 + h}!", "#FFF1D8", shade=(2, 3), rim=NO, line=4)
    for x, h in ((216, 26), (296, 26), (256, 22)):
        f.shape(f"{x - 12},{459 - abs(x - 256) * .1}! {x + 12},{459 - abs(x - 256) * .1}! {x},{456 - h}!", "#FFF1D8", shade=(2, 3), rim=NO, line=4)
    for w in pair("160,336! 214,342! 220,384 196,424 172,446! 180,404 156,372"):
        f.shape(w, "#FFF1D8", shade=(6, 7), line=5, inner=L("172,352 188,392" if w[0:3] == "160" else flip("172,352 188,392"), 5, "#C9A97E"))
    for w in pair("150,366 86,360 76,440 116,500", 256):
        f.shape(limb(w, [44, 38, 30, 8]), leg, shade=(7, 8))
    for x in (86, 426):
        f.shape(oval(x, 386, 19), amber, shade=(5, 6))
    return f


def primordial_worker():
    """Somebody took a bite out of the delivery. She is coming through it to discuss the matter."""
    f = Figure()
    red, hat, icing, dough, claw = "#CE4A32", "#FFC83A", "#FF8FC4", "#E8B06A", "#8E463C"
    cx, cy = 256, 236
    for w in pair("176,330 110,430 60,496"):
        f.shape(ribbon(w, [38, 32, 26]), dark(red, .4), shade=(5, 6), rim=NO)
    for w in pair("78,462! 90,486 78,508 40,528! 42,506! 14,504! 36,480 56,466"):
        f.shape(w, dark(claw, .3), shade=(4, 5), rim=NO)
    # The doughnut, on edge, with the bite.
    outer = "256,-12 350,6! 356,34 384,34! 386,64 418,62! 420,92 456,98! 492,166 500,236 482,330 426,412 344,464 256,480 168,464 86,412 30,330 12,236 30,142 86,60 168,8"
    f.shape(outer, dough, shade=(14, 16), inner=S("330,-10! 350,6! 356,34 384,34! 386,64 418,62! 420,92 456,98! 470,120! 430,126! 400,100! 372,96! 366,64! 334,56!", light(dough, .45)))
    ice = [(cx + r * math.cos(t), cy + r * math.sin(t)) for t, r in ((math.radians(-52 + 12 * i), 224 if i % 2 else 200) for i in range(2, 29))]
    f.shape(" ".join(f"{x:.0f},{y:.0f}" for x, y in ice) + " 334,30! 344,68! 372,72! 376,104! 408,106! 414,132!", icing, shade=(10, 12), line=4.5,
            inner="".join(L(f"{cx + r * math.cos(t) - 9 * math.cos(t * 5):.0f},{cy + r * math.sin(t) - 9 * math.sin(t * 5):.0f} {cx + r * math.cos(t) + 9 * math.cos(t * 5):.0f},{cy + r * math.sin(t) + 9 * math.sin(t * 5):.0f}", 9, c)
                          for t, r, c in ((math.radians(-18 + 16.5 * i), 150 + 34 * (i * 7 % 3) / 2, ("#FFFFFF", "#7FE8FF", "#FFE27A")[i % 3]) for i in range(19))))
    f.shape(oval(cx, cy + 8, 128, 124), dark(dough, .55), shade=NO, rim=NO, inner=S(oval(cx + 6, cy + 18, 118, 112), "#2E1F3A"))
    # Antennae whipped back over the rim.
    for w in pair("226,130 206,50 150,36 110,-20"):
        f.shape(ribbon(w, [15, 13, 12, 9]), red, shade=(3, 4), line=4.5)
    # Head through the hole.
    scaled(f, .84, 256, 256)
    f.shape("256,130 332,146 376,204 378,282 340,342 256,366 172,342 134,282 136,204 180,146", red, shade=(15, 16), inner=S("256,300 300,310 310,350 256,366 202,350 212,310", dark(red, .25)))
    for x, k in ((194, 1), (318, -1)):
        f.shape(f"{x - 46 * k},{206}! {x + 10 * k},{226} {x + 46 * k},{258}! {x + 22 * k},{292} {x - 22 * k},{288} {x - 48 * k},{250}", "#FFF3DC", shade=NO, rim=NO, line=6, inner=S(oval(x + 2 * k, 258, 23, 25), "#FF8A2A") + S(oval(x + 4 * k, 260, 11, 14), INK) + S(oval(x - 5, 250, 5), "#FFFFFF"))
        f.ink(f"{x - 54 * k},{200}! {x + 12 * k},{222} {x + 52 * k},{258}", 13)
    # Mandibles like an excavator.
    f.shape("206,306! 256,322 306,306! 318,346 296,392 256,402 216,392 194,346", "#5A1430", shade=NO, rim=NO, inner=S("220,392 256,366 292,392 256,412", "#E8556A"))
    for w in pair("204,300! 150,296 100,334 90,398 116,454 168,482 232,476! 226,456! 206,456! 208,436! 184,434! 188,412! 168,402! 178,378! 166,364 186,340 222,336!"):
        f.shape(w, claw, shade=(9, 10), inner=L("188,316 136,328 116,374 124,420 150,454" if w[0:3] == "204" else flip("188,316 136,328 116,374 124,420 150,454"), 7, light(claw, .3)))
    # Hard hat, dented, lamp on.
    f.shape("112,218! 128,142 178,88 256,72 334,88 384,142 400,218! 340,188 256,178 172,188!", hat, shade=(11, 12), inner=L("256,72 256,180", 13, dark(hat, .3)) + L("192,84 176,184", 7, dark(hat, .35)) + L("320,84 336,184", 7, dark(hat, .35)) + L("138,152! 156,166! 150,184!", 5, dark(hat, .55)) + L("156,166! 174,160!", 5, dark(hat, .55)))
    f.shape("104,216! 172,182 256,172 340,182 408,216! 404,236! 336,208 256,198 176,208 108,236!", dark(hat, .12), shade=(3, 6))
    f.glow(256, 126, 120, "#FFFBD0", .75)
    f.shape(oval(256, 126, 36), "#9AA4C0", shade=(5, 6))
    f.shape(oval(256, 126, 24), "#FFFBD8", shade=NO, rim=NO)
    f.turn()
    # Feet hooked over the rim, hauling.
    for w in pair("160,250 88,232 40,156 8,170"):
        fl = (lambda s: s) if w[0:3] == "160" else flip
        f.shape(limb(w, [40, 34, 30, 24]), red, shade=(7, 8), inner=L(fl("60,214 88,196"), 6, dark(red, .5)))
        f.shape(fl("24,144! 34,176 18,200 -14,224! -16,196! -40,192! -20,168 0,146"), claw, shade=(4, 5))
    for w in pair("134,300 66,330 46,400 14,420"):
        fl = (lambda s: s) if w[0:3] == "134" else flip
        f.shape(limb(w, [40, 34, 30, 24]), red, shade=(7, 8), inner=L(fl("50,346 78,360"), 6, dark(red, .5)))
        f.shape(fl("26,396! 42,424 28,448 -4,474! -6,446! -32,444! -12,418 6,396"), claw, shade=(4, 5))
    return f


def string_singer():
    """The concert is over. The harp turns out to have been a bow all along."""
    f = Figure()
    tail, scale, skin, shell, ivory, fin, top, sea = "#EC6A4C", "#FFC56E", "#9DB6F2", "#FFF0D8", "#F6E3BC", "#FFDF9A", "#7C55C4", "#8FF4FF"
    # Spines standing up all along the back.
    f.shape("416,196! 470,164 520,170! 492,200 528,226! 488,238 510,276! 468,274 480,316! 430,306!", fin, shade=(7, 8), inner="".join(L(s, 5, dark(fin, .4)) for s in ("426,206 506,178", "430,234 512,226", "430,262 498,268")))
    # Tail bent into a bow.
    path = "386,300 402,400 318,474 200,474 104,406 60,300 62,180 104,84"
    wide = [96, 104, 92, 76, 62, 50, 40, 26]
    f.shape("96,96! 52,66 -14,74! -2,40 -34,2! 30,8 72,34! 76,-14 120,-52! 128,-8 160,16! 134,44 118,98!", fin, shade=(8, 9), inner="".join(L(s, 5, dark(fin, .4)) for s in ("98,80 40,40 -14,16", "104,76 100,20 112,-30")))
    f.shape(ribbon(path, wide), tail, shade=(12, 14), inner=S(ribbon(path, wide, .4, 1.0), scale) + "".join(L(f"{x - 10},{y - 4} {x},{y + 9} {x + 10},{y - 4}", 4.5, scale) for x, y in ((372, 340), (398, 344), (380, 376), (404, 378), (374, 410), (396, 416), (350, 440), (370, 456), (316, 456), (326, 482), (272, 466), (276, 492), (228, 470), (222, 494), (184, 454), (170, 476), (142, 424), (124, 440), (108, 386), (90, 396), (80, 340), (62, 346), (66, 290), (48, 292), (62, 240), (46, 234), (70, 190), (56, 180), (84, 144))))
    f.shape("300,492! 280,534 226,552! 232,520 206,494!", fin, shade=(5, 6), inner=L("276,498 240,536", 4.5, dark(fin, .4)))
    # Strings drawn to the ear.
    hx, hy = 330, 232
    f.glow(20, 236, 90, sea, .7)
    for x, y in ((106, 98), (84, 150), (80, 206), (82, 276), (96, 336), (130, 392), (182, 440)):
        f.ink(f"{x},{y} {hx},{hy}", 9)
        f.ink(f"{x},{y} {hx},{hy}", 4, sea)
    f.shape(ribbon("336,232 160,236 0,238", [9, 10, 11]), ivory, shade=(2, 3), line=4.5)
    f.shape("16,206! -56,238! 16,272! 2,238!", sea, shade=(5, 6))
    # Body leaning back into the draw.
    f.shape("372,176 422,196 440,248 432,318 386,344 338,318 344,262 330,214", top, shade=(10, 11), inner="".join(L(s, 6, light(top, .4)) for s in ("336,262 384,284 440,254", "336,290 384,314 436,288")))
    f.shape("328,306! 382,334 440,302! 448,336! 416,332 404,362! 378,346 352,364! 346,336 322,340!", fin, shade=(5, 6))
    f.shape("352,160 402,166 404,206 376,216 346,204", skin, shade=(4, 6), rim=NO, inner="".join(L(s, 4.5, dark(skin, .5)) for s in ("382,182 396,178", "382,192 398,190")))
    f.shape("334,196 376,214 418,196 422,212 378,232 330,214", ivory, shade=(3, 4), line=4.5)
    # Far arm along the shaft.
    f.shape(limb("350,226 270,266 196,248", [40, 34, 24]), dark(skin, .22), shade=(5, 6), rim=NO)
    for s in ("200,242 176,226 152,230", "198,250 170,244 146,252", "200,258 178,262 158,274"):
        f.shape(limb(s, [15, 13, 5], end=True), dark(skin, .22), shade=(2, 3), rim=NO, line=4.5)
    # The shell has grown horns, and she has stopped singing.
    f.turn(8, 370, 110)
    f.shape("330,58 356,2 412,-34! 420,-60 446,-72! 444,-34 488,-32! 520,-46 532,-30! 514,6 526,40! 556,48 560,68! 522,82 502,120! 512,146 498,164! 466,146 420,164 384,150 366,104", shell, shade=(13, 14), inner="".join(S(q, "#C46A3E") for q in ("350,14! 378,-10 404,-30! 400,0 390,18 380,44!", "428,-52! 446,-40 456,-34! 444,-10 438,4 424,26!", "492,-32! 516,-12 520,12! 488,16 474,24 454,40!", "528,50! 526,80 512,100! 488,80 474,72 452,72!", "496,130! 474,146 450,152! 450,126 442,110 428,98!")) + L("376,106 376,60 412,34 456,46 476,82 460,118 426,122 408,100 416,76 438,74", 7, dark(shell, .62)))
    f.shape("358,46 404,60 418,106 406,150 376,176 340,172 316,150 300,130 304,104 312,70", skin, shade=(8, 9), rim=(3, 4), inner=S(oval(388, 84, 5, 4), light(skin, .6)) + S(oval(396, 98, 4, 3), light(skin, .6)) + S(oval(380, 72, 3), light(skin, .6)))
    f.shape("302,124! 330,124 356,116! 366,140 350,166 322,164 306,146", "#4A1A5A", shade=NO, rim=NO, inner=S("316,160 334,146 352,154 336,172", "#FF8A9A") + "".join(S(q, "#FFFFFF") for q in ("306,122! 318,122! 313,138!", "322,122! 334,122! 329,140!", "338,120! 350,117! 346,136!", "318,166! 328,166! 322,152!", "336,168! 348,164! 341,152!")))
    f.shape("308,86! 336,96 356,84! 352,106 328,112 310,102", "#F4FFFF", shade=NO, rim=NO, line=5, inner=S(oval(328, 100, 6, 8), "#3A2A8A"))
    f.ink("298,82! 334,92 362,72", 8)
    f.shape("342,34! 306,46 290,78! 296,90! 322,72 350,78 372,100! 380,70 364,46!", shell, shade=(5, 6), inner=L("350,62 328,56 308,70", 6, "#C46A3E"))
    f.shape("376,112! 408,82 456,82! 438,104 462,126! 432,134 440,160! 404,150 378,136!", fin, shade=(5, 6), line=5, inner=L("384,120 436,96", 4.5, dark(fin, .4)) + L("384,126 440,126", 4.5, dark(fin, .4)))
    f.turn()
    # Near arm holding it all.
    f.shape(limb("410,220 474,262 440,300 392,262 346,240", [46, 42, 38, 30, 24]), skin, shade=(7, 8))
    f.shape("440,292! 484,276! 520,320! 480,316 456,340!", fin, shade=(4, 5), line=4.5)
    f.shape("354,222 336,214 318,222 314,240 324,254 344,256 358,248", skin, shade=(4, 5), line=4.5, inner=L("318,232 336,232", 4) + L("318,242 336,243", 4))
    return nudge(f, 10, 12, .96)


def frontier_griffin():
    """The edge of the map, seen by whoever was standing on it."""
    f = Figure()
    lion, feather, white, gold, sky, red = "#D8A45A", "#9A623E", "#FFF1D8", "#F2B93F", "#3F9AC8", "#D8453A"
    # Tail and hind legs streaming behind and above.
    f.shape(ribbon("300,120 350,40 330,-20 380,-44", [22, 20, 17, 14]), lion, shade=(4, 5))
    f.shape("366,-34! 384,-58 424,-58! 412,-42 428,-24! 394,-16 372,-22", feather, shade=(4, 5))
    # Wings: three rows of quills each, filling the sky.
    for side in (False, True):
        fl = flip if side else (lambda s: s)
        for bx, by, tx, ty, w in ((190, 230, 96, 390, 30), (166, 210, 34, 356, 31), (136, 186, -20, 304, 31), (106, 158, -54, 240, 31), (84, 126, -58, 166, 30), (72, 96, -50, 92, 28), (74, 72, -26, 24, 26), (90, 56, 26, -28, 24)):
            dx, dy = tx - bx, ty - by
            q = math.hypot(dx, dy)
            nx, ny = -dy / q * w, dx / q * w
            f.shape(fl(" ".join(f"{bx + dx * t + nx * k:.0f},{by + dy * t + ny * k:.0f}{e}" for t, k, e in ((0, 0, "!"), (.35, .85, ""), (.8, .85, ""), (1, 0, "!"), (.8, -.85, ""), (.35, -.85, "")))), feather, shade=(6, 7), inner=L(fl(f"{bx},{by} {bx + dx * .85:.0f},{by + dy * .85:.0f}"), 5, dark(feather, .5)))
        for bx, by, tx, ty, w in ((196, 214, 134, 312, 24), (166, 188, 78, 278, 25), (134, 160, 32, 234, 25), (108, 130, 10, 178, 24), (92, 100, 8, 116, 22)):
            dx, dy = tx - bx, ty - by
            q = math.hypot(dx, dy)
            nx, ny = -dy / q * w, dx / q * w
            f.shape(fl(" ".join(f"{bx + dx * t + nx * k:.0f},{by + dy * t + ny * k:.0f}{e}" for t, k, e in ((0, 0, "!"), (.4, .9, ""), (1, 0, "!"), (.4, -.9, "")))), gold, shade=(5, 6), line=4.5)
        f.shape(limb(fl("228,238 160,176 104,110 82,54"), [78, 60, 48, 34], end=True), white, shade=(8, 9), inner="".join(L(fl(f"{x - 11},{y - 4} {x - 2},{y + 9} {x + 11},{y + 2}"), 5, dark(white, .35)) for x, y in ((92, 78), (104, 106), (124, 128), (140, 156), (166, 172), (180, 200))))
    # Chest, foreshortened, with the hindquarters behind it.
    f.shape("256,120 324,150 350,220 324,300 256,330 188,300 162,220 188,150", lion, shade=(12, 13))
    # Flag, carried like a lance.
    f.turn(-14, 256, 400)
    f.shape("380,392! 420,410 450,390 500,412! 484,436 508,462! 470,452 446,476! 420,456 380,468!", sky, shade=(6, 7), inner=S(burst(426, 430, 26, 9, 4), white) + S(burst(426, 430, 14, 6, 4, 45), gold))
    f.shape(ribbon("20,392 256,392 492,392", [15, 16, 15]), "#8A5A3A", shade=(3, 4))
    f.shape("34,374! -40,392! 34,410! 22,392!", "#DCE4F4", shade=(4, 5))
    f.turn()
    for w in pair("204,270 150,330 162,384"):
        f.shape(limb(w, [70, 56, 40]), white, shade=(8, 9), inner=S("110,346! 220,346! 220,420! 110,420!" if w[0:3] == "204" else flip("110,346! 220,346! 220,420! 110,420!"), gold))
    for x, y, k in ((160, 416, 1), (352, 368, -1)):
        f.shape(f"{x - 34},{y - 8} {x - 26},{y - 36} {x + 26},{y - 36} {x + 34},{y - 8} {x + 22},{y + 14} {x - 22},{y + 14}", gold, shade=(6, 7))
        for d in (-28, 0, 28):
            f.shape(limb(f"{x + d},{y - 6} {x + d * 1.25},{y + 26} {x + d * 1.05},{y + 50}", [25, 24, 19], end=True), gold, shade=(4, 5), line=4.5)
            f.shape(f"{x + d * 1.05 - 11:.0f},{y + 44}! {x + d * 1.05 + 11:.0f},{y + 44}! {x + d * .8:.0f},{y + 88}!", "#4A3A5A", shade=(3, 4), line=4.5)
    # Ruff and neckerchief.
    f.shape(burst(256, 214, 122, 88, 13, 14), white, shade=(10, 12))
    f.shape("164,250! 210,286 256,298 302,286 348,250! 344,292 300,322 256,370! 212,322 168,292", red, shade=(7, 8), inner="".join(S(oval(x, y, 6), white) for x, y in ((196, 286), (226, 306), (256, 318), (286, 306), (316, 286), (256, 344))))
    # Head coming straight at you, beak wide.
    for w in pair("196,92! 172,40 184,-8! 216,14 234,70!"):
        f.shape(w, white, shade=(5, 6), inner=S("200,82 184,42 190,14 210,28 222,70" if w[0:3] == "196" else flip("200,82 184,42 190,14 210,28 222,70"), "#E8A79A"))
    f.shape("256,48 318,66 350,124 344,186 316,232 256,248 196,232 168,186 162,124 194,66", white, shade=(12, 13), inner="".join(L(s, 5, dark(white, .35)) for s in ("240,76 256,90 272,76", "222,94 234,104 246,94", "266,94 278,104 290,94")))
    f.shape("204,186! 256,206 308,186! 312,234 288,280 256,302! 224,280 200,234", "#6A1A34", shade=NO, rim=NO, inner=S("256,214 282,240 270,276 256,284 242,276 230,240", "#F07A8A"))
    f.shape("212,250! 224,262 256,282 288,262 300,250! 296,292 256,328! 216,292", gold, shade=(5, 6))
    f.shape("256,126 296,142 320,178 318,210! 292,200 274,212 256,258! 238,212 220,200 194,210! 192,178 216,142", gold, shade=(9, 10), inner=L("256,140 256,196", 6, light(gold, .5)) + S(oval(236, 172, 6, 8), INK) + S(oval(276, 172, 6, 8), INK))
    for k in (1, -1):
        x = 256 - 58 * k
        f.shape(f"{x - 30 * k},{104}! {x + 6 * k},{116} {x + 30 * k},{142}! {x + 4 * k},{156} {x - 22 * k},{138}", "#FFFFFF", shade=NO, rim=NO, inner=S(oval(x + 2 * k, 132, 14, 15), "#FF8A2A") + S(oval(x + 3 * k, 133, 5, 7), INK))
        f.ink(f"{x - 40 * k},{94}! {x + 6 * k},{106} {x + 38 * k},{138}", 14, feather)
    return nudge(f, 4, 10, .96)


def imperial_tarantula():
    """Retreat? He has brought the artillery, and he is sitting on it."""
    f = Figure()
    pink, plum, gold, navy, white, boot, iron = "#FF6AC8", "#7A3298", "#F2B93F", "#3F56BC", "#FFF3EA", "#6A3A50", "#8A7A5A"

    def leg(path, widths, col):
        p = spine(path)
        n = len(p)
        for i in range(5, n - 5, 5):
            (x, y), (x1, y1) = p[i], p[i + 1]
            q = math.hypot(x1 - x, y1 - y) or 1
            k = -1 if x < 256 else 1
            ux, uy = (x1 - x) / q, (y1 - y) / q
            nx, ny = uy * k, -ux * k
            w = widths[min(len(widths) - 1, i * len(widths) // n)] / 2
            f.shape(f"{x + nx * (w - 6) - ux * 9:.0f},{y + ny * (w - 6) - uy * 9:.0f}! {x + nx * (w + 24):.0f},{y + ny * (w + 24):.0f}! {x + nx * (w - 6) + ux * 9:.0f},{y + ny * (w - 6) + uy * 9:.0f}!", col, shade=NO, rim=NO, line=4)
        bands = "".join(S(ribbon(f"{p[int(n * a)][0]:.0f},{p[int(n * a)][1]:.0f} {p[int(n * b)][0]:.0f},{p[int(n * b)][1]:.0f}", [80, 80]), plum) for a, b in ((.25, .37), (.52, .64)))
        f.shape(limb(path, widths), col, shade=(6, 7), inner=bands)
    # Legs up in arms on both sides.
    for k, fl in ((1, lambda s: s), (-1, flip)):
        leg(fl("180,250 70,190 -10,250 -26,340"), [54, 48, 42, 30], dark(pink, .25))
        leg(fl("190,280 100,250 40,320 40,400"), [54, 48, 42, 32], pink)
    for w in pair("-46,330! -6,330! -4,366 -8,392! -78,392! -76,376 -44,366"):
        f.shape(w, boot, shade=(4, 5), inner=S("-52,326! 0,326! 0,344! -52,344!" if w[0] == "-" else flip("-52,326! 0,326! 0,344! -52,344!"), gold))
    # Wheels.
    for w in (oval(96, 420, 54, 98), oval(416, 420, 54, 98)):
        x = 96 if w.startswith("M42") else 416
        f.shape(w, "#A8744A", shade=(6, 8), inner=S(oval(x, 420, 38, 78), "#2A2440") + "".join(L(f"{x},420 {x + 50 * math.cos(a):.0f},{420 + 92 * math.sin(a):.0f}", 11, "#A8744A") for a in (math.pi * i / 4 for i in range(8))) + L(oval(x, 420, 38, 78), 4.5))
        f.shape(oval(x, 420, 16, 22), gold, shade=(4, 5))
    f.shape("150,404! 362,404! 362,436! 150,436!", "#7A5238", shade=(4, 6))
    # Coat, burst open.
    f.shape("256,196 344,222 372,290 350,360 256,384 162,360 140,290 168,222", navy, shade=(12, 13), inner=S("256,200! 318,240! 300,290! 320,320! 300,390! 212,390! 192,320! 212,290! 194,240!", pink) + "".join(L(s, 5, dark(pink, .4)) for s in ("228,300! 238,316! 248,300!", "264,300! 274,316! 284,300!")) + L("194,236 212,290 194,322 214,380", 8, gold) + L("318,236 300,290 318,322 298,380", 8, gold))
    # Barrel, straight at you.
    f.shape(oval(256, 424, 104), iron, shade=(12, 14), inner=L(oval(256, 424, 88), 6, dark(iron, .4)))
    f.shape(oval(256, 424, 72), "#2A2038", shade=NO, rim=NO, line=6, inner=S(oval(264, 436, 62), "#1C1628"))
    f.shape(oval(262, 434, 48), "#7C86A8", shade=(8, 10), inner=S(oval(244, 414, 12, 9), "#C9D2E8"))
    for a in range(0, 360, 45):
        t = math.radians(a + 22)
        f.shape(oval(256 + 88 * math.cos(t), 424 + 88 * math.sin(t), 7), gold, shade=NO, rim=NO, line=4)
    # Face: mouthparts wide open.
    f.shape(burst(256, 196, 122, 102, 25, 4), pink, shade=(11, 12), inner=S("150,230! 210,210 256,220 302,210 362,230! 340,330 172,330", light(pink, .35)))
    f.shape("210,232! 256,244 302,232! 310,280 286,316 256,324 226,316 202,280", "#5A1430", shade=NO, rim=NO, inner=S("230,316 256,286 282,316 256,330", "#FFB03A"))
    for w in pair("238,216! 196,206 164,236 162,284 184,312! 210,292 226,256"):
        f.shape(w, plum, shade=(8, 9), inner="".join(L(s if w[0:3] == "238" else flip(s), 5, pink) for s in ("186,232 180,270", "206,232 200,274")))
    for w in pair("176,298! 208,286! 222,316 214,350! 196,336 180,320"):
        f.shape(w, white, shade=(4, 5), rim=NO)
    for x, k in ((206, 1), (306, -1)):
        f.shape(oval(x, 182, 35, 31), "#FFF1B8", shade=NO, rim=NO, line=6, inner=S(oval(x + 7 * k, 190, 14, 15), "#E8402A") + S(oval(x + 7 * k, 190, 6, 8), INK) + S(f"{x - 42 * k},130! {x + 42 * k},130! {x + 42 * k},190! {x - 42 * k},158!", plum))
        f.ink(f"{x - 40 * k},{156}! {x + 38 * k},{190}!", 10)
        f.shape(oval(x - 48 * k, 208, 12), "#FFF1B8", shade=NO, rim=NO, line=4.5, inner=S(oval(x - 46 * k, 209, 5), "#E8402A"))
    f.shape(oval(234, 146, 9), "#FFF1B8", shade=NO, rim=NO, line=4.5, inner=S(oval(236, 148, 4), "#E8402A"))
    f.shape(oval(278, 146, 9), "#FFF1B8", shade=NO, rim=NO, line=4.5, inner=S(oval(276, 148, 4), "#E8402A"))
    # The hat, with one honourable hole.
    f.shape("66,150! 90,104 146,74 178,18 222,-14 256,-22 290,-14 334,18 366,74 422,104 446,150! 392,146 330,132 256,112 182,132 120,146", navy, shade=(11, 12), inner=L("74,144 150,128 200,114 256,96 312,114 362,128 438,144", 9, gold))
    f.shape("352,56! 366,66! 384,60! 378,78! 392,92! 372,94! 362,110! 354,92! 334,88! 348,76!", "#2A2440", shade=NO, rim=NO, line=4)
    f.shape("250,18! 232,-20 254,-66! 284,-54 288,-14 270,18!", white, shade=(5, 6), inner=L("260,12 264,-44", 4.5, dark(white, .4)))
    f.shape(oval(256, 42, 32), "#E9465A", shade=NO, rim=NO, inner=S(oval(256, 42, 22), white) + S(oval(256, 42, 11), "#4AA8E8"))
    # Epaulettes and arms: one sabre, one match.
    for w in pair("178,232 134,226 104,250 98,280! 190,284!"):
        for i in range(5):
            x = 110 + 17 * i if w[0:3] == "178" else 402 - 17 * i
            f.ink(f"{x},278 {x},300", 11)
            f.ink(f"{x},278 {x},300", 5.5, gold)
        f.shape(w, gold, shade=(5, 6))
    f.shape("66,150! 82,136! 92,152! 76,168!", gold, shade=(3, 4))
    f.shape("66,152! -20,30! -36,-46! 6,4! 84,136!", "#DCE4F4", shade=(6, 5))
    f.shape(limb("142,262 88,284 60,250 80,196", [58, 58, 50, 42]), navy, shade=(7, 8))
    f.shape("46,176! 104,156! 112,174! 54,196!", gold, shade=(3, 4), line=4.5)
    f.shape("60,190 58,164 74,146 98,150 108,172 102,196 82,204", white, shade=(4, 5), inner="".join(L(s, 4.5) for s in ("64,166 84,162", "64,180 84,176")))
    f.shape(ribbon("470,168 430,250 372,322", [12, 12, 11]), "#A8744A", shade=(3, 3), line=4.5)
    f.glow(362, 330, 54, "#FFB03A", .8)
    f.shape("376,308! 390,330 380,352 362,360 342,350 340,330! 352,334! 354,310! 366,322!", "#FF8A2A", shade=(3, 4), line=4.5, inner=S("370,326 376,342 362,352 350,342 360,336", "#FFF0A8"))
    f.shape(limb("370,262 424,290 456,264 446,232", [58, 58, 50, 42]), navy, shade=(7, 8))
    f.shape("412,228! 464,214! 470,234! 418,248!", gold, shade=(3, 4), line=4.5)
    f.shape("424,222 420,196 436,182 460,186 470,206 462,226 444,232", white, shade=(4, 5), inner="".join(L(s, 4.5) for s in ("424,202 444,200", "426,214 446,212")))
    return nudge(f, 34, 30, .87)


def titanic_primate():
    """The butterfly flew off. It is now somebody's fault, and this is somebody's mountain."""
    f = Figure()
    fur, skin, stone, wing, moss = "#7E729A", "#C9A896", "#A9A6B8", "#FF9A2E", "#6FAF5A"
    for w in pair("190,350 118,380 116,440 96,474! 210,480! 240,410"):
        f.shape(w, dark(fur, .25), shade=(8, 9), rim=NO)
    for w in pair("78,492 84,462 120,450 196,456 214,476 208,500 90,500"):
        f.shape(w, skin, shade=(5, 6), inner="".join(L(s if w[0:2] == "78" else flip(s), 5) for s in ("114,476 112,500", "146,474 146,500", "178,476 180,500")))
    f.shape("256,180 360,204 398,270 370,360 320,420 256,434 192,420 142,360 114,270 152,204", fur, shade=(16, 18))
    f.shape("256,300 330,300 352,340 320,376 256,384 192,376 160,340 182,300", skin, shade=(9, 10), inner=L("256,310 256,380", 5, dark(skin, .5)))
    # A mountain, roots and all.
    f.shape("-40,110! -4,64! 34,58! 78,-4! 112,10! 160,-46! 186,-34! 236,-104! 262,-90! 300,-128! 340,-70! 366,-76! 410,-10! 440,-14! 486,52! 516,60! 552,112! 470,142! 440,132! 400,164! 352,142! 300,170! 250,146! 200,172! 150,142! 104,162! 60,134!", stone, shade=(18, 20),
            inner=S("-60,120! -4,64! 34,58! 78,-4! 90,40! 60,60! 70,90! 30,96! 10,130!", moss) + S("560,120! 516,60! 486,52! 440,-14! 430,30! 462,56! 446,86! 490,92! 510,130!", moss)
            + S("160,-46! 186,-34! 236,-104! 262,-90! 300,-140! 340,-70! 366,-76! 396,-30! 360,-34! 344,-8! 316,-36! 290,4! 262,-34! 236,-2! 212,-22! 180,6! 168,-20! 140,-14!", "#F4F8FF") + "".join(L(s, 6, dark(stone, .5)) for s in ("236,20! 220,60! 244,100!", "330,10! 352,60! 330,100!", "130,20! 150,70!", "410,20! 396,60! 414,90!")))
    for x in (30, 58):
        f.shape(f"{x},52! {x - 16},52! {x - 4},22! {x - 12},22! {x + 4},-10! {x + 20},22! {x + 12},22! {x + 24},52!", "#3F8A5A", shade=(4, 5), line=4.5)
    f.shape("470,50! 454,50! 466,20! 458,20! 474,-12! 490,20! 482,20! 494,50!", "#3F8A5A", shade=(4, 5), line=4.5)
    # Arms like gateposts.
    for w in pair("164,302 92,302 40,232 64,120"):
        fl = (lambda s: s) if w[0:3] == "164" else flip
        f.shape(limb(w, [124, 116, 96, 74]), fur, shade=(13, 15), inner="".join(L(fl(s), 5.5, dark(fur, .5)) for s in ("44,176! 58,190! 74,176!", "28,214! 42,228! 58,214!", "56,262! 70,276! 86,262!", "98,290! 112,304! 128,290!")))
        f.shape(fl("14,128 6,92 24,66 104,66 122,92 114,130 66,142"), skin, shade=(7, 8), inner="".join(L(fl(f"{x},70 {x},100"), 5) for x in (40, 64, 88)))
    # The roar.
    scaled(f, 1.2, 256, 250, 14)
    f.shape("256,136 320,156 352,214 350,282 316,336 256,352 196,336 162,282 160,214 192,156", fur, shade=(12, 14), inner="".join(L(s, 5.5, dark(fur, .5)) for s in ("240,150! 256,164! 272,150!", "226,170! 240,182! 254,172!", "260,172! 274,182! 288,170!")))
    for w in pair("166,222 144,214 134,236 146,260 168,258"):
        f.shape(w, skin, shade=(3, 4))
    f.shape("200,196 256,206 312,196 334,226 326,262 334,300 310,340 256,354 202,340 178,300 186,262 178,226", skin, shade=(9, 10))
    f.shape("172,218! 184,186 228,186 256,206 284,186 328,186 340,218! 300,220 256,244 212,220", dark(fur, .15), shade=(5, 6))
    for x, k in ((218, 1), (294, -1)):
        f.shape(f"{x - 20 * k},{220}! {x + 22 * k},{238}! {x + 8 * k},{250} {x - 14 * k},{242}", "#FFF1C8", shade=NO, rim=NO, line=5, inner=S(oval(x, 235, 5, 7), "#C8301E"))
    f.flat("234,258 256,250 278,258 280,270 256,276 232,270", dark(skin, .35))
    f.flat(oval(245, 264, 6, 4), INK)
    f.flat(oval(267, 264, 6, 4), INK)
    f.shape("204,288! 256,276 308,288! 314,320 290,342 256,346 222,342 198,320", "#5A1430", shade=NO, rim=NO, inner=S("224,344 256,316 288,344", "#E8556A"))
    for s in ("208,286! 230,281! 222,312!", "304,286! 282,281! 290,312!", "214,338! 234,344! 226,318!", "298,338! 278,344! 286,318!", "236,281! 254,278! 246,292!", "276,281! 258,278! 266,292!"):
        f.shape(s, "#FFF6E6", shade=NO, rim=NO, line=4)
    f.turn()
    # And there it is, on the summit.
    for s in ("298,-128! 266,-172 234,-170! 244,-146 260,-126! 248,-108 268,-98! 292,-108", "304,-128! 326,-178 362,-184! 360,-156 346,-134! 362,-118 346,-102! 314,-108"):
        f.shape(s, wing, shade=(5, 6), inner=S(oval(262 if s[0:3] == "298" else 340, -150, 8), "#FFF1C8"))
    f.shape(limb("302,-142 300,-108", [11, 9], end=True), "#5A3A5E", shade=(2, 2), rim=NO, line=4)
    return nudge(f, 48, 116, .77)


def portal_hare():
    """Spring does not knock. Spring leads with the left."""
    f = Figure()
    fur, belly, pink, gold, blue, mint, leaf = "#D9B6DA", "#FFF0F6", "#FF6FA8", "#FFD24A", "#5AA8F0", "#7FE0B8", "#5FA85A"
    far = dark(fur, .25)
    # The hole in the year it has come through, with blossom growing round the edge.
    px, py = 318, 210
    f.glow(px, py, 270, mint, .45)
    f.shape(oval(px, py, 212, 222), leaf, shade=(9, 11), inner="".join(L(f"{px + 203 * math.cos(t):.0f},{py + 213 * math.sin(t):.0f} {px + 190 * math.cos(t + .16):.0f},{py + 200 * math.sin(t + .16):.0f} {px + 203 * math.cos(t + .3):.0f},{py + 213 * math.sin(t + .3):.0f}", 6, light(leaf, .4)) for t in (math.tau * i / 14 for i in range(14))))
    swirl = "".join(L(" ".join(f"{px + r * math.cos(t0 + r / 46):.0f},{py + r * .97 * math.sin(t0 + r / 46):.0f}" for r in range(20, 200, 14)), 17, c) for t0, c in ((0, "#FFFFFF"), (math.pi / 2, "#FFB8D8"), (math.pi, "#FFFFFF"), (math.pi * 1.5, "#FFB8D8")))
    f.shape(oval(px, py, 180, 190), mint, shade=NO, rim=(-8, -9), inner=swirl)
    for i in range(11):
        t = math.tau * i / 11 + .32
        x, y, r = px + 197 * math.cos(t), py + 206 * math.sin(t), 27 if i % 2 else 33
        c = ("#FF9CC8", "#FFFFFF", gold)[i % 3]
        f.shape(" ".join(f"{x + r * k * math.cos(q):.0f},{y + r * k * math.sin(q):.0f}{e}" for j in range(5) for q, k, e in ((math.tau * j / 5 + i, .45, "!"), (math.tau * (j + .3) / 5 + i, 1, ""), (math.tau * (j + .7) / 5 + i, 1, ""))), c, shade=(4, 5), line=4.5, inner=S(oval(x, y, r * .3), "#E8963A" if c != gold else "#C8503A"))
    # Ears flat back with the speed.
    f.shape("306,92 330,40 396,-10 452,-16 446,24 398,74 342,118", far, shade=(6, 7), rim=NO)
    f.shape("282,86 276,20 304,-40 346,-66 358,-24 340,40 322,98", fur, shade=(8, 9), inner=S("294,78 292,24 314,-24 340,-46 344,-18 326,36 310,84", pink))
    # Right glove cocked behind.
    f.shape(limb("330,226 384,262 424,250 434,204", [58, 54, 46, 38]), far, shade=(6, 7), rim=NO)
    f.shape("394,190! 384,150 410,100 446,84 484,104 504,150 492,194 450,214 410,208!", mint, shade=(8, 9), inner="".join(S(oval(x, y, a), "#FFFFFF" if a > 8 else pink) for x, y, a in ((420, 136, 10), (450, 114, 8), (464, 150, 11), (430, 176, 8), (480, 124, 6), (474, 186, 9))))
    f.shape("404,186 384,170 380,146 396,134 412,146 418,172", mint, shade=(3, 4), line=4.5)
    f.shape(ribbon("398,196 424,214 456,214", [16, 17, 16]), "#FFFFFF", shade=(3, 4), line=4.5)
    # One leg already over the edge.
    f.shape(limb("330,360 424,372 408,452", [100, 74, 44]), fur, shade=(9, 10))
    f.shape("388,436 432,436 446,466 440,500! 286,502! 280,480 308,464 356,462", fur, shade=(6, 7), inner=L("308,480 304,502", 5) + L("334,476 330,502", 5))
    for x in (292, 318, 344):
        f.shape(f"{x - 9},494! {x + 9},494! {x - 6},516!", "#8A7AA0", shade=(2, 3), rim=NO, line=4)
    f.shape("270,196 344,210 376,280 364,360 306,392 246,366 216,300 222,230", fur, shade=(12, 13), inner=S("240,210 290,220 306,290 280,370 220,350 200,270", belly))
    f.shape("226,318! 290,350 374,300! 408,350 410,402! 348,420! 300,396! 262,416! 224,372!", pink, shade=(9, 10), inner=S("220,310! 290,344 380,292! 386,318! 292,372 222,340!", gold) + L("346,424! 412,404!", 12, "#FFFFFF"))
    # Head.
    f.shape("290,64 342,92 356,152 326,200 270,216 214,202 182,168 180,136 208,112 236,78", fur, shade=(11, 12), inner=S("170,134 230,148 280,160 330,186 270,240 170,210", belly))
    f.shape("176,124 194,112 210,124 200,140 184,140", pink, shade=(2, 3), line=4.5)
    f.shape("190,158! 226,176 274,166 306,140! 306,186 262,216 214,204 194,184", "#7A1F4E", shade=NO, rim=NO, inner=S("214,204 244,186 284,190 256,222", "#FF8AA6") + S("190,154! 226,172 274,162 308,136! 306,152! 274,178 226,188 196,172!", "#FFFFFF") + "".join(L(s, 4) for s in ("212,164 212,184", "232,170 232,190", "252,168 254,186", "272,162 276,180", "290,150 294,168")))
    f.shape(oval(226, 116, 19, 22), "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(218, 122, 6), INK) + S("200,84! 252,84! 252,112! 200,100!", dark(fur, .2)))
    f.shape(oval(278, 108, 31, 33), "#FFFFFF", shade=NO, rim=NO, line=5, inner=S(oval(262, 118, 9), INK) + L("306,96 292,102", 3.5, pink) + L("306,116 292,114", 3.5, pink) + L("290,138 286,126", 3.5, pink) + S("240,70! 316,70! 316,76! 240,104!", dark(fur, .2)))
    f.ink("204,92 226,96 246,106", 9)
    f.ink("250,102 280,86 314,76", 9)
    # The left, most of the way to your nose.
    f.shape(limb("266,250 206,262 172,300", [70, 70, 76]), fur, shade=(9, 10))
    f.shape("112,268! 142,228 206,232 238,276 236,330! 200,300 150,276!", "#FFFFFF", shade=(6, 7), inner=L("142,258 196,268 224,306", 5, "#C9B8DC"))
    f.shape("92,256 164,262 222,312 238,384 208,456 140,490 58,480 -10,430 -34,362 -10,298 38,264", blue, shade=(16, 18),
            inner=S("-60,330! 20,296 120,300 260,360! 260,392! 120,336 20,332 -60,366!", "#FFFFFF") + L("-40,404! -8,370! 22,408! 56,372! 90,412! 124,380! 154,424! 186,398! 214,444!", 17, gold) + S("-40,440! 60,452 140,470 220,456! 220,490! 140,500 60,480 -40,470!", "#FFFFFF"))
    f.shape("168,286 204,276 238,296 246,336 226,372 194,372 172,346 158,314", blue, shade=(6, 7), inner=L("196,298 218,318 220,344", 6, light(blue, .5)))
    return nudge(f, 30, 24, .93)


FIGURES = {
    "boss_cave_spider_matriarch": cave_matriarch,
    "boss_ant_worker_prime": primordial_worker,
    "boss_stringsinger": string_singer,
    "boss_new_frontier": frontier_griffin,
    "boss_tarantula": imperial_tarantula,
    "boss_titan_ape": titanic_primate,
    "season_spring": portal_hare,
}
