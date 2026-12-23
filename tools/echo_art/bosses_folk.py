"""Boss forms of seven Echoes: the same characters on the day they decide to win."""
import math

from folk import both, limb
from ink import INK, Figure, dark, light, mix, oval, pair, ribbon

S, L = Figure.fill, Figure.stroke
NO = (0, 0)


def wind_walker():
    """The glide is over: he folds the whole sky behind him and drops on you."""
    f = Figure()
    fur, sail, hem, pale, red, claw = "#3F8C80", "#8FD9C4", "#2B6472", "#F1FFF6", "#E8604A", "#FFE9B8"
    # Tail and hind feet, far away and small.
    f.shape("232,100! 216,60! 188,58! 202,34! 176,14! 202,2! 192,-28! 222,-26! 232,-56! 256,-34! 280,-56! 290,-26! 320,-28! 310,2! 336,14! 310,34! 324,58! 296,60! 280,100!", fur, shade=(8, 9), inner=S("160,-70! 350,-70! 350,-6! 310,10! 280,-8! 256,12! 232,-8! 202,10! 160,-6!", hem))
    f.shape("84,-6! 180,70 256,84 332,70 428,-6! 470,120 530,220 540,380! 470,340 420,300 256,280 92,300 42,340 -28,380! -18,220 42,120", sail, shade=(15, 17),
            inner="".join(both(s)(lambda q: L(q, 6, "#4FA894")) for s in ("190,230 110,170 56,120", "180,250 80,230 0,220", "180,270 70,300 -10,350")) + L("84,-6! 180,70 256,84 332,70 428,-6! 470,120 530,220 540,380! 470,340 420,300 256,280 92,300 42,340 -28,380! -18,220 42,120 84,-6!", 24, hem))
    for q in pair("214,160 150,80 88,6"):
        f.shape(limb(q, [40, 30, 22]), fur, shade=(5, 6))
    for q in pair("108,8 98,24 76,22 60,-2 66,-24 92,-18"):
        f.shape(q, pale, shade=(3, 4), line=4.5)
    # Scarf dragged upward.
    f.shape("300,220! 370,170 370,110 430,60! 432,104 474,110! 430,170 400,230 330,262!", red, shade=(7, 8), inner=L("326,236 390,180 420,110", 5, dark(red, .5)))
    # Arms and enormous hands.
    for q in pair("190,270 100,280 60,370"):
        f.shape(limb(q, [84, 76, 70]), fur, shade=(9, 10))
    for q in pair("10,440! 6,476! 34,522! 44,486!"):
        f.shape(q, claw, shade=(4, 5))
    for q in pair("44,456! 52,496! 82,536! 86,492!"):
        f.shape(q, claw, shade=(4, 5))
    for q in pair("88,456! 104,490! 140,520! 126,470!"):
        f.shape(q, claw, shade=(4, 5))
    for q in pair("112,420! 136,436! 176,440! 140,406!"):
        f.shape(q, claw, shade=(4, 5))
    for q in pair("6,384 30,350 76,342 116,362 132,402 122,452 104,478 84,470 72,500 50,496 40,474 24,488 6,472 -4,430"):
        f.shape(q, pale, shade=(9, 10), inner=both("40,474 44,440")(lambda s: L(s, 5)) + both("84,470 82,438")(lambda s: L(s, 5)) + both("28,390 60,376 96,388")(lambda s: L(s, 5, "#A9CFC4")))
    # Head, much too close.
    for q in pair("150,210 108,186 92,140 112,106 150,104 182,128 200,160"):
        f.shape(q, fur, shade=(7, 8), inner=both("150,190 122,172 112,142 126,122 150,122 172,142 184,164")(lambda s: S(s, "#F2A7A0")))
    f.shape("256,130 336,146 384,204 400,268 440,320 424,390 350,430 256,452 162,430 88,390 72,320 112,268 128,204 176,146", fur, shade=(16, 17), inner=S("256,250 300,190 366,206 386,276 428,324 412,382 350,420 256,446 162,420 100,382 84,324 126,276 146,206 212,190", pale) + S("256,130! 282,190 256,250! 230,190", hem))
    f.shape("172,330! 214,316 256,322 298,316 340,330! 332,390 300,430 256,440 212,430 180,390", "#5A1440", shade=NO, rim=NO, inner=S("200,440 220,398 256,388 292,398 312,440", "#F0708E"))
    f.shape("226,322! 286,322! 282,372! 257,378 230,372!", "#FFFFFF", shade=(5, 5), rim=NO, line=4.5, inner=L("256,318 256,380", 4))
    f.shape("236,436! 240,408! 256,400! 272,408! 276,436!", "#FFFFFF", shade=NO, rim=NO, line=4, inner=L("256,400 256,440", 3))
    f.shape("232,286 256,276 280,286 274,306 256,314 238,306", "#3A2E4E", shade=(3, 4), line=4.5)
    for x, k in ((190, 1), (322, -1)):
        f.shape(oval(x, 246, 42, 44), "#FFFFFF", shade=NO, rim=NO)
        f.flat(oval(x + 9 * k, 254, 20, 24), INK)
        f.flat(oval(x + 9 * k - 7, 244, 7), "#FFFFFF")
    for q in pair("128,176! 190,184 246,236! 236,250 186,212 134,206!"):
        f.shape(q, hem, shade=(4, 5), line=4.5)
    for q in pair("104,350 122,372 150,376"):
        f.ink(q, 5, "#A9CFC4")
    return f


def polyglot_trial():
    """The oral exam. The questions come out in every alphabet at once and the paper has teeth."""
    f = Figure()
    sand, blue, gold, cyan, paper, ink = "#DDB067", "#3F6FC4", "#F2B93F", "#4AD8FF", "#F7EBCB", "#7A3A5A"

    def glyph(x, y, k, n, c=ink, w=9):
        marks = ((f"-14,16! -8,16! -12,4 -15,-8 0,-20 15,-8 12,4 8,16! 14,16!",), ("0,-18 0,18", "-14,-16 14,16", "14,-16 -14,16"), ("-13,18! 0,-16! 13,18!", "-8,6 8,6"), ("-10,-10 -2,-19 10,-12 6,0 0,6", "0,17 0,18"),
                 ("-12,-16 12,-16", "0,-16 0,18", "-12,18 12,18"), ("-12,18! -12,-16! 12,18! 12,-16!",))[n]
        out = ""
        for m in marks:
            pts = [t.rstrip("!").split(",") + [t.endswith("!")] for t in m.split()]
            out += L(" ".join(f"{x + float(a) * k:.1f},{y + float(b) * k:.1f}{'!' if c2 else ''}" for a, b, c2 in pts), w, c)
        return out
    # Wings: two scrolls thrown open.
    for q, gl in zip(pair("190,250! 110,160 20,60 -30,-10! -46,90 -30,200 -46,300! 40,310 120,330 200,350!"), (((-6, 110, 0), (52, 176, 1), (-6, 230, 2), (110, 246, 3)), ((518, 110, 2), (460, 176, 5), (518, 230, 1), (402, 246, 4)))):
        f.shape(q, paper, shade=(11, 13), inner="".join(glyph(x, y, 1.25, n) for x, y, n in gl))
    for q in pair("-30,-16 -44,90 -28,200 -46,306"):
        f.shape(limb(q, [28, 26, 26, 28]), light(paper, .4), shade=(5, 6))
    for x, y in ((-31, -30), (-46, 320), (543, -30), (558, 320)):
        f.shape(oval(x, y, 14), gold, shade=(4, 5), line=4.5)
    # Haunches and tail.
    f.shape(limb("360,380 460,400 500,350 470,320", [24, 22, 18, 14]), sand, shade=(4, 5))
    f.shape("478,340 452,334 436,300 450,276 480,296", blue, shade=(5, 6))
    f.shape("150,350 256,310 362,350 400,440 256,470 112,440", dark(sand, .2), shade=(12, 12))
    # Headdress flared like a cobra's hood.
    f.shape("256,0 350,20 410,100 440,220 430,330! 390,390! 340,380! 256,360 172,380! 122,390! 82,330! 72,220 102,100 162,20", blue, shade=(15, 16),
            inner="".join(both(s)(lambda q: L(q, 17, gold)) for s in ("200,40 140,90 100,130", "190,90 130,140 76,190", "190,150 120,200 70,250", "190,210 130,260 74,310", "190,270 150,320 100,364")))
    for q in pair("172,70! 140,10 150,-34! 200,-10 228,40!"):
        f.shape(q, sand, shade=(6, 7), inner=both("182,60! 160,16 164,-10! 196,8 212,42!")(lambda s: S(s, "#D9705A")))
    # Face: a schoolmistress mid-roar.
    f.shape("256,40 326,56 360,130 356,230 330,320 290,366 256,372 222,366 182,320 156,230 152,130 186,56", sand, shade=(14, 15), inner=S("256,150 290,190 340,210 330,320 256,380 182,320 172,210 222,190", light(sand, .4)))
    f.shape("150,96! 186,54 256,38 326,54 362,96! 356,124! 256,92 156,124!", gold, shade=(6, 8))
    f.shape("244,92! 238,40 226,10 240,-22 262,-26 282,-12 276,10 266,40 270,92!", gold, shade=(5, 6), inner=S(oval(254, -8, 4), INK) + L("246,50 264,50", 4, "#A8702A"))
    f.shape("262,-6! 296,-2! 268,8!", "#D9384A", shade=NO, rim=NO, line=4)
    for q in pair("168,142! 214,140 244,172! 212,188 178,176"):
        f.shape(q, "#FFFFFF", shade=NO, rim=NO, line=5)
    for x in (212, 300):
        f.shape(oval(x, 162, 13, 14), cyan, shade=NO, rim=NO, line=4)
        f.flat(oval(x, 162, 4, 11), INK)
    for q in pair("158,122! 206,122 248,160!"):
        f.put(L(q, 13, "#2A4A9A"))
    # Spectacles, one lens gone, hanging on by pride.
    for x in (208, 304):
        f.put(L(f"{x - 32},196! {x + 32},196! {x + 24},222! {x - 24},222! {x - 32},196!", 12) + L(f"{x - 32},196! {x + 32},196! {x + 24},222! {x - 24},222! {x - 32},196!", 6, gold))
    f.ink("240,198 256,192 272,198", 12)
    f.ink("240,198 256,192 272,198", 6, gold)
    f.ink("290,198! 300,208! 296,214! 306,222!", 4, "#FFFFFF")
    f.shape("240,202 256,196 272,202 264,220 256,226 248,220", "#8A4A3A", shade=(3, 4), line=4.5)
    f.shape("180,250! 214,232 256,238 298,232 332,250! 330,310 300,346 256,354 212,346 182,310", "#5A1440", shade=NO, rim=NO)
    for x, y, h in ((200, 240, 36), (228, 236, 20), (284, 236, 20), (312, 240, 36)):
        f.shape(f"{x - 11},{y}! {x + 11},{y}! {x},{y + h}!", "#FFF3D8", shade=(3, 0), rim=NO, line=4)
    # The tongue is a long roll of examination paper.
    f.shape("204,300! 256,286 308,300! 318,370 306,430 326,508! 256,520 186,508! 206,430 194,370", "#FFF6DC", shade=(10, 10), inner=glyph(256, 330, 1.1, 3, "#D9384A") + glyph(226, 384, .9, 0) + glyph(286, 384, .9, 2) + glyph(226, 440, .9, 5) + glyph(286, 440, .9, 1) + L("206,480 306,480", 5, "#C9AE86"))
    f.shape(limb("180,512 256,526 332,512", [30, 32, 30]), light(paper, .4), shade=(4, 6))
    for x, h in ((206, 30), (306, 30)):
        f.shape(f"{x - 11},{350 - abs(x - 256) * .1}! {x + 11},{350 - abs(x - 256) * .1}! {x},{318}!", "#FFF3D8", shade=(3, 0), rim=NO, line=4)
    # Paws on your desk.
    for q in pair("150,370 90,400 88,460"):
        f.shape(limb(q, [90, 86, 86]), sand, shade=(10, 11), inner=both("40,404 136,404")(lambda s: L(s, 12, blue)) + both("40,420 136,420")(lambda s: L(s, 8, gold)))
    for q in pair("22,500 20,460 52,436 110,434 150,456 154,500 120,520 50,520"):
        f.shape(q, sand, shade=(8, 9), inner=both("64,476 62,520")(lambda s: L(s, 5)) + both("108,476 110,520")(lambda s: L(s, 5)))
    for x in (40, 86, 132, 380, 426, 472):
        f.shape(f"{x - 13},504! {x + 13},504! {x},548!", "#FFF3D8", shade=(4, 3), rim=NO, line=4.5)
    return f


def memory_labyrinth():
    """Every drawer open, every wall moving: he remembers the way out and you do not."""
    f = Figure()
    violet, pale, gold, cream, wood = "#6A54B4", "#B8A4F0", "#FFD24A", "#FFF1D0", "#A8683E"
    # Wings are the maze.
    wing = "210,170! 150,90 60,20 -46,-30! -30,30! -54,70! -24,120! -50,170! -14,210! -36,262! 14,286! 6,336! 60,336! 70,374! 126,340! 200,330!"
    maze = ("186,190! 120,120! 40,70! -10,40!", "170,220! 100,160! 30,120! 30,170! 80,200!", "-10,110! 0,150! -10,200!", "60,140! 60,180!", "150,250! 100,210! 60,236! 20,214! 24,256!", "160,290! 116,260! 90,286! 50,266! 50,304!", "150,316! 124,300! 100,326!", "110,110! 100,160!", "140,150! 130,190!")
    for q in pair(wing):
        f.shape(q, violet, shade=(13, 15), inner="".join(both(m)(lambda s: L(s, 17, dark(violet, .5))) for m in maze) + "".join(both(m)(lambda s: L(s, 9, gold)) for m in maze))
    # Tail and body.
    f.shape("190,380! 160,470! 200,460! 214,510! 256,480! 298,510! 312,460! 352,470! 322,380!", violet, shade=(8, 9))
    f.shape("256,150 340,190 364,290 336,390 256,430 176,390 148,290 172,190", violet, shade=(15, 16))
    # Cabinet: nothing is staying in its place.
    f.shape("176,250! 336,250! 326,404! 186,404!", "#5A3226", shade=(8, 9), inner=L("230,250 232,404", 6, wood) + L("282,250 280,404", 6, wood) + L("176,300 336,300", 6, wood) + L("176,352 336,352", 6, wood))
    cards = ((60, 420, -24, "#FF9AB8"), (20, 380, 30, "#8FE3FF"), (456, 414, 20, "#8FE3FF"), (494, 366, -28, cream), (402, 470, -12, "#FF9AB8"), (112, 474, 14, cream))
    for x, y, a, c in cards:
        f.turn(a, x, y)
        f.shape(f"{x - 22},{y - 15}! {x + 22},{y - 15}! {x + 22},{y + 15}! {x - 22},{y + 15}!", c, shade=(3, 4), line=4.5, inner=L(f"{x - 12},{y - 4} {x + 12},{y - 4}", 4, INK, .5) + L(f"{x - 12},{y + 5} {x + 4},{y + 5}", 4, INK, .5))
    f.turn()
    for x, y, w, dx, dy, c in ((190, 268, 46, -40, 14, "#8FE3FF"), (322, 268, 46, 40, 14, "#FF9AB8"), (196, 368, 46, -34, 30, cream), (316, 368, 46, 34, 30, "#8FE3FF"), (256, 316, 56, 0, 34, "#FF9AB8")):
        a, b = x + dx, y + dy
        f.shape(f"{x - w * .4},{y - 12}! {x + w * .4},{y - 12}! {a + w * .6},{b - 6}! {a - w * .6},{b - 6}!", "#3E2028", shade=NO, rim=NO, inner=S(f"{a - 14},{b - 40}! {a + 10},{b - 40}! {a + 14},{b}! {a - 12},{b}!", c))
        f.shape(f"{a - w * .62},{b - 8}! {a + w * .62},{b - 8}! {a + w * .56},{b + 26}! {a - w * .56},{b + 26}!", wood, shade=(5, 6), inner=L(f"{a - w * .45},{b - 1} {a + w * .45},{b - 1}", 4, light(wood, .4)))
        f.shape(oval(a, b + 11, 6), gold, shade=(2, 2), line=3.5)
    f.turn(0, 0, 0, 0, -46)
    # Head thrust forward, the eyes still going round.
    f.shape("90,14! 140,64 200,72 256,66 312,72 372,64 422,14! 424,100 400,190 340,244 256,262 172,244 112,190 88,100", violet, shade=(15, 16), inner="".join(both(s)(lambda q: L(q, 6, pale)) for s in ("116,50 136,90", "112,80 126,106")))
    for x, d in ((180, 1), (332, -1)):
        f.shape(oval(x, 148, 66, 64), cream, shade=(6, 7))
        spiral = " ".join(f"{x + d * (10 + t * 2.15) * math.cos(t * .52):.1f},{148 + (10 + t * 2.1) * math.sin(t * .52):.1f}" for t in range(0, 23))
        f.ink(spiral, 7, violet)
        f.shape(oval(x, 148, 19), "#FF5A6E", shade=NO, rim=NO, line=5)
        f.flat(oval(x, 148, 8), INK)
    for q in pair("96,72! 170,80 244,128! 236,152! 170,112 108,106!"):
        f.shape(q, dark(violet, .3), shade=(4, 5))
    f.shape("256,130! 290,164 282,196 256,216 230,196 222,164", gold, shade=(6, 7))
    f.shape("230,196! 256,214 282,196! 276,226 256,246! 236,226", "#5A1440", shade=NO, rim=NO, inner=S("240,240 256,218 272,240 256,250", "#F0708E"))
    f.turn()
    # Talons first; one of them has the key, held like a spear.
    f.turn(-5, 256, 476)
    f.shape("60,466! 440,466! 440,486! 60,486!", gold, shade=(4, 5))
    f.shape("40,484! 62,484! 62,506! 76,506! 76,484! 104,484! 104,530! 84,530! 84,518! 62,518! 62,540! 40,540!", gold, shade=(4, 5))
    f.shape("26,460! 60,460! 60,492! 26,492!", gold, shade=(4, 5))
    f.put(L(oval(470, 476, 34), 26) + L(oval(470, 476, 34), 15, gold))
    f.turn()
    for x, s in ((196, "214,400 196,430 190,456"), (318, "298,400 316,430 322,456")):
        f.shape(limb(s, [48, 38, 30]), pale, shade=(5, 6))
        for dx, tip in ((-24, -38), (0, 0), (24, 38)):
            f.shape(limb(f"{x},460 {x + dx},476 {x + tip * .8},502", [22, 22, 16]), gold, shade=(3, 4), line=4.5)
            f.shape(f"{x + tip * .8 - 9},498! {x + tip * .8 + 9},498! {x + tip * .7},530!", INK, shade=NO, rim=(3, 3), line=4)
    return f


def cold_philosopher():
    """He has finished thinking. His conclusion is a block of ice, and it is coming your way."""
    f = Figure()
    fur, shade, skin, ice, gold = "#EEF3FC", "#A9BEDD", "#6F9AD4", "#7FD4F4", "#F2B93F"
    f.shape("20,500 90,470 256,462 420,470 492,500 440,520 70,520", "#C9E6F8", shade=(6, 7))
    # The argument itself, with a very surprised premise inside.
    f.shape("70,-20! 180,-56! 370,-50! 450,0! 440,92! 340,120! 160,116! 60,80!", ice, shade=(15, 17),
            inner=S("70,-20! 180,-56! 370,-50! 450,0! 330,-4! 170,0!", light(ice, .65)) + L("170,0! 160,116!", 5, "#FFFFFF", .8) + L("330,-4! 340,120!", 5, "#FFFFFF", .8) + S("186,56 210,24 260,18 300,44! 334,20! 326,54 338,90! 300,68! 262,92 210,86", "#F08A5A") + S(oval(214, 50, 12), "#FFFFFF") + S(oval(212, 50, 5), INK) + S(oval(190, 66, 5, 7), "#7A2A2A") + L("250,30 260,54 250,80", 4, "#B85A3A") + L("90,20 110,50", 6, "#FFFFFF", .8) + L("104,16 118,38", 6, "#FFFFFF", .8))
    # Shaggy trunk and legs planted wide.
    for q in pair("190,330! 120,360! 96,400! 112,420! 84,470! 206,480! 210,440! 240,430! 250,340!"):
        f.shape(q, fur, shade=(11, 12), inner=both("140,400 150,412 162,400")(lambda s: L(s, 5, shade)) + both("124,440 134,452 146,440")(lambda s: L(s, 5, shade)))
    for q in pair("48,506 50,476 90,458 160,460 206,480 210,506!"):
        f.shape(q, skin, shade=(6, 7), inner="".join(both(s)(lambda u: L(u, 5)) for s in ("78,482 74,506", "108,478 106,506", "140,480 142,506")))
    f.shape("150,180! 362,180! 400,240! 384,256! 412,300! 388,312! 400,360! 360,366! 350,400! 310,390! 290,420! 256,396! 222,420! 202,390! 162,400! 152,366! 112,360! 124,312! 100,300! 128,256! 112,240!", fur, shade=(17, 18),
            inner="".join(L(f"{x - 11},{y} {x},{y + 12} {x + 11},{y}", 5, shade) for x, y in ((180, 320), (232, 344), (290, 336), (340, 312), (206, 372), (312, 368), (150, 276), (364, 264))))
    # Arms straight up, hands under the block.
    for q in pair("176,230! 100,250! 96,226! 60,226! 68,196! 34,184! 50,156! 22,136! 48,120! 40,70! 116,66! 120,130! 150,150! 190,160!"):
        f.shape(q, fur, shade=(12, 13), inner=both("74,150 84,162 96,150")(lambda s: L(s, 5, shade)) + both("108,196 118,208 130,196")(lambda s: L(s, 5, shade)))
    for q in pair("34,88 26,44 40,14 60,16 66,30 78,8 98,12 102,30 118,22 130,40 124,78 100,96 60,98"):
        f.shape(q, skin, shade=(7, 8), inner=both("66,30 66,54")(lambda s: L(s, 5)) + both("102,30 98,56")(lambda s: L(s, 5)))
    # Head: mane standing on end.
    f.shape("256,96! 284,124! 318,108! 326,142! 366,140! 358,176! 396,194! 370,222! 396,254! 360,266! 366,302! 326,302! 256,330 186,302! 146,302! 152,266! 116,254! 142,222! 116,194! 154,176! 146,140! 186,142! 194,108! 228,124!", fur, shade=(13, 14))
    f.shape("256,142 316,156 340,204 330,270 296,316 256,326 216,316 182,270 172,204 196,156", skin, shade=(10, 11))
    f.shape("194,250! 224,236 256,242 288,236 318,250! 312,296 256,318 200,296", "#4A1440", shade=NO, rim=NO, inner=S("216,320 236,284 276,284 296,320", "#F0708E"))
    for x, y, h in ((208, 246, 30), (234, 241, 16), (256, 242, 14), (278, 241, 16), (304, 246, 30)):
        f.shape(f"{x - 10},{y}! {x + 10},{y}! {x},{y + h}!", "#FFFFFF", shade=(3, 0), rim=NO, line=4)
    f.shape("186,276! 200,300 256,316 312,300 326,276! 336,318! 310,316! 304,356! 280,334! 256,376! 232,334! 208,356! 202,316! 176,318!", "#BFF3F0", shade=(6, 8))
    f.shape("240,212 256,206 272,212 276,228 256,234 236,228", dark(skin, .3), shade=(3, 4), line=4.5)
    # The spectacles have not survived the conclusion.
    f.turn(-9, 256, 186)
    for x in (212, 300):
        f.shape(oval(x, 186, 31), "#F2FCFF", shade=NO, rim=NO, line=13)
        f.put(L(oval(x, 186, 31), 7, gold))
        f.flat(oval(x + (6 if x < 256 else -6), 190, 7), INK)
    f.ink("243,184 256,178 269,184", 12)
    f.ink("243,184 256,178 269,184", 6, gold)
    f.ink("318,162! 304,176! 314,184! 300,196! 312,210!", 4, "#7FA6D8")
    f.turn()
    for q in pair("168,142! 214,146 250,172! 246,186! 206,172 172,170!"):
        f.shape(q, fur, shade=(4, 5))
    # The book, no longer needed.
    f.turn(-8, 256, 500)
    f.shape("200,488! 256,498 312,488! 316,512! 256,524 196,512!", "#D9384A", shade=(3, 4), line=4.5)
    f.shape("206,480! 256,494 306,480! 306,500! 256,514 206,500!", "#FFF6E0", shade=(3, 4), line=4.5, inner=L("256,490 256,516", 4))
    f.turn()
    return f


def stoic_challenge():
    """Eight centuries of patience, and then somebody moved his pigeons."""
    f = Figure()
    stone, copper, moss, hot, ledge = "#A4A2C4", "#5FC2A8", "#6FA04A", "#7DFFD8", "#C9B8A0"
    # Wings at full stretch.
    for q in pair("200,210! 150,120 110,20 116,-52! 70,-20 10,-26! 16,30 -46,60! -10,110 -54,170! 0,196 -20,260! 50,250 80,300! 130,270 200,290!"):
        f.shape(q, copper, shade=(15, 17), inner="".join(both(s)(lambda u: L(u, 8, dark(copper, .45))) for s in ("190,230 130,110 108,-30", "186,240 90,140 14,-6", "180,254 70,190 -34,72", "180,266 80,240 -36,176", "184,276 110,276 -4,254")) + both("40,20 60,60")(lambda s: L(s, 9, light(copper, .5))) + both("4,120 30,150")(lambda s: L(s, 9, light(copper, .5))))
    # Haunches, body.
    for q in pair("190,300 100,310 70,380 110,440 200,430"):
        f.shape(q, dark(stone, .15), shade=(11, 12))
    f.shape("180,200 332,200 376,290 340,420 256,440 172,420 136,290", stone, shade=(15, 16))
    # What is left of the ledge.
    f.shape("-20,470! 60,452! 96,476! 130,446! 170,470! 214,440! 256,476! 298,440! 342,470! 382,446! 416,476! 452,452! 532,470! 510,520! 440,524! 420,560! 92,560! 72,524! 2,520!", ledge, shade=(10, 13),
            inner=L("2,506 510,506", 5, dark(ledge, .5)) + "".join(L(s, 7) for s in ("130,446! 144,486! 120,510! 136,556!", "256,476! 240,504! 268,526! 256,560!", "382,446! 368,486! 392,510! 376,556!")))
    # Arms like dropped masonry.
    for q in pair("170,240 60,290 100,400"):
        f.shape(limb(q, [94, 92, 84]), stone, shade=(12, 13), inner=both("40,270! 64,292! 50,316! 74,334!")(lambda s: L(s, 6, dark(stone, .55))))
    f.shape("96,232 130,206 172,212 180,236! 164,232 158,262! 140,240 124,270! 112,248!", moss, shade=(6, 7))
    for q in pair("50,400 86,372 140,378 172,410 172,456 140,482 80,482 48,452"):
        f.shape(q, stone, shade=(11, 12), inner="".join(both(s)(lambda u: L(u, 6)) for s in ("84,438 84,482", "112,436 112,482", "140,436 140,482")) + both("56,430 166,430")(lambda s: L(s, 5, dark(stone, .5))))
    for s in ("20,430! 44,412! 40,444!", "492,430! 468,412! 472,444!", "10,390! 26,372! 32,394!", "486,384! 506,372! 500,398!"):
        f.shape(s, ledge, shade=(3, 4), line=4.5)
    # Horns, ears, head lowered at you.
    for q in pair("186,130! 130,130 94,80 112,10! 136,60 172,80 216,84!"):
        f.shape(q, "#D9CBB4", shade=(8, 9), inner=both("108,60 128,52")(lambda s: L(s, 5, "#9A8A76")) + both("118,96 144,76")(lambda s: L(s, 5, "#9A8A76")))
    for q in pair("172,180 110,190 60,160! 80,210 120,240 176,236"):
        f.shape(q, stone, shade=(7, 8), inner=both("160,196 116,204 92,186 116,224 160,222")(lambda s: S(s, dark(stone, .4))))
    f.shape("256,76 330,92 366,160 364,250 340,330 256,364 172,330 148,250 146,160 182,92", stone, shade=(16, 17), inner="".join(L(s, 6, hot) for s in ("300,86! 290,112! 310,124! 300,146!", "180,300! 196,284! 190,262!", "352,250! 334,262! 340,284!")))
    f.shape("180,240! 218,250 256,252 294,250 332,240! 338,300 306,336 256,344 206,336 174,300", "#2F3A5E", shade=NO, rim=NO, inner=S("190,350 220,310 256,302 292,310 322,350", hot) + S("214,350 236,326 276,326 298,350", "#E8FFF6"))
    f.shape("176,300! 206,322 256,328 306,322 336,300! 340,336 306,366 256,372 206,366 172,336", stone, shade=(6, 8), line=5)
    for x, y, h in ((196, 318, 56), (316, 318, 56)):
        f.shape(f"{x - 14},{y}! {x + 14},{y}! {x - 2 if x < 256 else x + 2},{y - h}!", "#FFF6E0", shade=(4, 0), rim=NO, line=4.5)
    for x in (222, 256, 290):
        f.shape(f"{x - 11},{251}! {x + 11},{251}! {x},{272}!", "#FFF6E0", shade=(3, 0), rim=NO, line=4)
    f.shape("226,204 240,188 272,188 286,204 288,228 256,238 224,228", light(stone, .12), shade=(5, 6), inner=S(oval(242, 216, 7, 8), INK) + S(oval(270, 216, 7, 8), INK))
    f.glow(204, 182, 46, hot, .6)
    f.glow(308, 182, 46, hot, .6)
    for q in pair("172,166! 220,174 240,198! 206,206 180,194"):
        f.shape(q, "#E8FFF6", shade=NO, rim=NO, inner=both("180,178 220,184 226,198 190,198")(lambda s: S(s, hot)))
    f.shape("152,142! 200,132 256,176 312,132 360,142! 356,176! 310,164 256,206! 202,164 156,176!", stone, shade=(6, 8))
    # Only the nest is left.
    f.shape("188,86 204,68 256,74 308,68 324,86 306,112 256,118 206,112", "#B07A4A", shade=(6, 7), inner="".join(L(s, 4, "#6E4A2C") for s in ("194,84 256,98 318,84", "206,102 256,108 306,100", "220,72 236,114", "290,72 274,114")))
    f.shape(ribbon("256,70 286,44 300,10", [5, 20, 3]), "#8FB0E0", shade=(3, 4), line=4.5, inner=L("260,66 298,16", 3, "#FFFFFF"))
    return f


def culinary_ritual():
    """The soup wanted something, he said, and climbed out of the kitchen wearing the pot."""
    f = Figure()
    skin, iron, soup, white, red, steel, wood = "#86AA48", "#5E6BA0", "#FF9F38", "#FBF6EC", "#D8453A", "#D3DAEA", "#A8683E"
    # Legs hurrying out from under the pot.
    f.shape(limb("190,420 150,460 168,500", [76, 62, 52]), skin, shade=(8, 9))
    f.shape("80,536! 84,506 120,490 180,486 206,510 206,536!", skin, shade=(6, 6), inner="".join(S(f"{x - 10},536! {x - 8},518 {x + 8},518 {x + 10},536!", "#F3E6CF") for x in (100, 126, 152)))
    f.shape(limb("326,420 390,440 372,484", [76, 62, 52]), dark(skin, .2), shade=(8, 9), rim=NO)
    f.shape("330,470 380,452 420,474 428,510 396,526 344,516", dark(skin, .2), shade=(6, 6), rim=NO, inner="".join(S(oval(x, y, 10, 8), "#C9BFA6") for x, y in ((356, 508), (384, 512), (410, 502))))
    # Shoulders and raised cleaver arm behind.
    f.shape("256,150 380,176 440,260 400,340 112,340 72,260 132,176", skin, shade=(13, 14))
    f.turn(24, 440, 60, -10, 36)
    f.shape("430,60! 452,60! 456,180! 426,180!", wood, shade=(4, 4))
    f.shape("376,-70! 470,-78! 512,-60! 512,66! 376,66!", steel, shade=(10, 11), inner=L("384,46 506,46", 12, "#FFFFFF") + S(oval(488, -44, 9), INK))
    f.turn()
    f.shape(limb("398,240 484,240 448,140", [86, 80, 62]), skin, shade=(10, 11))
    f.shape("394,132 396,98 424,82 460,88 480,112 472,148 440,164 408,156", skin, shade=(6, 7), inner=L("400,110 440,120", 5) + L("398,128 438,138", 5) + L("406,146 440,152", 5))
    # The pot, worn low.
    f.shape("76,300! 436,300! 456,370 420,450 330,488 182,488 92,450 56,370", iron, shade=(18, 18), inner=L("64,350 256,376 448,350", 6, dark(iron, .5)) + "".join(S(oval(x, y, 7), light(iron, .5)) for x, y in ((110, 386), (180, 402), (256, 408), (332, 402), (402, 386))))
    f.shape("60,280! 256,258 452,280! 452,312! 256,336 60,312!", light(iron, .12), shade=(6, 8))
    f.shape("84,286 160,270 256,264 352,270 428,286 392,304 330,310! 336,350 316,362 304,312! 240,318! 238,392 214,400 204,316! 150,312! 146,340 130,344 124,306", soup, shade=(6, 7), inner=S(oval(180, 288, 13, 8), "#FFD98A") + S(oval(340, 290, 16, 9), "#FFD98A"))
    f.shape("372,262! 408,250! 424,296! 384,304!", "#F0702E", shade=(4, 5), line=4.5, inner=L("384,272 404,268", 4, "#A83E1A"))
    f.shape("370,268! 356,240! 376,246! 382,226! 392,246! 410,240! 402,262!", "#5FA04A", shade=(3, 3), line=4)
    # Head: all appetite.
    for q in pair("160,130 96,110 40,56! 44,120 84,170 160,180"):
        f.shape(q, skin, shade=(7, 8), inner=both("146,140 100,126 64,92 84,140 146,164")(lambda s: S(s, "#E08A6A")))
    f.shape("150,70 256,50 362,70 376,160 352,250 256,278 160,250 136,160", skin, shade=(15, 16))
    f.shape("168,180! 256,170 344,180! 350,232 312,266 256,272 200,266 162,232", "#5A1420", shade=NO, rim=NO, inner=S("190,280 220,236 292,236 322,280", "#F0708E"))
    for x, h in ((190, 26), (218, 34), (294, 34), (322, 26)):
        f.shape(f"{x - 12},180! {x + 12},180! {x},{180 + h}!", "#FFF6DC", shade=(3, 0), rim=NO, line=4)
    for x, h in ((182, 40), (212, 24), (300, 24), (330, 40)):
        y = 266 - abs(x - 256) * .28
        f.shape(f"{x - 12},{y}! {x + 12},{y}! {x},{y - h}!", "#FFF6DC", shade=(3, 0), rim=NO, line=4)
    for q in pair("256,166! 210,152 150,172 104,150! 92,190 130,218 190,206 246,192!"):
        f.shape(q, "#A8552E", shade=(6, 7), inner=both("240,180 180,188 120,186")(lambda s: L(s, 5, "#6E3218")))
    f.shape("222,150 232,122 256,114 280,122 290,150 276,172 236,172", mix(skin, "#C98A5A", .5), shade=(7, 8), inner=S(oval(246, 162, 5, 4), INK) + S(oval(268, 162, 5, 4), INK))
    f.shape(oval(196, 116, 26, 23), "#FFF6D0", shade=NO, rim=NO)
    f.shape(oval(312, 116, 20, 18), "#FFF6D0", shade=NO, rim=NO)
    f.flat(oval(202, 120, 9), red)
    f.flat(oval(202, 120, 4), INK)
    f.flat(oval(308, 120, 8), red)
    f.flat(oval(308, 120, 3.5), INK)
    f.ink("156,86! 232,112!", 16, "#4E6B2A")
    f.ink("356,86! 282,112!", 16, "#4E6B2A")
    # The hat caught fire some time ago.
    f.shape("170,-6! 140,-50! 180,-34! 190,-58! 222,-34! 252,-58! 274,-34! 312,-58! 324,-32! 366,-52! 344,-4!", "#FF7A2A", shade=(5, 6), inner=S("186,0! 190,-30! 216,-14! 250,-36! 276,-14! 314,-32! 330,0!", "#FFE27A"))
    f.shape("156,68! 158,28 130,8 142,-18 186,-20 210,-6 256,-20 304,-6 330,-20 370,-14 382,10 354,30 356,68! 256,50", white, shade=(9, 10), inner=L("200,10 206,46", 5, "#C9BFB0") + L("256,4 256,44", 5, "#C9BFB0") + L("312,10 306,46", 5, "#C9BFB0"))
    # Fork, levelled.
    f.turn(-12, 70, 330)
    f.shape("60,200! 80,200! 82,430! 58,430!", wood, shade=(4, 4))
    f.shape("20,60! 34,60! 38,140! 62,146! 62,60! 78,60! 78,146! 102,140! 106,60! 120,60! 122,156 92,186! 86,216! 54,216! 48,186! 18,156", steel, shade=(6, 6))
    f.turn()
    f.shape(limb("114,240 20,270 60,336", [86, 80, 62]), skin, shade=(10, 11))
    f.shape("40,340 38,304 62,286 98,290 118,314 112,350 82,366 50,360", skin, shade=(6, 7), inner=L("76,292 84,326", 5) + L("56,300 64,334", 5) + L("98,296 102,322", 5))
    for x, y in ((230, 420), (324, 384), (138, 366)):
        f.shape(f"{x},{y - 12}! {x + 8},{y + 3} {x},{y + 11} {x - 8},{y + 3}", soup, shade=NO, rim=NO, line=4)
    return f


def goblin_warlord():
    """Five beaten armies left their helmets behind. He has taught the helmets to walk."""
    f = Figure()
    skin, iron, gold, red, steel, hide, copper = "#7DB348", "#7C86A8", "#F2A93A", "#D8453A", "#D5DDF0", "#8A5E46", "#C07A44"

    def helm(x, y, r, c, a=0, slit=True):
        f.turn(a, x, y)
        f.shape(f"{x - r},{y + r * .62}! {x - r},{y - r * .1} {x - r * .62},{y - r * .72} {x},{y - r * .92} {x + r * .62},{y - r * .72} {x + r},{y - r * .1} {x + r},{y + r * .62}!", c, shade=(r * .13, r * .15), rim=(4, 4),
                inner=L(f"{x},{y - r} {x},{y + r * .1}", 6, dark(c, .4)) + L(f"{x - r},{y + r * .46} {x + r},{y + r * .46}", 6, dark(c, .4)) + (S(f"{x - r * .66},{y + r * .02}! {x - r * .1},{y + r * .14}! {x + r * .1},{y + r * .14}! {x + r * .66},{y + r * .02}! {x + r * .5},{y + r * .32}! {x - r * .5},{y + r * .32}!", INK)
                + S(oval(x - r * .32, y + r * .19, r * .09), "#FFD24A") + S(oval(x + r * .32, y + r * .19, r * .09), "#FFD24A") if slit else ""))
        f.turn()
    # Banner cape behind the pile.
    f.shape("150,150! 60,240 20,360 -10,470! 50,440! 80,490! 130,440! 256,460 382,440! 432,490! 462,440! 522,470! 492,360 452,240 362,150!", red, shade=(14, 15), inner="".join(both(s)(lambda q: L(q, 6, dark(red, .5))) for s in ("130,220 70,340 50,430", "160,260 120,360 110,430")))
    # Two for feet, one for a body, one on each shoulder.
    helm(146, 474, 84, copper, 0, False)
    helm(366, 474, 84, copper, 0, False)
    f.turn(14, 470, 100, 0, 22)
    f.shape("458,20! 480,20! 482,260! 456,230!", hide, shade=(4, 4), inner=L("452,150 486,166", 5, "#4E3226") + L("452,180 486,196", 5, "#4E3226"))
    f.shape("470,-86! 386,-60 360,20 380,100! 420,76 474,78!", steel, shade=(11, 12), inner=L("396,-54 374,16 390,88", 12, "#FFFFFF") + L("430,-10 444,8 430,26", 5, "#93A4C2"))
    f.shape("478,-60! 520,-40! 506,0! 528,30! 478,60!", steel, shade=(6, 7))
    # The other gauntlet, closed round the shaft; its forearm comes up out of the shoulder.
    f.shape("440,150! 502,150! 508,240! 436,240!", iron, shade=(6, 7))
    f.shape("430,108 446,98 494,98 510,110 512,146 498,160 444,160 430,148", iron, shade=(7, 8), inner="".join(L(f"432,{y} 486,{y}", 5, dark(iron, .5)) for y in (114, 129, 144)))
    f.shape("426,154! 514,154! 510,176! 430,176!", gold, shade=(4, 5), line=4.5)
    f.turn()
    helm(434, 226, 72, gold, 24, False)
    helm(256, 372, 158, iron)
    # Fist arm, coming at you.
    helm(84, 290, 76, gold, -30, False)
    f.shape("-30,420 -20,376 30,360 90,366 124,398 122,456 84,486 16,486 -22,464", iron, shade=(12, 13), inner=L("16,424 16,486", 6) + L("50,424 50,486", 6) + L("86,424 86,484", 6) + L("-24,416 120,416", 6, dark(iron, .5)))
    for x in (0, 34, 68, 104):
        f.shape(f"{x - 14},402! {x + 14},402! {x},366!", steel, shade=(4, 3), line=4.5)
    # The warlord, no bigger than before.
    f.shape(limb("236,196 196,214 190,240", [32, 28, 24]), dark(skin, .15), shade=(4, 5))
    f.shape(limb("276,196 316,214 322,240", [32, 28, 24]), dark(skin, .15), shade=(4, 5))
    for x in (182, 330):
        f.shape(f"{x - 22},264! {x - 22},242 {x + 6},234 {x + 26},248 {x + 28},264!", hide, shade=(3, 4), line=4.5)
    f.shape("214,128! 298,128! 310,204! 256,216 202,204!", "#5E6A8E", shade=(7, 8), inner="".join(L(f"{x - 7},{y} {x},{y + 7} {x + 7},{y}", 3.5, "#A9B4D4") for y in (150, 168, 186) for x in range(212 + (y // 18 % 2) * 8, 310, 17)))
    f.shape(limb("290,146 352,150 386,190", [30, 26, 20]), skin, shade=(4, 5))
    f.shape("378,176 372,196 388,212 404,206 430,234! 420,198 400,178", skin, shade=(4, 5), line=4.5)
    f.shape(limb("222,146 160,150 126,190", [30, 26, 20]), skin, shade=(4, 5))
    f.shape("134,176 140,196 124,212 108,206 82,234! 92,198 112,178", skin, shade=(4, 5), line=4.5)
    for q in pair("196,70 140,52 110,14! 104,70 140,106 198,110"):
        f.shape(q, skin, shade=(5, 6), inner=both("186,78 146,66 126,46 132,80 184,98")(lambda s: S(s, "#E08A6A")))
    f.shape("256,20 312,36 330,84 306,130 256,144 206,130 182,84 200,36", skin, shade=(9, 10))
    f.shape("204,92! 240,88 256,104 272,88 310,92! 300,130 256,140 212,130", "#5A1420", shade=NO, rim=NO, line=4.5, inner=S("226,140 240,120 272,120 286,140", "#F0708E"))
    for x, h in ((220, 16), (242, 12), (272, 12), (294, 16)):
        f.shape(f"{x - 8},92! {x + 8},92! {x},{92 + h}!", "#FFF6DC", shade=NO, rim=NO, line=3.5)
    f.shape(oval(288, 60, 20, 19), "#FFF6E0", shade=NO, rim=NO)
    f.shape(oval(286, 63, 11), "#F08A2E", shade=NO, rim=NO, line=3.5)
    f.flat(oval(286, 63, 4.5), INK)
    f.ink("318,36! 268,56!", 8)
    f.shape("240,86! 254,74 290,78 340,88 374,110! 330,110 284,108 250,106", mix(skin, "#C9B85A", .4), shade=(4, 5), line=4.5)
    f.flat(oval(354, 99, 5, 3), INK)
    f.shape(oval(226, 62, 21, 20), "#FFF6E0", shade=NO, rim=NO)
    f.shape(oval(228, 64, 12), "#F08A2E", shade=NO, rim=NO, line=3.5)
    f.flat(oval(228, 64, 5), INK)
    f.ink("196,36! 246,56!", 8)
    for q in pair("186,20! 130,10 106,-54! 144,-28 192,-20!"):
        f.shape(q, "#EBD9B4", shade=(6, 7), inner=both("124,-20 140,-26")(lambda s: L(s, 4, "#A8906A")) + both("142,0 154,-18")(lambda s: L(s, 4, "#A8906A")))
    f.shape("174,48! 178,-10 214,-44 256,-54 298,-44 334,-10 338,48! 296,34! 262,44! 262,72! 250,72! 250,40! 214,34!", iron, shade=(9, 10), inner=L("256,-54 256,60", 9, gold) + "".join(S(oval(x, y, 4), "#C9D2EA") for x, y in ((190, 30), (218, 22), (294, 22), (322, 30))))
    return f


FIGURES = {
    "boss_wind_walker": wind_walker,
    "boss_polyglot_trial": polyglot_trial,
    "boss_memory_labyrinth": memory_labyrinth,
    "boss_cold_philosopher": cold_philosopher,
    "boss_stoic_challenge": stoic_challenge,
    "boss_culinary_ritual": culinary_ritual,
    "boss_goblin_warlord": goblin_warlord,
}
