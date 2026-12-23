"""Warriors, mages and craftspeople. Most of them are not people at all."""
import math

from ink import INK, Figure, burst, dark, flip, light, mix, oval, pair, ribbon

S, L = Figure.fill, Figure.stroke
NO = (0, 0)


def both(s, axis=256):
    """Inner detail and its mirror image: pass a function that turns an outline into SVG."""
    return lambda draw: draw(s) + draw(flip(s, axis))


def limb(s, widths):
    """A ribbon with rounded ends, so shoulders and hips do not look sawn off."""
    p = ribbon(s, widths)
    n = len(p) // 2

    def cap(a, b):
        cx, cy, r, t = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, math.hypot(a[0] - b[0], a[1] - b[1]) / 2, math.atan2(a[1] - b[1], a[0] - b[0])
        return [(cx + r * math.cos(t - k * math.pi / 6), cy + r * math.sin(t - k * math.pi / 6), False) for k in range(1, 6)]
    soft = [(x, y, False) for x, y, _ in p]
    return soft[:n] + cap(p[n - 1], p[n]) + soft[n:] + cap(p[-1], p[0])


def glad_recruit():
    """A mouse who was given the only helmet left: he looks out through the mouth hole."""
    f = Figure()
    bronze, red, fur, cloth = "#D9A24A", "#C9473B", "#B9A999", "#8A6A4A"
    f.shape(limb("300,420 380,470 450,440 440,380 480,350", [16, 14, 11, 8, 4]), "#E8A79A", shade=(3, 4), rim=(2, 3), line=4)
    for x in (206, 282):
        f.shape(f"{x - 16},420! {x + 18},420! {x + 18},462 {x + 10},484 {x - 40},484 {x - 44},466 {x - 16},456", fur, shade=(4, 5), inner=L(f"{x - 30},470 {x - 30},484", 4) + L(f"{x - 16},472 {x - 16},484", 4))
    f.shape("190,360! 310,360! 326,440! 296,432! 276,448! 248,434! 222,448! 200,434! 176,440!", cloth, inner=L("180,414 250,408 322,414", 6, "#FFC86A"))
    # Crest, helmet, and a very small face in a very large opening.
    f.turn(-7, 256, 250)
    f.shape("132,130! 150,58 238,14 340,24 420,90 450,200 444,300! 404,290! 396,196 350,128 270,96 190,108 156,140!", red, shade=(8, 10),
            inner="".join(L(s, 5, dark(red, .5)) for s in ("190,108 176,46", "236,100 232,20", "282,98 296,22", "330,116 362,46", "368,146 412,88", "390,184 440,152", "400,232 446,214", "404,268 446,266")))
    f.shape("118,250 134,160 200,104 280,96 356,128 402,206 414,300 406,398! 320,412 230,412 140,396! 122,330", bronze, shade=(14, 15),
            inner=L("124,238 190,212 262,206 340,212 410,240", 7, dark(bronze, .55)) + L("240,98 246,206", 5, dark(bronze, .4)) + L("348,300 380,296", 5, dark(bronze, .4)) + L("352,318 376,316", 5, dark(bronze, .4)))
    for w in pair("150,262! 180,238 222,240 234,264! 208,280 170,280", 252):
        f.shape(w, "#4A3440", shade=(-4, -5), rim=NO)
    f.shape("162,412! 158,350 178,308 236,292 238,300 266,300 268,292 326,308 346,350 342,412!", "#4A3440", shade=(-6, -8), rim=NO)
    for w in pair("188,330 176,312 184,300 204,306 212,322", 252):
        f.shape(w, "#E8A79A", shade=(3, 4), rim=NO, line=4)
    f.shape("252,304 296,318 320,356 306,396 252,410 198,396 184,356 208,318", fur, shade=(7, 8), inner=S("252,360 290,372 280,410 224,410 214,372", "#F3E7DA"))
    for x, lx in ((222, 3), (282, 3)):
        f.shape(oval(x, 352, 17, 20), "#FFFFFF", shade=NO, rim=NO, line=4.5)
        f.flat(oval(x + lx, 356, 8, 10), INK)
        f.flat(oval(x + lx - 3, 351, 3), "#FFFFFF")
    f.ink("202,326 214,318 232,322", 5)
    f.ink("272,322 290,318 302,326", 5)
    f.shape("240,376 264,376 260,390 252,396 244,390", "#E8748A", shade=NO, rim=NO, line=4)
    for w in ("206,382 170,374 150,380", "206,392 176,396 158,408", "298,382 334,374 354,380", "298,392 328,396 346,408"):
        f.ink(w, 3.5, "#F3E7DA")
    f.turn()
    # One paw props the helmet up, the other has a wooden sword.
    f.shape(limb("322,372 372,398 404,362", [26, 24, 22]), fur, shade=(4, 5))
    f.shape("386,366 392,344 412,338 428,350 424,370 404,380", fur, shade=(4, 5), inner=L("400,342 402,356", 4) + L("414,342 414,356", 4))
    f.shape("44,204! 62,190! 84,206! 116,364! 86,372!", "#C08A54", shade=(6, 5), inner=L("66,212 96,350", 4, "#8A5C34"))
    f.shape("62,380! 142,360! 146,378! 66,398!", "#8A5C34", shade=(3, 4))
    f.shape("98,384! 116,380! 124,424! 106,428!", "#8A5C34", shade=(3, 4))
    f.shape(limb("196,378 160,418 122,408", [26, 24, 22]), fur, shade=(4, 5))
    f.shape("94,398 116,388 136,394 138,414 120,426 98,420", fur, shade=(4, 5), inner=L("98,402 122,398", 4) + L("100,412 124,409", 4))
    return f


def glad_net():
    """A frog gladiator in mid-leap; the net is quicker than his tongue ever was."""
    f = Figure()
    skin, belly, red, gold, rope = "#7FA046", "#F0E3A8", "#B8432F", "#FFC86A", "#E3C48C"
    far = dark(skin, .3)
    # The net opens like a flower, weighted at the rim.
    rim = [(440 + 118 * math.cos(a), 156 + 128 * math.sin(a)) for a in (math.radians(20 + 36 * i) for i in range(10))]
    f.flat(" ".join(f"{x:.0f},{y:.0f}" for x, y in rim), "#4A4668", .8)
    lines = [f"388,250 {x:.0f},{y:.0f}" for x, y in rim]
    for k in (.36, .68, 1):
        ring = [(388 + (x - 388) * k, 250 + (y - 250) * k) for x, y in rim]
        lines += [f"{a:.0f},{b:.0f} {(a + c) / 2 + (388 - (a + c) / 2) * .1:.0f},{(b + d) / 2 + (250 - (b + d) / 2) * .1:.0f} {c:.0f},{d:.0f}" for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1])]
    for w, c in ((11, INK), (5, rope)):
        for s in lines:
            f.ink(s, w, c)
    for x, y in rim:
        f.shape(oval(x, y, 12), "#9AA0A8", shade=(3, 4), rim=(2, 2), line=4)
    # Trident, trailing behind.
    f.turn(-55, 200, 282, -46, 50)
    f.shape("194,130! 206,130! 206,400! 194,400!", "#A9714A", shade=(4, 3), rim=NO, line=4)
    f.shape("200,50! 212,76! 206,78! 206,122! 226,122! 226,84! 219,84! 232,58! 245,84! 238,84! 238,138! 162,138! 162,84! 155,84! 168,58! 181,84! 174,84! 174,122! 194,122! 194,78! 188,76!", "#C8D0DC", shade=(3, 4), rim=(2, 2), line=4)
    f.turn(0, 0, 0, -46, 50)
    # Far leg, far arm, body, near leg.
    f.shape(limb("214,346 290,420 230,452", [48, 36, 20]), far, rim=NO)
    f.shape("244,436 226,466 190,490! 186,472! 164,478! 172,460! 152,452! 190,440 224,436", far, rim=NO, shade=(4, 5))
    f.shape(limb("300,272 372,280 434,216", [34, 28, 22]), far, rim=NO)
    f.shape("150,340 160,280 216,226 280,206 322,236 318,300 262,356 200,384 160,376", skin, inner=S("190,392 260,340 310,290 330,250 340,320 270,380 210,400", belly))
    f.shape("138,322! 178,262! 262,344! 250,388! 226,382! 216,402! 194,390! 178,404! 164,384! 142,384!", red, inner=L("162,288 240,364", 9, gold))
    f.shape("150,300! 184,248! 206,262! 170,322!", "#8A5C34", shade=(4, 5), inner="".join(S(oval(x, y, 5), gold) for x, y in ((164, 300), (176, 282), (188, 265))))
    f.shape(limb("190,346 112,318 74,382", [60, 46, 28]), skin)
    f.shape(limb("76,372 122,424 66,456", [30, 24, 18]), skin, shade=(5, 6))
    f.shape("78,438 88,462 60,474 34,498! 36,476! 8,484! 22,464! -2,452! 34,446", skin, shade=(4, 5), inner=L("60,462 36,476", 3) + L("54,456 22,464", 3))
    # Head, tongue-tip out in concentration.
    f.shape("238,196 246,130 300,112 372,140 396,182 384,222 330,250 270,246", skin, shade=(8, 10), inner=S("250,226 320,226 392,192 390,240 320,262 262,256", belly))
    f.ink("264,212 320,224 390,188", 6)
    f.shape("352,216! 366,210! 380,226 372,240 358,234", "#E8748A", shade=NO, rim=NO, line=4)
    f.flat(oval(378, 168, 4, 3), INK)
    for x, y, r in ((256, 214, 7), (276, 186, 5), (264, 172, 4)):
        f.flat(oval(x, y, r), dark(skin, .25))
    f.shape("292,152 290,112 316,94 344,108 350,144 322,164", skin, shade=(5, 6))
    f.shape(oval(324, 128, 20, 19), "#FFD86A", shade=NO, rim=NO, line=4.5)
    f.flat(oval(330, 128, 11, 5), INK)
    f.ink("302,112! 342,122!", 8)
    f.shape("236,178! 256,132! 274,138! 256,190!", red, shade=(3, 4), line=4)
    f.shape("240,160! 206,136 176,150! 194,160 180,180! 214,184 238,178!", red, shade=(4, 5), line=4)
    # Near arm keeps the trident.
    f.shape(limb("262,258 230,326 198,284", [36, 32, 24]), skin, shade=(5, 6))
    f.shape("172,252 192,244 212,256 214,276 196,288 176,276", skin, shade=(4, 5), inner=L("182,252 194,268", 4) + L("196,250 206,264", 4))
    f.shape("416,222 420,198 440,184 460,194 460,214 440,230", far, shade=(3, 4), rim=NO, line=4.5, inner=L("438,186 436,204", 4) + L("452,190 446,206", 4))
    f.turn()
    return f


def god_servant():
    """A bronze statue that polishes itself every morning and has not got to the other half yet."""
    f = Figure()
    bronze, green, cream = "#D08A3E", "#5FAE98", "#F6EFD9"
    half = lambda s: S(s, green)
    stone = "#A79F98"
    f.shape("120,330! 392,330! 392,366! 372,372! 372,452! 398,458! 398,490! 114,490! 114,458! 140,452! 140,372! 120,366!", stone, shade=(12, 12),
            inner=L("120,366 392,366", 5, dark(stone, .5)) + L("116,456 396,456", 5, dark(stone, .5)) + S("300,330 320,350 316,400 330,350 344,372 350,330", green, .6))
    # Legs over the edge, ankles crossed.
    f.shape(limb("306,322 330,372 274,432", [50, 42, 28]), green, shade=(6, 8))
    f.shape("262,420 288,424 286,448 244,462 222,456 226,440", green, shade=(4, 5), inner=L("234,444 238,458", 3))
    f.shape(limb("214,322 196,374 252,430", [50, 42, 28]), bronze, shade=(6, 8), inner=L("184,366 204,362", 4, "#FFE6B0"))
    f.shape("238,428 262,416 280,434 300,446 296,460 262,462 240,452", bronze, shade=(4, 5), inner=L("284,446 282,458", 3))
    # Torso and pleated kilt, half new, half old.
    f.shape("176,300! 212,260 300,260 338,300! 346,344! 300,352 212,352 168,344!", bronze, inner=half("258,250! 270,280! 254,300! 268,324! 258,360! 360,360! 360,250!") + "".join(L(s, 4, INK, .55) for s in ("204,290 194,346", "228,284 224,350", "256,284 256,350", "284,284 288,350", "310,290 320,346")))
    f.shape("188,186 226,170 286,170 326,186 334,220 308,280 204,280 178,220", bronze, shade=(10, 12),
            inner=half("262,160! 252,196! 270,220! 254,250! 264,290! 350,290! 350,160!") + L("206,226 232,240 254,228", 5, dark(bronze, .6)) + L("258,228 280,240 306,226", 5, dark(green, .6)) + L("256,236 256,276", 4, INK, .5))
    # His tired left arm just rests.
    f.shape(limb("322,204 364,264 344,326", [46, 38, 28]), green, shade=(6, 8), inner=S("356,250 374,262 366,290 352,276", dark(green, .25), .7))
    f.shape("328,316 354,312 372,330 366,344 334,346", green, shade=(4, 5), inner=L("350,330 352,344", 3.5) + L("340,332 341,345", 3.5))
    # Neck, head: smooth statue eyes, a pleased face.
    f.shape("234,140! 280,140! 286,182 256,192 228,182", bronze, inner=half("258,130! 252,160! 262,200! 300,200! 300,130!"))
    f.turn(9, 256, 150)
    f.shape("256,40 304,54 322,98 310,146 280,174 256,180 230,172 204,144 192,98 208,54", bronze, shade=(10, 12), inner=half("262,30! 250,66! 266,96! 254,130! 264,150! 256,190! 340,190! 340,30!"))
    curl = "".join(f"{256 + 68 * math.cos(a):.0f},{84 + 56 * math.sin(a):.0f} " for a in (math.radians(180 + 20 * i) for i in range(10)))
    for n, p in enumerate(curl.split()):
        x, y = map(float, p.split(","))
        f.shape(oval(x, y, 18), bronze if n < 5 else green, shade=(4, 5), rim=(3, 3), line=4, inner=L(f"{x - 7},{y + 3} {x},{y - 7} {x + 7},{y} {x},{y + 5}", 3, INK, .6))
    for w, c in ((ribbon("214,96 226,84 246,94", [6, 9, 6]), bronze), (ribbon("266,94 286,84 300,96", [6, 9, 6]), green)):
        f.flat(w, dark(c, .6))
    f.shape("212,114 230,102 246,114 230,124", light(bronze, .6), shade=(3, 3), rim=NO, line=4)
    f.shape("268,114 284,102 302,114 284,124", light(green, .5), shade=(3, 3), rim=NO, line=4)
    f.ink("254,100 248,132 262,136", 5)
    f.ink("234,150 256,160 282,148", 5)
    f.turn()
    # The other arm, with the cloth, crosses over to the green shoulder.
    f.shape(limb("190,206 210,268 290,218", [46, 42, 32]), bronze, shade=(7, 8), inner=L("190,232 202,256", 5, "#FFE6B0"))
    f.shape("282,176! 310,168 346,180! 356,204! 344,216! 352,238! 326,230! 314,246! 296,228", cream, shade=(6, 7))
    f.shape("276,204 296,188 324,192 334,206 322,224 290,234", bronze, shade=(4, 5), inner=L("304,192 316,204", 4) + L("296,200 312,212", 4) + L("292,212 304,222", 4))
    for s in ("352,158 372,146", "362,174 386,170", "338,148 348,128"):
        f.ink(s, 5, "#FFE08A")
    return f


def forgotten_mage():
    """He sat down to think a few centuries ago. The mushrooms, the spider and the blackbird have moved in."""
    f = Figure()
    robe, hat, beard, moss, skin = "#6F7390", "#8478B8", "#E4E0D8", "#86A85A", "#DDB79C"
    # Staff that has taken root and come into leaf.
    f.shape(limb("410,490 404,330 420,190 398,110", [24, 18, 18, 16]), "#8A6444", shade=(5, 4), inner=L("406,420 414,400", 4, "#5C402C") + L("410,290 406,270", 4, "#5C402C"))
    f.shape(limb("398,120 380,70 420,40 456,66 446,104 420,102", [17, 16, 16, 15, 12, 7]), "#8A6444", shade=(4, 5))
    f.shape("452,60 466,24 496,20 490,50", moss, shade=(4, 5), line=4)
    f.shape("384,76 352,64 346,38 374,44", moss, shade=(4, 5), line=4)
    f.shape("420,210 452,190 476,204 456,224", moss, shade=(4, 5), line=4)
    f.shape("386,490! 372,470 398,452 428,452 452,472 444,490!", "#8A6444", shade=(5, 5))
    # A hill of robe.
    f.shape("28,488! 40,410 84,320 140,250 256,220 350,252 390,330 408,420 414,488!", robe, shade=(14, 16),
            inner=S("30,500 40,430 70,440 90,470 130,474 150,500", moss) + S("330,250 366,270 386,320 366,326 350,296 330,290", moss)
            + L("120,300 100,400 96,480", 6, dark(robe, .4)) + L("346,340 356,420 350,480", 6, dark(robe, .4)))
    # The hand asleep on its knee.
    f.shape("300,372 352,350 390,372 398,420 352,440 306,430", dark(robe, .1), shade=(6, 8))
    f.shape("376,378 402,368 424,382 428,408 404,420 382,410", skin, shade=(4, 5), inner=L("424,388 404,388", 4) + L("426,400 406,401", 4))
    # Beard, down to the floor and beyond.
    f.shape("130,236 200,214 282,226 312,270 304,340 318,400 292,440 300,486! 250,470 216,490! 190,468 140,488! 150,430 118,390 134,320 112,280", beard, shade=(10, 12),
            inner="".join(L(s, 5, "#A8A2A6") for s in ("170,280 164,360 178,440", "212,300 220,380 208,450", "256,284 264,360 256,440", "286,300 284,350")))
    # Hat first behind the brow: brim, cone, patches, nest.
    f.shape("112,214 122,160 190,140 268,150 310,190 306,240 262,262 160,260", skin, shade=(8, 10))
    f.shape("154,228 176,206 206,214 214,240 188,258 158,250", mix(skin, "#E0806A", .4), shade=(6, 7))
    f.shape("108,240 134,232 164,248 184,250 206,244 236,232 288,238! 268,262 230,276 188,266 146,280 112,268", beard, shade=(5, 6))
    for w in ("112,208 128,192 156,198 160,214 132,216", "206,214 218,192 262,192 288,216 250,214"):
        f.shape(w, beard, shade=(4, 5), line=4)
    f.ink("126,222 138,230 150,224", 5)
    f.ink("222,222 238,230 256,222", 5)
    f.shape("40,190 90,150 190,132 300,146 366,196 340,214 250,186 150,184 70,212", hat, shade=(7, 9))
    f.shape("104,160! 128,96 170,40 240,24 316,60 356,110 344,122 296,96 288,120 300,168! 200,176", hat, shade=(10, 12),
            inner=L("108,146 200,152 300,150", 14, "#5C4E90") + S("250,40 300,60 330,96 290,88 262,72", moss))
    f.shape("196,82! 232,76! 238,110! 204,116!", "#C9B8FF", shade=(3, 4), line=4, inner=L("200,90 208,88", 3) + L("204,104 212,102", 3))
    # Nest and its tenant.
    f.shape("130,16 146,-14 176,-26 202,-16 214,2 204,28 150,34", "#4A4668", shade=(5, 6))
    f.shape("130,0! 104,8! 132,14!", "#FFB84A", shade=NO, rim=NO, line=4)
    f.shape(oval(150, 0, 6), "#FFFFFF", shade=NO, rim=NO, line=3.5)
    f.flat(oval(149, 0, 2.6), INK)
    f.shape("112,20 130,12 180,24 226,10 238,24 224,54 176,68 130,54", "#A9794A", shade=(5, 6), inner="".join(L(s, 4, "#6E4A2C") for s in ("116,30 170,44 230,26", "128,48 180,52 222,40", "140,24 156,62", "200,24 190,64")))
    # Mushrooms and the web.
    for x, y, k, c in ((70, 338, 1.1, "#D9604A"), (98, 306, .8, "#D9604A"), (330, 246, .9, "#E9A84A")):
        f.shape(f"{x - 9 * k},{y}! {x + 9 * k},{y}! {x + 11 * k},{y + 32 * k} {x - 11 * k},{y + 32 * k}", "#F3E7D4", shade=(3, 4), line=4)
        f.shape(f"{x - 30 * k},{y + 4 * k}! {x - 22 * k},{y - 20 * k} {x},{y - 30 * k} {x + 22 * k},{y - 20 * k} {x + 30 * k},{y + 4 * k}!", c, shade=(4, 5), line=4, inner=S(oval(x - 8 * k, y - 12 * k, 5 * k), "#FFF3DC") + S(oval(x + 10 * k, y - 8 * k, 4 * k), "#FFF3DC"))
    for s in ("344,206 380,206 412,196", "350,206 384,240 408,262", "346,204 390,184 414,160", "370,196 370,206 366,222", "392,184 390,206 384,242"):
        f.ink(s, 3, "#E4E0F4")
    return f


def blind_seer():
    """A mole who has never seen the sky and reads the future with his fingertips."""
    f = Figure()
    fur, pink, red, earth, page = "#5C74B4", "#F2A7A0", "#D9384A", "#9A6B48", "#F2EBD6"
    f.shape("20,470 60,410 120,370 190,350 330,350 400,372 456,414 492,470 470,492 40,492", dark(earth, .25), rim=(4, 5))
    # Barrel of a body coming out of the hill, head tipped up as if listening.
    f.shape("120,420 116,310 146,220 210,170 300,170 366,220 392,310 390,420", fur, shade=(14, 15), inner=S("200,420 196,320 240,280 300,290 330,340 326,420", light(fur, .35)))
    f.turn(-8, 256, 180)
    f.shape("150,210 144,130 190,66 262,48 330,72 366,136 356,212 300,254 210,252", fur, shade=(13, 14))
    f.shape("350,150! 396,120 432,128! 414,146 446,166! 408,172 420,204! 372,186 346,186!", red, shade=(5, 6))
    f.shape("146,140 200,124 300,122 364,140! 366,184! 300,170 208,172 144,190", red, shade=(6, 7), inner=L("150,166 230,150 360,164", 5, dark(red, .4)))
    f.shape(oval(352, 162, 17, 21), red, shade=(4, 5))
    f.shape("176,206 194,176 236,168 268,184 276,216 246,242 204,242", light(fur, .45), shade=(6, 7))
    f.shape("192,190 204,166 230,164 244,184 230,204 206,206", pink, shade=(5, 6), inner=S(oval(212, 178, 7, 4), "#FFE3DC"))
    f.ink("200,222 222,230 248,218", 5)
    for s in ("180,212 140,206 112,214", "184,224 148,232 126,246", "276,232 300,236 322,250"):
        f.ink(s, 3.5, "#DCE4FF")
    f.shape("210,60! 214,34 236,18! 232,36 262,20! 254,38 278,36! 262,62! 236,68", fur, shade=(5, 5))
    f.turn()
    # The book: raised dots, no ink.
    f.shape("76,392! 252,414! 432,392! 444,462! 254,484! 64,462!", "#8A4A6A", shade=(5, 6))
    f.shape("88,376! 170,370 254,400! 254,470! 170,446 78,450!", page, shade=(4, 5), inner="".join(S(oval(x, y, 4.5), "#9A8FA8") for x, y in ((106, 394), (106, 408), (120, 394), (106, 432), (120, 420), (120, 432), (220, 404), (232, 420), (220, 434), (232, 448), (218, 450))))
    f.shape("420,376! 338,370 254,400! 254,470! 338,446 430,450!", page, shade=(6, 5), inner="".join(S(oval(x, y, 4.5), "#9A8FA8") for x, y in ((276, 412), (290, 408), (276, 428), (276, 444), (290, 440), (400, 392), (400, 406), (414, 392), (414, 420), (400, 434))))
    for w in ("128,292 116,340 134,372 176,380 200,356 196,312 166,286", flip("128,292 116,340 134,372 176,380 200,356 196,312 166,286", 254)):
        f.shape(w, fur, shade=(6, 7), rim=(4, 4))
    paw = "126,372 144,346 186,346 206,368 208,398 190,424 150,428 126,404"
    for w, m in ((paw, False), (flip(paw, 254), True)):
        fl = (lambda s: flip(s, 254)) if m else (lambda s: s)
        for s in ("128,398! 142,412! 118,436!", "142,412! 160,416! 142,446!", "160,416! 180,416! 170,448!", "180,412! 196,404! 200,440!", "194,398! 206,384! 226,416!"):
            f.shape(fl(s), "#FFF3DC", shade=(2, 3), rim=NO, line=4)
        f.shape(w, pink, shade=(6, 7), inner="".join(L(fl(s), 4, INK) for s in ("146,404 144,386", "164,408 163,388", "182,404 183,386")))
    # Clods along the edge.
    f.shape("16,476 40,446 76,452 100,470 140,466 170,478 220,474 262,484 310,474 352,480 390,466 430,468 462,450 496,476 480,496 256,500 30,496", earth, shade=(6, 7))
    for x, y, r in ((52, 420, 12), (462, 424, 14), (24, 440, 8)):
        f.shape(oval(x, y, r), earth, shade=(3, 4), line=4)
    return f


def astral_weaver():
    """A spider at her loom: eight legs, no hurry, and tonight's sky is half done."""
    f = Figure()
    skin, wood, night, gold, silk = "#8A6FD0", "#B57A48", "#27307E", "#FFE27A", "#DCE4FF"
    # Back legs, then her big starred abdomen.
    for s in ("300,130 420,40 482,150 452,236", "300,150 400,110 448,180 430,300"):
        for w in pair(s):
            f.shape(limb(w, [24, 20, 15, 7]), dark(skin, .25), shade=(4, 5), rim=(2, 3))
    f.shape("256,-6 334,8 372,66 344,130 256,156 168,130 140,66 178,8", "#4F4AA8", shade=(13, 14),
            inner=L("196,40 232,24 262,52 300,34 326,74", 3, gold) + "".join(S(burst(x, y, r, r * .45, 5), gold) for x, y, r in ((196, 40, 9), (232, 24, 7), (262, 52, 10), (300, 34, 7), (326, 74, 9))))
    # Loom.
    for x in (84, 392):
        f.shape(f"{x},196! {x + 36},196! {x + 36},470! {x + 52},490! {x - 16},490! {x},470!", wood, shade=(7, 6), inner=L(f"{x + 12},240 {x + 14},330", 4, "#7E5030") + L(f"{x + 24},360 {x + 22},440", 4, "#7E5030"))
    f.flat("122,226! 390,226! 390,340! 122,340!", "#3A3A62")
    for x in range(134, 388, 14):
        f.ink(f"{x},226 {x},344", 3, silk)
    f.shape("120,330! 392,330! 392,466! 120,466!", night, shade=(6, 7), rim=(3, 4),
            inner=S("120,420 200,396 300,430 392,404 392,470 120,470", "#46408F") + L("150,360 190,390 236,372 262,410 330,430 366,380 324,360", 4, silk)
            + "".join(S(burst(x, y, r, r * .42, 5), gold) for x, y, r in ((150, 360, 12), (190, 390, 9), (236, 372, 14), (262, 410, 9), (330, 430, 13), (366, 380, 10), (324, 360, 9))))
    f.shape("66,196! 446,196! 446,230! 66,230!", wood, shade=(5, 7), inner=L("90,214 200,212", 4, "#7E5030") + L("260,216 400,212", 4, "#7E5030"))
    f.shape("70,454! 442,454! 442,482! 70,482!", wood, shade=(5, 7))
    # Head: a tidy bun, spectacles for the first two eyes and none for the rest.
    f.shape("256,40 286,52 292,78 256,92 220,78 226,52", "#EDE4FF", shade=(5, 6), inner=L("234,70 256,56 280,66", 4, "#A99CD0"))
    f.shape("256,72 322,86 346,134 326,184 256,204 186,184 166,134 190,86", skin, shade=(11, 12), inner=S("164,140 176,84 256,66 336,84 348,140 316,104 256,92 196,104", "#EDE4FF"))
    for x, y, r in ((194, 128, 9), (318, 128, 9), (214, 110, 7), (298, 110, 7)):
        f.flat(oval(x, y, r, r * 1.1), INK)
        f.flat(oval(x - 2, y - 3, r * .35), "#FFFFFF")
    for x in (228, 284):
        f.shape(oval(x, 142, 24), "#FFFFFF", shade=NO, rim=NO, line=9)
        f.put(L(oval(x, 142, 24), 5, gold))
        f.flat(oval(x, 150, 11, 12), INK)
        f.flat(oval(x - 4, 145, 4), "#FFFFFF")
    f.ink("252,140 256,136 260,140", 5, gold)
    f.ink("238,180 256,187 274,180", 5)
    # Front legs come over the beam: comb on one side, shuttle on the other.
    for s in ("190,180 110,150 60,230 104,300", "196,190 150,190 140,250 178,316"):
        for w in pair(s):
            f.shape(limb(w, [24, 21, 17, 8]), skin, shade=(4, 5), rim=(3, 3))
    f.ink("334,316 300,330 270,328", 4, gold)
    f.shape("306,308! 336,296 372,300 392,312! 366,326 330,326", "#E8748A", shade=(4, 5), line=4, inner=S("330,304 366,304 366,320 330,320", gold))
    f.shape("320,296 334,290 346,302 336,316", skin, shade=(2, 3), line=4)
    return f


def cursed_samurai():
    """A crab wearing a drowned captain's helmet, and with it his grudge."""
    f = Figure()
    shell, pale, iron, gold, red = "#C93A3A", "#F2B08A", "#4B4478", "#E9B44C", "#FF5A4A"
    # Six walking legs, knees high.
    for s, w in (("170,330 60,270 10,400", [34, 28, 6]), ("180,360 84,330 52,456", [34, 28, 6]), ("204,384 130,390 112,490", [32, 26, 6])):
        for q in pair(s):
            f.shape(limb(q, w), dark(shell, .12), shade=(5, 6), inner=L(q.split()[1] + " " + q.split()[2], 4, dark(shell, .5), .6))
    # Shell with the captain's face pressed into it.
    f.shape("256,196 340,206 408,256 400,320 350,386 256,414 162,386 112,320 104,256 172,206", shell, shade=(14, 15),
            inner=S("150,350 200,326 312,326 362,350 330,400 256,420 182,400", pale) + "".join(both(q)(lambda s: S(s, dark(shell, .4))) for q in ("120,262 134,254 142,268 130,280", "134,300 146,296 150,310 138,316")))
    for q in pair("146,236! 190,238 240,272! 236,292 196,276 152,266"):
        f.shape(q, "#4A1F3A", shade=NO, rim=NO, line=4)
    for q in pair("164,284! 200,282 236,302! 222,324 184,318"):
        f.shape(q, "#FFF3D8", shade=NO, rim=NO, line=5)
    for x in (206, 306):
        f.flat(oval(x, 304, 9), "#C8241E")
        f.flat(oval(x, 304, 4), INK)
    f.shape("256,296 274,326 266,340 246,340 238,326", light(shell, .15), shade=(4, 5), line=4)
    f.shape("196,362! 256,350 316,362! 308,386 256,378 204,386!", "#FFF3D8", shade=NO, rim=NO, inner="".join(L(f"{x},346 {x},392", 4) for x in (216, 236, 256, 276, 296)))
    for q in pair("250,340! 220,334 180,346 150,376! 190,366 236,356"):
        f.shape(q, "#EDE6F2", shade=(3, 4), rim=NO, line=4)
    # Helmet: neck guard, bowl, brim and the two long horns.
    for q in pair("196,120! 120,140 66,196! 62,226! 96,236! 100,252! 140,250! 186,214!"):
        f.shape(q, iron, shade=(6, 8), inner=both("190,150 124,168 76,212")(lambda s: L(s, 6, red)) + both("190,184 140,200 100,238")(lambda s: L(s, 6, red)))
    f.shape("150,214! 156,130 200,72 256,56 312,72 356,130 362,214! 256,190", iron, shade=(12, 13),
            inner="".join(L(s, 5, dark(iron, .5)) for s in ("256,60 256,190", "214,72 196,196", "298,72 316,196", "176,104 160,190", "336,104 352,190")) + "".join(S(oval(x, y, 4), gold) for x, y in ((226, 120), (222, 150), (286, 120), (290, 150))))
    f.shape("130,226! 180,186 256,176 332,186 382,226! 330,214 256,206 182,214", gold, shade=(4, 5))
    for q in pair("246,176! 196,150 140,80 134,-16! 168,60 214,112 256,128!"):
        f.shape(q, gold, shade=(6, 7))
    f.shape("256,112 280,130 284,160 256,186 228,160 232,130", red, shade=(5, 6), inner=L("238,140 256,150 274,140", 5, "#FFE08A") + L("240,156 256,166 272,156", 5, "#FFE08A"))
    # Pincer raised in threat, and pincer round a sword.
    f.shape(limb("130,300 60,290 54,220", [36, 34, 28]), shell, shade=(6, 7))
    f.shape("76,226 28,214 2,160 14,96 44,66! 46,120! 62,140! 74,112! 92,84! 112,140 106,196", shell, shade=(8, 9), inner=S("30,190 60,200 90,180 80,210 50,214", pale))
    f.shape("470,206! 482,206! 508,20! 494,-26! 474,14!", "#DCE6F2", shade=(5, 3), rim=(3, 3), inner=L("488,10 474,196", 4, "#9FB0C8"))
    f.shape("450,200! 506,206! 504,222! 448,216!", gold, shade=(3, 4), line=4)
    f.shape("464,218! 486,220! 478,312! 456,310!", iron, shade=(4, 4), inner="".join(L(f"450,{y} 492,{y + 16}", 4, gold) for y in range(222, 312, 18)))
    f.shape(limb("382,300 440,320 462,290", [36, 34, 28]), shell, shade=(6, 7))
    f.shape("440,300 432,262 444,236 476,232 506,246 510,274! 492,264! 474,268! 494,282! 506,296! 484,316 456,318", shell, shade=(5, 6), inner=S("448,296 470,304 484,300 470,314 452,312", pale))
    return f


def storm_witch():
    """She makes the fog herself and is late every morning because of it."""
    f = Figure()
    dress, fogc, skin, hair, wood, cyan = "#4A58C8", "#B9C8F0", "#A9D0B4", "#EDE8F8", "#A9714A", "#9FF3FF"
    # Fog pouring out of the broom.
    f.shape("-20,378! -48,340 -20,296 18,304! 22,262 78,250 98,290! 134,272 172,300 164,334! 206,312 246,336 244,366! 290,350 332,376 318,414! 306,446 256,452 234,430! 216,476 152,480 138,446! 108,488 48,480 42,440! 4,456 -40,428 -20,378!", fogc, shade=(10, 14),
            inner=L("20,340 50,310 90,322 96,352 70,360", 6, "#8E9FDC") + L("150,390 190,372 226,392 214,414", 6, "#8E9FDC") + L("30,420 70,404 110,424", 6, "#8E9FDC"))
    # Cape and hair, blown straight back.
    f.shape("270,196! 200,186 120,216 66,200! 84,236! 50,254! 100,276! 92,302! 170,300 240,320 290,300", dark(dress, .15), shade=(8, 10), inner=L("250,220 170,232 90,230", 5, dark(dress, .5)) + L("250,250 180,266 110,276", 5, dark(dress, .5)))
    f.shape("300,130! 232,120 176,146 116,126! 142,158! 100,170! 150,190! 134,210! 206,206 270,222 316,190", hair, shade=(7, 8), inner=L("290,150 220,150 150,152", 5, "#B7AED6") + L("290,178 220,178 150,186", 5, "#B7AED6"))
    # Broom.
    f.shape("130,306! 470,262! 474,278! 134,324!", wood, shade=(3, 5))
    f.shape("150,300! 100,278 40,268 4,284! 26,296! 0,312! 28,322! 6,344! 40,346! 34,366! 96,356 152,330!", "#E3BC6C", shade=(6, 8), inner="".join(L(s, 4, "#9A6E34") for s in ("130,306 70,300 30,298", "130,316 80,322 34,324", "130,324 90,340 44,346")))
    f.shape("124,294! 142,292! 148,334! 130,336!", "#D9384A", shade=(3, 4))
    # Far boot, skirt, near stocking and boot.
    f.shape("214,254 280,238 336,262 348,304 312,342 250,346 206,322", dress, shade=(9, 11))
    f.shape(limb("302,320 370,348 356,402", [46, 38, 28]), "#F4EFFA", shade=(5, 7), inner="".join(L(s, 10, "#D9384A") for s in ("318,304 306,350", "346,312 326,364", "376,330 346,372", "386,354 340,374", "384,378 330,384")))
    f.shape("340,392! 378,386! 384,414 420,414 446,398! 440,434 412,450 350,450!", "#6A3F8A", shade=(5, 6), inner=L("346,404 380,398", 6, cyan))
    f.shape("286,262! 340,290 346,314! 318,336! 290,330! 262,350! 236,338! 214,340! 220,270", dress, shade=(8, 9), inner=L("300,276 320,310", 5, dark(dress, .5)) + L("262,280 268,336", 5, dark(dress, .5)))
    f.shape("262,184 318,182 344,220 336,270 286,286 240,264 244,216", dress, shade=(8, 10))
    f.shape("234,262! 336,268! 334,284! 238,282!", "#E9B44C", shade=(3, 4), line=4)
    f.shape(limb("286,206 324,266 392,262", [40, 34, 26]), light(dress, .12), shade=(6, 7))
    f.shape("376,258 392,244 418,248 426,266 414,284 386,282", skin, shade=(4, 5), inner=L("400,250 402,266", 4) + L("412,250 414,266", 4))
    # Profile: all nose and chin.
    f.shape("270,122 300,86 350,84 380,108! 424,126 440,152 424,160 390,154! 384,164! 400,178 398,196 374,206 336,204 300,192 278,164", skin, shade=(8, 10), inner=S(oval(366, 168, 14, 9), "#E8A0A0", .7))
    f.ink("386,164 368,170 352,160", 5)
    f.shape("376,170! 388,168! 384,182!", "#FFFFFF", shade=NO, rim=NO, line=3)
    f.flat(oval(424, 134, 5), dark(skin, .35))
    f.shape(limb("286,128 330,122 372,120", [12, 12, 12]), "#6A3F8A", shade=NO, rim=NO, line=4)
    f.shape(oval(358, 126, 24, 25), "#E9B44C", shade=(3, 4))
    f.shape(oval(360, 127, 15, 16), "#FFFFFF", shade=NO, rim=NO, line=4, inner=S("340,106! 380,106! 380,122! 340,116!", mix(skin, "#2A5A5A", .3)))
    f.flat(oval(366, 130, 6, 7), INK)
    # Hat, bent by the wind.
    f.shape("236,112! 280,60 210,40 132,52! 188,-6 288,-14 350,28 376,84!", dark(dress, .05), shade=(9, 11), inner=L("250,104 320,84 384,80", 18, "#D9384A") + L("210,18 250,30 290,60", 5, dark(dress, .5)))
    f.shape("214,132 236,102 320,78 400,66 420,78 384,100 300,122 240,142", dark(dress, .05), shade=(5, 7))
    # Fog lamp.
    f.glow(456, 332, 60, cyan, .8)
    f.ink("454,270 460,294", 5)
    f.shape("440,300! 484,300! 476,290 448,290", "#E9B44C", shade=(3, 4), line=4)
    f.shape("440,302! 484,302! 492,352! 432,352!", "#E6FFFF", shade=(5, 6), line=4, inner=S("462,310 474,334 462,350 450,334", cyan))
    f.shape("428,350! 496,350! 490,366! 434,366!", "#E9B44C", shade=(3, 4), line=4)
    return f


def plague_doctor():
    """The rat brought the plague; the rat also happens to sell the cure."""
    f = Figure()
    coat, fur, lea, green, pink = "#5B5A8C", "#A08E88", "#B98A54", "#9CFF7A", "#F0A6A8"
    f.shape(limb("150,440 80,480 20,440 34,380 -6,350", [22, 18, 14, 10, 5]), pink, shade=(4, 5), inner="".join(L(s, 3, dark(pink, .4)) for s in ("90,460 86,486", "56,452 40,478", "30,430 10,440", "24,410 44,404")))
    for x in (190, 286):
        f.shape(f"{x - 26},440! {x + 26},440! {x + 30},466 {x + 66},476 {x + 72},492! {x - 30},492!", "#7A4A34", shade=(5, 5))
    # Hunched coat with a long tail.
    f.shape("150,250 170,190 230,166 300,180 336,230 332,330 344,456! 300,440! 262,462! 216,444! 170,464! 110,470! 134,380", coat, shade=(13, 14),
            inner=L("300,250 296,340 306,440", 5, dark(coat, .5)) + "".join(S(oval(316, y, 5), "#E9B44C") for y in (270, 306, 342, 378)))
    f.shape(ribbon("156,238 230,290 326,322", [14, 14, 14]), "#7A4A34", shade=(3, 4), line=4)
    f.shape("150,340! 238,330! 246,404! 158,414!", "#A9714A", shade=(6, 7), inner=S("146,336! 240,326! 244,362! 200,376 152,370!", "#C98A58"))
    for x, c in ((168, "#FF7A8A"), (192, "#7AD8FF"), (216, "#FFD86A")):
        f.shape(f"{x - 8},340! {x - 8},318! {x - 5},318! {x - 5},304! {x + 6},304! {x + 6},318! {x + 9},318! {x + 9},338!", c, shade=(3, 3), rim=(2, 2), line=4)
    f.shape(limb("266,212 330,300 262,336", [44, 38, 28]), dark(coat, .15), shade=(6, 7), rim=NO)
    # Collar and rat.
    f.shape("186,180! 240,214 310,226 352,206! 356,240! 300,262 220,246 168,216!", "#7E7CB4", shade=(5, 7))
    f.shape("206,132 156,122 132,84 152,46 196,46 226,84", pink, shade=(6, 7), inner=S("196,120 164,108 150,82 166,62 194,70 210,96", dark(pink, .15)))
    f.shape("196,150 220,96 280,84 336,112 392,150 436,166 446,184 430,198 372,214 300,226 234,212", fur, shade=(10, 12), inner=S("280,230 330,198 390,190 440,190 430,216 340,236", "#DCCFC4"))
    f.shape("430,160 450,158 458,174 446,188 428,180", pink, shade=(3, 4), line=4)
    f.shape("394,196! 418,193! 418,222! 398,224!", "#FFF3C8", shade=(3, 3), rim=NO, line=4, inner=L("407,196 408,224", 3))
    f.ink("434,194 390,206 344,204 326,192", 5)
    for s in ("410,180 448,206 476,206", "408,176 456,190 486,182", "404,184 430,220 456,230"):
        f.ink(s, 3, "#F3E7DA")
    f.shape("306,152! 334,138 356,152! 346,168 320,168", "#FFF0B0", shade=NO, rim=NO, line=4.5)
    f.flat(oval(338, 155, 7, 8), INK)
    f.ink("296,146! 330,132 362,146!", 7)
    # The mask, pushed up on his forehead, still looks more trustworthy.
    f.shape(ribbon("204,146 262,134 326,92", [10, 10, 10]), "#7A4A34", shade=NO, rim=NO, line=4)
    f.shape("238,96 262,56 312,46 352,40 410,4 452,-34! 446,24 404,80 352,112 306,124 262,120", lea, shade=(8, 10),
            inner=L("330,96 390,60 440,-10", 4, "#7A5230") + "".join(L(f"{x},{y} {x + 8},{y + 9}", 4, "#7A5230") for x, y in ((348, 76), (370, 62), (392, 46), (412, 28))))
    f.shape(oval(304, 82, 27), "#E9B44C", shade=(4, 5))
    f.shape(oval(305, 83, 17), green, shade=(5, 6), line=4, inner=L("296,78 306,70", 5, "#FFFFFF"))
    f.shape("154,62! 176,-10 218,-42 266,-34 280,8 268,50! 210,72!", coat, shade=(8, 10), inner=L("156,48 214,54 276,30", 16, green))
    f.shape("104,96 130,64 210,56 270,28 306,26 300,50 236,88 160,108", coat, shade=(5, 7))
    # The merchandise.
    f.glow(420, 326, 80, green, .6)
    f.shape(limb("214,226 270,326 372,336", [48, 42, 30]), coat, shade=(7, 8))
    f.shape("340,314! 366,308! 370,360! 344,362!", "#E9B44C", shade=(3, 4), line=4)
    f.shape("402,262! 432,262! 432,294 464,326 456,370 416,382 378,366 372,324 402,292", "#E9FFE6", shade=NO, line=5, inner=S("360,326 400,316 440,328 480,318 470,390 370,390", green) + S(oval(404, 346, 6), "#EFFFE8") + S(oval(428, 356, 8), "#EFFFE8") + L("440,312 450,330", 5, "#FFFFFF"))
    f.shape("398,246! 436,246! 434,268! 400,268!", "#A9714A", shade=(3, 4), line=4)
    f.shape("360,326 376,312 398,318 402,334 394,352 368,354", fur, shade=(4, 5), inner=L("380,322 398,324", 4) + L("378,338 398,338", 4))
    return f


def dark_cavalry():
    """A ghost charge that has not been told the war ended: the horse is keen, the rider hangs on."""
    f = Figure()
    horse, flame, steel, plum, gold = "#6478C8", "#8FD4FF", "#B9C4E4", "#5A3E86", "#E9B44C"
    far = dark(horse, .35)
    # Tail and cloak in the slipstream.
    f.shape("112,262! 60,240 24,262 -36,240! 0,280 -30,300! 16,304 0,334! 56,316 116,304!", flame, shade=(6, 8), inner=L("100,276 50,272 10,276", 5, "#4F8FD0") + L("100,292 60,296 20,316", 5, "#4F8FD0"))
    # Far legs.
    f.shape(limb("140,300 164,366 112,392 104,446", [62, 34, 20, 14]), far, rim=NO)
    f.shape("90,440! 118,440! 124,466! 84,470!", dark(steel, .4), rim=NO, shade=(3, 4))
    f.shape(limb("326,316 384,384 330,410 306,398", [54, 28, 20, 16]), far, rim=NO)
    f.shape("314,386! 322,412! 296,424! 286,398!", dark(steel, .4), rim=NO, shade=(3, 4))
    # Barrel, neck, head stretched forward.
    f.shape("104,282 124,240 190,232 270,240 330,230 370,268 356,326 300,350 220,336 150,348 108,326", horse, shade=(12, 14))
    f.shape("300,250 342,190 386,150 424,170 420,210 392,270 350,320", horse, shade=(9, 10))
    f.shape("400,140! 382,100 330,92 290,64! 296,100 246,104! 276,130 226,148! 268,166 236,196! 290,196 270,228! 320,226 376,180!", flame, shade=(6, 8), inner=L("380,130 330,124 300,116", 5, "#4F8FD0") + L("366,154 310,156 280,160", 5, "#4F8FD0") + L("344,184 306,192", 5, "#4F8FD0"))
    f.shape("382,176 386,134 416,120 452,140 494,190 504,216 490,232 466,230 440,212 412,210", horse, shade=(7, 8))
    f.shape("400,128! 402,92 416,76! 428,98 426,128!", horse, shade=(4, 5))
    f.shape("406,124! 436,122! 470,160 494,196! 470,204! 442,178! 414,172!", steel, shade=(5, 6), inner=L("430,132 476,192", 4, "#7F8CB8"))
    f.shape("424,146! 442,146 450,160! 434,162!", "#FFFFFF", shade=NO, rim=NO, line=4)
    f.flat(oval(441, 153, 4), INK)
    f.flat(oval(490, 214, 4, 3), INK)
    f.ink("492,226 474,220 462,212", 4)
    # Caparison and near legs.
    f.shape(limb("134,296 126,366 60,372 6,424", [84, 46, 24, 16]), horse, shade=(7, 9))
    f.shape("-10,410! 14,424! 4,452! -26,434!", steel, shade=(3, 4))
    f.shape(limb("336,300 416,338 440,396 474,424", [66, 32, 20, 16]), horse, shade=(7, 9))
    f.shape("466,410! 482,416! 500,444! 464,444!", steel, shade=(3, 4))
    f.shape("150,238! 286,240! 300,356! 278,340! 256,364! 234,342! 210,362! 190,340! 166,356!", plum, shade=(8, 10), inner=L("150,322 220,326 300,322", 7, gold) + S(burst(196, 286, 20, 9, 4), gold))
    f.shape("304,250! 330,236! 376,290 368,338! 338,350! 310,310!", plum, shade=(6, 8), inner=L("322,240 350,290 344,346", 6, gold))
    f.ink("392,206! 340,232! 282,214!", 6, gold)
    f.ink("390,190! 400,212! 446,206!", 6, gold)
    # Rider, half out of the saddle.
    f.shape("224,96! 150,92 96,124 26,96! 58,140 14,164! 70,184 58,214! 130,204 200,222! 244,170", "#8A4FB8", shade=(8, 10), inner=L("210,120 140,132 80,136", 5, "#5A2E86") + L("210,150 150,168 96,184", 5, "#5A2E86"))
    f.shape("164,240! 172,216 220,214 292,222! 300,240! 276,250 190,252", "#8A5A44", shade=(5, 6))
    f.shape(limb("222,216 278,262 236,316", [44, 36, 26]), steel, shade=(6, 7))
    f.shape(oval(276, 260, 17), steel, shade=(4, 5), line=4)
    f.shape("222,306! 250,310! 252,326 280,336 278,350! 220,348!", steel, shade=(4, 5))
    f.shape("196,212 198,150 230,108 282,114 296,156 268,226 230,234", plum, shade=(8, 10), inner=L("214,206 270,216", 9, gold))
    # Lance under the arm.
    f.shape("90,200! 92,186! 380,98! 500,52! 388,118!", "#E8D8B0", shade=(3, 5), inner="".join(L(f"{x},{220 - x * .31} {x + 24},{180 - x * .31}", 7, "#D9384A") for x in range(320, 460, 34)))
    f.shape("316,104! 336,130 340,148! 300,156! 296,126!", gold, shade=(4, 5))
    f.shape(limb("230,138 238,196 296,146", [40, 34, 28]), steel, shade=(6, 7))
    f.shape("276,140 290,124 312,130 316,148 304,164 284,160", steel, shade=(4, 5), inner=L("296,130 304,146", 4) + L("286,136 294,154", 4))
    f.shape(oval(228, 132, 27, 24), plum, shade=(5, 6), inner=L("206,140 226,152 250,144", 5, gold))
    # Helm with a cheerful grin of slots.
    f.shape("240,38! 200,20 150,30 116,10! 126,46! 96,54! 150,72 210,74!", "#D9384A", shade=(6, 7), inner=L("226,52 180,46 140,44", 5, "#8A1F3A"))
    f.shape("232,106! 224,60 252,28 292,30 318,58 330,86! 312,116! 262,124!", steel, shade=(8, 9), inner=L("258,40 262,118", 5, "#7F8CB8"))
    f.shape("276,62! 324,68! 326,80! 278,78!", INK, shade=NO, rim=NO, line=3)
    f.flat(oval(302, 72, 7, 5), flame)
    for x in (284, 296, 308):
        f.ink(f"{x},92 {x + 2},108", 5)
    return f


def abyss_warlock():
    """He went down for forbidden knowledge and evolved a reading lamp."""
    f = Figure()
    skin, belly, cyan, sucker, robe = "#2F7FA8", "#A8D8DC", "#6AF4FF", "#F0B8C8", "#7A4FA8"
    # Tentacles on the floor.
    for s, w in (("200,380 120,420 60,480 14,452 34,420", [70, 50, 34, 20, 10]), ("310,380 392,420 446,484 500,452 478,422", [70, 50, 34, 20, 10]), ("230,390 186,456 210,496 250,476", [64, 44, 28, 12]), ("290,390 330,450 312,494 274,488", [64, 44, 28, 12])):
        f.shape(limb(s, w), skin, shade=(6, 8), inner=S(ribbon(s, w, .3, 1.0) if s[:3] in ("200", "230") else ribbon(s, w, -1.0, -.3), sucker, .9))
    # Kelp collar and round body.
    f.shape("256,250 370,268 440,330! 408,336! 420,384! 376,372! 366,420! 322,396! 296,436! 256,404! 216,436! 190,396! 146,420! 136,372! 92,384! 104,336! 72,330! 142,268", robe, shade=(9, 11), inner="".join(L(s, 5, dark(robe, .5)) for s in ("180,300 130,360", "210,320 180,390", "256,330 256,400", "302,320 332,390", "332,300 382,360")))
    # Fins behind the head like a high collar.
    for q in pair("120,210! 40,130 14,60! 60,84 80,60! 98,100 130,90! 150,150!"):
        f.shape(q, robe, shade=(6, 7), inner=both("130,190 90,130 50,84")(lambda s: L(s, 5, dark(robe, .5))) + both("138,170 116,130 100,100")(lambda s: L(s, 5, dark(robe, .5))))
    # Fishing rod of light.
    f.glow(390, 40, 78, cyan, .8)
    f.shape(limb("244,110 230,20 310,-24 376,16", [22, 16, 12, 8]), skin, shade=(4, 5))
    f.shape(oval(390, 40, 26), "#E8FFFF", shade=(6, 7), inner=S(oval(396, 48, 16), cyan))
    f.shape("256,80 340,88 408,140 426,220 394,300 320,344 256,352 192,344 118,300 86,220 104,140 172,88", skin, shade=(15, 16),
            inner=S("90,250 160,300 352,300 422,250 400,360 256,380 112,360", belly) + "".join(S(oval(x, y, r), dark(skin, .35)) for x, y, r in ((160, 124, 9), (184, 108, 5), (346, 118, 8), (370, 140, 6), (256, 104, 6))))
    # The underbite.
    f.shape("110,206! 170,232 256,240 342,232 402,206! 400,270 340,316 256,326 172,316 112,270", "#5A1440", shade=NO, rim=NO, inner=S("170,320 200,284 256,274 312,284 342,320 256,340", "#D9486A"))
    for x, h in ((136, 28), (168, 46), (204, 34), (240, 50), (278, 36), (314, 48), (348, 32), (378, 22)):
        y = 240 - 30 * ((x - 256) / 140) ** 2
        f.shape(f"{x - 12},{y - 8}! {x + 12},{y - 8}! {x + 2},{y + h}!", "#F4FBE8", shade=(3, 0), rim=NO, line=4)
    for x, h in ((122, 40), (150, 60), (186, 44), (222, 66), (258, 46), (296, 64), (330, 44), (364, 58), (390, 38)):
        y = 322 - 58 * ((x - 256) / 140) ** 2
        f.shape(f"{x - 12},{y + 4}! {x + 12},{y + 4}! {x - 2},{y - h}!", "#F4FBE8", shade=(3, 0), rim=NO, line=4)
    f.shape("112,262! 172,312 256,324 340,312 400,262! 398,306 340,350 256,360 172,350 114,306", belly, shade=(5, 7), inner="".join(S(oval(x, 338 - abs(x - 256) * .12, 4), "#5F9FB4") for x in (190, 230, 280, 320)))
    # Small tired scholar's eyes.
    for q, x in zip(pair("148,178 160,146 196,140 220,164 212,194 172,202"), (188, 324)):
        f.shape(q, light(skin, .12), shade=(4, 5))
    for x, d in ((186, 5), (326, 5)):
        f.shape(oval(x, 174, 22, 19), "#F8FFE0", shade=NO, rim=NO, line=4.5, inner=S(f"{x - 30},150! {x + 30},150! {x + 30},166! {x - 30},166!", dark(skin, .1)) + L(f"{x - 30},167 {x + 30},167", 5))
        f.flat(oval(x + d, 177, 7), INK)
    # Tentacle arms: a book held up to the lamp and a pointing tip.
    f.shape("376,128! 432,150 440,152! 500,108! 516,216! 450,262! 440,262! 388,238!", "#8A2F5A", shade=(5, 6))
    f.shape("384,136! 434,158! 442,250! 394,228!", "#F2EBD6", shade=(3, 4), rim=NO, line=4, inner="".join(L(f"{396 + n},{164 + 16 * n} {426 + n},{178 + 16 * n}", 4, "#8A7FA8") for n in range(4)))
    f.shape("434,158! 494,118! 506,210! 442,250!", "#F2EBD6", shade=(3, 4), rim=NO, line=4, inner=L("452,176 484,154", 4, "#8A7FA8") + L(burst(476, 192, 14, 6, 5), 4, "#D9486A"))
    f.shape(limb("352,360 440,370 480,300 446,240 430,222", [48, 38, 30, 20, 10]), skin, shade=(6, 7), inner="".join(S(oval(x, y, 5), sucker) for x, y in ((430, 372), (456, 352), (470, 326), (472, 300), (462, 272))))
    f.shape(limb("160,360 74,362 30,310 52,262 78,276", [48, 38, 28, 18, 9]), skin, shade=(6, 7), inner="".join(S(oval(x, y, 5), sucker) for x, y in ((90, 362), (62, 350), (44, 328), (38, 304))))
    return f


def crimson_knight():
    """The black knight of a chess set, tired of moving in an L."""
    f = Figure()
    ebony, red, gold, steel, ivory = "#5E4F92", "#C8324A", "#E9B44C", "#C4CCE0", "#F2EBD6"
    # Turned base.
    f.shape("112,490! 108,456 140,436 372,436 404,456 400,490!", ebony, shade=(12, 9), inner=L("108,466 404,466", 7, gold))
    f.shape("150,438! 166,406 346,406 362,438!", ebony, shade=(9, 7))
    f.shape("180,408! 204,352 206,300 306,300 308,352 332,408!", ebony, shade=(12, 10), inner=L("190,392 322,392", 6, gold) + L("226,310 222,390", 7, "#8F7FC8"))
    # Cloak hung from the shoulder.
    f.shape("300,256! 392,268 446,330 470,440! 432,424! 412,456! 380,430! 352,446! 316,380", red, shade=(9, 11), inner=L("380,290 420,360 432,420", 5, dark(red, .5)) + L("340,300 372,370 380,428", 5, dark(red, .5)))
    # Horse's neck and head, carved.
    f.shape("356,300! 380,220 372,130 330,60! 340,40! 306,34! 310,10! 276,24! 262,-8! 240,40 330,140 300,300", red, shade=(8, 9), inner="".join(L(s, 5, dark(red, .5)) for s in ("300,60 340,56", "320,100 356,96", "334,150 374,150", "334,200 380,200", "326,250 370,254")))
    f.shape("176,306! 188,250 232,206 236,178! 196,196 150,212 118,206 96,176 104,146 150,104 184,62 232,36 284,58 328,120 344,200 336,306!", ebony, shade=(15, 16),
            inner=L("236,178 270,170 286,140", 6, dark(ebony, .5)) + L("300,90 322,160 318,240", 7, "#8F7FC8"))
    f.shape("206,64! 200,10 224,-20! 250,14 252,56!", ebony, shade=(6, 7), inner=S("216,52 214,16 224,2 236,20 238,48", red))
    # Barding: plates down the neck, faceplate over the nose.
    for y, a, b in ((250, 200, 340), (210, 232, 346), (170, 262, 344)):
        f.shape(f"{a},{y}! {(a + b) / 2},{y + 16} {b},{y - 4}! {b + 4},{y + 40}! {(a + b) / 2},{y + 58} {a - 14},{y + 42}!", steel, shade=(6, 8), inner=L(f"{a - 10},{y + 34} {(a + b) / 2},{y + 49} {b},{y + 32}", 5, gold))
    f.shape("240,56! 196,72 158,114 118,152! 130,184! 176,160! 216,142! 252,108!", steel, shade=(6, 8), inner=L("226,72 170,124 126,166", 5, "#8590B4"))
    f.shape("184,108! 216,92 230,104! 214,122 192,124!", "#2A1838", shade=NO, rim=NO, line=4)
    f.flat(oval(208, 109, 9, 7), "#FF4A5A")
    f.flat(oval(206, 107, 3), "#FFE0D0")
    f.flat(oval(114, 178, 6, 5), INK)
    f.ink("104,196 130,192 156,180", 5)
    # Checkered shield.
    f.shape("22,250! 96,262 166,246! 170,340 140,400 96,430! 48,396 20,336", ivory, shade=(9, 11),
            inner="".join(S(f"{x},{y}! {x + 38},{y}! {x + 38},{y + 38}! {x},{y + 38}!", ebony) for i, x in enumerate(range(20, 172, 38)) for j, y in enumerate(range(240, 430, 38)) if (i + j) % 2))
    f.put(L("22,250! 96,262 166,246! 170,340 140,400 96,430! 48,396 20,336 22,250!", 14) + L("22,250! 96,262 166,246! 170,340 140,400 96,430! 48,396 20,336 22,250!", 7, gold))
    f.shape("152,262 196,252 226,280 220,322 180,336 150,312", steel, shade=(7, 8), inner=L("158,310 188,322 214,304", 5, gold))
    # Sword arm.
    f.shape(limb("340,292 412,330 430,262", [48, 42, 34]), ebony, shade=(6, 8))
    f.shape("306,276 336,250 378,262 388,300 356,326 316,316", steel, shade=(7, 8), inner=L("314,302 344,312 378,294", 5, gold))
    f.shape("414,190! 442,190! 446,-10! 430,-44! 410,-10!", steel, shade=(8, 4), inner=L("429,0 428,186", 6, red))
    f.shape("376,206! 382,186! 474,186! 480,206!", gold, shade=(4, 5))
    f.shape("420,206! 438,206! 438,290! 420,290!", "#8A3A3A", shade=(3, 3), line=4)
    f.shape(oval(429, 298, 13), gold, shade=(3, 4), line=4)
    f.shape("402,226 414,212 444,212 458,228 456,258 440,270 414,268 402,254", steel, shade=(5, 6), inner=L("404,232 432,230", 4) + L("404,246 432,246", 4) + L("414,262 432,260", 4))
    return f


def royal_assassin():
    """The ermine trim on the crown is not trim. It is a stoat, and it has been waiting for the coronation."""
    f = Figure()
    fur, tip, velvet, gold, red, steel, sat = "#F4F0F6", "#4A3568", "#8A46B8", "#FFCB45", "#D9384A", "#D3DEEE", "#A8324E"
    # Cushion.
    f.shape("38,440! 70,398 160,412 256,404 352,412 442,398 474,440! 462,470 478,500! 380,486 256,494 132,486 34,500! 50,470", sat, shade=(12, 13), inner=L("80,430 170,444 256,440 342,444 432,430", 6, dark(sat, .5)) + L("60,474 170,462 256,466 342,462 452,474", 6, gold))
    for x in (34, 478):
        f.shape(oval(x, 498, 12), gold, shade=(3, 4), line=4)
        f.shape(f"{x - 9},506! {x + 9},506! {x + 15},538! {x},530! {x - 15},538!", gold, shade=(3, 4), line=4)
    # Crown: velvet caps between gold points, and a jewelled band.
    f.shape("76,300! 66,200 110,130 196,100 282,130 326,200 316,300!", velvet, shade=(14, 15), inner="".join(L(s, 6, dark(velvet, .5)) for s in ("130,290 120,210 150,140", "196,290 196,120", "262,290 272,210 242,140")))
    f.shape("70,322! 24,120! 96,206! 118,72! 164,190! 196,34! 228,190! 274,72! 296,206! 368,120! 322,322!", gold, shade=(10, 11))
    for x, y, r in ((24, 112, 19), (118, 62, 20), (196, 20, 24), (274, 62, 20), (368, 112, 19)):
        f.shape(oval(x, y, r), "#FFE28A", shade=(5, 6))
    f.shape("62,270! 196,288 330,270! 326,346! 196,366 66,346!", gold, shade=(8, 9), inner=L("62,284 196,302 330,284", 5, "#A8702A"))
    for x, y, c in ((104, 312, "#5FD0F0"), (150, 320, red), (196, 324, "#5FD0F0"), (242, 320, red), (288, 312, "#5FD0F0")):
        f.shape(f"{x},{y - 17}! {x + 14},{y}! {x},{y + 17}! {x - 14},{y}!", c, shade=(3, 4), line=4)
    # The trim: tail, long body, and hind feet nobody ever noticed.
    f.shape(limb("110,376 40,372 8,310 34,250 14,196", [58, 50, 44, 40, 10]), fur, shade=(8, 9), inner=S(ribbon("44,282 34,240 12,190", [90, 90, 60]), tip))
    f.shape("76,338 170,356 256,358 342,350 420,316 452,356 432,408 342,430 256,434 170,430 84,412 60,372", fur, shade=(12, 15),
            inner="".join(S(f"{x},{y}! {x + 7},{y + 12} {x},{y + 26} {x - 7},{y + 12}", tip) for x, y in ((118, 356), (164, 384), (208, 364), (250, 392), (294, 366), (338, 390))))
    for x in (124, 176):
        f.shape(f"{x - 22},432 {x - 18},412 {x + 6},408 {x + 24},420 {x + 22},438 {x},442", fur, shade=(4, 5), inner=L(f"{x + 6},428 {x + 7},438", 4) + L(f"{x - 6},430 {x - 6},440", 4))
    # Its other end rears up with a knife.
    f.shape(limb("398,384 446,320 420,230 404,180", [88, 84, 70, 62]), fur, shade=(11, 12))
    f.shape("364,96 340,62 356,32 386,40 396,76", fur, shade=(5, 6), inner=S("370,88 354,62 364,46 380,54 386,78", "#F2A7B8"))
    f.shape("444,98 452,54 484,46 496,74 474,106", fur, shade=(5, 6), inner=S("456,94 460,66 478,58 484,74 470,98", "#F2A7B8"))
    f.shape("416,68 462,82 484,122 470,160 432,196 402,212 372,204 342,186 336,162 346,118 374,80", fur, shade=(10, 12))
    f.shape("344,122! 376,84 420,72 462,86 484,120! 474,156! 436,150 404,154 372,142 340,152!", red, shade=(7, 8))
    f.shape("478,112! 520,96 548,112! 526,126 542,152! 506,150 474,142!", red, shade=(5, 6))
    f.shape("350,120! 372,112 388,126! 374,140 356,136!", "#FFF6D8", shade=NO, rim=NO, line=4)
    f.shape("414,130! 432,114 456,120! 448,138 426,142!", "#FFF6D8", shade=NO, rim=NO, line=4)
    f.flat(oval(368, 127, 5, 8), INK)
    f.flat(oval(430, 129, 5, 8), INK)
    f.shape("350,166 364,160 376,168 370,180 354,180", tip, shade=(3, 3), rim=(2, 2), line=4)
    f.ink("364,182 374,194 398,190 414,178", 5)
    f.shape("392,190! 402,188! 399,204!", "#FFFFFF", shade=NO, rim=NO, line=3)
    f.shape("382,214! 420,224 456,206! 464,226! 422,248 380,238!", gold, shade=(4, 5), line=4)
    f.shape(limb("448,262 500,300 496,250", [42, 36, 28]), fur, shade=(6, 7))
    f.shape("484,206! 506,206! 514,112! 498,64! 480,110!", steel, shade=(6, 4), inner=L("497,84 495,204", 4, "#93A4C2"))
    f.shape("462,202! 528,206! 526,222! 462,218!", gold, shade=(3, 4), line=4)
    f.shape("474,252 474,230 488,220 508,222 520,236 516,256 498,266", fur, shade=(4, 5), inner=L("476,236 498,236", 4) + L("476,250 498,250", 4))
    f.shape(limb("404,276 356,300 330,268", [40, 34, 28]), fur, shade=(6, 7))
    f.shape("312,268 312,244 328,236 346,244 350,264 338,280", fur, shade=(4, 5), inner=L("324,240 326,254", 4) + L("336,240 337,254", 4))
    return f


def glad_juggernaut():
    """An elephant in brick-patterned plate: the arena stopped building a gate the day he was hired."""
    f = Figure()
    hide, brick, mortar, gold, steel = "#A392BE", "#B85A3A", "#F0C9A0", "#FFD27A", "#B9C4DC"
    # Legs like gateposts.
    for q in pair("108,350! 236,350! 236,470 228,490! 110,490! 100,470"):
        f.shape(q, hide, shade=(9, 9), inner=both("104,430 170,440 240,430")(lambda s: L(s, 5, dark(hide, .4))))
    for q in pair("104,396! 238,396! 236,440! 170,452 104,440!"):
        f.shape(q, gold, shade=(6, 7), inner=both("120,418 224,418")(lambda s: L(s, 5, "#A8702A")))
    for x in (124, 154, 184, 328, 358, 388):
        f.shape(f"{x - 14},490! {x - 14},476 {x},468 {x + 14},476 {x + 14},490!", "#F3E4DA", shade=(2, 3), rim=NO, line=4)
    # Ears: two tower shields.
    for q in pair("176,70! 60,44 -14,92! -26,200 0,300 44,336! 130,310 186,250!"):
        f.shape(q, hide, shade=(8, 10))
    for q in pair("150,86! 66,68 4,104! -4,200 16,280 50,314! 118,290 158,240!"):
        f.shape(q, brick, shade=(8, 10), inner=both("150,86! 66,68 4,104! -4,200 16,280 50,314! 118,290 158,240! 150,86!")(lambda s: L(s, 20, gold)) + both("4,190 80,184 154,170")(lambda s: L(s, 8, gold)))
    for x in (76, 436):
        f.shape(oval(x, 186, 32), steel, shade=(6, 7))
        f.shape(f"{x - 14},186! {x},146! {x + 14},186! {x},204", steel, shade=(4, 5), line=4)
    # A wall for a chest.
    rows = "".join(L(f"80,{y} 430,{y}", 5, mortar) + "".join(L(f"{x},{y} {x},{y + 34}", 5, mortar) for x in range(100 + 28 * (n % 2), 430, 56)) for n, y in enumerate(range(224, 400, 34)))
    f.shape("150,232 256,206 362,232 412,300 404,384! 330,404 256,408 182,404 108,384! 100,300", brick, shade=(16, 14), inner=rows)
    f.shape("108,376! 256,394 404,376! 408,410! 256,430 104,410!", "#7A4A34", shade=(5, 6), inner="".join(S(oval(x, 402 - abs(x - 256) * .1, 6), gold) for x in (136, 176, 336, 376)))
    # Left fist, planted.
    f.shape(limb("134,268 58,330 78,408", [78, 70, 60]), hide, shade=(9, 11))
    f.shape("38,352! 112,336! 116,378! 48,394!", gold, shade=(6, 7), inner=L("50,374 108,360", 5, "#A8702A"))
    f.shape("40,404 62,388 104,388 122,410 114,444 76,454 44,438", hide, shade=(6, 7), inner=L("62,420 62,446", 5) + L("82,424 82,450", 5) + L("102,420 102,444", 5))
    f.shape(limb("378,268 462,304 400,366", [78, 70, 60]), hide, shade=(9, 11))
    # Mace.
    f.shape("364,250! 382,242! 486,430! 468,440!", "#8A5A3A", shade=(4, 4), line=4.5)
    f.shape(burst(476, 440, 62, 42, 10, 10), steel, shade=(7, 8))
    f.shape(oval(476, 440, 38), steel, shade=(7, 8), line=4)
    # Head.
    f.shape("256,34 334,52 364,120 346,196 306,236 256,244 206,236 166,196 148,120 178,52", hide, shade=(13, 14))
    for q in pair("200,206! 168,238 140,292 146,330! 184,308 214,270 232,236!"):
        f.shape(q, "#FFF3D8", shade=(6, 7))
    for q in pair("150,296! 168,316 180,310! 146,344! 134,330!"):
        f.shape(q, gold, shade=(3, 4), line=4)
    trunk, wd = "256,150 256,250 276,336 346,376 414,354 428,316 398,300", [78, 70, 60, 50, 42, 36, 28]
    f.shape(limb(trunk, wd), hide, shade=(10, 12), inner="".join(L(s, 4, dark(hide, .42)) for s in ("226,196 256,204 286,196", "224,226 256,236 288,226", "226,258 258,266 288,254", "234,290 262,296 290,280", "250,322 274,318 298,302", "282,352 296,338 310,322", "326,390 332,370 332,354")))
    f.shape("150,122! 152,60 204,16 256,6 308,16 360,60 362,122! 306,100 256,122! 206,100", gold, shade=(10, 12), inner=both("160,96 206,78 250,98")(lambda q: L(q, 5, "#A8702A")) + L("256,10 256,120", 7, "#A8702A"))
    f.shape("236,18! 246,-34 256,-46 266,-34 276,18! 268,60! 244,60!", brick, shade=(5, 6))
    for x, a, b in ((196, -.3, .2), (316, .2, -.3)):
        f.shape(oval(x, 144, 19, 15), "#FFF6E0", shade=NO, rim=NO, line=4.5)
        f.flat(oval(x + (4 if x < 256 else -4), 146, 7), INK)
        f.ink(f"{x - 26},{144 + 40 * a:.0f} {x + 26},{144 + 40 * b:.0f}", 10)
    f.ink("178,168 194,174 212,168", 4, dark(hide, .5))
    f.ink("300,168 318,174 334,168", 4, dark(hide, .5))
    return f


def shadow_mercenary():
    """Paid by the hour, invisible by the quarter: the back half of him is already a branch."""
    f = Figure()
    skin, pale, pink, bark, leaf, wood = "#8A5CD8", "#D8B8FF", "#FF5FAE", "#A9714A", "#7FB06A", "#C98A54"
    f.shape("-50,392! 60,372 180,398 320,376 440,390 540,356! 548,382! 450,420 330,412 190,434 70,408 -44,424!", bark, shade=(7, 9), inner="".join(L(s, 4, "#6E4A2C") for s in ("0,396 80,388 140,400", "220,412 300,398", "360,394 450,402")))
    f.shape("-20,380 -50,350 -40,320 -8,346", leaf, shade=(4, 5), line=4.5, inner=L("-40,330 -14,374", 3.5, "#4A7A42"))
    f.shape("470,394 520,410 530,446 484,432", leaf, shade=(4, 5), line=4.5, inner=L("478,400 522,438", 3.5, "#4A7A42"))
    # Tail, the giveaway: a spiral no twig would make.
    f.shape(limb("150,290 60,240 -20,250 -40,320 14,350 56,316 34,286 12,304", [70, 48, 36, 28, 22, 16, 11, 6]), bark, shade=(6, 7), inner="".join(L(s, 4, "#6E4A2C") for s in ("96,240 70,276", "50,226 40,262", "0,226 6,262", "-50,276 -18,290")))
    # Far feet.
    for s, foot in (("300,310 316,350 300,378", 300), ("176,300 206,340 190,384", 190)):
        f.shape(limb(s, [40, 32, 26]), dark(bark if foot == 190 else skin, .35), rim=NO, shade=(4, 5))
    # Body: a leaf of a body, half of it gone over to the other side.
    f.shape("110,276! 122,240 116,222! 150,214 152,190! 186,190 194,166! 226,174 240,152! 268,168 288,150! 310,180 380,220 372,290 320,336 220,346 140,320", skin, shade=(13, 14),
            inner=S("270,300 340,270 380,250 380,330 280,360 230,340", pale) + S("60,140! 210,140! 200,200! 226,216! 204,250! 232,276! 206,300! 220,360! 60,360!", bark) + "".join(L(s, 4, "#6E4A2C") for s in ("130,240 170,232 196,244", "134,268 176,262 210,274", "146,300 180,292 204,304", "160,206 184,200")) + S("150,250 176,222 190,240 172,262", leaf) + S("172,318 190,290 208,306 196,328", leaf)
            + "".join(S(oval(x, y, r), pink) for x, y, r in ((262, 206, 8), (298, 220, 7), (250, 240, 6), (284, 254, 7))))
    for s, foot, c in (("164,300 128,340 140,386", 140, bark), ("326,300 376,340 350,372", 350, skin)):
        f.shape(limb(s, [50, 38, 28]), c, shade=(6, 7))
        f.shape(f"{foot - 26},392 {foot - 24},370 {foot},364 {foot + 4},388 {foot - 4},420 {foot - 20},416", c, shade=(3, 4), line=4.5)
        f.shape(f"{foot + 26},390 {foot + 24},368 {foot + 4},366 {foot + 2},390 {foot + 10},420 {foot + 24},414", c, shade=(3, 4), line=4.5)
    # Bandolier of darts.
    f.shape("250,156! 272,150! 336,320! 312,330!", "#5A3A6E", shade=(4, 4), line=4.5)
    for x, y in ((274, 200), (288, 236), (302, 272)):
        f.shape(f"{x - 14},{y + 6}! {x + 12},{y - 6}! {x + 16},{y + 2}! {x - 10},{y + 14}!", "#E8E0F4", shade=NO, rim=NO, line=3.5)
        f.shape(f"{x + 10},{y - 12}! {x + 28},{y - 14}! {x + 20},{y - 2}! {x + 30},{y + 6}! {x + 14},{y + 8}!", pink, shade=NO, rim=NO, line=3.5)
    # Blowpipe, already aimed.
    f.shape("426,238! 536,92! 552,104! 442,250!", wood, shade=(3, 5), inner="".join(L(f"{x},{y} {x + 24},{y + 18}", 6, "#7A4A2A") for x, y in ((482, 150), (504, 122))))
    f.shape("524,92! 540,70! 572,94! 556,116!", pink, shade=(3, 4), line=4.5)
    # Head: casque, one turret eye doing all the aiming.
    f.shape("310,220 296,150! 300,90 334,58! 380,92 420,140 452,190 456,220 440,246 400,262 350,268", skin, shade=(11, 12), inner=S("330,250 400,236 456,222 450,270 350,290", pale) + L("310,146 330,100 340,70", 6, pink) + "".join(S(oval(x, y, 5), pink) for x, y in ((330, 160), (346, 128), (426, 186))))
    f.ink("452,232 420,238 380,226 360,232", 5.5)
    f.shape(oval(390, 168, 40, 38), pale, shade=(7, 8), inner=L(oval(390, 168, 28, 26), 4, dark(pale, .3)))
    f.shape(oval(400, 172, 17), "#FFF6E0", shade=NO, rim=NO, line=4.5)
    f.flat(oval(406, 174, 8, 9), INK)
    f.ink("352,140! 424,146!", 9)
    f.shape("300,250! 346,276 404,262! 400,286! 340,298 296,276!", pink, shade=(5, 6))
    f.shape("310,262! 270,262 236,290! 258,296 248,320! 290,304 318,284!", pink, shade=(5, 6))
    # Two-fingered hand steadies the pipe.
    f.shape(limb("356,300 446,312 488,212", [46, 36, 28]), skin, shade=(6, 7))
    f.shape("470,204 464,180 474,166 486,172 488,196 500,210 486,220", skin, shade=(3, 4), line=4.5)
    f.shape("490,212 484,186 494,172 508,176 510,200 512,218 500,226", skin, shade=(3, 4), line=4.5)
    return f


def shadow_blacksmith():
    """A badger who could not leave the forge behind, so she took it with her, lit."""
    f = Figure()
    fur, white, apron, brick, fire, iron, wood = "#7C6A94", "#F3EEF4", "#A8653E", "#B8604A", "#FF9A3D", "#8E9AC0", "#A9714A"
    # Smoke, chimney.
    for x, y, r in ((40, 2, 30), (70, -26, 24), (92, 14, 22)):
        f.shape(oval(x, y, r), "#C9C2DC", shade=(6, 8))
    f.shape("82,140! 86,46! 138,46! 142,140!", brick, shade=(8, 6), inner=L("80,80 146,80", 4, "#7A3A34") + L("80,110 146,110", 4, "#7A3A34") + L("112,50 112,80", 4, "#7A3A34") + L("98,80 98,110", 4, "#7A3A34"))
    f.shape("74,34! 150,34! 150,58! 74,58!", "#8A7F9C", shade=(4, 6))
    # Tail and far leg.
    f.shape("104,386 60,392 30,424! 66,424 60,446! 100,436 134,420", fur, shade=(6, 7))
    f.shape(limb("230,380 262,430 252,466", [70, 48, 40]), dark(fur, .3), rim=NO)
    f.shape("226,460 280,452 312,470 316,490! 224,490!", dark("#6E4A3A", .2), rim=NO, shade=(4, 5))
    # Bent body in a leather apron.
    f.shape("118,300 170,230 262,196 330,214 346,280 316,370 250,420 160,424 112,384", fur, shade=(12, 14))
    f.shape("226,238! 320,230 346,290 318,374 292,440! 218,452! 190,330!", apron, shade=(9, 11), inner=L("214,340 270,352 322,340", 5, "#6E3E28") + L("232,356 236,400 292,396 306,352", 5, "#6E3E28"))
    f.shape(limb("170,384 146,440 160,468", [86, 54, 42]), fur, shade=(8, 9))
    f.shape("132,458 190,452 224,470 228,490! 130,490!", "#8A5A44", shade=(5, 6), inner=L("136,474 224,476", 4, "#5A382C"))
    # The forge on a carrying frame.
    f.shape("20,350! 236,300! 244,322! 26,374!", wood, shade=(4, 6))
    f.turn(-13, 130, 240)
    f.shape("26,330! 26,190 60,130 128,112 196,130 230,190 230,330!", brick, shade=(14, 13),
            inner="".join(L(f"10,{y} 240,{y}", 4, "#7A3A34") + "".join(L(f"{x},{y} {x},{y + 30}", 4, "#7A3A34") for x in range(30 + 24 * (n % 2), 240, 48)) for n, y in enumerate(range(120, 330, 30))))
    f.shape("66,316! 66,230 96,190 128,182 160,190 190,230 190,316!", "#8A7F9C", shade=(6, 7))
    f.shape("84,316! 84,240 104,212 128,206 152,212 172,240 172,316!", "#5A1F3A", shade=NO, rim=NO)
    f.flat("88,314! 88,270 104,284 108,240 126,262 134,222 150,264 162,246 168,280 168,314!", "#FF6A2E")
    f.flat("100,314! 104,292 116,298 126,264 140,296 154,284 158,314!", "#FFD85A")
    f.shape("16,322! 240,322! 240,346! 16,346!", iron, shade=(4, 6))
    f.turn()
    f.glow(134, 262, 88, fire, .4)
    # Things that clank.
    f.ink("60,366 58,384", 4)
    f.ink("58,384 40,400 46,424", 13)
    f.ink("58,384 40,400 46,424", 6, iron)
    f.ink("58,384 78,398 74,422", 13)
    f.ink("58,384 78,398 74,422", 6, iron)
    # Straps, head carried low.
    f.shape(ribbon("210,206 262,240 276,316 220,346", [18, 18, 18, 18]), "#5E3A2E", shade=(3, 4), line=4)
    f.shape("300,136 294,100 324,88 348,108 344,142", fur, shade=(4, 5), inner=S("310,130 308,110 324,102 334,118", white))
    f.shape("284,214 290,150 338,118 392,134 432,176 478,212 484,236 462,250 410,254 350,274 304,262", white, shade=(9, 11),
            inner=S("300,176 340,140 392,150 440,196 474,216 460,232 410,212 360,206 310,226", dark(fur, .25)))
    f.shape("462,206 484,204 496,220 484,236 464,232", "#3E2E54", shade=(3, 4), rim=(2, 2), line=4)
    f.ink("470,242 436,240 408,232", 5)
    f.shape(oval(386, 178, 12, 13), "#FFFFFF", shade=NO, rim=NO, line=4)
    f.flat(oval(390, 180, 6, 7), INK)
    f.ink("368,162! 402,166!", 7, white)
    f.shape("292,160! 340,116 398,130! 390,150! 344,142 306,180!", "#D9384A", shade=(4, 5), inner="".join(S(oval(x, y, 4), "#FFE9D0") for x, y in ((316, 152), (342, 132), (370, 134))))
    # Sledgehammer for a walking stick.
    f.shape("410,300! 428,300! 434,478! 414,478!", wood, shade=(4, 4))
    f.shape("372,440! 470,440! 478,456! 478,490! 366,490! 366,456!", iron, shade=(7, 8), inner=L("394,446 394,488", 5, dark(iron, .5)) + L("450,446 450,488", 5, dark(iron, .5)))
    f.shape(limb("284,262 336,346 410,328", [58, 50, 38]), fur, shade=(7, 9))
    f.shape("392,316 408,302 436,304 446,322 438,346 412,352 394,340", fur, shade=(4, 5), inner=L("414,316 442,316", 4) + L("414,330 442,331", 4))
    return f


def dark_alchemist_shadow():
    """He drank his own masterpiece; now the masterpiece wears his collar and runs the shop."""
    f = Figure()
    goo, glass, brass, cape, lining, glove = "#F062D0", "#DDE8FF", "#D9A95E", "#6E3F8E", "#E9B44C", "#F3EAF6"
    # Cape with a tall collar.
    f.shape("256,150 330,170 400,60! 430,170 420,260 462,370 480,480! 420,456! 380,486! 330,460! 256,480! 182,460! 132,486! 92,456! 32,480! 50,370 92,260 82,170 112,60! 182,170", cape, shade=(12, 14),
            inner="".join(both(s)(lambda q: L(q, 6, dark(cape, .5))) for s in ("96,300 70,400 60,460", "120,340 110,420 128,470")) + "".join(both(s)(lambda q: S(q, "#A8447A")) for s in ("112,60! 100,170 118,280 180,240 182,170",)))
    # Brass stand on lion feet.
    for q in pair("120,356! 142,350! 150,440 120,470 96,490! 60,490! 64,470 100,456 122,430"):
        f.shape(q, brass, shade=(5, 6))
    f.shape("226,430! 286,430! 280,470 300,490! 212,490! 232,470", brass, shade=(6, 6))
    # Flask.
    d = oval(256, 304, 146, 142)
    f.shape(d, glass, shade=NO, rim=NO, inner=S("90,270! 140,254 190,276 256,260 322,248 370,270 420,256! 420,470! 90,470!", goo) + S("90,270! 140,254 190,276 256,260 322,248 370,270 420,256 420,274! 370,290 322,268 256,280 190,296 140,274 90,290!", light(goo, .5))
            + S("300,470 380,400 398,300 430,300 430,470", dark(goo, .35)) + "".join(S(oval(x, y, r), light(goo, .55)) for x, y, r in ((150, 330, 9), (170, 400, 7), (352, 330, 6), (340, 404, 10), (232, 424, 6), (290, 430, 8))))
    f.shape("212,188! 218,80! 294,80! 300,188! 256,196", glass, shade=NO, rim=NO, inner=S("232,196! 232,160 244,130 262,146 276,120 282,196!", light(goo, .3)))
    f.ink("214,186 256,194 298,186", 6, glass)
    f.shape("200,70! 312,70! 316,92! 196,92!", glass, shade=(4, 5))
    f.ink("146,256 170,212 206,190", 12, "#FFFFFF", .9)
    f.ink("136,300 138,284", 11, "#FFFFFF", .9)
    f.ink("230,102 228,150", 8, "#FFFFFF", .9)
    # The cork is his top hat.
    f.shape("214,72! 206,-24! 306,-24! 298,72!", "#C98A58", shade=(9, 8), inner=S(oval(236, 0, 6, 4), "#8A5636") + S(oval(280, -8, 7, 4), "#8A5636") + S(oval(264, 24, 5, 4), "#8A5636") + L("208,50 304,50", 18, cape))
    # Face: eyes are bubbles of two sizes, the beard a slow swirl.
    f.shape(oval(206, 316, 34), "#FFF3FB", shade=(5, 6), rim=NO)
    f.shape(oval(306, 310, 25), "#FFF3FB", shade=(4, 5), rim=NO)
    f.flat(oval(214, 320, 13, 15), "#5A1F6A")
    f.flat(oval(208, 312, 5), "#FFFFFF")
    f.flat(oval(300, 314, 9, 11), "#5A1F6A")
    f.flat(oval(296, 308, 4), "#FFFFFF")
    f.ink("170,284! 232,292!", 10, "#7A2A7E")
    f.ink("284,284! 334,270!", 10, "#7A2A7E")
    f.shape("186,366! 226,376 280,374 332,352! 322,392 280,410 230,406 200,392", "#7A1F6A", shade=NO, rim=NO, inner=S("180,360! 340,346! 336,366 280,386 226,388 190,380", "#FFFFFF") + "".join(L(f"{x},350 {x},392", 3.5) for x in (214, 236, 258, 280, 302)))
    f.shape("96,350! 256,452 416,350! 416,378! 256,476 96,378!", brass, shade=(6, 8), inner="".join(S(oval(x, y, 5), "#8A5A2A") for x, y in ((130, 386), (180, 424), (332, 424), (382, 386))))
    # Hands: one pours from on high, the other waits with the dish.
    f.shape(limb("106,300 40,270 58,190", [44, 40, 32]), cape, shade=(6, 8))
    f.shape("38,196! 80,190! 84,212! 40,218!", lining, shade=(3, 4), line=4)
    f.shape("20,68! 40,58! 72,120 98,130 102,162 72,176 44,164 42,132!", glass, shade=NO, rim=NO, line=4.5, inner=S("36,140 70,132 110,126 110,190 40,190", "#8AF0B8"))
    f.shape("34,178 38,154 58,146 80,152 88,174 74,192 48,194", glove, shade=(4, 5), inner=L("54,150 52,168", 4) + L("68,150 68,168", 4))
    f.shape(limb("406,300 474,316 470,240", [44, 40, 32]), cape, shade=(6, 8))
    f.shape("448,236! 492,238! 492,260! 448,258!", lining, shade=(3, 4), line=4)
    f.shape("448,100! 474,100! 472,176! 460,196! 450,176!", glass, shade=NO, rim=NO, line=4.5, inner=S("440,132! 480,126! 480,200! 440,200!", "#FFD24A"))
    f.shape("442,92! 480,92! 480,106! 442,106!", "#C98A58", shade=(2, 3), line=4)
    f.shape("444,222 442,194 454,176 480,180 496,200 492,228 468,238", glove, shade=(4, 5), inner=L("446,192 468,192", 4) + L("446,206 468,207", 4))
    return f


def mind_flayer():
    """A brain that devours minds the honest way: one book at a time, with a napkin."""
    f = Figure()
    brain, fold, page = "#C77AE0", "#7A3AA0", "#F6EFD9"
    books = ((76, 440, 372, 48, "#3F8F8A"), (110, 394, 316, 46, "#D9604A"), (92, 352, 330, 42, "#E9B44C"))
    for x, y, w, h, c in books:
        f.shape(f"{x},{y}! {x + w},{y}! {x + w},{y + h}! {x},{y + h}!", c, shade=(5, 8), inner=S(f"{x + w - 60},{y + 8}! {x + w + 9},{y + 8}! {x + w + 9},{y + h - 8}! {x + w - 60},{y + h - 8}!", page) + L(f"{x + w - 54},{y + h / 2} {x + w},{y + h / 2}", 3, "#B7A98E") + L(f"{x + 24},{y} {x + 24},{y + h}", 6, light(c, .5)) + L(f"{x + 70},{y + h / 2} {x + 190},{y + h / 2}", 7, light(c, .5)))
    # Little legs over the edge, in slippers.
    for s, x in (("196,326 180,372 176,400", 170), ("292,326 312,372 316,400", 322)):
        f.shape(limb(s, [36, 30, 24]), brain, shade=(4, 6))
        f.shape(f"{x - 34},424! {x - 32},398 {x - 6},384 {x + 24},394 {x + 32},424!", "#4AA8E0", shade=(5, 6), inner=S(oval(x - 14, 404, 8), "#FFFFFF"))
    f.shape("172,260 332,260 338,330 300,352 204,352 166,330", brain, shade=(8, 9))
    # Two hemispheres and all the folds.
    f.shape("256,20 300,0 350,14 384,46 424,66 440,112 432,156 440,196 412,240 366,262 330,284 256,290 182,284 146,262 100,240 72,196 80,156 72,112 88,66 128,46 162,14 212,0", brain, shade=(15, 17),
            inner="".join(L(s, 8, fold, .75) for s in ("256,20 248,60 262,96 252,130", "212,4 200,36 222,60 206,86", "162,16 158,56 126,62 128,92 98,98", "184,96 160,86 150,114 172,130 150,144", "90,150 112,136 132,160 116,186", "300,0 312,34 292,56 304,86", "350,16 346,52 376,64 370,92 400,100", "326,84 352,92 354,118 334,126", "428,140 404,134 390,160 404,184", "100,226 122,214 138,232", "410,228 390,212 372,230")))
    f.ink("92,92 116,56 150,42", 8, "#F7DBFF", .9)
    # A reader's face: spectacles on the end of the nose.
    for x in (208, 300):
        f.shape(oval(x, 170, 31, 29), "#FFFFFF", shade=NO, rim=NO, inner=S(f"{x - 40},130! {x + 40},130! {x + 40},162! {x - 40},162!", mix(brain, fold, .25)) + L(f"{x - 40},163 {x + 40},163", 6))
        f.flat(oval(x + 6, 180, 11, 12), fold)
        f.flat(oval(x + 6, 181, 6, 7), INK)
        f.flat(oval(x + 2, 176, 3.5), "#FFFFFF")
    f.shape("240,192 254,182 270,192 268,208 254,214 242,208", light(brain, .25), shade=(3, 4), rim=NO, line=4)
    for x in (214, 296):
        f.put(L(oval(x, 200, 26, 18), 10) + L(oval(x, 200, 26, 18), 5, "#FFD86A"))
    f.ink("240,200 255,194 270,200", 5, "#FFD86A")
    f.shape("170,226! 210,238 270,240 330,224! 322,262 284,282 226,284 186,264", "#5A1440", shade=NO, rim=NO, inner=S("200,290 220,262 270,258 300,284", "#F0708E"))
    f.shape("180,230! 206,238! 204,252! 186,248!", "#FFFFFF", shade=NO, rim=NO, line=3.5)
    f.shape("208,238! 234,240! 232,256! 210,254!", "#FFFFFF", shade=NO, rim=NO, line=3.5)
    # Napkin.
    f.shape("176,286! 256,300 336,284! 320,316 262,366! 256,372 190,320", "#FFFFFF", shade=(7, 8), inner="".join(L(s, 6, "#F08AB0", .8) for s in ("184,306 256,320 330,304", "206,334 256,344 304,330")))
    # The meal, with a bite already gone.
    f.turn(-14, 390, 250)
    f.shape("302,206! 392,190! 480,206! 480,310! 392,296! 330,308! 330,290 312,288 318,268 300,264 308,244 296,232!", "#3F6FC0", shade=(6, 7))
    f.shape("316,198! 392,184! 392,286! 340,296! 342,280 322,276 328,258 310,252 320,234 306,222!", page, shade=(4, 5), rim=NO, line=4, inner="".join(L(f"{a},{y} 378,{y - 7}", 4, "#9A8FA8") for a, y in ((334, 216), (338, 234), (346, 252), (356, 270))))
    f.shape("392,184! 468,198! 468,298! 392,286!", page, shade=(4, 5), rim=NO, line=4, inner="".join(L(f"406,{y} 454,{y + 8}", 4, "#9A8FA8") for y in (208, 226, 244, 262)))
    f.turn()
    f.shape(limb("342,290 410,340 452,296", [34, 30, 24]), brain, shade=(5, 7))
    f.shape("430,296 432,268 450,256 474,264 480,288 462,306 440,308", brain, shade=(4, 5), inner=L("436,274 454,274", 4) + L("436,288 456,288", 4))
    for x, y, r in ((292, 252, 9), (276, 300, 6)):
        f.shape(f"{x - r},{y}! {x},{y - r}! {x + r},{y - 2}! {x + 2},{y + r}!", page, shade=NO, rim=NO, line=3.5)
    # Fork.
    f.shape("50,150! 58,150! 60,186! 68,186! 68,150! 76,150! 76,186! 84,186! 86,150! 94,150! 96,196 82,214! 82,330! 62,330! 62,214! 48,196", "#D3DAEA", shade=(4, 4), line=4.5)
    f.shape(limb("172,296 108,328 78,286", [34, 30, 24]), brain, shade=(5, 7))
    f.shape("50,288 52,262 70,250 92,256 100,280 84,298 62,300", brain, shade=(4, 5), inner=L("54,268 74,266", 4) + L("54,282 76,281", 4))
    return f


def calendar_knight():
    """Every day he waters the same sapling. It has been growing in his helmet for years."""
    f = Figure()
    steel, cape, gold, leaf, skin, hair, water = "#5B86C8", "#EDE3D0", "#E9B44C", "#7CC46A", "#E8B48C", "#8A5236", "#8FE8FF"
    f.shape("10,470 120,452 300,460 480,454 508,476 480,496 40,496", "#7A9A5A", shade=(6, 8), inner="".join(L(f"{x},462 {x + 4},452", 5, "#A6CC78") for x in (60, 230, 340, 490)))
    # Cape behind, kneeling leg.
    f.shape("150,170! 96,220 50,320 26,456! 70,444! 100,462! 150,440! 210,456! 220,300", cape, shade=(11, 13), inner=L("130,240 90,340 76,440", 5, "#B7A58C") + L("160,270 134,360 130,446", 5, "#B7A58C"))
    f.shape(limb("176,340 200,442 90,456", [80, 60, 38]), dark(steel, .25), shade=(7, 8), rim=NO)
    f.shape("96,436 60,430 36,452 40,476! 104,476!", dark(steel, .25), shade=(5, 5), rim=NO)
    # Torso.
    f.shape("134,190 196,164 256,180 276,240 258,330 246,362 150,362 132,300", steel, shade=(13, 14), inner=L("206,180 226,250 208,330", 5, dark(steel, .5)) + L("140,300 200,316 262,300", 6, "#A9C8F0"))
    f.shape("132,322! 258,322! 260,346! 132,346!", "#8A5236", shade=(4, 5), inner=S("186,320! 212,320! 212,350! 186,350!", gold))
    # Front leg, sole flat on the ground.
    f.shape(limb("190,364 312,346 296,452", [82, 64, 46]), steel, shade=(9, 10), inner=L("270,420 324,424", 6, "#A9C8F0"))
    f.shape("266,440! 322,440! 356,456 366,480! 262,480!", steel, shade=(6, 6), inner=L("322,446 330,480", 4) + L("342,452 350,480", 4))
    f.shape(oval(312, 348, 36, 34), "#A9C8F0", shade=(7, 8), inner=L(oval(312, 348, 18, 17), 5, steel))
    # Helmet as a flower pot, upside down, plume on the grass.
    f.shape("430,462! 470,448 520,470 548,440! 552,484! 500,494 440,484!", "#D9384A", shade=(5, 6), inner=L("450,470 490,476 530,472", 5, "#8A1F3A"))
    f.shape("376,384! 500,384! 502,430 480,468 438,482 396,468 374,430", "#A9C8F0", shade=(10, 11), inner=L("438,384 438,484", 7, steel) + "".join(S(oval(x, y, 4.5), INK) for x in (396, 414, 462, 480) for y in (402, 416)))
    f.shape("386,428! 430,434! 430,448! 392,442!", INK, shade=NO, rim=NO, line=3)
    f.shape("490,428! 446,434! 446,448! 484,442!", INK, shade=NO, rim=NO, line=3)
    f.shape("368,370! 508,370! 508,390! 368,390!", gold, shade=(4, 5))
    f.shape("382,374 410,356 440,360 470,354 498,374!", "#7A5236", shade=(4, 5))
    f.shape(ribbon("440,366 446,320 434,270 444,214", [13, 11, 9, 6]), "#9A6E44", shade=(3, 3), rim=NO, line=4)
    for s, v in (("442,316 470,276 512,280 498,314 468,326", "446,316 494,292"), ("438,288 400,276 382,240 418,238 440,262", "436,282 398,250"), ("440,256 456,214 500,206 494,242 468,260", "444,252 486,220"), ("440,226 410,204 412,162 442,172 452,204", "440,220 422,178")):
        f.shape(s, leaf, shade=(5, 6), line=4.5, inner=L(v, 4, "#4A8A48"))
    f.shape("448,212 440,184 456,160 474,184 466,208", "#FF9AB8", shade=(4, 5), line=4.5, inner=L("456,166 456,206", 4, "#C85A80"))
    # Head, bent over it: ordinary, content, badly shaved.
    f.shape("176,176! 188,146! 240,150! 250,184! 214,200", skin, shade=(6, 7), rim=NO)
    f.shape("178,30 240,24 282,56 290,96 304,118 290,130 288,152 262,172 220,170 180,150 162,96", skin, shade=(9, 11))
    f.shape("196,104 222,120 252,132 292,128! 296,152 276,182 236,184 200,162 180,120", hair, shade=(6, 8))
    f.ink("258,140 274,146 288,138", 5, "#F6D8C0")
    f.shape("150,96 150,40 194,4 256,8 296,38 288,66! 256,54 230,62! 222,88 206,96! 204,120 190,140 164,130", hair, shade=(8, 10), inner=L("190,30 236,24 270,38", 5, dark(hair, .5)) + L("170,60 200,48 226,56", 5, dark(hair, .5)))
    f.shape("184,100 194,86 208,94 206,114 192,118", skin, shade=(3, 4), rim=NO, line=4.5)
    f.ink("248,96 260,104 274,98", 5.5)
    f.ink("244,78 262,70 280,76", 7, dark(hair, .3))
    f.flat(oval(240, 116, 10, 6), "#E58A78", .7)
    # Shield on his back: a notch for every day.
    f.shape("104,176! 168,206! 190,262 168,322 112,352! 60,310 52,240", gold, shade=(9, 10), inner=S("108,194! 156,216! 172,262 154,312 112,334! 74,300 68,244", "#3F62A0"))
    for x, y in ((92, 236), (92, 282)):
        for n in range(4):
            f.ink(f"{x + n * 13},{y} {x - 2 + n * 13},{y + 28}", 5, "#FFF1CF")
        f.ink(f"{x - 8},{y + 24} {x + 48},{y + 4}", 5, "#FFF1CF")
    # The can and the near arm.
    f.shape("352,196! 430,232! 424,246! 346,238!", "#D9A95E", shade=(4, 5), line=4.5)
    f.shape("422,222! 446,220! 440,262! 416,254!", "#D9A95E", shade=(3, 4), line=4.5)
    for x, y in ((446, 268), (432, 284), (454, 298), (440, 318)):
        f.shape(f"{x},{y - 10}! {x + 6},{y + 3} {x},{y + 9} {x - 6},{y + 3}", water, shade=NO, rim=NO, line=3.5)
    f.shape("290,180! 356,186! 362,262! 290,262!", "#D9A95E", shade=(8, 9), inner=L("288,200 360,204", 5, "#8A5A2A"))
    f.ink("296,184 304,142 344,144 352,186", 15)
    f.ink("296,184 304,142 344,144 352,186", 7, "#D9A95E")
    f.shape(limb("196,220 232,296 290,250", [54, 46, 36]), steel, shade=(8, 9), inner=L("250,300 236,268", 6, "#A9C8F0"))
    f.shape("154,196 196,172 234,196 236,236 196,254 160,236", "#A9C8F0", shade=(7, 8), inner=L("164,224 196,238 230,222", 5, steel))
    f.shape("276,244 282,216 306,206 328,220 326,248 304,264 284,262", "#A9C8F0", shade=(4, 5), inner=L("290,218 312,226", 4) + L("286,232 312,240", 4))
    return f


def quest_boss_wind_walker():
    """A flying squirrel who let go of a tree one autumn and has not needed another since."""
    f = Figure()
    fur, sail, hem, pale, red, wind = "#4F9A8C", "#A8E4D0", "#2F6E74", "#F1FFF6", "#E8604A", "#D9FFF4"
    f.turn(-13, 256, 260, 0, -24)
    # Flat tail for a rudder.
    f.shape("236,380! 222,420! 200,424! 212,448! 188,466! 208,484! 190,514! 214,524! 210,556! 236,554! 256,584! 276,554! 302,556! 298,524! 322,514! 304,484! 324,466! 300,448! 312,424! 290,420! 276,380!", fur, shade=(10, 12), inner=S("180,520! 220,506! 256,524! 292,506! 332,520! 332,600! 180,600!", hem) + S("240,380! 236,440 256,470 276,440 272,380!", sail))
    # The sail: skin stretched from wrist to ankle.
    f.shape("-6,92! 60,140 150,170 256,160 362,170 452,140 518,92! 540,190 510,310 402,424! 340,392 256,388 172,392 110,424! 2,310 -28,190", sail, shade=(15, 17),
            inner="".join(both(s)(lambda q: L(q, 5, "#5FB8A4")) for s in ("190,210 90,180 -10,160", "184,240 90,250 -10,260", "186,280 110,310 40,360", "200,310 150,350 110,410")) + L("-6,92! -28,190 2,310 110,424! 172,392 256,388 340,392 402,424! 510,310 540,190 518,92!", 26, hem))
    # Legs and arms run along its edges.
    for q in pair("226,330 170,376 112,422"):
        f.shape(limb(q, [56, 40, 28]), fur, shade=(6, 7))
    for q in pair("200,196 100,150 10,100"):
        f.shape(limb(q, [54, 40, 28]), fur, shade=(6, 7))
    for q in pair("120,404 130,428 118,452 94,456 82,438 92,412"):
        f.shape(q, pale, shade=(4, 5), inner=both("92,432 100,452")(lambda s: L(s, 4)) + both("106,430 112,452")(lambda s: L(s, 4)))
    for q in pair("22,82 34,104 22,126 -4,126 -20,106 -6,82"):
        f.shape(q, pale, shade=(4, 5), inner=both("-16,96 4,100")(lambda s: L(s, 4)) + both("-14,112 6,112")(lambda s: L(s, 4)))
    f.shape("256,170 316,200 328,270 306,340 256,368 206,340 184,270 196,200", fur, shade=(11, 13), inner=S("256,210 296,234 300,290 256,344 212,290 216,234", pale))
    # Scarf, then a face with nothing on its mind.
    f.shape("300,196! 360,190 390,226 450,214! 430,240 448,266! 396,262 350,240 300,232!", red, shade=(6, 7))
    f.shape("190,176! 256,206 322,176! 326,206! 256,240 186,206!", red, shade=(6, 7))
    for q in pair("190,70 168,36 176,2 206,12 226,48"):
        f.shape(q, fur, shade=(5, 6), inner=both("192,56 180,34 186,16 202,24 214,48")(lambda s: S(s, "#F2A7A0")))
    f.shape("256,30 316,46 346,96 336,148 300,186 256,196 212,186 176,148 166,96 196,46", fur, shade=(12, 13), inner=S("256,96 284,80 324,96 326,150 296,186 256,196 216,186 186,150 188,96 228,80", pale) + S("256,30! 270,70 256,100! 242,70", hem))
    f.ink("202,120 220,134 238,120", 7)
    f.ink("274,120 292,134 310,120", 7)
    f.shape("244,136 256,130 268,136 264,148 256,152 248,148", "#3A2E4E", shade=(2, 3), line=4)
    f.ink("236,158 246,166 256,158 266,166 276,158", 5)
    f.shape("248,164! 264,164! 263,180! 249,180!", "#FFFFFF", shade=NO, rim=NO, line=3.5, inner=L("256,162 256,182", 3))
    for q in pair("206,150 214,142 224,150 214,158"):
        f.flat(q, "#F2A7A0", .8)
    f.turn()
    for s in ("-40,440 30,430 64,440 78,416 58,404 46,420", "360,500 440,486 486,496 506,464 480,448 462,468", "-50,486 60,478 130,490"):
        f.ink(s, 16)
        f.ink(s, 7, wind)
    return f


def shieldbreaker():
    """A rhinoceros who has never once gone round."""
    f = Figure()
    hide, metal, wood, orange, horn = "#A39DBE", "#C4CCE4", "#C98148", "#FF8A3A", "#FBEFD8"
    far = dark(hide, .3)
    for x, y, r in ((20, 446, 34), (62, 476, 26), (-8, 482, 22), (486, 448, 34), (450, 478, 24), (518, 482, 22)):
        f.shape(oval(x, y, r, r * .8), "#D9C6A8", shade=(6, 8))
    # Hindquarters far behind, then a hill of shoulder.
    f.shape("300,60 390,40 470,80 500,170 480,280 380,320", far, shade=(12, 13), rim=NO)
    f.shape(limb("450,250 478,330 456,396", [84, 60, 50]), far, rim=NO)
    f.shape(limb("492,110 530,90 540,40", [16, 13, 10]), hide, shade=(3, 4))
    f.shape("530,46! 548,44! 566,4! 546,14! 526,0!", "#4A3E5A", shade=(3, 4), line=4)
    f.shape("60,250 70,130 150,54 256,30 362,54 442,130 452,250 400,360 256,400 112,360", hide, shade=(16, 17))
    f.shape("84,170! 120,80 196,30 256,20 316,30 392,80 428,170! 340,130 256,120 172,130", metal, shade=(10, 12), inner=L("100,150 180,104 256,96 332,104 412,150", 8, orange) + "".join(S(oval(x, y, 6), "#7F8CB8") for x, y in ((150, 86), (200, 62), (312, 62), (362, 86))))
    for s in ("150,62! 134,4! 188,40!", "236,24! 256,-44! 276,24!", "362,62! 378,4! 324,40!"):
        f.shape(s, metal, shade=(5, 5))
    # Legs: one planted, one flying.
    f.shape(limb("130,320 110,400 122,446", [96, 78, 66]), hide, shade=(9, 10))
    f.shape("78,452 122,436 166,452 172,492! 72,492!", hide, shade=(6, 6))
    for x in (94, 122, 150):
        f.shape(f"{x - 13},492! {x - 11},474 {x},468 {x + 11},474 {x + 13},492!", horn, shade=(2, 3), rim=NO, line=4)
    f.shape(limb("382,320 420,374 384,414", [96, 80, 70]), hide, shade=(9, 10))
    f.shape(oval(386, 424, 48, 40), hide, shade=(6, 7), inner=S(oval(386, 432, 26, 20), dark(hide, .3)))
    for x, y in ((352, 404), (386, 394), (420, 404)):
        f.shape(f"{x - 13},{y + 6} {x - 9},{y - 12} {x + 9},{y - 12} {x + 13},{y + 6} {x},{y + 12}", horn, shade=(2, 3), rim=NO, line=4)
    # Top of the head over the rim.
    for q in pair("170,150 134,112 128,66 160,64 200,110"):
        f.shape(q, hide, shade=(5, 6), inner=both("172,134 148,106 144,80 160,80 184,112")(lambda s: S(s, "#D9A0A8")))
    f.shape("160,230 164,140 206,96 256,86 306,96 348,140 352,230", hide, shade=(10, 12))
    for x, d in ((200, 1), (312, -1)):
        f.shape(f"{x - 26 * d},140! {x},134 {x + 28 * d},156! {x + 8 * d},172 {x - 18 * d},164!", "#FFF6E0", shade=NO, rim=NO, line=4.5)
        f.flat(oval(x + 6 * d, 154, 7, 8), INK)
        f.ink(f"{x - 36 * d},122! {x + 34 * d},148!", 13)
    f.ink("240,112 256,118 272,112", 5, dark(hide, .45))
    # The shield, face on, with the horn through the middle of it.
    f.shape(oval(256, 296, 152, 146), metal, shade=(12, 13), inner="".join(S(oval(256 + 137 * math.cos(a), 296 + 131 * math.sin(a), 7), "#7F8CB8") for a in (math.radians(30 * i + 15) for i in range(12))))
    f.shape(oval(256, 296, 122, 117), wood, shade=(10, 11), inner="".join(L(f"{x},170 {x},420", 5, "#8A5230") for x in (176, 216, 296, 336)) + S("256,296! 330,172! 420,230! 430,296!", orange, .75) + S("256,296! 182,420! 92,362! 82,296!", orange, .75))
    crack = ("210,268! 176,262! 164,236! 136,228!", "216,330! 190,342! 184,366! 156,380!", "300,268! 334,254! 346,226! 366,220!", "300,326! 328,346! 326,372! 348,392!", "256,342! 246,372! 262,390! 252,412!", "246,244! 232,214! 244,196! 236,180!")
    for s in crack:
        f.ink(s, 9)
    # Boss plate burst open into petals.
    f.shape(burst(256, 296, 78, 46, 8, 12), metal, shade=(7, 8))
    f.shape(burst(256, 296, 54, 34, 8, 30), "#4A2038", shade=NO, rim=NO, line=4)
    f.shape("206,310! 214,262 228,210 236,160 262,92! 280,160 294,210 308,262 306,312! 286,328 228,328", horn, shade=(14, 10), inner=L("222,300 262,310 302,296", 5, "#C9AE86") + L("228,274 266,284 306,268", 5, "#C9AE86") + L("220,244 260,252 304,242", 5, "#C9AE86"))
    for s, c in (("70,214! 48,190! 82,184!", wood), ("60,330! 26,340! 50,362!", metal), ("452,232! 484,214! 474,250!", wood), ("440,350! 474,362! 446,378!", wood), ("236,430! 262,462! 226,456!", wood)):
        f.shape(s, c, shade=(3, 4), line=4.5)
    return f


def diligent_artisan():
    """Eight arms: three for work, four to stand on, and one that never lets go of the coffee."""
    f = Figure()
    skin, dots, apron, gold, steel, wood = "#F58AC2", "#C8508E", "#6A5AB8", "#FFD04A", "#C8D4E8", "#B9793F"
    # Lower arms, curling on the floor.
    for s in ("210,370 150,430 80,430 50,470 86,490", "240,390 220,460 160,484 140,456"):
        for q in pair(s):
            f.shape(limb(q, [56, 44, 32, 20, 10] if s[0:3] == "210" else [52, 40, 26, 12]), dark(skin, .12), shade=(6, 8))
    # Tools held high and wide, each in the curl of an arm.
    f.shape("70,20! 84,14! 124,130! 108,136!", wood, shade=(3, 3), line=4.5)
    f.shape("36,24! 100,-2! 112,26! 48,54! 30,44!", steel, shade=(6, 7))
    f.shape(limb("170,290 90,230 74,130 116,82 132,110", [58, 44, 32, 22, 12]), skin, shade=(7, 8), inner="".join(S(oval(x, y, 5), dots) for x, y in ((104, 246), (86, 212), (76, 176), (78, 140))))
    f.shape("396,130! 412,124! 450,24! 436,18!", wood, shade=(3, 3), line=4.5)
    f.shape("434,26! 456,34! 462,10 480,-22! 444,-10 430,10", "#4FC3E8", shade=(4, 5), line=4.5)
    f.shape(limb("342,290 422,230 438,130 396,82 380,110", [58, 44, 32, 22, 12]), skin, shade=(7, 8), inner="".join(S(oval(x, y, 5), dots) for x, y in ((408, 246), (426, 212), (436, 176), (434, 140))))
    f.shape("-20,250! 6,232! 10,256! 66,262! 66,284! 8,288! 2,310! -22,290! 0,272!", steel, shade=(4, 5))
    f.shape("56,254! 100,256! 100,290! 56,292!", "#D9384A", shade=(4, 5))
    f.shape(limb("190,340 120,350 60,316 84,262 104,278", [54, 40, 28, 18, 10]), skin, shade=(7, 8), inner="".join(S(oval(x, y, 5), dots) for x, y in ((140, 356), (106, 350), (76, 334))))
    # The coffee, on the other side.
    f.ink("482,244 512,250 506,284 480,282", 15)
    f.ink("482,244 512,250 506,284 480,282", 6, "#F4EFE4")
    f.shape("422,222! 488,222! 482,300 430,300!", "#F4EFE4", shade=(7, 8), inner=S("410,252! 500,252! 500,272! 410,272!", "#4FC3E8"))
    f.shape(oval(455, 222, 33, 9), "#7A4526", shade=NO, rim=NO, line=4.5)
    for x in (444, 466):
        f.ink(f"{x},208 {x + 7},196 {x - 1},184 {x + 5},172", 4.5, "#FFFFFF", .8)
    f.shape(limb("322,340 392,356 450,330 440,282 418,280", [54, 40, 28, 18, 10]), skin, shade=(7, 8), inner="".join(S(oval(x, y, 5), dots) for x, y in ((372, 362), (406, 358), (436, 342))))
    # Head, all bulb.
    f.shape("256,24 340,44 384,112 374,190 338,250 330,320 296,360 216,360 182,320 174,250 138,190 128,112 172,44", skin, shade=(15, 17), inner="".join(S(oval(x, y, a, b), light(skin, .45)) for x, y, a, b in ((186, 82, 20, 13), (164, 112, 9, 8), (300, 62, 10, 7), (334, 90, 14, 10))))
    f.shape("186,266! 256,286 326,266! 340,340 330,404! 256,420 182,404! 172,340", apron, shade=(9, 11), inner=S("212,338! 300,338! 296,384 256,392 216,384!", "#8A7AD8") + L("212,338 300,338", 5, "#3E3280"))
    f.shape("276,346! 284,302! 292,302! 294,346!", gold, shade=(2, 3), line=4)
    f.shape("224,346! 222,316! 240,316! 240,346!", "#FFFFFF", shade=(2, 3), line=4)
    f.shape("218,316! 244,316! 236,296 226,296", "#7CD87A", shade=(2, 3), line=4)
    # Octopus eyes: one through a loupe.
    f.shape(oval(208, 188, 27, 24), "#FFF6D8", shade=NO, rim=NO)
    f.flat("190,186! 226,186! 224,198! 192,198!", INK)
    f.shape(ribbon("132,140 220,146 296,170 376,150", [12, 12, 12, 12]), "#7A4526", shade=NO, rim=NO, line=4.5)
    f.shape(oval(308, 184, 46), gold, shade=(6, 7))
    f.shape(oval(308, 184, 34), "#E9FBFF", shade=NO, rim=NO, inner=S("286,176! 332,176! 330,196! 288,196!", INK) + S("280,164 300,152 296,166 284,176", "#FFFFFF"))
    f.shape("332,146! 356,124! 368,136! 344,158!", gold, shade=(3, 3), line=4.5)
    f.ink("182,152 204,144 228,152", 7, dots)
    f.ink("236,236 254,246 276,240", 6)
    f.shape("258,244! 280,238! 284,256 268,262", "#E8486A", shade=NO, rim=NO, line=4)
    return f


def pilgrim():
    """The road is wound round his shell, and he is about a third of the way in."""
    f = Figure()
    body, shell, path, cloth, gold, wood = "#A9C27A", "#C98A54", "#FFE8B8", "#C94A3E", "#FFD04A", "#8A5C38"
    # Foot.
    f.shape("-30,470! 30,430 110,410 260,420 340,390 372,300 380,220 424,204 462,232 458,320 432,410 456,452 500,470! 500,486 -20,486", body, shade=(12, 12),
            inner=S("-30,476! 100,460 300,464 420,456 510,472! 510,500 -30,500", light(body, .5)) + "".join(L(f"{x},440 {x + 10},462", 4, dark(body, .4)) for x in range(40, 420, 46)))
    # Staff with lamp and pennant, strapped to the shell.
    f.shape(ribbon("270,300 300,200 330,-10", [13, 13, 12]), wood, shade=(3, 3), rim=NO, line=4.5)
    f.shape(ribbon("327,0 366,-34 414,-26 422,-4", [13, 12, 11, 8]), wood, shade=(3, 3), rim=NO, line=4.5)
    f.glow(422, 38, 64, "#FFE08A", .7)
    f.shape("400,8! 444,8! 434,-8 410,-8", cloth, shade=(3, 4), line=4.5)
    f.shape("402,10! 442,10! 450,58! 394,58!", "#FFF6C8", shade=NO, rim=NO, line=4.5, inner=S("422,18 436,42 422,56 408,42", "#FFB13A"))
    f.shape("390,56! 454,56! 448,72! 396,72!", cloth, shade=(3, 4), line=4.5)
    # Shell: the route spirals in, milestones done and to do.
    f.shape("150,96 254,102 322,170 338,270 306,366 222,424 116,424 34,370 6,274 34,170", shell, shade=(18, 18), inner=L("300,390 200,420 90,396 30,320 34,220 90,150 180,134 262,176 288,262 252,340 170,364 100,322 90,250 136,206 200,222 218,276 178,304", 26, dark(shell, .42)))
    route = "300,390 200,420 90,396 30,320 34,220 90,150 180,134 262,176 288,262 252,340 170,364 100,322 90,250 136,206 200,222 218,276 178,304"
    f.put(f'<path d="{f.d(route, False)}" fill="none" stroke="{path}" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 15"/>')
    f.ink("166,292! 190,316!", 9, cloth)
    f.ink("190,292! 166,316!", 9, cloth)
    f.shape("60,184! 66,128! 74,128! 72,184!", wood, shade=NO, rim=NO, line=4)
    f.shape("72,130! 118,142! 72,160!", gold, shade=(3, 4), line=4.5)
    # Bedroll, tin cup.
    f.shape("112,106 104,66 130,44 236,44 262,66 256,104 236,122 132,122", cloth, shade=(8, 10), inner=L("146,40 146,126", 10, gold) + L("222,40 222,126", 10, gold))
    f.shape(oval(252, 82, 24, 38), light(cloth, .2), shade=(5, 6), inner=L("252,60 264,82 252,104 242,86 252,76", 4.5, "#7A2438"))
    f.shape("246,300! 286,298! 284,340 250,342!", "#B9C4DC", shade=(4, 5), line=4.5)
    # Head: two stalks under one straw hat, an old man's moustache.
    f.shape(limb("400,236 394,190 398,150", [26, 20, 18]), body, shade=(4, 5))
    f.shape(limb("440,240 456,196 462,160", [26, 20, 18]), body, shade=(4, 5))
    for x, y in ((398, 176), (464, 184)):
        f.shape(oval(x, y, 21, 20), "#FFFFFF", shade=NO, rim=NO, inner=S(f"{x - 24},{y - 24}! {x + 24},{y - 24}! {x + 24},{y - 2}! {x - 24},{y - 5}!", light(body, .1)) + L(f"{x - 24},{y - 5} {x + 24},{y - 2}", 5))
        f.flat(oval(x + 6, y + 6, 7, 8), INK)
    f.shape("330,162! 372,126 432,82! 484,132 526,176! 470,158 400,152", "#E9C56C", shade=(8, 9), inner=L("378,136 430,130 486,144", 5, "#A97E34") + L("406,108 430,104 456,112", 5, "#A97E34") + L("350,154 430,146 506,166", 5, "#A97E34"))
    f.flat(oval(414, 256, 13, 8), "#E8907A", .7)
    f.shape("440,252! 414,256 400,284 410,310! 424,290 444,282 470,300 482,272 464,254", "#F6F1E6", shade=(4, 5), line=4.5)
    f.ink("436,294 448,300 460,296", 5)
    f.shape("376,336! 418,350 460,330! 462,360! 418,380 372,364!", cloth, shade=(5, 6))
    f.shape("384,356! 360,420! 384,412! 398,430! 410,370!", cloth, shade=(5, 6))
    return f


def lvl_centurion():
    """One hundred feet, one hundred sandals, and he can tell when any one of them is out of step."""
    f = Figure()
    f.turn(0, 0, 0, 0, 62)
    shell, belly, red, gold, steel, strap = "#C8553A", "#F4C78A", "#D9283E", "#FFC94A", "#C8D4E8", "#7A4526"
    segs = [(28, 392, 30), (74, 402, 36), (126, 410, 41), (182, 412, 45), (240, 404, 49), (292, 380, 52), (322, 336, 55), (322, 282, 57), (296, 232, 59)]
    # Rear: a row of marching feet.
    for back in (True, False):
        for n, (x, y, r) in enumerate(segs[:6]):
            dx, lift = (22, 0 if n % 2 else 14) if back else (-6, 14 if n % 2 else 0)
            c = dark(belly, .35) if back else belly
            fy = 474 - lift
            f.shape(limb(f"{x + dx},{y + 16} {x + dx + 12},{(y + fy) / 2 + 12} {x + dx + 2},{fy - 6}", [17, 15, 13]), c, shade=(3, 4), rim=NO, line=4.5)
            f.shape(f"{x + dx - 10},{fy - 14} {x + dx + 12},{fy - 14} {x + dx + 28},{fy + 2} {x + dx + 28},{fy + 10}! {x + dx - 12},{fy + 10}!", c, shade=(3, 4), rim=NO, line=4.5, inner=L(f"{x + dx - 12},{fy + 8} {x + dx + 30},{fy + 8}", 8, strap) + L(f"{x + dx + 4},{fy - 16} {x + dx + 14},{fy + 8}", 5, strap))
    for s in ("10,380 -30,352 -46,310", "8,392 -36,384 -60,352"):
        f.shape(limb(s, [12, 9, 5]), shell, shade=(2, 3), rim=NO, line=4.5)
    # Far arms with spear and standard.
    f.shape("428,-30! 440,-30! 440,470! 428,470!", "#B9793F", shade=(3, 2), rim=NO, line=4.5)
    f.shape("434,-60! 392,-36! 392,60! 408,48! 420,66! 434,48! 448,66! 460,48! 476,60! 476,-36!", red, shade=(6, 8), inner=L("392,-22 476,-22", 8, gold) + L("410,4 410,34", 7, gold) + L(oval(434, 19, 7, 15), 6, gold) + L(oval(458, 19, 7, 15), 6, gold))
    f.shape("382,-52! 486,-52! 486,-38! 382,-38!", gold, shade=(3, 4), line=4.5)
    f.shape("434,-92! 446,-70! 434,-52! 422,-70!", gold, shade=(3, 4), line=4.5)
    f.shape(limb("350,232 400,254 432,208", [28, 24, 20]), belly, shade=(4, 5))
    f.shape("416,204 420,186 436,180 450,190 450,208 434,218", belly, shade=(3, 4), line=4.5, inner=L("420,194 438,194", 3.5) + L("420,204 438,205", 3.5))
    f.shape(limb("362,290 412,322 434,284", [28, 24, 20]), belly, shade=(4, 5))
    f.shape("416,282 420,264 436,258 450,268 450,286 434,296", belly, shade=(3, 4), line=4.5, inner=L("420,272 438,272", 3.5) + L("420,282 438,283", 3.5))
    # Armoured segments, tail to chest.
    for n, (x, y, r) in enumerate(segs):
        up = n > 5
        f.shape(oval(x, y, r, r * .94), shell, shade=(8, 9), inner=(S(oval(x - r * .62, y + r * .1, r * .62, r * .9), belly) if up else S(oval(x, y + r * .95, r * 1.1, r * .55), belly)) + (L(f"{x - r * .1},{y - r} {x + r * .28},{y} {x + r * .1},{y + r}", 7, gold) if up else L(f"{x - r * .5},{y - r} {x - r * .2},{y - r * .2} {x - r * .5},{y + r * .5}", 7, gold)))
    # Cloak from the shoulders.
    f.shape("300,176! 352,178 396,236 404,320 388,376! 366,352! 348,372! 346,300 326,240!", red, shade=(8, 10), inner=L("350,206 376,280 372,344", 5, dark(red, .5)))
    # Near arms: shield, sword, a pointing finger.
    f.shape(limb("286,330 226,350 196,318", [30, 26, 22]), belly, shade=(4, 5))
    f.shape("96,214! 150,196 204,214! 210,290 200,356! 150,376 100,356! 90,290", red, shade=(11, 13), inner=L("96,214! 150,196 204,214! 210,290 200,356! 150,376 100,356! 90,290 96,214!", 16, gold) + "".join(L(s, 6, gold) for s in ("150,286 118,236", "150,286 182,236", "150,286 118,336", "150,286 182,336")))
    f.shape(oval(150, 286, 23), gold, shade=(5, 6))
    f.shape("38,40! 56,34! 104,128! 84,138!", steel, shade=(6, 4), inner=L("50,44 92,130", 4, "#93A4C2"))
    f.shape("66,146! 116,120! 122,134! 74,158!", gold, shade=(3, 4), line=4.5)
    f.shape(limb("262,220 176,226 116,168", [34, 28, 22]), belly, shade=(5, 6))
    f.shape("90,158 96,138 114,134 130,146 130,166 112,176", belly, shade=(3, 4), line=4.5, inner=L("102,142 116,152", 3.5) + L("96,152 112,163", 3.5))
    # Head: stern, all brow and mandible, crest set sideways.
    for s in ("214,40 176,-20 118,-34", "286,40 330,-10 366,-6"):
        f.shape(limb(s, [12, 10, 6]), shell, shade=(3, 3), rim=NO, line=4.5)
    f.shape("250,42 316,62 336,118 318,172 276,198 224,198 182,172 164,118 184,62", shell, shade=(12, 13), inner=S("176,120 250,110 322,120 320,180 270,206 220,206 180,180", belly))
    f.shape("218,186! 196,184 188,206 206,230! 214,212 238,204!", "#FFF0D0", shade=(3, 4), line=4.5)
    f.shape("282,186! 304,184 312,206 294,230! 286,212 262,204!", "#FFF0D0", shade=(3, 4), line=4.5)
    f.ink("226,184 250,176 274,184", 6)
    for x, lx in ((214, -4), (284, -4)):
        f.shape(oval(x, 138, 22, 19), "#FFFFFF", shade=NO, rim=NO, line=5)
        f.flat(oval(x + lx, 141, 8, 9), INK)
    f.ink("188,112! 238,132!", 13)
    f.ink("310,112! 262,132!", 13)
    f.shape("150,64! 142,4 180,-44 250,-62 320,-44 358,4 350,64! 300,34 250,26 200,34", red, shade=(9, 10), inner="".join(L(s, 5, dark(red, .5)) for s in ("172,50 162,0", "204,34 188,-40", "234,28 226,-58", "266,28 274,-58", "296,34 312,-40", "328,50 338,0")))
    f.shape("160,124! 158,72 196,32 250,22 304,32 342,72 340,124! 300,104 250,98 200,104", gold, shade=(9, 10), inner=L("162,96 250,72 338,96", 6, "#A8702A") + S(oval(250, 54, 9), red))
    for q in pair("160,112! 188,112! 196,160 180,186! 162,160", 250):
        f.shape(q, gold, shade=(4, 5))
    return f


def penitent_monk():
    """He spilled a cup of water once. He will stand here until he is sure it cannot happen again."""
    f = Figure()
    fur, muzzle, robe, sash, wood, water, iron = "#A86E48", "#EBCFA4", "#D9B36A", "#8A4A3A", "#B98A5E", "#7FD0F0", "#8E8AA8"
    # Post.
    f.shape("214,420! 298,420! 304,500! 208,500!", wood, shade=(8, 6), inner=L("234,440 232,500", 4, "#7A5636") + L("272,436 276,496", 4, "#7A5636"))
    f.shape(oval(256, 420, 44, 12), "#E3C08E", shade=(3, 4), inner=L(oval(256, 420, 22, 5), 3, "#9A7048"))
    # The leg that does the work, and the one folded against it.
    f.shape(limb("262,320 262,370 256,398", [78, 62, 50]), fur, shade=(8, 8))
    f.shape("222,414 224,392 256,384 290,392 294,414 258,422", fur, shade=(5, 5), inner=L("240,406 240,418", 4) + L("256,406 256,420", 4) + L("272,406 272,418", 4))
    f.shape(limb("200,316 150,362 226,374", [76, 62, 44]), fur, shade=(8, 9))
    f.shape("214,350 246,352 262,372 252,394 222,392 208,374", muzzle, shade=(4, 5), inner=S(oval(236, 374, 9, 8), "#7A4A3A"))
    # Round, robed middle.
    f.shape("170,196 256,170 342,196 368,270 340,338! 300,326! 256,346! 212,326! 166,344! 144,270", robe, shade=(14, 15), inner=L("190,190 256,280 330,330", 6, dark(robe, .45)) + L("210,250 200,320", 5, dark(robe, .35)) + L("320,250 322,320", 5, dark(robe, .35)))
    f.shape("146,268! 256,290 366,268! 366,292! 256,316 146,292!", sash, shade=(5, 6))
    f.shape("290,304! 276,356! 296,350! 306,366! 316,302!", sash, shade=(4, 5), line=4.5)
    # Arms dead level, handles over the fists.
    for q in pair("158,212 110,206 40,204"):
        f.shape(limb(q, [66, 52, 40]), fur, shade=(8, 9))
    for q in pair("208,176! 140,176! 128,240! 190,262!"):
        f.shape(q, robe, shade=(8, 9))
    for x in (26, 486):
        f.ink(f"{x - 38},316 {x - 24},232 {x},206 {x + 24},232 {x + 38},316", 13)
        f.ink(f"{x - 38},316 {x - 24},232 {x},206 {x + 24},232 {x + 38},316", 5, iron)
        f.shape(f"{x - 44},310! {x + 44},310! {x + 34},398! {x - 34},398!", wood, shade=(8, 8), inner=L(f"{x - 44},332 {x + 44},332", 8, iron) + L(f"{x - 40},380 {x + 40},380", 8, iron) + L(f"{x - 12},312 {x - 10},400", 4, "#7A5636") + L(f"{x + 14},312 {x + 11},400", 4, "#7A5636"))
        f.shape(oval(x, 310, 44, 11), water, shade=NO, rim=NO, inner=S(oval(x - 10, 307, 18, 4), "#E0F7FF"))
        f.shape(f"{x - 22},208 {x - 18},186 {x + 2},178 {x + 22},188 {x + 24},210 {x + 2},222", fur, shade=(5, 6), inner="".join(L(f"{x + d},204 {x + d},218", 4) for d in (-8, 2, 12)))
    # The first drop in eleven years.
    f.shape("534,330! 544,350 534,362 524,350", water, shade=NO, rim=NO, line=4)
    # Head: concentrating with the whole face.
    for q in pair("176,72 158,40 180,16 210,28 214,58"):
        f.shape(q, fur, shade=(5, 6), inner=both("182,60 176,40 188,30 202,40 202,56")(lambda s: S(s, muzzle)))
    f.shape("256,24 318,38 352,88 350,140 318,184 256,198 194,184 162,140 160,88 194,38", fur, shade=(12, 14))
    f.shape("256,106 296,118 312,148 290,178 256,186 222,178 200,148 216,118", muzzle, shade=(7, 8), line=4.5)
    f.shape("234,110 256,102 278,110 272,128 256,136 240,128", "#4A2E3A", shade=(3, 4), line=4)
    f.ink("256,136 256,150", 5)
    f.ink("228,164 242,154 256,162 270,154 284,164", 5.5)
    for q in pair("184,88! 218,100! 186,112!"):
        f.put(L(q, 7))
    for q in pair("178,72 200,68 222,82"):
        f.put(L(q, 8, dark(fur, .5)))
    for x, y in ((342, 60), (168, 128)):
        f.shape(f"{x},{y - 14}! {x + 9},{y + 3} {x},{y + 12} {x - 9},{y + 3}", water, shade=NO, rim=NO, line=4)
    # And a full bowl on top.
    f.shape("188,-22! 324,-22! 312,18 284,36 228,36 200,18", "#4F7FB8", shade=(8, 9), inner=L("190,0 256,8 322,0", 6, "#DCEBFF"))
    f.shape(oval(256, -22, 68, 12), water, shade=NO, rim=NO, inner=S(oval(236, -25, 28, 4), "#E0F7FF"))
    return f


def riddle_sage():
    """An old snake who has taken the shape of his favourite sentence ending; the answer is under him, locked."""
    f = Figure()
    skin, belly, mark, beard, gold = "#5CA858", "#E6E8A0", "#2F7A56", "#F4F1E8", "#FFD04A"
    path = "142,196 104,110 170,24 284,2 390,60 398,170 330,250 262,300 256,376"
    wd = [84, 88, 88, 90, 92, 88, 76, 56, 18]
    spots = "".join(S(f"{x},{y - 17}! {x + 13},{y}! {x},{y + 17}! {x - 13},{y}!", mark) for x, y in ((112, 112), (156, 48), (226, 12), (304, 10), (374, 52), (402, 124), (378, 202), (322, 254)))
    # The dot: a ball with a keyhole, which he balances on.
    f.shape(oval(256, 440, 64), gold, shade=(13, 14), inner=L("196,420 256,436 316,420", 6, "#A8702A") + L("196,466 256,482 316,466", 6, "#A8702A"))
    f.shape(oval(256, 448, 27), "#E9A83A", shade=(4, 5), line=4.5)
    f.flat(oval(256, 440, 10), INK)
    f.flat("250,440! 262,440! 268,466! 244,466!", INK)
    f.shape(ribbon(path, wd), skin, shade=(12, 13), inner=S(ribbon(path, wd, .3, 1.0), belly) + "".join(L(s, 4, dark(belly, .35)) for s in ("138,110 166,104", "148,78 174,88", "172,52 190,74", "208,36 216,64", "250,28 250,58", "296,30 288,60", "336,50 316,74", "362,84 334,96", "368,122 338,118", "360,160 332,146", "336,192 314,172", "306,220 288,198", "272,246 254,226")) + spots)
    f.shape("240,366 256,352 276,362 282,378 262,388 242,380", skin, shade=(3, 4), line=4.5)
    # Head hanging from the hook, reading glasses at the end of the snout.
    f.shape("98,206! 92,268 118,322! 126,300! 144,360! 160,310! 176,336! 196,280 190,214!", beard, shade=(7, 9), inner="".join(L(s, 4, "#B7B09E") for s in ("118,230 120,290", "144,236 146,320", "170,232 170,300")))
    f.shape("142,96 196,112 222,154 216,200 188,226 142,234 96,226 68,200 62,154 88,112", skin, shade=(11, 12), inner=S("142,168 200,184 200,214 142,240 84,214 84,184", belly) + S("142,100! 158,122! 142,146! 126,122!", mark))
    f.shape("88,206! 114,196 142,208 170,196 196,206! 184,226 160,224 142,216 124,224 100,226", beard, shade=(4, 5), line=4.5)
    for x in (128, 156):
        f.flat(oval(x, 186, 4, 3), INK)
    f.shape(ribbon("142,226 142,254 130,268", [7, 6, 4]), "#E8486A", shade=NO, rim=NO, line=4)
    f.shape(ribbon("142,250 152,262 158,264", [5, 4, 3]), "#E8486A", shade=NO, rim=NO, line=3)
    for x in (106, 178):
        f.shape(oval(x, 160, 27, 25), "#FFFFFF", shade=NO, rim=NO, line=10)
        f.put(L(oval(x, 160, 27, 25), 5, gold))
        f.flat(oval(x + 4, 162, 5, 15), INK)
    f.ink("132,156 142,150 152,156", 10)
    f.ink("132,156 142,150 152,156", 5, gold)
    f.shape("66,142! 84,116 122,122 128,134! 100,132!", beard, shade=(3, 4), line=4.5)
    f.shape("216,130! 200,98 164,112 158,126! 186,124!", beard, shade=(3, 4), line=4.5)
    return f


def town_crier():
    """A howler monkey. The council gave him a bell as well, which nobody has ever managed to hear."""
    f = Figure()
    fur, face, coat, gold, red, paper, wood = "#C46A3A", "#8A5068", "#3F8A5C", "#FFC94A", "#E0483E", "#F7EBCB", "#8E6A4E"
    # Signpost, with a tail and both feet round it.
    f.shape("52,30! 72,6! 92,30! 92,500! 52,500!", wood, shade=(8, 5), inner=L("66,60 66,200", 4, "#5E4232") + L("78,260 78,440", 4, "#5E4232"))
    f.shape("20,64! -30,64! -52,86! -30,108! 104,108! 104,64!", "#C09468", shade=(5, 7), inner=L("-28,86 80,86", 5, "#7E5A3C"))
    f.shape(limb("190,390 150,470 80,440 30,470 26,430", [38, 34, 28, 22, 12]), fur, shade=(6, 7))
    f.shape(limb("230,360 190,300 100,300", [64, 50, 34]), dark(fur, .3), rim=NO)
    # Coat tails, near leg, body leaning far out.
    f.shape("190,330! 130,420! 170,414! 176,450! 214,420! 250,440! 290,350!", dark(coat, .15), shade=(8, 9))
    f.shape(limb("240,372 196,410 96,372", [72, 56, 36]), fur, shade=(8, 9))
    f.shape("44,368 60,350 96,350 116,368 108,392 64,396", face, shade=(4, 5), inner=L("62,366 62,386", 4) + L("76,364 76,388", 4) + L("90,366 90,386", 4))
    f.shape("38,300 54,284 96,284 112,300 104,320 58,324", dark(face, .2), shade=(4, 5), rim=NO, inner=L("58,298 58,314", 4) + L("72,296 72,316", 4) + L("86,298 86,314", 4))
    f.shape("214,240 270,206 330,226 344,300 306,376 240,400 188,376 186,300", coat, shade=(13, 14), inner=L("290,214 304,300 270,396", 12, gold))
    for x, y in ((276, 290), (268, 324), (254, 356)):
        f.shape(oval(x, y, 8), gold, shade=(2, 3), line=4)
    # Far arm, bell at full swing.
    f.shape(limb("316,244 410,230 440,150", [54, 46, 34]), dark(coat, .2), shade=(6, 7), rim=NO)
    f.shape("418,166! 464,172! 462,190! 414,184!", gold, shade=(3, 4), line=4.5)
    f.turn(28, 446, 130)
    f.shape("438,60! 454,60! 454,140! 438,140!", wood, shade=(3, 3), line=4.5)
    f.shape(oval(446, 74, 13), "#C98A3A", shade=(3, 4), line=4.5)
    f.shape("392,66! 408,36 410,-14 428,-34 464,-34 482,-14 484,36 500,66!", gold, shade=(9, 10), inner=L("398,44 446,52 494,44", 5, "#A8702A"))
    f.turn()
    f.shape("418,136 424,112 446,104 470,112 476,138 460,158 432,156", face, shade=(4, 5), inner=L("428,122 456,124", 4) + L("426,138 456,140", 4))
    for s in ("420,-6 408,-24", "540,96 560,104", "516,130 532,146", "398,30 380,24"):
        f.ink(s, 6, "#FFF1CF")
    # Head: nearly all of it is mouth.
    f.shape("150,150! 176,120 172,70 214,46 230,10 270,24 320,8 340,44 380,70 386,130 410,170 380,200 376,240 330,250 300,280 256,262 210,264 196,226 164,210!", fur, shade=(13, 14))
    f.shape("176,150 160,126 170,106 192,110 200,138", face, shade=(3, 4), line=4.5)
    f.shape("226,100 250,78 280,90 312,78 346,96 356,140 366,190 340,240 296,256 250,244 214,196 212,140", face, shade=(9, 10), inner=S("230,120 270,100 300,110 340,100 346,136 300,146 236,146", light(face, .25)))
    f.shape("292,132 338,142 352,184 334,226 294,238 252,226 236,188 250,146", "#5A1440", shade=NO, rim=NO, inner=S("244,226 270,196 314,196 344,226 300,250", "#F0708E"))
    f.shape("262,138! 326,136! 330,154! 300,160 260,156!", "#FFFFFF", shade=NO, rim=NO, line=3.5, inner=L("294,130 294,162", 3))
    f.ink("240,116! 268,106 272,122!", 7)
    f.ink("318,120! 322,106 346,110!", 7)
    f.flat(oval(288, 124, 4, 3), INK)
    f.flat(oval(304, 124, 4, 3), INK)
    # Tricorn.
    f.shape("168,70! 150,30 152,2! 206,18 262,8 310,-14 362,-26! 352,18 326,48! 270,40 220,54", coat, shade=(8, 9), inner=L("158,8 208,26 264,16 356,-20", 9, gold))
    # Proclamation, much longer than necessary.
    f.shape("352,302! 462,290! 474,420 452,488! 430,474! 410,494! 390,478! 366,492! 372,400", paper, shade=(8, 9), inner="".join(L(f"382,{y} {444 - y % 5 * 6},{y - 6}", 5, "#A08A60") for y in range(348, 476, 21)) + L("376,326 430,320", 9, red))
    f.shape(ribbon("342,306 410,298 474,288", [22, 22, 22]), light(paper, .3), shade=(3, 4), line=4.5)
    f.shape(limb("236,262 280,340 366,316", [58, 50, 34]), coat, shade=(8, 9), inner=L("336,300 346,336", 12, gold))
    f.shape("352,320 354,294 374,284 396,290 402,310 388,328 366,332", face, shade=(4, 5), inner=L("362,300 384,302", 4) + L("360,314 386,316", 4))
    return f


def patient_baker():
    """A sloth. The dough will be ready when it is ready, and so will he."""
    f = Figure()
    fur, face, mask, cloth, wood, dough, bowl = "#A5886E", "#F0DDBE", "#6E5244", "#F6F4EE", "#B97A48", "#F5D9A4", "#4F8FB8"
    # Slumped body behind the counter.
    f.shape("180,220 260,196 350,230 400,310 410,420! 120,420! 126,300", fur, shade=(13, 14))
    f.shape("208,300! 330,300! 352,420! 190,420!", cloth, shade=(8, 9), inner=L("230,340 312,340", 5, "#C9BFB0"))
    f.ink("214,300 196,250 206,220", 12)
    f.ink("214,300 196,250 206,220", 6, cloth)
    # Hat that gave up long before he did.
    f.shape("300,52 296,6 330,-30 380,-34 402,-10 446,-8 470,28 462,66 484,96 466,130 424,126 398,92 380,112", cloth, shade=(11, 13), inner=L("340,60 356,20 350,-4", 5, "#C9BFB0") + L("376,72 410,50 420,20", 5, "#C9BFB0") + L("404,88 440,90", 5, "#C9BFB0"))
    f.turn(14, 290, 150)
    # Head, sinking into one hand.
    f.shape("280,52 350,66 390,122 386,186 340,232 280,242 218,232 174,186 170,122 210,66", fur, shade=(13, 14))
    f.shape("280,88 336,92 366,130 360,184 320,218 280,224 240,218 200,184 194,130 224,92", face, shade=(8, 9), line=4.5, inner="".join(S(q, mask) for q in pair("190,150 222,128 256,134 262,154 230,168 194,176", 280)))
    f.shape("218,72! 280,58 342,72! 346,34! 280,20 214,34!", cloth, shade=(6, 7), inner=L("246,30 246,60", 4, "#C9BFB0") + L("280,26 280,56", 4, "#C9BFB0") + L("314,30 314,60", 4, "#C9BFB0"))
    f.shape(oval(236, 150, 17, 15), "#FFFFFF", shade=NO, rim=NO, line=4.5, inner=S("210,130! 262,130! 262,156! 210,154!", mix(mask, face, .3)) + S(oval(238, 160, 7, 6), INK))
    f.ink("219,155 254,157", 5)
    f.ink("308,152 324,160 342,152", 6)
    f.shape("260,166 280,160 300,166 296,184 280,192 264,184", "#4A3238", shade=(3, 4), line=4)
    f.ink("240,196 260,208 284,206 308,196", 5)
    f.flat(oval(222, 192, 13, 8), "#F0A08A", .7)
    f.flat(oval(338, 192, 13, 8), "#F0A08A", .7)
    f.turn()
    # Dough past the rim of a bowl it has clearly outgrown.
    f.shape("20,330! 8,270 30,190 80,150 140,150 192,186 212,260 204,330!", dough, shade=(14, 15), inner=S("50,220 70,186 104,176 90,200 66,232", light(dough, .7)) + L("130,190 150,204 160,230", 5, dark(dough, .3)) + L("60,280 80,290 104,284", 5, dark(dough, .3)))
    f.shape("4,314! 218,314! 206,376 172,418! 50,418! 16,376", bowl, shade=(11, 11), inner=L("8,340 212,340", 9, "#DCEBF8"))
    f.shape("-8,302! 230,302! 230,324! -8,324!", light(bowl, .25), shade=(4, 5))
    # Counter, elbow and long lazy claws.
    f.shape("-20,412! 500,412! 500,444! -20,444!", wood, shade=(5, 8), inner=L("20,430 180,428", 4, "#7E4E2C") + L("260,432 440,428", 4, "#7E4E2C"))
    f.shape("4,444! 476,444! 470,496! 10,496!", dark(wood, .12), shade=(8, 8), inner="".join(L(f"{x},444 {x},496", 5, "#6E4226") for x in (96, 188, 284, 380)))
    f.shape(limb("376,322 420,360 438,392", [74, 66, 54]), fur, shade=(8, 9))
    f.shape(limb("440,390 420,330 398,264", [58, 50, 44]), fur, shade=(8, 9))
    f.shape("372,270 366,238 386,220 416,226 426,254 410,280", fur, shade=(5, 6))
    for s in ("366,250! 352,226! 340,196! 362,212 380,238!", "380,236! 372,206! 366,174! 386,196 398,228!", "398,230! 398,200! 400,168! 414,196 416,232!"):
        f.shape(s, "#F7EBD0", shade=(3, 3), rim=NO, line=4)
    f.shape(limb("170,320 206,396 262,404", [66, 52, 42]), fur, shade=(8, 9))
    f.shape("246,384 274,378 296,390 296,412 268,422 244,414", fur, shade=(4, 5))
    for y in (388, 400, 412):
        f.shape(f"286,{y - 6}! 316,{y - 5} 340,{y + 6}! 312,{y + 6} 284,{y + 5}!", "#F7EBD0", shade=(2, 3), rim=NO, line=4)
    for x, y, a in ((356, 408, 15), (386, 410, 8)):
        f.shape(oval(x, y, a, 6), "#FFFFFF", shade=NO, rim=NO, line=3.5)
    return f


def tea_master():
    """A raccoon dog who once turned into a kettle for a joke and found the work suited him."""
    f = Figure()
    iron, fur, mask, cream, steam, gold, tea = "#38907E", "#B08A6A", "#5C4350", "#F3E6CC", "#E4FFF0", "#F0B84A", "#9BD06A"
    f.turn(0, 0, 0, 0, 20)
    # Tail for balance.
    tail = "120,350 40,360 -10,290 20,210 60,190"
    f.shape(limb(tail, [40, 66, 76, 66, 26]), fur, shade=(9, 11), inner="".join(L(s, 22, mask) for s in ("30,318 -4,356 -20,390", "28,276 -30,290 -60,300", "40,240 4,214 -20,190")))
    # One foot planted, one kicked up.
    f.shape(limb("214,400 206,430 204,448", [50, 42, 38]), mask, shade=(5, 6))
    f.shape("170,464! 172,444 204,434 236,444 242,464!", mask, shade=(4, 5), inner=L("190,452 190,464", 4, "#A88A94") + L("206,452 206,464", 4, "#A88A94"))
    f.shape(limb("320,390 368,424 392,404", [50, 42, 36]), mask, shade=(5, 6))
    f.shape("378,416 376,384 396,366 416,374 420,404 404,428", mask, shade=(4, 5), inner=S(oval(399, 398, 10, 14), "#D9A0A8"))
    f.turn(11, 256, 330, 0, 20)
    # The kettle: bail handle, spout, cast-iron belly with a bamboo relief.
    f.shape(ribbon("128,250 92,110 150,-20 256,-62 362,-20 420,110 384,250", [22, 20, 20, 24, 20, 20, 22]), "#8A5A44", shade=(5, 6), inner="".join(L(f"{x},{y} {x + 26},{y + 12}", 5, gold) for x, y in ((92, 60), (376, 60), (150, -40), (330, -28))))
    f.shape(limb("360,340 440,330 446,250 480,176", [84, 66, 46, 30]), iron, shade=(8, 9))
    f.shape("458,170! 500,186! 494,202! 452,186!", gold, shade=(3, 4), line=4.5)
    leaf = light(iron, .55)
    f.shape("256,190 340,200 402,256 410,330 366,398 256,424 146,398 102,330 110,256 172,200", iron, shade=(17, 18),
            inner=L("90,300 256,322 420,300", 6, dark(iron, .45)) + L("100,360 256,388 412,360", 6, dark(iron, .45)) + L("236,420 240,330 252,240", 9, leaf) + L("286,420 284,350 276,280", 7, leaf)
            + "".join(S(q, leaf) for q in ("246,290! 212,262 176,268! 206,290!", "250,262! 286,236 320,244! 290,266!", "240,350! 204,336 172,350! 206,366!", "284,336! 318,322 350,336! 316,350!")))
    for x, y in ((130, 246), (382, 246)):
        f.shape(oval(x, y, 17), gold, shade=(4, 5), line=4.5)
    f.shape("156,206! 256,184 356,206! 350,232! 256,212 162,232!", gold, shade=(4, 5))
    # Head, with the lid for a hat.
    for q in pair("186,96 158,64 164,26 200,30 222,62"):
        f.shape(q, fur, shade=(5, 6), inner=both("186,80 172,58 178,42 196,46 208,66")(lambda s: S(s, mask)))
    f.shape("256,46 320,60 356,110 390,150! 352,160! 362,184! 326,184 296,210 256,218 216,210 186,184 150,184! 160,160! 122,150! 156,110 192,60", fur, shade=(11, 13),
            inner=S("256,140 300,156 316,186 290,216 256,224 222,216 196,186 212,156", cream) + both("160,150 176,116 214,102 244,122 240,150 206,164 176,172")(lambda s: S(s, mask)))
    f.ink("196,134 212,124 230,134", 6, cream)
    f.shape(oval(302, 132, 15, 16), "#FFF6E0", shade=NO, rim=NO, line=4)
    f.flat(oval(306, 134, 7, 9), INK)
    f.ink("278,104 300,98 322,108", 6, cream)
    f.shape("238,158 256,150 274,158 268,172 256,180 244,172", "#3A2638", shade=(3, 4), line=4)
    f.shape("226,188! 256,198 286,188! 276,206 256,210 236,206", "#B8405A", shade=NO, rim=NO, line=4)
    f.shape("178,70! 200,34 256,20 312,34 334,70! 256,56", iron, shade=(6, 7), inner="".join(S(oval(x, y, 4), light(iron, .4)) for x, y in ((214, 46), (242, 38), (270, 38), (298, 46))))
    f.shape(oval(256, 10, 17), gold, shade=(4, 5))
    # Arm on hip, arm with the cup, just under the spout.
    f.shape(limb("134,268 74,300 118,346", [48, 38, 30]), mask, shade=(6, 7))
    f.shape("102,332 122,324 142,336 144,354 124,364 104,354", mask, shade=(4, 5), inner=L("128,336 142,342", 4, "#A88A94") + L("124,346 140,353", 4, "#A88A94"))
    f.turn(0, 0, 0, 0, 20)
    f.shape(ribbon("494,226 522,246 520,336", [10, 12, 9]), tea, shade=NO, rim=NO, line=4.5)
    f.shape("472,336! 562,336! 552,374 536,392! 498,392! 482,374", "#F6F1E6", shade=(7, 8), inner=S("488,354 516,364 544,354 534,370 502,370", iron))
    f.shape(oval(517, 336, 45, 10), tea, shade=NO, rim=NO, line=4.5)
    f.shape(limb("350,350 410,424 488,402", [50, 42, 32]), mask, shade=(6, 7))
    f.shape("470,394 484,378 516,384 544,380 550,398 524,414 486,414", mask, shade=(4, 5), inner=L("504,390 506,406", 4, "#A88A94") + L("522,390 524,404", 4, "#A88A94"))
    for s in ("550,316 560,298 548,280 558,262",):
        f.ink(s, 6, steam, .85)
    return f


def harbour_warden():
    """Nothing ties up at this pier until a walrus has looked at it for a long time."""
    f = Figure()
    hide, coat, tusk, brass, wood, glow = "#C08A7A", "#2F5F9A", "#FFF6E0", "#F0B84A", "#A8714A", "#8FF0FF"
    # Pier and posts.
    f.shape("-30,440! 520,440! 520,468! -30,468!", wood, shade=(6, 8), inner="".join(L(f"{x},440 {x},468", 5, "#6E4428") for x in (40, 130, 220, 310, 400, 480)))
    for x in (6, 430):
        f.shape(f"{x},462! {x + 46},462! {x + 42},508! {x + 4},508!", dark(wood, .25), shade=(7, 5))
    # A back like a hill, tail flippers trailing on the planks.
    f.shape("400,400! 470,396 520,370 532,396! 508,412 536,436! 480,446 400,442!", hide, shade=(7, 8), inner=L("500,406 470,414", 5, dark(hide, .4)))
    f.shape("130,240 200,170 300,150 384,200 436,300 446,440! 96,440! 92,330", coat, shade=(17, 18), inner=L("236,250 226,340 232,440", 6, dark(coat, .5)) + L("400,280 414,360 410,430", 6, dark(coat, .5)))
    for y in (300, 346, 392):
        for x in (176, 262):
            f.shape(oval(x + (y - 300) * .02, y, 11), brass, shade=(3, 4), line=4.5)
    f.shape("80,404! 444,404! 446,430! 80,430!", "#7A4A34", shade=(5, 6), inner=S("186,398! 236,398! 236,436! 186,436!", brass))
    # Lantern held out over the water.
    f.glow(4, 336, 60, glow, .75)
    f.ink("-16,300 4,268 26,300", 14)
    f.ink("-16,300 4,268 26,300", 6, brass)
    f.shape("-24,312! 34,312! 26,296 -16,296", brass, shade=(3, 4), line=4.5)
    f.shape("-22,314! 32,314! 38,368! -28,368!", "#E9FEFF", shade=NO, rim=NO, line=4.5, inner=S("5,322 20,348 5,364 -10,348", glow))
    f.shape("-32,366! 42,366! 36,384! -26,384!", brass, shade=(3, 4), line=4.5)
    f.shape(limb("130,300 60,334 20,268", [70, 58, 42]), light(coat, .1), shade=(9, 10))
    f.shape("-8,274 -8,248 12,234 38,242 46,264 30,282 8,286", hide, shade=(5, 6), inner=L("8,246 36,256", 4) + L("4,262 32,270", 4))
    # Collar and head.
    f.shape("108,232! 150,206 300,196 352,200! 366,250! 250,290 120,284!", light(coat, .18), shade=(6, 8))
    f.shape("120,100 180,56 262,52 322,96 336,170 310,228 230,256 140,248 92,206 90,146", hide, shade=(14, 15), inner=L("290,206 306,190", 5, dark(hide, .4)) + L("280,222 300,212", 5, dark(hide, .4)))
    # Tusks, then the moustache that hides everything else.
    for s in ("112,226! 146,232! 142,300 122,350! 108,300", "178,234! 214,228! 214,300 196,352! 180,300"):
        f.shape(s, tusk, shade=(6, 7))
    f.shape("160,166 196,152 246,166 270,204 252,240 206,248 164,232 118,246 74,232 60,196 82,162 126,152", light(hide, .32), shade=(9, 10), inner="".join(S(oval(x, y, 3.5), dark(hide, .5)) for x, y in ((92, 190), (108, 206), (88, 212), (122, 186), (202, 190), (220, 206), (238, 188), (240, 212), (202, 216))))
    f.shape("132,154 160,144 190,152 184,172 160,182 138,172", "#5A3444", shade=(4, 5), line=4.5)
    for s in ("78,206 40,204 16,218", "80,218 48,228 30,246", "250,204 292,200 316,210", "250,218 286,226 306,242"):
        f.ink(s, 4, "#FFF6E0")
    f.shape(oval(118, 124, 11, 12), INK, shade=NO, rim=NO, line=3)
    f.shape(oval(216, 122, 12, 13), INK, shade=NO, rim=NO, line=3)
    f.flat(oval(114, 120, 4), "#FFFFFF")
    f.flat(oval(212, 118, 4), "#FFFFFF")
    f.shape("90,112! 104,96 134,100 138,116! 116,110", tusk, shade=(3, 4), line=4.5)
    f.shape("190,112! 204,92 240,96 250,116! 220,108", tusk, shade=(3, 4), line=4.5)
    # Cap and the gull that comes with the job.
    f.shape("92,84! 78,40 130,8 220,2 310,22 338,62 322,100! 210,70", "#F2EEE2", shade=(9, 10))
    f.shape("94,82! 210,60 324,92! 326,118! 210,86 96,106!", coat, shade=(5, 6), inner=L("96,98 210,78 324,110", 5, brass))
    f.shape("90,104! 150,84 214,86! 196,106 140,110 80,126!", "#3E3A5E", shade=(4, 5))
    f.shape(oval(166, 66, 15, 16), brass, shade=(4, 5), line=4.5)
    f.turn(0, 0, 0, -58, -2)
    f.shape("236,6! 250,-28 290,-44 340,-30 392,-34! 356,4 310,16 262,14!", "#FFFFFF", shade=(6, 7), inner=S("290,-30 330,-26 400,-40 360,4 310,2", "#AEB9CC"))
    f.shape("250,-10 232,-26 232,-48 254,-58 274,-46 274,-20", "#FFFFFF", shade=(4, 5))
    f.shape("234,-44! 208,-36! 236,-30!", brass, shade=NO, rim=NO, line=4)
    f.flat(oval(248, -41, 4), INK)
    f.turn()
    # Boat hook, planted.
    f.shape("376,40! 390,36! 436,440! 422,440!", wood, shade=(4, 4))
    f.shape("370,44! 360,4! 376,-34! 390,2! 420,-4 426,20 408,36! 408,18 394,20! 398,42!", "#C8D4E8", shade=(5, 6), line=4.5)
    f.shape(limb("344,240 390,330 402,262", [78, 66, 48]), light(coat, .1), shade=(9, 10))
    f.shape("376,268 378,234 400,218 428,226 434,252 418,276", hide, shade=(5, 6), inner=L("394,232 428,240", 4) + L("392,248 430,254", 4))
    return f


def oath_companion():
    """He gave his paw once, solemnly, and as far as he is concerned that settles it for life."""
    f = Figure()
    fur, pale, rose, gold, steel, nose = "#E9A95C", "#FFE9C4", "#D9568A", "#FFD86A", "#C4CCE8", "#4A2E3E"
    # Plume of a tail, far foreleg.
    f.shape("110,430 40,440 -10,400 -20,330! 14,350 20,318! 50,360 100,376", fur, shade=(8, 10), inner=S("-20,330 0,400 50,430 110,436 60,460 -30,420", pale))
    f.shape(limb("300,300 330,390 326,452", [62, 44, 38]), dark(fur, .28), rim=NO)
    f.shape("302,482! 300,456 326,446 360,456 368,482!", dark(fur, .28), rim=NO, shade=(4, 5), inner=L("334,466 334,482", 4) + L("350,466 350,482", 4))
    # Seated body.
    f.shape("250,180 320,196 344,260 336,340 300,410 250,460 130,470 84,430 90,350 140,280 200,220", fur, shade=(15, 16), inner=S("300,220 350,240 340,350 300,420 280,360 290,290", pale))
    f.shape("130,470! 92,430 100,360 150,330 206,352 226,410 210,460! 270,462 284,484! 120,486!", fur, shade=(10, 10), inner=L("240,470 240,484", 4) + L("258,472 260,484", 4) + L("140,370 180,360 206,390", 5, dark(fur, .35)))
    # Cape and plate.
    f.shape("246,196! 180,224 112,300 70,392! 104,384! 118,420! 150,390! 180,410! 206,350! 246,330! 290,260!", rose, shade=(10, 12), inner=L("220,230 150,320 120,390", 5, dark(rose, .5)) + L("250,250 200,310 180,380", 5, dark(rose, .5)))
    f.shape("250,206! 340,214! 366,270 350,340! 304,366 266,336! 246,270", steel, shade=(10, 12), inner=L("256,226 344,232", 6, gold) + L("306,234 314,356", 5, "#8590B4"))
    # The paw.
    f.shape(limb("320,300 396,336 446,250", [72, 56, 44]), fur, shade=(9, 10))
    f.shape("394,290! 424,254! 462,282! 436,322!", steel, shade=(5, 6), inner=L("406,300 446,304", 5, gold))
    f.shape("422,240 414,196 432,166 466,160 494,178 494,218 470,248 444,254", fur, shade=(7, 8), inner=S(oval(460, 222, 17, 14), "#E88A9A") + "".join(S(oval(x, y, 7, 9), "#E88A9A") for x, y in ((434, 198), (454, 186), (476, 194))))
    # Scarf, medal: half a heart, the other half is yours.
    f.shape("230,176! 290,206 356,190! 364,226! 296,248 228,222!", rose, shade=(6, 7))
    f.ink("306,240 318,262", 5)
    f.shape("326,258! 306,240 280,252 284,284 328,322! 318,304! 334,292! 316,276!", gold, shade=(4, 5), line=4.5)
    # Head lifted, ears back, eyes entirely sincere.
    f.shape("220,90 226,40 280,14 336,22 366,58 416,88 446,96 456,124 436,146 388,160 356,192 300,204 248,190 222,146", fur, shade=(12, 13), inner=S("330,18 352,60 420,90 460,110 440,150 390,150 350,180 330,140 340,90 318,50", pale))
    f.shape("422,86 446,82 462,96 458,114 436,112", nose, shade=(3, 4), rim=(2, 2), line=4.5)
    f.ink("450,116 440,134 404,142 378,136", 5.5)
    f.shape("388,144! 416,142! 418,164 402,174 390,162", "#F07A92", shade=(3, 3), rim=NO, line=4.5)
    f.shape(oval(352, 86, 17, 19), "#FFFFFF", shade=NO, rim=NO, line=4.5)
    f.flat(oval(356, 86, 12, 14), "#6E3A22")
    f.flat(oval(358, 86, 7, 9), INK)
    f.flat(oval(351, 79, 4.5), "#FFFFFF")
    f.ink("332,58 350,48 370,56", 6, dark(fur, .4))
    f.shape("282,40 240,30 198,60 180,120 186,176 214,190 240,164 258,116 290,82", dark(fur, .16), shade=(9, 10), inner=L("236,60 212,110 212,160", 5, dark(fur, .5)))
    return f


FIGURES = {
    "glad_recruit": glad_recruit,
    "glad_net": glad_net,
    "god_servant": god_servant,
    "forgotten_mage": forgotten_mage,
    "blind_seer": blind_seer,
    "astral_weaver": astral_weaver,
    "cursed_samurai": cursed_samurai,
    "storm_witch": storm_witch,
    "plague_doctor": plague_doctor,
    "dark_cavalry": dark_cavalry,
    "abyss_warlock": abyss_warlock,
    "crimson_knight": crimson_knight,
    "royal_assassin": royal_assassin,
    "glad_juggernaut": glad_juggernaut,
    "shadow_mercenary": shadow_mercenary,
    "shadow_blacksmith": shadow_blacksmith,
    "dark_alchemist_shadow": dark_alchemist_shadow,
    "mind_flayer": mind_flayer,
    "calendar_knight": calendar_knight,
    "quest_boss_wind_walker": quest_boss_wind_walker,
    "shieldbreaker": shieldbreaker,
    "diligent_artisan": diligent_artisan,
    "pilgrim": pilgrim,
    "lvl_centurion": lvl_centurion,
    "penitent_monk": penitent_monk,
    "riddle_sage": riddle_sage,
    "town_crier": town_crier,
    "patient_baker": patient_baker,
    "tea_master": tea_master,
    "harbour_warden": harbour_warden,
    "oath_companion": oath_companion,
}
