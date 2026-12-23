"""Bosses, S rank and seasonal: the Echo you win, seen from the wrong side of the fight."""
import math

from ink import INK, Figure, burst, dark, flip, light, mix, oval, pair, ribbon

S, L = Figure.fill, Figure.stroke
NO = (0, 0)
from folk import limb


def astral_dragon():
    """Head-on and closing, with a star already between its teeth."""
    f = Figure()
    body, belly, mane, bone = "#3D49B8", "#C9B8FF", "#8FE3FF", "#FFE9B0"
    loop = "300,380 440,350 476,230 400,90 256,44 112,90 36,230 72,400 190,470 330,482 440,450"
    for s in ("440,120! 492,96 500,50! 462,66 420,84!", "478,220! 512,214 520,176! 494,184 474,190!", "72,120! 20,96 12,50! 50,66 92,84!", "34,220! 0,214 -8,176! 18,184 38,190!",
              "36,330! -6,340 -14,376! 16,366 50,366!", "300,52! 330,14 372,6! 356,34 346,66!", "212,52! 182,14 140,6! 156,34 166,66!"):
        f.shape(s, mane, shade=(5, 6))
    stars = [(452, 290), (462, 200), (400, 118), (310, 66), (200, 66), (110, 118), (50, 210), (56, 330), (110, 424)]
    f.shape(ribbon(loop, [60, 84, 82, 76, 72, 74, 78, 78, 66, 44, 6]), body, inner=S(ribbon(loop, [60, 84, 82, 76, 72, 74, 78, 78, 66, 44, 6], .4, 1.0), belly)
            + "".join(L(f"{a},{b} {c},{d}", 2, "#DDE6FF", .7) for (a, b), (c, d) in zip(stars, stars[1:])) + "".join(S(oval(x, y, 5), "#FFFFFF") for x, y in stars))
    f.shape("440,450! 476,420 508,440! 484,454 506,486! 462,482 430,464!", mane, shade=(4, 5))
    for w in pair("186,196! 116,170 96,204! 128,214 88,248! 132,252 104,296! 146,286 136,332! 182,306 204,300!"):
        f.shape(w, mane, shade=(6, 8))
    for w in pair("206,156! 150,120 140,44! 176,92 236,136!"):
        fl = (lambda s: s) if w[0:3] == "206" else flip
        f.shape(w, bone, shade=(6, 7), inner=L(fl("150,92 174,90"), 5, "#C9A15A") + L(fl("164,120 200,112"), 5, "#C9A15A"))
    # Lower jaw, throat, star, upper jaw: in that order, coming at you.
    f.shape("176,300! 180,390 214,448 256,464 298,448 332,390 336,300!", body, shade=(9, 11), inner=S("200,420 256,440 312,420 300,480 212,480", belly))
    f.shape("188,290! 324,290! 316,384 286,424 256,430 226,424 196,384", "#6A1846", shade=NO, rim=NO, inner=S("214,410 232,376 256,384 280,376 298,410 256,440", "#E8527A"))
    f.glow(256, 344, 96, "#FFE9A0", .9)
    f.shape(burst(256, 346, 46, 20, 5), "#FFD75E", shade=(6, 7), inner=L("256,304! 256,342! 226,362!", 4, "#FFF6D0"))
    for x, y in ((206, 392), (228, 414), (284, 414), (306, 392)):
        f.shape(f"{x - 11},{y + 5}! {x},{y - 28}! {x + 11},{y + 5}!", "#FFFFFF", shade=(3, 3), rim=NO, line=4)
    f.shape("256,130 320,146 362,196 356,240 326,262 332,304! 300,318 280,304 256,312 232,304 212,318 180,304! 186,262 156,240 150,196 192,146", body, shade=(11, 13),
            inner=S("256,240 296,250 306,300 256,316 206,300 216,250", light(body, .25)))
    for x, y, h in ((194, 306, 44), (222, 314, 26), (290, 314, 26), (318, 306, 44)):
        f.shape(f"{x - 11},{y - 4}! {x + 11},{y - 4}! {x},{y + h}!", "#FFFFFF", shade=(3, 3), rim=NO, line=4)
    for w in pair("228,272 240,264 248,274 240,282"):
        f.shape(w, INK, shade=NO, rim=NO, line=3)
    for w in pair("164,192! 206,200 238,232! 214,246 184,232"):
        f.shape(w, "#FFD75E", shade=NO, rim=NO, inner=S(oval(208 if w[0:3] == "164" else 304, 222, 6, 18), INK))
    for w in pair("150,172! 200,170 250,226! 240,238 196,196 158,196!"):
        f.shape(w, dark(body, .2), shade=(4, 5))
    f.shape("256,136! 270,166! 256,204! 242,166!", mane, shade=(4, 5), line=4)
    for w in pair("214,284 150,300 100,360 118,420"):
        f.ink(ribbon(w, [9, 8, 6, 3]), 5)
        f.flat(ribbon(w, [9, 8, 6, 3]), mane)
    return f


def storm_bringer():
    """The whole sky leaning over you."""
    f = Figure()
    cloud, under, bolt, skin = "#8F98D8", "#4B4F86", "#FFD84A", "#7A86E0"
    for s in ("120,330! 70,410! 104,408! 60,500! 168,390! 130,392! 176,330!", "392,330! 442,410! 408,408! 452,500! 344,390! 382,392! 336,330!", "226,360! 196,430! 228,428! 210,504! 300,408! 262,410! 292,360!"):
        f.shape(s, bolt, shade=(6, 8))
    f.shape("40,330 6,280 30,226 74,212 66,150 118,104 170,116 192,54 262,26 326,56 344,112 400,104 446,150 438,212 484,226 506,280 472,330 420,352 372,340 330,376 256,384 182,376 140,340 92,352", under, shade=(12, 16))
    f.shape("76,300 48,262 74,222 116,218 112,166 158,136 200,148 218,88 262,66 306,88 316,148 358,136 402,166 396,218 440,222 464,262 436,300 390,300 340,250 256,236 172,250 122,300", cloud, shade=(12, 14))
    for w in pair("196,104! 150,70 140,10! 188,36 232,84!"):
        f.shape(w, "#F4E3C1", shade=(6, 7), inner=L("152,50 176,44" if w[0:3] == "196" else flip("152,50 176,44"), 5, "#B99A66"))
    f.shape("138,216! 200,206 250,240! 236,268 176,272 146,250", "#FFF8D8", shade=(5, 6), rim=NO)
    f.shape("374,216! 312,206 262,240! 276,268 336,272 366,250", "#FFF8D8", shade=(5, 6), rim=NO)
    for x in (206, 306):
        f.glow(x, 246, 44, bolt, .8)
        f.shape(oval(x, 246, 17, 15), bolt, shade=NO, rim=NO, line=5)
        f.flat(oval(x, 246, 6), INK)
    f.shape("122,196! 190,176 256,226! 322,176 390,196! 330,206 256,254! 182,206", under, shade=(5, 7))
    f.shape("156,290! 208,282 256,292 304,282 356,290! 340,344 296,366 256,370 216,366 172,344", "#2A1040", shade=NO, rim=NO, inner=S("190,350 230,330 256,340 282,330 322,350 290,380 222,380", bolt))
    for x, y, h in ((180, 288, 34), (212, 284, 26), (300, 284, 26), (332, 288, 34)):
        f.shape(f"{x - 14},{y}! {x + 14},{y}! {x},{y + h}!", "#FFFFFF", shade=(3, 4), rim=NO, line=4)
    # Hands take hold of the edge of the world.
    for w in (0, 1):
        fl = flip if w else (lambda s: s)
        f.shape(fl("20,300 60,286 112,304 122,342 92,362 40,356 14,332"), skin, shade=(6, 8))
        for x in (30, 58, 86, 112):
            f.shape(fl(f"{x - 14},328 {x},320 {x + 14},328 {x + 13},366 {x},388! {x - 13},366"), skin, shade=(4, 5), line=4.5)
            f.shape(fl(f"{x - 8},368 {x},364 {x + 8},368 {x},388!"), "#FFF3C0", shade=NO, rim=NO, line=3)
        f.shape(fl("16,304! 118,290! 124,312! 18,328!"), "#F2B93F", shade=(4, 5))
    return f


def time_master():
    """The hour it stopped being polite: the case has burst and the hands have become legs."""
    f = Figure()
    wood, brass, face, glass = "#8A4B32", "#F2B93F", "#FBF1DA", "#7FE7FF"

    def gear(x, y, r, col=brass):
        n = 9
        pts = " ".join(f"{x + r * k * math.cos(q):.1f},{y + r * k * math.sin(q):.1f}!" for i in range(n) for q, k in ((math.tau * i / n, .78), (math.tau * (i + .18) / n, 1), (math.tau * (i + .48) / n, 1), (math.tau * (i + .66) / n, .78)))
        f.shape(pts, col, shade=(4, 5), line=4.5)
        f.shape(oval(x, y, r * .34), "#3A2A44", shade=NO, rim=NO, line=4)
    # Eight clock-hand legs.
    for a, b, c in (("190,300", "74,196", "20,330"), ("186,336", "88,280", "48,450"), ("200,366", "130,352", "126,486")):
        for fl in ((lambda s: s), flip):
            f.shape(ribbon(fl(f"{a} {b}"), [22, 14]), "#4A4C78", shade=(3, 4))
            x, y = (float(v) for v in b.split(","))
            u, v = (float(q) for q in c.split(","))
            nx, ny = -(v - y), u - x
            m = math.hypot(nx, ny)
            nx, ny = nx / m, ny / m
            px, py = x + (u - x) * .62, y + (v - y) * .62
            f.shape(fl(f"{x + nx * 5:.0f},{y + ny * 5:.0f}! {px + nx * 6:.0f},{py + ny * 6:.0f}! {px + nx * 19:.0f},{py + ny * 19:.0f}! {u},{v}! {px - nx * 19:.0f},{py - ny * 19:.0f}! {px - nx * 6:.0f},{py - ny * 6:.0f}! {x - nx * 5:.0f},{y - ny * 5:.0f}!"), "#4A4C78", shade=(4, 4))
            f.shape(oval(x if fl("1,1")[0] == "1" else 512 - x, y, 13), brass, shade=(3, 4))
    gear(120, 90, 40)
    gear(404, 74, 34, "#D98A3A")
    gear(436, 146, 24)
    gear(70, 146, 22, "#D98A3A")
    # Burst case.
    f.shape("180,250! 332,250! 346,420! 316,408! 300,446! 272,418! 250,462! 226,420! 200,440! 192,410! 166,424!", wood, shade=(11, 12))
    f.shape("206,274! 306,274! 312,390! 288,376! 270,402! 250,380! 226,404! 200,384!", "#1E2A44", shade=NO, rim=NO)
    f.glow(256, 330, 64, glass, .8)
    gear(236, 330, 27)
    gear(280, 352, 22, "#D98A3A")
    f.shape("138,250! 132,130 180,66 256,48 332,66 380,130 374,250!", wood, shade=(13, 14))
    f.shape("150,78! 160,26 218,44 256,-6! 294,44 352,26 362,78! 310,58 256,48 202,58", brass, shade=(6, 7), inner=S(oval(256, 34, 9, 11), "#E8405A"))
    f.shape("124,240! 388,240! 398,266! 114,266!", brass, shade=(5, 6))
    f.shape(oval(256, 152, 96), brass, shade=(9, 10))
    f.shape(oval(256, 152, 82), face, shade=(9, 10), rim=NO, line=4, inner="".join(L(f"{256 + 66 * math.sin(math.tau * i / 12):.0f},{152 - 66 * math.cos(math.tau * i / 12):.0f} {256 + 77 * math.sin(math.tau * i / 12):.0f},{152 - 77 * math.cos(math.tau * i / 12):.0f}", 6) for i in range(12) if i not in (5, 6, 7)))
    f.ink("316,96! 296,118! 312,134! 284,150!", 5)
    f.ink("296,118! 276,112!", 4)
    # Gear-toothed mouth.
    f.shape("192,176! 224,186 256,188 288,186 320,176! 312,206 286,224 256,228 226,224 200,206", "#4A1226", shade=NO, rim=NO)
    for x, y in ((210, 181), (234, 187), (256, 188), (278, 187), (302, 181)):
        f.shape(f"{x - 10},{y - 2}! {x + 10},{y - 2}! {x + 6},{y + 15}! {x - 6},{y + 15}!", brass, shade=(2, 3), rim=NO, line=4)
    for x, y in ((226, 222), (256, 227), (286, 222)):
        f.shape(f"{x - 6},{y - 14}! {x + 6},{y - 14}! {x + 9},{y + 2}! {x - 9},{y + 2}!", brass, shade=(2, 3), rim=NO, line=4)
    for w in pair("190,120! 218,122 244,146! 226,158 200,148"):
        f.shape(w, "#E8405A", shade=NO, rim=NO, inner=S(oval(222 if w[0:3] == "190" else 290, 140, 5, 9), INK))
    for w in pair("256,166! 232,150 198,102 168,94! 184,120 214,164 240,178"):
        f.shape(w, "#3A2A44", shade=(3, 4), line=4)
    f.shape(oval(256, 168, 11), brass, shade=(3, 3), line=4)
    f.shape("250,408! 262,408! 262,452! 250,452!", brass, shade=(2, 3), line=4)
    f.shape(oval(256, 474, 25), brass, shade=(6, 7), inner=S(burst(256, 474, 17, 8, 8), "#FFF3C0"))
    return f


def boss_star_breaker():
    """Already in the air. You are the star."""
    f = Figure()
    coat, trim, pink, gold, steel, skin, boot = "#34489A", "#F4E3C1", "#FF4F9A", "#F6B73C", "#9FB2D8", "#8E6BD8", "#7A4630"
    f.shape("236,232! 330,196 420,214! 392,240 446,268! 386,276 396,316! 330,290 262,284!", pink, shade=(8, 10))
    # Coat tails and legs tucked up behind.
    f.shape("276,264 340,300 408,330 470,410! 414,404! 412,450! 360,416! 336,452! 300,396! 250,350", coat, shade=(10, 12), inner=L("470,410! 414,404! 412,450! 360,416! 336,452! 300,396!", 13, trim))
    f.shape("262,322 308,336 330,376 300,410 268,400 280,372 244,352", dark(coat, .3), shade=(6, 7))
    f.shape("264,386! 306,404! 298,440 312,470! 250,486! 236,462 256,432", boot, shade=(6, 7), inner=L("258,400! 304,420!", 7, trim))
    f.shape("208,316 250,330 246,372 206,404 172,392 190,366 188,340", dark(coat, .3), shade=(6, 7))
    f.shape("170,374! 206,404! 184,428 176,458! 118,440! 124,414 152,400", boot, shade=(6, 7), inner=L("160,386! 196,416!", 7, trim))
    f.shape("186,226 250,214 306,250 300,310 254,352 196,342 170,290", coat, shade=(10, 12), inner=S("200,214! 236,214! 250,350! 206,346!", trim) + S("240,214! 262,220! 212,346! 192,332!", boot))
    f.shape("174,296! 286,322! 276,346! 178,322!", boot, shade=(4, 5), inner=S("206,298! 240,306! 234,340! 200,330!", gold))
    # Hammer at the top of the swing.
    f.turn(58, 110, 78)
    f.shape("46,6! 62,-10! 154,-10! 170,6! 170,158! 154,174! 62,174! 46,158!", steel, shade=(12, 13), inner=S("36,22! 180,22! 180,48! 36,48!", gold) + S("36,118! 180,118! 180,144! 36,144!", gold))
    f.shape(burst(108, 83, 30, 13, 5), pink, shade=(4, 5))
    f.shape("56,176! 160,176! 148,196! 164,214! 132,206! 112,236! 98,206! 58,216! 72,196!", "#FFD9F4", shade=(5, 6))
    f.turn()
    for s in ("20,250! 38,236! 44,256! 30,268!", "70,284! 86,270! 92,290! 78,300!", "150,262! 164,250! 168,268!"):
        f.shape(s, "#FFD9F4", shade=(3, 3), line=4)
    # Head, thrust down at the target.
    f.turn(-16, 256, 220, 18, 30)
    f.shape("198,180 206,146 320,146 326,184 314,228 284,256 254,262 224,252 206,226", skin, shade=(8, 10))
    f.shape("216,226! 256,234 306,222! 296,252 258,262 226,250", "#2A1038", shade=NO, rim=NO, inner=S("214,222! 256,234 308,218! 302,234 258,244 222,238", "#FFFFFF"))
    for x in (232, 298):
        f.glow(x, 186, 44, pink, .7)
        f.shape(oval(x, 186, 33, 29), gold, shade=(4, 5))
        f.shape(oval(x, 186, 22, 19), pink, shade=(4, 5), rim=NO, line=4, inner=S(oval(x, 186, 8, 7), "#FFFFFF"))
    f.shape("198,158! 264,180! 334,152! 334,166! 264,196! 198,174!", dark(coat, .3), shade=(3, 4))
    f.shape("128,158 190,130 262,122 340,130 402,154 350,172 262,162 178,174", coat, shade=(4, 8))
    f.shape("198,144 206,88 238,64 270,76 304,62 332,92 336,144 266,152", coat, shade=(9, 11))
    f.shape("194,146! 198,116! 216,130! 230,104! 248,128! 268,94! 288,128! 310,104! 320,130! 338,116! 342,146! 268,156", gold, shade=(5, 6), inner=S(oval(268, 134, 7, 8), pink))
    f.turn()
    # Both fists on the handle, in front of everything.
    f.shape(ribbon("128,120 160,232 208,396", [20, 20, 20]), "#8A5636", shade=(4, 5))
    f.shape(limb("212,288 196,304 178,282", [46, 40, 34]), dark(coat, .2), shade=(5, 6))
    f.shape("142,268 154,246 180,242 196,260 192,286 170,296 148,288", boot, shade=(5, 6), inner=L("154,260 172,256", 4) + L("156,276 174,272", 4))
    f.shape(limb("302,300 270,368 220,352", [54, 48, 38]), coat, shade=(7, 8))
    f.shape("170,338 182,316 210,314 224,334 220,360 196,368 176,360", boot, shade=(5, 6), inner=L("182,332 200,328", 4) + L("184,348 202,344", 4))
    return f


def sangreal_blood_knight():
    """Off the piste, with the second blade he never mentions."""
    f = Figure()
    red, armor, plume, gold, steel = "#A81C34", "#5B5872", "#E83A4E", "#F2B93F", "#E3EAFA"
    f.shape("200,150! 110,120 46,40! 58,130 4,150! 46,200 6,270! 60,276 40,360! 96,344 96,430! 160,380 256,420 352,380 416,430! 416,344 472,360! 452,276 506,270! 466,200 508,150! 454,130 466,40! 402,120 312,150!", red, shade=(13, 15),
            inner="".join(L(s, 6, dark(red, .5)) + L(flip(s), 6, dark(red, .5)) for s in ("190,170 110,150 46,40", "186,200 90,190 4,150", "180,240 90,260 6,270", "184,280 110,310 40,360", "196,310 140,360 96,430")))
    for w in pair("206,322 256,338 226,392 190,420 176,452! 124,452! 138,404 176,360"):
        f.shape(w, armor, shade=(8, 9), inner=L("150,400 190,424" if w[0:3] == "206" else flip("150,400 190,424"), 6, gold))
    for w in pair("120,440! 184,444! 182,470 176,490! 78,490! 88,468"):
        f.shape(w, "#7A2A2E", shade=(5, 6))
    for w in pair("190,376 168,366 146,384 156,410 184,404"):
        f.shape(w, gold, shade=(5, 6))
    f.shape("186,176 256,160 326,176 336,240 310,318 256,344 202,318 176,240", armor, shade=(11, 13), inner=S("256,196! 296,226! 256,300! 216,226!", red) + L("256,196! 296,226! 256,300! 216,226! 256,196!", 5, gold) + S(oval(256, 238, 13, 15), plume))
    f.shape("196,304! 316,304! 312,328! 200,328!", "#4A2430", shade=(4, 5), inner=S("240,298! 272,298! 272,332! 240,332!", gold))
    f.shape("204,328! 246,334! 232,388! 212,364! 190,380!", red, shade=(5, 6))
    f.shape("308,328! 266,334! 280,388! 300,364! 322,380!", red, shade=(5, 6))
    # Crossed blades.
    f.shape("172,300! 188,314! 424,60! 432,28! 402,42!", steel, shade=(6, 4), line=4.5, inner=L("186,300 420,44", 4, "#8C9ABF"))
    f.shape("340,300! 324,314! 88,60! 80,28! 110,42!", steel, shade=(6, 4), line=4.5, inner=L("326,300 92,44", 4, "#8C9ABF"))
    for w in pair("190,196 140,206 112,260 124,304 160,322 176,298 156,276 168,250 206,238"):
        fl = (lambda s: s) if w[0:3] == "190" else flip
        f.shape(w, armor, shade=(7, 8), inner=L(fl("114,262 158,272"), 6, gold))
        f.shape(fl("144,282! 208,334! 198,346! 134,294!"), gold, shade=(3, 4))
        f.shape(fl("148,322! 164,336! 132,374! 116,360!"), "#4A2430", shade=(3, 3))
        f.shape(fl("142,300 170,298 186,320 172,344 146,342 132,322"), "#7A2A2E", shade=(5, 6), inner=L(fl("146,312 164,336"), 4) + L(fl("160,304 176,328"), 4))
        f.shape(fl("212,190! 196,150 150,132 112,152! 122,186 156,212 190,216!"), steel, shade=(7, 8), inner=L(fl("126,160 160,164 198,196"), 5, "#8C9ABF"))
        f.shape(fl("140,142! 118,104! 164,130!"), steel, shade=(4, 5))
    # Helm: visor forged into a snarl, plume like a fire.
    f.shape("226,74! 196,40 206,-8! 228,16 240,-26! 262,2 284,-26! 288,16 316,-6! 312,42 290,76!", plume, shade=(8, 10), inner=S("240,70 234,34 256,16 276,36 274,70", "#FF8A5A"))
    f.shape("256,52 304,64 326,104 318,150 292,186 256,204 220,186 194,150 186,104 208,64", steel, shade=(10, 12))
    f.shape("190,100! 246,130! 250,152! 200,138!", "#1C1020", shade=NO, rim=NO)
    f.shape("322,100! 266,130! 262,152! 312,138!", "#1C1020", shade=NO, rim=NO)
    f.shape("210,118! 240,134! 236,142! 214,134!", "#FF5A6A", shade=NO, rim=NO, line=0)
    f.shape("302,118! 272,134! 276,142! 298,134!", "#FF5A6A", shade=NO, rim=NO, line=0)
    f.shape("212,154! 232,164! 244,156! 256,168! 268,156! 280,164! 300,154! 284,186! 270,176! 256,190! 242,176! 228,186!", "#1C1020", shade=NO, rim=NO, line=4)
    f.shape("256,46! 268,80! 262,150! 256,160! 250,150! 244,80!", gold, shade=(3, 4))
    f.shape("186,98! 180,52! 206,70! 218,38! 238,60! 256,30! 274,60! 294,38! 306,70! 332,52! 326,98! 290,76 256,70 222,76", gold, shade=(5, 6))
    return f


def forgotten_lich():
    """What was under the throne: only the skull and the hands, and they are the size of the room."""
    f = Figure()
    bone, fire, gold, earth = "#EDE4CC", "#C46BFF", "#C99A3E", "#5A4478"
    f.glow(256, 230, 230, fire, .35)
    f.shape("206,80! 170,50 176,-6! 206,14 216,-40! 252,-4 270,-46! 288,-6 330,-22! 322,24 350,44! 320,84!", fire, shade=(8, 10), inner=S("222,76 210,30 240,20 256,-4 284,24 306,40 296,76", "#F0D0FF"))
    f.shape("256,52 354,70 412,140 408,220 370,258 366,320 330,366 256,378 182,366 146,320 142,258 104,220 100,140 158,70", bone, shade=(15, 17),
            inner=L("336,74 316,108 340,132 318,170", 5, dark(bone, .5)) + L("340,132 366,140", 4, dark(bone, .5)) + L("160,270 176,300", 5, dark(bone, .45)) + L("352,270 336,300", 5, dark(bone, .45)))
    for w in pair("128,158! 180,150 240,194! 236,238 196,254 144,238 124,200"):
        f.shape(w, "#241038", shade=NO, rim=NO)
    for x in (190, 322):
        f.glow(x, 206, 62, fire, 1)
        f.shape(f"{x},{168}! {x + 18},{202} {x + 12},{226} {x - 12},{226} {x - 18},{202}", "#F3DDFF", shade=NO, rim=NO, line=0)
    for w in pair("112,150! 176,130 248,186! 236,204 176,164 118,172!"):
        f.shape(w, bone, shade=(5, 7))
    f.shape("256,214! 278,258! 256,248! 234,258!", "#241038", shade=NO, rim=NO)
    # Jaw open.
    f.shape("160,282! 210,274 256,278 302,274 352,282! 346,340 310,362 256,368 202,362 166,340", "#241038", shade=NO, rim=NO)
    f.glow(256, 326, 70, fire, .8)
    for x, y in ((178, 280), (208, 277), (240, 279), (272, 279), (304, 277), (334, 280)):
        f.shape(f"{x - 14},{y - 6}! {x + 14},{y - 6}! {x + 11},{y + 22} {x},{y + 30} {x - 11},{y + 22}", light(bone, .4), shade=(3, 4), rim=NO, line=4)
    f.shape("158,326! 184,352 220,340 256,346 292,340 328,352 354,326! 348,398 306,430 256,438 206,430 164,398", bone, shade=(10, 12))
    for x, y in ((196, 350), (226, 344), (256, 348), (286, 344), (316, 350)):
        f.shape(f"{x - 12},{y + 6}! {x - 9},{y - 16} {x},{y - 22} {x + 9},{y - 16} {x + 12},{y + 6}!", light(bone, .4), shade=(3, 4), rim=NO, line=4)
    f.shape("124,120! 78,22! 146,52! 152,-14! 212,46! 256,-22! 300,46! 360,-14! 366,52! 434,22! 388,120! 326,86 256,78 186,86", gold, shade=(10, 12),
            inner=S("96,40 150,64 150,104 124,110", "#5FA08A", .7) + S("350,0 372,60 344,90 322,60", "#5FA08A", .7) + S("236,20 252,56 232,80 214,60", "#5FA08A", .5))
    f.shape("256,30! 276,60! 256,92! 236,60!", fire, shade=(5, 6), line=4)
    # Hands break through the floor.
    f.shape("0,496! 20,440! 70,456! 110,424! 160,460! 206,440! 256,466! 306,440! 352,460! 402,424! 442,456! 492,440! 512,496!", earth, shade=(8, 10))
    for fl in ((lambda s: s), flip):
        for s in ("90,404 52,372 24,404 14,446", "100,392 74,340 48,350 40,390", "118,388 106,326 82,322 72,360", "134,394 140,340 118,322 108,350", "146,410 176,388 188,412 180,444"):
            f.shape(ribbon(fl(s), [24, 21, 18, 6]), bone, shade=(4, 5), line=4.5)
        f.shape(fl("84,396 116,380 150,398 156,440! 136,470! 90,470! 74,440!"), bone, shade=(6, 8))
        for s in ("60,452! 84,430! 104,456! 92,478!", "128,450! 156,436! 172,470! 140,480!"):
            f.shape(fl(s), light(earth, .15), shade=(4, 5))
    return f


def midnight_reaper():
    """The carrion bird without its coat, on the one night it doesn't need the lantern."""
    f = Figure()
    feather, bone, steel, soul, pump = "#4A3F78", "#EFE7D6", "#D5DDF0", "#FF6A4A", "#F28A2E"
    f.shape(oval(256, 214, 196), "#FFE7A6", shade=(14, 16), inner=S(oval(150, 130, 26, 20), "#F0CC7E") + S(oval(350, 100, 18, 14), "#F0CC7E") + S(oval(380, 300, 30, 24), "#F0CC7E") + S(oval(120, 300, 16, 13), "#F0CC7E"))
    for w in pair("226,200! 170,110 70,60 -6,84! 40,116 -14,150! 40,166 -10,222! 48,220 14,290! 74,270 54,340! 112,300 116,362! 160,310 206,306 236,280!"):
        fl = (lambda s: s) if w[0:3] == "226" else flip
        f.shape(w, feather, shade=(11, 14), inner="".join(L(fl(s), 6, dark(feather, .55)) for s in ("190,190 100,120 -6,84", "186,210 90,170 -14,150", "184,230 90,210 -10,222", "188,250 100,250 14,290", "196,266 130,290 54,340", "210,280 160,310 116,362")))
        f.shape(ribbon(fl("226,206 150,116 40,78"), [26, 20, 8]), light(feather, .12), shade=(4, 5))
    f.shape("256,150 306,180 318,250 296,330 276,378! 266,356! 256,404! 246,356! 236,378! 216,330 194,250 206,180", feather, shade=(10, 12))
    f.shape(ribbon("256,200 258,260 256,330", [15, 14, 10]), bone, shade=(3, 3), line=4)
    for y, k in ((222, 40), (246, 42), (270, 38), (294, 28)):
        for w in pair(f"250,{y - 5} {256 - k * .6:.0f},{y - 12} {256 - k},{y + 4} {256 - k * .72:.0f},{y + 18}"):
            f.shape(ribbon(w, [10, 11, 10, 5]), bone, shade=(2, 3), line=4)
    # Skull, looking straight down the beak.
    f.shape("256,54! 236,72 208,44! 212,78 180,72! 200,104 256,120 312,104 332,72! 300,78 304,44! 276,72", feather, shade=(5, 6))
    f.shape("256,70 306,84 330,126 316,164 288,182 272,238 256,284! 240,238 224,182 196,164 182,126 206,84", bone, shade=(10, 12), inner=L("256,190 256,262", 5, dark(bone, .5)) + L("290,82 280,102 292,114", 4, dark(bone, .5)))
    for w in pair("196,120! 236,128 246,150! 230,168 204,156"):
        f.shape(w, "#241038", shade=NO, rim=NO)
    for x in (222, 290):
        f.glow(x, 146, 34, soul, 1)
        f.flat(oval(x, 146, 8), "#FFF0D8")
    for w in pair("242,192 234,186 238,204 246,210"):
        f.shape(w, "#241038", shade=NO, rim=NO, line=3)
    # Talons, scythe and its catch.
    f.shape(ribbon("44,452 250,420 470,380", [15, 15, 15]), "#8A5636", shade=(4, 4))
    f.shape("440,398! 496,370! 520,250 466,170! 484,260 456,320 410,362!", steel, shade=(9, 7), inner=L("476,196 500,270 470,340", 5, "#8C9ABF"))
    f.shape("428,370! 470,350! 480,384! 438,404!", "#C99A3E", shade=(4, 5))
    for w, ys in ((210, (426, 430, 424)), (302, (412, 414, 408))):
        f.shape(ribbon(f"{w + (12 if w < 256 else -12)},360 {w},400", [14, 13]), bone, shade=(3, 4), line=4)
        for d, y in zip((-20, 0, 20), ys):
            f.shape(ribbon(f"{w},398 {w + d},{y - 12} {w + d},{y + 16}", [12, 12, 4]), bone, shade=(2, 3), line=4)
    f.ink("96,446 96,462", 5)
    f.glow(96, 482, 66, pump, .6)
    f.shape("96,456 126,454 146,478 136,508 96,516 56,508 46,478 66,454", pump, shade=(7, 8), inner=L("96,456 96,514", 4, dark(pump, .4)) + L("74,458 66,508", 4, dark(pump, .4)) + L("118,458 126,508", 4, dark(pump, .4)))
    f.shape("66,474! 86,478! 74,488!", "#FFF0A0", shade=NO, rim=NO, line=3)
    f.shape("126,474! 106,478! 118,488!", "#FFF0A0", shade=NO, rim=NO, line=3)
    f.shape("66,492! 82,498! 90,492! 98,500! 108,492! 126,492! 112,508 82,508", "#FFF0A0", shade=NO, rim=NO, line=3)
    f.shape("90,456! 92,440! 104,438! 104,456!", "#6FA84E", shade=(2, 3), line=4)
    return f


def solstice_seraph():
    """The longest night opens one eye."""
    f = Figure()
    ice, white, pine, gold, red, eye = "#9FD8FF", "#F4F9FF", "#3F8A5A", "#F2B93F", "#D8384A", "#2F7AD8"
    f.glow(256, 256, 220, ice, .4)
    # Six wings: ice above, pine boughs across, frost below.
    for fl in ((lambda s: s), flip):
        for s in ("236,330! 190,380 150,450 158,510! 196,470 240,420 254,350!", "226,316! 150,350 90,400 74,460! 130,440 200,400 246,340!"):
            f.shape(fl(s), ice, shade=(7, 9), inner=L(fl("240,340 170,420 150,480"), 4, white))
        f.shape(fl("230,232! 180,210 150,214! 140,196 104,206! 92,190 56,204! 44,192 -4,222! 40,236 36,254! 72,248 76,270! 112,260 120,284! 154,268 166,290! 196,270 236,284!"), pine, shade=(8, 10), inner=L(fl("230,258 120,238 10,222"), 6, "#6E4A36"))
        for x, y in ((150, 238), (96, 226), (120, 262)):
            f.shape(oval(x if fl("1,1")[0] == "1" else 512 - x, y, 10), red, shade=(3, 4), line=4)
        for s in ("236,200! 180,130 140,40 150,-10! 196,40 242,110 256,180!", "228,212! 140,160 80,90 70,30! 130,70 206,130 250,192!", "224,226! 130,196 50,150 20,92! 86,116 180,156 244,204!"):
            f.shape(fl(s), white, shade=(8, 10), rim=(5, 6), inner=S(fl("150,-10! 196,40 160,60 140,20"), ice, .8) + S(fl("70,30! 130,70 100,90 70,60"), ice, .8) + S(fl("20,92! 86,116 70,140 30,120"), ice, .8))
    # A real snowflake: six frost branches with twigs, not a star.
    for i in range(6):
        f.turn(60 * i, 256, 252)
        for s, w in (("256,252 256,118", [22, 17, 9]), ("256,166 230,140", [13, 7]), ("256,166 282,140", [13, 7]), ("256,196 224,166", [14, 7]), ("256,196 288,166", [14, 7])):
            f.shape(ribbon(s, w), ice, shade=(3, 4), line=4.5)
    f.turn()
    f.shape(oval(256, 252, 90, 84), white, shade=(7, 9), inner=L(oval(256, 252, 80, 74), 4, ice))
    f.shape("180,250! 218,202 256,188 294,202 332,250! 294,298 256,312 218,298", "#FFFFFF", shade=(5, 9), rim=NO, inner=S(oval(256, 250, 46, 50), dark(eye, .4)) + S(oval(256, 256, 40, 41), eye) + S(oval(256, 272, 24, 18), "#8FE3FF") + S(oval(256, 250, 11, 34), INK) + S(oval(240, 228, 11), "#FFFFFF"))
    f.shape("172,252! 214,192 256,178 298,192 340,252! 298,214 256,204 214,214", gold, shade=(4, 5))
    f.shape("172,252! 214,308 256,324 298,308 340,252! 298,288 256,298 214,288", gold, shade=(4, 5))
    f.shape("246,322! 266,322! 262,350! 256,392! 250,350!", ice, shade=(3, 4), line=4.5)
    # Crown of icicles on a sprig of holly.
    f.shape("186,168! 176,96! 204,140! 212,62! 236,130! 256,28! 276,130! 300,62! 308,140! 336,96! 326,168! 256,150", ice, shade=(6, 8), inner=L("256,50 256,130", 4, white) + L("213,84 220,140", 4, white) + L("299,84 292,140", 4, white))
    for w in pair("250,166! 226,146 206,158! 192,148 172,166! 192,174 206,186! 226,176!"):
        f.shape(w, pine, shade=(4, 5), line=4.5)
    for x, yy in ((242, 160), (270, 160), (256, 174)):
        f.shape(oval(x, yy, 11), red, shade=(3, 4), line=4)
    return f


def titan_of_resolutions():
    """Built overnight from last year's promises. It expects them kept."""
    f = Figure()
    steel, red, yellow, white, dk, blue = "#8FA0B8", "#D8384A", "#F2B93F", "#F2F4F8", "#4A4E70", "#3F86B8"
    # Rockets on its back.
    for x, y, t, c in ((130, 92, -24, red), (178, 60, -12, blue), (334, 60, 12, yellow), (382, 92, 24, red)):
        f.turn(t, x, y + 90)
        f.shape(f"{x - 17},{y}! {x + 17},{y}! {x + 17},{y + 110}! {x - 17},{y + 110}!", c, shade=(6, 7), inner=L(f"{x - 20},{y + 40}! {x + 20},{y + 22}!", 9, white) + L(f"{x - 20},{y + 74}! {x + 20},{y + 56}!", 9, white))
        f.shape(f"{x},{y - 44}! {x + 24},{y + 2}! {x - 24},{y + 2}!", dark(c, .25), shade=(5, 6))
    f.turn()
    f.shape("168,390! 246,390! 250,440 262,488! 138,488! 158,440", steel, inner="".join(L(f"150,{y}! 256,{y}!", 6, dark(steel, .5)) for y in (412, 432)) + S("130,460! 270,460! 270,492! 130,492!", red))
    f.shape("266,390! 344,390! 354,440 374,488! 250,488! 262,440", steel, inner="".join(L(f"256,{y}! 362,{y}!", 6, dark(steel, .5)) for y in (412, 432)) + S("240,460! 380,460! 380,492! 240,492!", red))
    f.shape("134,210! 378,210! 396,300! 360,400! 152,400! 116,300!", dk, shade=(14, 15))
    # Calendar chest: every day ticked in red, and one left blank.
    f.shape("172,232! 340,232! 340,382! 172,382!", white, shade=(7, 8), inner=S("160,226! 352,226! 352,264! 160,264!", red) + "".join(L(f"{x},{y}! {x + 6},{y + 8}! {x + 17},{y - 8}!", 5, blue) for y in (286, 318, 350) for x in (186, 224, 262, 300) if (x, y) != (300, 350)) + L("302,336! 326,336! 326,362! 302,362! 302,336!", 5, red))
    for x in (204, 256, 308):
        f.ink(f"{x},222 {x},246", 9)
        f.ink(f"{x},222 {x},246", 4, yellow)
    # One arm a confetti cannon, the other a hammer-fist.
    f.shape(ribbon("376,240 436,254 446,190", [48, 44, 40]), steel, inner=L("404,230 402,276", 6, dark(steel, .5)) + L("428,226 466,238", 6, dark(steel, .5)))
    f.shape("426,206! 392,60! 500,60! 466,206!", blue, shade=(8, 9), inner=L("396,96! 500,74!", 12, yellow) + L("406,136! 492,116!", 12, yellow) + L("414,172! 486,156!", 12, yellow))
    f.shape(oval(446, 60, 58, 15), dk, shade=NO, rim=NO)
    f.shape("410,62! 396,10 420,20 428,-24! 446,8 468,-28! 470,16 498,4! 482,62! 446,68", "#FFF0A0", shade=(4, 6))
    for x, y, a, c in ((400, -8, 20, red), (446, -30, -10, "#6FD08A"), (492, -16, 35, red), (386, 26, -30, yellow), (508, 24, 10, "#7FC8FF")):
        f.turn(a, x, y)
        f.shape(f"{x - 8},{y - 5}! {x + 8},{y - 5}! {x + 8},{y + 5}! {x - 8},{y + 5}!", c, shade=(2, 2), rim=NO, line=4)
    f.turn()
    f.shape("402,196 422,180 470,182 490,204 478,228 418,228", dk, shade=(4, 5), inner=L("432,188 432,224", 4) + L("456,188 456,226", 4))
    f.shape(ribbon("136,240 76,256 62,330", [48, 44, 40]), steel, inner=L("108,230 110,276", 6, dark(steel, .5)) + L("46,284 88,292", 6, dark(steel, .5)))
    f.shape("20,332! 38,314! 98,318! 114,338! 108,404! 88,420! 30,414! 14,396!", red, shade=(9, 10), inner="".join(L(f"{x},334! {x - 2},370!", 5, dark(red, .5)) for x in (44, 66, 88)) + L("18,374! 110,378!", 5, dark(red, .5)))
    for w in pair("110,232! 112,184 152,166 190,186 192,224!"):
        f.shape(w, yellow, shade=(7, 8), inner="".join(S(oval(x if w[0:3] == "110" else 512 - x, 208, 5), dk) for x in (130, 152, 174)))
    # Head: an alarm clock set for five in the morning.
    for w in pair("196,86! 172,58 194,26 226,34 236,64!"):
        f.shape(w, yellow, shade=(5, 6))
    f.shape("250,44! 262,44! 262,14! 250,14!", steel, shade=(2, 2), line=4)
    f.shape(oval(256, 12, 15, 11), steel, shade=(3, 4))
    f.shape(oval(256, 126, 82), red, shade=(9, 11))
    f.shape(oval(256, 126, 66), white, shade=(7, 8), rim=NO, line=4, inner="".join(L(f"{256 + 53 * math.sin(math.tau * i / 12):.0f},{126 - 53 * math.cos(math.tau * i / 12):.0f} {256 + 62 * math.sin(math.tau * i / 12):.0f},{126 - 62 * math.cos(math.tau * i / 12):.0f}", 5) for i in range(12)))
    for w in pair("206,100! 230,106 250,126! 234,136 212,126"):
        f.shape(w, "#FFB03A", shade=NO, rim=NO, inner=S(oval(232 if w[0:3] == "206" else 280, 119, 5, 7), INK))
    for w in pair("200,94! 254,122!"):
        f.ink(w, 9)
    f.shape("216,150! 296,150! 288,178! 224,178!", dk, shade=NO, rim=NO, line=4.5)
    for x in (230, 247, 265, 282):
        f.shape(f"{x - 7},151! {x + 7},151! {x + 6},163! {x - 6},163!", white, shade=NO, rim=NO, line=3)
        f.shape(f"{x - 6},166! {x + 6},166! {x + 6},177! {x - 6},177!", white, shade=NO, rim=NO, line=3)
    return f


def solstice_dragon():
    """The whelp, grown. It has caught the longest day of the year and is not giving it back."""
    f = Figure()
    hide, belly, web, horn, sun = "#7440B8", "#F3B6DC", "#D9489F", "#EBD9FF", "#FFC93D"
    # Wing arched over the hoard.
    f.shape("392,330! 420,200 380,70 300,-6! 306,60 250,40! 262,100 196,96! 226,150 180,186! 250,200 270,260!", web, shade=(12, 14),
            inner="".join(L(s, 6, dark(web, .5)) for s in ("392,240 360,120 250,40", "390,260 330,160 196,96", "386,280 300,210 180,186")))
    f.shape(ribbon("396,336 424,200 384,76 300,-4", [44, 34, 24, 6]), hide, shade=(6, 7))
    # The sun, held like a ball of yarn.
    f.glow(236, 176, 180, "#FFE28A", .6)
    f.shape(burst(236, 176, 144, 106, 14, 4, .12), "#FF9A3A", shade=(6, 7))
    f.shape(oval(236, 176, 102), sun, shade=(10, 12), inner=S(oval(204, 134, 34, 26), "#FFF0A8", .9))
    # Coil, tail round the front.
    body, wide = "250,360 370,300 462,330 470,420 380,476 220,490 90,482 14,430 22,362", [70, 112, 124, 122, 112, 86, 60, 34, 14]
    for s in ("420,268! 470,226 480,196! 500,246 474,292!", "472,312! 520,300 540,276! 536,330 498,358!", "484,392! 532,404 556,392! 530,440 484,442!"):
        f.shape(s, web, shade=(5, 6))
    f.shape(ribbon(body, wide), hide, shade=(14, 16), inner="".join(L(s, 5, dark(hide, .4)) for s in ("404,330 418,344 434,332", "440,370 454,384 470,372", "392,372 406,386 422,374", "430,416 444,430 460,418", "372,420 386,434 402,422", "310,436 324,450 340,438")))
    f.shape("28,392! -4,372 -14,326! 16,334 28,296! 42,334 70,322! 62,366!", web, shade=(5, 6))
    # Claws over the rim of the sun.
    for x, y, a in ((334, 212, 34), (222, 232, -4)):
        f.turn(a, x, y)
        f.shape(f"{x - 34},{y + 62} {x - 38},{y + 8} {x},{y - 14} {x + 38},{y + 8} {x + 34},{y + 62}", hide, shade=(6, 8))
        for d in (-24, 0, 24):
            f.shape(f"{x + d - 12},{y + 4}! {x + d},{y - 6} {x + d + 12},{y + 4}! {x + d + 2},{y - 40}!", horn, shade=(3, 4), rim=NO, line=4.5)
        f.turn()
    # Head laid across it all, one brow up.
    f.turn(-6, 196, 370)
    for w in pair("120,330! 66,292 20,300! 46,326 14,350! 52,358 48,392! 88,384 122,392!", 200):
        f.shape(w, web, shade=(6, 7))
    for w in pair("152,300! 104,262 96,196! 134,238 200,276!", 200):
        fl = (lambda s: s) if w[0:3] == "152" else (lambda s: flip(s, 200))
        f.shape(w, horn, shade=(6, 8), inner=L(fl("104,246 134,240"), 4, "#A58AD0") + L(fl("118,270 156,256"), 4, "#A58AD0"))
    f.shape("200,268 266,282 300,328 288,372 262,400 262,440 232,466 200,472 168,466 138,440 138,400 112,372 100,328 134,282", hide, shade=(11, 13),
            inner=S("200,390 246,400 272,440 240,480 160,480 128,440 154,400", mix(hide, belly, .62)))
    f.shape("200,272! 184,302 200,340! 216,302!", web, shade=(4, 5), line=4.5)
    for w in pair("166,280! 156,300 168,322! 180,298!", 200):
        f.shape(w, web, shade=(3, 4), line=4.5)
    for w, k in (("116,336! 156,332 188,366! 168,378 134,370", 1), (flip("116,336! 156,332 188,366! 168,378 134,370", 200), -1)):
        f.shape(w, "#FFC93D", shade=NO, rim=NO, inner=S(oval(200 - 44 * k, 354, 6, 18), INK) + S(oval(200 - 44 * k - 9, 345, 4), "#FFFFFF"))
    f.shape("104,322! 150,312 194,358! 184,368 148,336 110,338!", dark(hide, .25), shade=(4, 5), line=4.5)
    f.shape("296,306! 250,300 206,350! 216,362 252,326 290,324!", dark(hide, .25), shade=(4, 5), line=4.5)
    for x in (182, 218):
        f.flat(oval(x, 414, 8, 5), INK)
    f.ink("140,430 164,446 200,436 236,446 260,430", 6)
    for x in (152, 176, 224, 248):
        f.shape(f"{x - 8},{440}! {x + 8},{441}! {x},{464}!", "#FFFFFF", shade=NO, rim=NO, line=3.5)
    f.turn()
    return f


BOSSES_S = {
    "boss_astral_drake": astral_dragon,
    "boss_storm_bringer": storm_bringer,
    "boss_chrono_master": time_master,
    "boss_star_breaker": boss_star_breaker,
    "boss_blood_knight": sangreal_blood_knight,
    "boss_lich_king": forgotten_lich,
    "season_halloween": midnight_reaper,
    "season_yule": solstice_seraph,
    "season_newyear": titan_of_resolutions,
    "season_summer": solstice_dragon,
}
