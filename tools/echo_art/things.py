"""Constructs, spirits, undead and living objects."""
import math

from ink import INK, Figure, burst, dark, flip, light, mix, oval, pair, ribbon

S, L = Figure.fill, Figure.stroke
NO = (0, 0)


def box(x, y, w, h):
    return f"{x},{y}! {x + w},{y}! {x + w},{y + h}! {x},{y + h}!"


def gear(x, y, r, n, tooth=.2, rot=0.0):
    """Outline of a toothed wheel."""
    out = []
    for i in range(n):
        a = rot + 2 * math.pi * i / n
        for d, q in ((-.30, r * (1 - tooth)), (-.17, r), (.17, r), (.30, r * (1 - tooth))):
            b = a + d * 2 * math.pi / n
            out.append(f"{x + q * math.cos(b):.1f},{y + q * math.sin(b):.1f}!")
    return " ".join(out)


def clockwork_pawn():
    """The smallest piece on the board, one square into the unknown."""
    f = Figure()
    brass, cyan, wood, cream = "#D2A55A", "#7FE7FF", "#8A5238", "#F2E3C2"
    f.shape("30,470! 80,428! 262,428! 236,470!", cream, shade=NO, rim=(3, 4))
    f.shape("30,470! 236,470! 236,494! 30,494!", mix(cream, "#7A5A4A", .4), shade=NO, rim=NO)
    f.shape("236,470! 262,428! 444,428! 446,470!", wood, shade=NO, rim=(3, 4))
    f.shape("236,470! 446,470! 446,494! 236,494!", dark(wood, .4), shade=NO, rim=NO)
    # Key in its back.
    f.shape("104,262! 190,284! 186,306! 98,284!", "#8FA3B8", shade=(3, 4), line=4)
    f.shape("106,270 92,222 58,196 26,216 28,254 62,270 30,286 16,322 40,350 76,336 98,296", "#B8C8DA", shade=(6, 7), inner=S(oval(56, 232, 13), INK) + S(oval(48, 312, 13), INK))
    # Back leg on its square, front leg out over the next one.
    f.shape(ribbon("196,366 182,408 176,444", [34, 28, 26]), "#8FA3B8", shade=(5, 5), inner=L("164,408 200,412", 5, "#5E7288"))
    f.shape("150,436 186,428 214,440 222,458! 140,458!", wood, shade=(5, 6))
    f.shape(ribbon("290,362 376,372 398,410", [38, 34, 26]), "#8FA3B8", shade=(5, 5), inner=L("364,350 350,396", 5, "#5E7288"))
    f.turn(-14, 370, 410, 34, 2)
    f.shape("344,404 378,396 416,404 428,424! 342,426!", wood, shade=(5, 6))
    f.turn()
    f.turn(5, 256, 300)
    f.shape("206,196! 300,196! 306,260 338,318 372,350! 372,386! 134,386! 134,350! 168,318 200,260", brass, shade=(14, 10),
            inner=L("150,346 256,358 358,346", 6, dark(brass, .5)) + L("190,298 256,308 318,298", 5, dark(brass, .4)) + "".join(S(oval(x, 370, 5), dark(brass, .6)) for x in (160, 206, 252, 298, 344)))
    f.shape("170,186! 334,186! 344,204 334,220! 170,220! 160,204", brass, shade=(6, 7))
    f.shape(oval(252, 112, 90, 88), brass, shade=(12, 14), inner=L("192,40 180,110 196,190", 4, dark(brass, .4)) + "".join(S(oval(x, y, 4.5), dark(brass, .6)) for x, y in ((180, 66), (170, 104), (176, 146))))
    for x, y, r in ((236, 112, 27), (304, 110, 24)):
        f.shape(oval(x, y, r, r + 4), "#8A5A2A", shade=NO, rim=NO, line=4)
        f.flat(oval(x, y, r - 5, r - 1), "#FFFDF0")
        f.flat(oval(x + 7, y + 9, 10, 12), INK)
        f.flat(oval(x + 3, y + 3, 4), cyan)
    f.shape("204,84! 252,66! 256,80! 210,98!", wood, shade=NO, rim=NO, line=4)
    f.shape("330,82! 288,66! 286,80! 326,96!", wood, shade=NO, rim=NO, line=4)
    f.ink("244,164 258,158 270,166 284,160 298,164", 6)
    f.turn()
    return f


def scout_sentinel():
    """All neck and nerves: a periscope that tiptoes like a heron."""
    f = Figure()
    steel, red, tan = "#6E8399", "#FF5A5A", "#F2B84A"
    # Folded far leg.
    f.shape(ribbon("250,300 322,342", [26, 16]), dark(steel, .3), shade=(3, 4))
    f.shape(ribbon("322,342 262,398", [15, 12]), dark(steel, .3), shade=(3, 3))
    f.shape("270,388! 282,404 262,424 240,452! 244,424 222,440! 236,414 208,418! 236,398 256,386!", dark(tan, .3), shade=(3, 3), line=4)
    f.shape(oval(322, 342, 14), dark(steel, .3), shade=(3, 4))
    # Tail vanes.
    for s in ("150,232! 40,170! 56,212! 150,264!", "150,250! 28,232! 52,268! 154,284!", "156,268! 44,296! 80,318! 170,298!"):
        f.shape(s, tan, shade=(4, 6), inner=L("150,262 40,220", 4, dark(tan, .4)))
    # Neck, elbow and eye.
    f.shape(ribbon("262,244 270,170 262,60", [48, 42, 42]), steel, shade=(9, 0), inner="".join(L(f"230,{y} 300,{y - 2}", 5, dark(steel, .6)) for y in (112, 128, 144, 190)))
    f.shape("236,66 240,24 280,14! 356,14! 356,86! 290,86! 284,96! 238,96!", steel, shade=(6, 10), inner=L("284,20 252,34 248,92", 4, dark(steel, .5)))
    f.shape("348,4! 384,-6! 396,-2! 396,104! 384,108! 348,98!", tan, shade=(4, 8))
    f.glow(420, 50, 66, red, .55)
    f.shape(oval(398, 51, 24, 52), "#D93A46", shade=NO, rim=(3, 3))
    f.flat(oval(402, 54, 15, 34), "#FF8A7A")
    f.flat(oval(404, 58, 8, 18), INK)
    f.flat(oval(396, 32, 5, 10), "#FFFFFF")
    f.shape("370,-10! 404,-14 428,14 432,34! 402,16 372,20!", steel, shade=(3, 4))
    f.shape("234,46! 190,32! 184,44! 232,64!", steel, shade=(3, 3), line=4)
    f.shape(oval(184, 38, 11), red, shade=(3, 3), line=4)
    # Body.
    f.shape("138,254 170,216 240,208 312,222 338,258 322,304 270,332 200,330 152,300", steel, shade=(10, 14),
            inner=L("150,276 240,292 334,270", 5, dark(steel, .5)) + "".join(S(f"{x},290! {x + 14},292! {x + 2},318! {x - 12},316!", tan) for x in (196, 224, 252, 280)) + "".join(S(oval(x, 232, 4), dark(steel, .6)) for x in (180, 214, 300)))
    f.shape(oval(292, 256, 19), "#2F4256", shade=NO, rim=NO, inner=L("292,256 302,246", 5, red))
    # Planted leg.
    f.shape(ribbon("214,304 146,382", [34, 20]), steel, shade=(4, 5))
    f.shape(ribbon("146,382 212,468", [18, 14]), steel, shade=(4, 4))
    f.shape(oval(146, 382, 18), tan, shade=(4, 5), inner=S(oval(146, 382, 6), INK))
    f.shape("202,454! 224,454! 240,468 298,480! 296,492! 236,488 220,494! 208,488 150,494! 148,482! 196,472", tan, shade=(3, 5))
    return f


def bone_collector():
    """A good dog that fetched every bone in the graveyard, then one of its own."""
    f = Figure()
    bone, olive, lime = "#EFE6CE", "#8A8F4E", "#D8FF7A"

    def stick(a, b, w, col=bone):
        """A cartoon bone from a to b."""
        (x0, y0), (x1, y1) = a, b
        n = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / n, (y1 - y0) / n
        shaft = f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}"
        knobs = [oval(round(x + s * uy * w * .55, 1), round(y - s * ux * w * .55, 1), w * .62) for x, y in (a, b) for s in (-1, 1)]
        f.back += [f'<path d="{k}"/>' for k in knobs] + [f'<path d="{shaft}" stroke-width="{w + 13}"/>']
        for grow, c in ((9, INK), (0, dark(col, .3)), (-5, col)):
            for k in knobs:
                f.put(f'<path d="{k}" fill="{c}" stroke="{c}" stroke-width="{max(grow, .1)}"/>' if grow >= 0 else f'<path d="{k}" fill="{c}" transform="translate(-2 -2.5)"/>')
            f.put(f'<path d="{shaft}" stroke="{c}" stroke-width="{w + grow}" fill="none"' + (' transform="translate(-2 -2.5)"/>' if grow < 0 else '/>'))

    far = dark(bone, .22)
    # Tail.
    for x, y, r in ((52, 128, 9), (42, 150, 11), (44, 176, 13), (58, 202, 15), (80, 224, 17)):
        f.shape(oval(x, y, r), bone, shade=(3, 4), line=4.5)
    # Far front leg.
    stick((330, 312), (352, 388), 17, far)
    stick((352, 396), (340, 462), 14, far)
    f.shape("326,458 350,454 376,470 374,488! 322,488!", far, shade=(3, 4), line=4.5, inner=L("352,474 352,488", 3.5))
    # Collected bones in the saddlebag.
    stick((168, 196), (142, 70), 17)
    stick((214, 190), (232, 48), 19)
    stick((250, 196), (292, 98), 15)
    # Spine and ribs.
    f.shape(ribbon("90,240 190,222 300,238 340,216", [34, 28, 30, 30]), bone, shade=(4, 7), inner="".join(L(f"{x},210 {x - 3},262", 4, dark(bone, .5)) for x in (116, 140, 300, 322)))
    f.shape("218,250 330,244 344,290 320,334 262,340 222,310", "#4A4A38", shade=NO, rim=NO)
    for x in (330, 300, 270, 240):
        f.shape(ribbon(f"{x - 6},240 {x + 14},284 {x - 4},336 {x - 26},342", [17, 17, 15, 11]), bone, shade=(4, 4), line=4.5)
    # Saddlebag.
    f.shape("136,176! 264,176! 274,196! 126,196!", dark(olive, .35), shade=(3, 4))
    f.shape("128,194! 272,194! 284,250 270,292 200,304 136,292 118,250", olive, shade=(9, 12), inner=L("146,210 262,210", 4, light(olive, .4)) + S("212,232! 256,230! 258,268! 214,270!", "#B86A4A") + L("218,238 250,236 252,262 220,264 218,238", 3, light(olive, .5)))
    f.shape("126,186! 276,186! 284,222 246,232 200,220 152,232 118,220", mix(olive, "#C9A15A", .35), shade=(5, 7))
    # Hips, one hind leg, and the gap where the other was.
    f.shape("62,228 104,212 132,238 126,276 94,292 66,272", bone, shade=(7, 9), inner=S(oval(96, 252, 13), "#4A4A38"))
    stick((96, 274), (130, 356), 19)
    stick((128, 366), (92, 446), 15)
    f.shape("76,448 104,442 134,462 134,488! 74,488!", bone, shade=(4, 5), line=4.5, inner=L("108,470 108,488", 3.5))
    # Near front leg.
    stick((302, 322), (292, 396), 18)
    stick((292, 404), (290, 456), 15)
    f.shape("270,456 298,450 328,466 328,488! 266,488!", bone, shade=(4, 5), line=4.5, inner=L("302,472 302,488", 3.5))
    # Neck, collar, skull.
    f.shape(ribbon("324,240 366,176", [36, 34]), bone, shade=(5, 6), inner=L("330,206 358,232", 4, dark(bone, .5)))
    f.shape("322,58! 336,36 356,40! 366,84! 340,96!", far, shade=(3, 4))
    f.shape("350,170 392,190 420,200 474,206 482,224 440,238 394,226 354,202", bone, shade=(4, 6))
    # Its own hind leg, held in the jaws.
    stick((436, 170), (456, 318), 19)
    f.shape("330,160 316,112 344,70 392,64 424,88 440,112 486,122 500,142 490,166 440,176 400,182 366,190", bone, shade=(8, 11), inner=L("438,116 432,132", 4, dark(bone, .5)))
    f.shape("482,120 502,126 502,144 486,142", "#4A4A38", shade=NO, rim=NO, line=4)
    f.shape("382,96 410,92 420,114 406,134 380,130 370,112", "#3A3A2C", shade=NO, rim=NO, line=4)
    f.glow(396, 113, 30, lime, .7)
    f.flat(oval(398, 114, 9, 10), lime)
    f.shape("338,82! 312,50 296,66 304,116 326,124 346,106!", bone, shade=(4, 6))
    f.shape("322,206! 342,170! 390,206! 366,240!", "#C8503C", shade=(4, 5))
    f.shape(oval(364, 244, 14), "#F2C14A", shade=(3, 4), line=4)
    for s in ("408,180! 424,178! 418,198!", "466,170! 482,167! 478,188!"):
        f.shape(s, "#FFFFFF", shade=NO, rim=NO, line=3.5)
    return f


def clockwork_automaton():
    """A tin monkey that was wound once and has not stopped applauding since."""
    f = Figure()
    tin, brass, red, cream = "#B9743C", "#FFD766", "#C93A44", "#F7DDB0"
    # Tail and winding key.
    f.shape(ribbon("310,400 416,412 446,344 408,322", [18, 17, 15, 12]), tin, shade=(4, 5))
    # Legs, soles to the front.
    f.shape(ribbon("214,386 150,392 112,440", [62, 54, 40]), tin, shade=(8, 10))
    f.shape(ribbon("298,386 362,392 400,440", [62, 54, 40]), tin, shade=(8, 10))
    for x, y, a in ((104, 442, -14), (408, 442, 14)):
        f.turn(a, x, y)
        f.shape(oval(x, y, 46, 48), tin, shade=(6, 7), inner=S(oval(x, y + 6, 30, 32), cream) + "".join(L(f"{x + q},{y - 52} {x + q},{y - 32}", 4) for q in (-16, 0, 16)))
        f.turn()
    # Body with its door open.
    f.shape("186,236 326,236 346,320 330,404 256,424 182,404 166,320", red, shade=(12, 14), inner=L("188,250 180,400", 6, brass) + L("324,250 332,400", 6, brass))
    f.shape(oval(256, 334, 58, 60), "#4A2A2E", shade=NO, rim=NO, inner=S(gear(236, 318, 36, 10), brass) + S(oval(236, 318, 12), "#4A2A2E") + S(gear(288, 354, 30, 9, .22, .2), "#D9E2EE") + S(oval(288, 354, 9), "#4A2A2E")
            + S(gear(232, 376, 24, 8), tin) + S(oval(232, 376, 7), "#4A2A2E"))
    f.flat("214,300 228,286 236,282 226,304", "#FFFFFF", .5)
    # Arms and cymbals.
    for right in (False, True):
        g = flip if right else (lambda s: s)
        f.shape(ribbon(g("196,262 128,304 92,246"), [44, 40, 32]), tin, shade=(6, 8), inner=L(g("150,268 128,322"), 5, dark(tin, .5)))
        a, x = (16, 440) if right else (-16, 72)
        f.turn(a, x, 200)
        f.shape(oval(x, 196, 40, 100), brass, shade=(9, 8), inner=S(oval(x, 196, 30, 78), light(brass, .3), .6) + L(f"M{x - 22} 196A22 58 0 1 1 {x + 22} 196A22 58 0 1 1 {x - 22} 196Z", 4, dark(brass, .35)))
        f.shape(oval(x, 196, 13, 24), brass, shade=(4, 5), line=4)
        f.turn()
        f.shape(g("70,214 90,200 112,214 112,242 92,256 70,246"), cream, shade=(4, 5), inner=L(g("74,222 92,226"), 3.5) + L(g("74,236 92,240"), 3.5))
    # Head.
    for w in pair("180,86 146,64 116,88 118,134 150,156 184,146"):
        f.shape(w, tin, shade=(6, 7), inner=S("170,98 148,86 134,104 138,130 168,136" if w[0:3] == "180" else flip("170,98 148,86 134,104 138,130 168,136"), cream))
    f.shape("172,128 184,68 226,42 286,42 328,68 340,128 326,190 292,222 256,230 220,222 186,190", tin, shade=(12, 14), inner=L("256,44 256,90", 4, dark(tin, .5)))
    f.shape("188,138 184,96 216,76 256,92 296,76 328,96 324,138 334,178 306,212 256,222 206,212 178,178", cream, shade=(7, 9))
    for x in (222, 290):
        f.shape(oval(x, 118, 25, 27), "#FFFFFF", shade=NO, rim=NO, inner=S(oval(x, 118, 17), brass) + S(oval(x, 118, 11), "#FFFFFF") + S(oval(x, 118, 6), INK))
    f.ink("246,148 250,154", 5)
    f.ink("266,148 262,154", 5)
    f.shape("194,164! 226,174 256,176 286,174 318,164! 308,200 256,212 204,200", "#FFFFFF", shade=NO, rim=NO, inner=L("200,186 256,194 312,186", 4) + "".join(L(f"{x},160 {x + (x - 256) * -.05},214", 4) for x in (218, 237, 256, 275, 294)))
    # Page's cap.
    f.shape("206,58! 212,6 256,-4 300,6 306,58! 256,70", red, shade=(8, 9), inner=L("204,46 256,58 308,46", 9, brass))
    f.shape(oval(256, -6, 13), brass, shade=(3, 4), line=4)
    return f


def cursed_scripture():
    """An old scroll with one rule: you may read it, but it reads first."""
    f = Figure()
    page, back, red, gold, wood = "#EBD3A0", "#B07A46", "#E2453C", "#D9A441", "#7A3A2A"
    text = "#8A3A2A"
    # Tail end of the parchment and the rod it unrolls from.
    f.shape("300,424! 420,414 474,440 500,420! 494,470 470,484 400,470 300,484!", page, shade=(6, 9), inner="".join(L(s, 5, text) for s in ("330,440 384,436", "400,438 440,446", "330,460 370,458", "392,460 446,468")))
    f.shape(box(28, 424, 44, 50), wood, shade=(4, 8))
    f.shape(oval(26, 448, 21, 25), gold, shade=(5, 6))
    f.shape("76,398 330,398 352,446 330,496 76,496 58,446", page, shade=(8, 14), inner="".join(L(s, 4, back) for s in ("80,420 330,420", "80,474 320,474")))
    f.shape(oval(332, 447, 26, 49), back, shade=NO, rim=NO, inner=L("346,430 324,414 314,446 330,476 344,456 332,440", 5, dark(back, .5)))
    f.shape("330,434! 366,434! 366,462! 330,462!", wood, shade=(3, 5))
    f.shape(oval(374, 448, 19, 25), gold, shade=(5, 6))
    # Neck and hood, one continuous sheet.
    f.shape("150,424 96,384 104,330 170,306! 226,300 208,262 130,236 98,170! 118,164! 112,132! 142,126! 146,98! 220,82 300,84 366,98! 372,124! 400,128! 396,160! 416,168! 392,236 326,266 316,310 326,352 298,408 250,432", back, shade=(12, 14))
    f.shape("160,420 120,382 126,342 188,322 246,308 236,262 158,226 130,176! 152,150! 176,128 256,112 336,128 362,150! 384,178! 356,226 292,256 288,312 296,346 272,392 226,424", page, shade=(9, 12),
            inner="".join(L(s, 6, text) for s in ("160,186 206,198", "222,200 288,200", "306,198 350,184", "178,212 236,222", "254,224 330,212", "214,238 250,244", "266,244 306,236", "250,270 280,268", "254,290 278,288", "246,312 276,310", "224,332 282,330",
                                                  "180,350 210,342", "226,352 284,350", "150,374 200,364", "216,372 276,370", "152,396 230,390"))
            + L("166,190 158,172 176,168 178,186", 5, red))
    # Head folded from the same sheet: flat planes, hard creases, a torn edge at the nape.
    crease, shadow, bright = dark(back, .3), "#C99E63", "#FBEBC4"
    f.shape("306,60! 372,14! 356,56! 396,62! 352,100!", shadow, shade=NO, rim=(3, 4), inner=L("310,64 372,14", 4, crease) + L("330,82 396,62", 4, crease))
    f.shape("176,102! 236,96! 296,150! 244,186! 170,178! 128,172!", "#8A1F2E", shade=NO, rim=NO)
    f.shape("112,168! 206,172! 254,138! 306,140! 282,186! 228,212! 150,206!", page, shade=NO, rim=(3, 4), inner=S("112,168! 206,172! 228,212! 150,206!", shadow) + S("254,138! 306,140! 282,186! 228,212! 206,172!", page)
            + "".join(L(s, 4, crease) for s in ("112,168 206,172 228,212", "254,138 206,172")) + "".join(L(s, 5, text) for s in ("240,172 280,160", "240,188 268,178")))
    f.shape("96,86! 146,50! 216,8! 300,4! 322,20! 312,34! 338,44! 326,60! 350,76! 330,88! 344,108! 322,116! 326,138! 298,152! 246,156! 196,128! 176,102! 104,102!", page, shade=NO, rim=(4, 5),
            inner=S("96,86! 146,50! 216,8! 300,4! 236,58! 168,76!", bright) + S("236,58! 360,60! 326,138! 298,152! 246,156!", shadow) + S("96,86! 168,76! 176,102! 104,102!", shadow)
            + "".join(L(s, 4, crease) for s in ("96,86 168,76 236,58 300,4", "236,58 246,156", "168,76 176,102"))
            + "".join(L(s, 5, text) for s in ("152,62 190,50", "202,44 250,30", "182,34 226,20", "256,78 306,72", "258,96 318,92", "258,114 296,112", "262,132 290,130", "196,116 230,124")))
    # Fangs: two dog-eared corners. The eye is a hole somebody read through.
    for s in ("116,102! 146,102! 128,144!", "154,102! 178,104! 166,142!"):
        f.shape(s, "#FFFFFF", shade=NO, rim=NO, line=4.5, inner=L(s.split()[0] + " " + s.split()[2], 9, "#E6D5B0"))
    f.shape("180,96! 190,70! 230,62! 236,82! 212,98!", "#4A1420", shade=NO, rim=NO, inner=S("192,92! 198,72! 224,66! 226,82! 210,94!", red) + S("208,66! 216,66! 212,96! 206,96!", "#FFE3A0"))
    # Ribbon tongue with its seal.
    f.shape(ribbon("216,152 150,156 84,140 62,190 80,226", [16, 16, 16, 16, 16]), red, shade=(3, 5), line=4.5)
    f.shape(burst(80, 246, 31, 26, 12, 8), red, shade=(5, 6), inner=S(oval(80, 246, 17), dark(red, .3)) + L("72,240 88,240 80,256 72,240", 4, "#FFB9A0"))
    return f


def crystal_golem():
    """Grows one new facet a year and polishes every single one."""
    f = Figure()
    base, cyan, deep, pale = "#3F78C4", "#6FCBF2", "#2F5298", "#C9F6FF"
    violet, plum, ice, frost, haze = "#A56BE8", "#6E3FB8", "#D3F7FF", "#FFFFFF", "#94C9E6"

    def gem(outline, *faces, col=base):
        f.shape(outline, col, shade=NO, rim=(5, 6), inner="".join(S(s, c) for s, c in faces) + "".join(L(s + " " + s.split()[0], 3, pale, .7) for s, c in faces))

    # Spires growing out of its back.
    for s, m in (("150,170! 96,60! 130,14! 196,70! 214,160!", "130,14! 196,70! 214,160! 166,160!"), ("214,140! 200,24! 236,-12! 282,30! 282,140!", "236,-12! 282,30! 282,140! 244,140!"),
                 ("290,150! 316,40! 364,14! 384,76! 356,170!", "364,14! 384,76! 356,170! 326,160!"), ("120,220! 34,152! 40,104! 110,130! 160,190!", "40,104! 110,130! 160,190! 110,180!"), ("360,190! 420,96! 466,84! 466,140! 400,226!", "466,84! 466,140! 400,226! 408,160!")):
        gem(s, (m, plum), col=violet)
    # Short back legs.
    gem("176,360! 250,360! 254,440! 236,490! 158,490! 150,440!", ("214,360! 250,360! 254,440! 236,490! 206,490!", deep), ("150,440! 206,450! 206,490! 158,490!", cyan))
    gem("272,360! 344,356! 366,430! 362,490! 276,490! 262,440!", ("318,360! 344,356! 366,430! 362,490! 326,490!", deep), ("262,440! 322,450! 326,490! 276,490!", cyan))
    # Trunk.
    gem("124,196! 196,130! 330,130! 398,196! 372,316! 318,388! 200,388! 144,316!", ("124,196! 196,130! 236,214! 144,316!", base), ("236,214! 196,130! 330,130! 300,214!", "#4F8AD2"), ("330,130! 398,196! 372,316! 300,214!", base),
        ("236,214! 300,214! 318,388! 200,388!", base), ("300,214! 372,316! 318,388!", deep), ("144,316! 236,214! 200,388!", "#386CB4"))
    # Planted arm, a pillar.
    gem("84,206! 146,186! 186,226! 170,300! 104,310! 70,262!", ("84,206! 146,186! 130,246!", pale), ("146,186! 186,226! 170,300! 130,246!", base), ("70,262! 130,246! 104,310!", cyan), ("104,310! 130,246! 170,300!", deep))
    gem("98,300! 166,292! 186,400! 176,440! 66,440! 60,390!", ("98,300! 166,292! 128,360!", cyan), ("166,292! 186,400! 176,440! 128,360!", deep), ("98,300! 128,360! 60,390!", pale))
    gem("50,434! 180,428! 194,466! 180,492! 44,492! 32,464!", ("50,434! 180,428! 140,458!", frost), ("180,428! 194,466! 180,492! 140,458!", haze), col=ice)
    for x in (76, 108, 142):
        f.ink(f"{x},462 {x - 2},490", 4)
    # Head, small and set low.
    gem("208,176! 236,146! 296,146! 326,178! 320,240! 292,276! 240,276! 212,240!", ("208,176! 236,146! 296,146! 266,190!", frost), ("296,146! 326,178! 320,240! 266,190!", haze), ("266,190! 320,240! 292,276! 240,276!", "#B4E4F4"), col=ice)
    f.ink("222,216 236,226 252,220", 6)
    f.ink("280,220 296,226 312,216", 6)
    f.ink("250,250 268,258 288,248", 6)
    # Polishing arm: elbow out, hand up on the shoulder.
    gem("336,218! 392,200! 446,262! 430,322! 384,330! 340,280!", ("336,218! 392,200! 392,266!", pale), ("392,200! 446,262! 430,322! 392,266!", "#4AA6D8"), col=cyan)
    gem("384,318! 446,306! 478,240! 456,196! 420,196! 398,250!", ("446,306! 478,240! 456,196! 436,250!", "#4AA6D8"), ("384,318! 436,250! 420,196! 398,250!", pale), col=cyan)
    f.shape("352,182 372,150 410,140 452,154 480,190! 470,196 484,232! 452,220 440,246! 414,214 378,220! 382,204", "#FFD24A", shade=(6, 8), inner=L("400,160 420,210", 4, "#C98A2A") + L("440,166 456,214", 4, "#C98A2A") + "".join(S(oval(x, y, 5), "#E2623C") for x, y in ((380, 180), (404, 192), (430, 180), (462, 200))))
    gem("392,150! 446,146! 466,176! 448,202! 396,200! 380,176!", ("392,150! 446,146! 424,174!", frost), ("446,146! 466,176! 448,202! 424,174!", haze), col=ice)
    for x in (404, 422, 440):
        f.ink(f"{x},178 {x - 2},200", 4)
    return f


def hired_golem():
    """Clay removal man, paid by the hour, currently under your armchair."""
    f = Figure()
    clay, green, gold, wood, rope = "#BBAA95", "#5FBF86", "#F0C04A", "#7A4A30", "#E8D2A0"
    # Far leg and arm.
    f.shape(ribbon("290,390 326,424 350,468", [60, 50, 42]), dark(clay, .25), shade=(6, 7))
    f.shape("318,462 352,448 390,462 396,490! 312,490!", dark(clay, .25), shade=(4, 6))
    # Armchair on its back.
    f.turn(12, 330, 180)
    for x in (222, 424):
        f.shape(f"{x},286! {x + 26},286! {x + 20},318! {x + 6},318!", wood, shade=(4, 4), line=4)
    f.shape("226,180 222,60 256,14 340,4 424,14 454,60 450,180", green, shade=(9, 10), inner=L("250,180 248,70 274,36 340,28 404,36 430,70 428,180", 5, dark(green, .45)) + "".join(S(oval(x, y, 6), dark(green, .5)) for x, y in ((300, 74), (340, 70), (380, 74), (320, 110), (360, 110))))
    f.shape("236,170! 440,170! 446,214 430,226 246,226 232,212", light(green, .25), shade=(6, 9))
    f.shape("214,222! 462,222! 458,292! 218,292!", green, shade=(8, 10), inner=L("222,240 456,240", 4, dark(green, .45)))
    for s in ("190,190 192,146 218,132 246,146 250,190 246,294! 200,294!", "430,190 432,146 458,132 486,146 490,190 480,294! 436,294!"):
        f.shape(s, green, shade=(7, 9), inner=S(oval(219 if s.startswith("190") else 459, 166, 15), light(green, .3)))
    f.turn()
    # Bent back: a wheel-thrown pot with legs.
    f.shape("150,232 206,210 280,254 338,320 344,384 306,428 226,432 170,398 136,330 130,272", clay, shade=(13, 14),
            inner="".join(L(s, 4, dark(clay, .4)) for s in ("140,264 214,236 262,240", "134,300 230,266 306,284", "146,350 250,312 338,328", "176,398 262,360 344,374")) + S("256,330! 282,322 276,344! 296,352! 270,372 262,350!", dark(clay, .5), .7))
    # Straps.
    f.shape(ribbon("250,226 186,270 200,350 296,410", [18, 18, 18, 18]), rope, shade=(3, 4), line=4.5)
    # Near leg, mid-step.
    f.shape(ribbon("214,396 168,416 160,462", [66, 56, 46]), clay, shade=(8, 9), inner=L("142,424 188,440", 4, dark(clay, .4)))
    f.shape("112,470 130,450 164,444 192,460 200,490! 104,490!", clay, shade=(6, 8), inner=L("128,474 126,490", 4) + L("146,472 144,490", 4))
    # Head: a jug with handle ears.
    for s in ("66,166 30,158 24,200 60,214", "176,152 214,140 222,184 184,206"):
        f.shape(ribbon(s, [15, 17, 15]), clay, shade=(3, 4), line=4.5)
    f.shape("72,110! 160,96! 164,118 186,154 184,214 156,250 108,258 72,238 54,196 64,142 78,126", clay, shade=(10, 12), inner=S("60,90! 176,80! 184,124 172,140 160,128 148,130 142,148 130,146 124,130 104,132 98,154 84,152 80,136 64,136!", green))
    f.shape("66,102 112,84 164,88 170,104 122,120 74,120", dark(green, .15), shade=NO, rim=(3, 3), inner=S("82,106 114,95 154,96 152,104 118,112", "#4A2A26"))
    f.shape(oval(92, 176, 13, 16), "#3A1E1E", shade=NO, rim=NO, line=3, inner=S(oval(90, 173, 5), "#8FFFB0"))
    f.shape(oval(142, 168, 13, 16), "#3A1E1E", shade=NO, rim=NO, line=3, inner=S(oval(140, 165, 5), "#8FFFB0"))
    f.shape("72,150! 108,160! 106,170! 70,162!", dark(clay, .3), shade=NO, rim=NO, line=3.5)
    f.shape("124,154! 164,142! 166,154! 126,166!", dark(clay, .3), shade=NO, rim=NO, line=3.5)
    f.shape("108,174 124,172 134,196 118,206 102,198", clay, shade=(3, 4), line=4)
    f.ink("98,228 120,218 148,222", 6)
    # Price tag.
    f.ink("34,206 40,230 52,244", 4, rope)
    f.shape("44,240! 66,250! 74,318! 24,324! 22,256!", gold, shade=(4, 5), inner=S(oval(48, 258, 5), INK) + L("38,276 62,273", 5, "#8A4A20") + L("36,292 64,289", 5, "#8A4A20") + L("40,308 56,306", 5, "#8A4A20"))
    # Hand hauling on the strap.
    f.shape("164,250 206,262 208,294 160,322 142,352 104,346 98,312 128,274", clay, shade=(8, 9))
    f.shape("104,312 132,308 186,334 186,370 146,374 102,350", clay, shade=(6, 8), inner=L("138,316 130,362", 4, dark(clay, .4)))
    f.shape("164,330 196,318 226,330 230,360 206,376 174,372 158,352", clay, shade=(5, 6), inner="".join(L(s, 4) for s in ("196,330 192,350", "210,334 206,354", "222,342 216,360")))
    return f


def golem_shard():
    """The left hand of something bigger. It got tired of waiting for the rest."""
    f = Figure()
    stone, amber, deep = "#9090A8", "#FFB03A", "#5E5C78"

    def slab(s, col=stone, cracks=(), shade=(9, 10)):
        f.shape(s, col, shade=shade, inner="".join(L(c, 4, deep) for c in cracks))

    # Thumb, kicked out behind.
    slab("392,196! 446,168! 482,190! 470,236! 414,258!", dark(stone, .15))
    slab("454,160! 484,96! 510,92! 512,150! 490,196! 462,190!", dark(stone, .15), shade=(6, 6))
    f.shape("486,102! 506,98! 508,128! 490,132!", light(stone, .35), shade=NO, rim=NO, line=3.5)
    # Broken wrist with light in the break.
    f.glow(236, 50, 100, amber, .5)
    f.shape("150,96! 160,60! 192,64! 214,30! 250,36! 286,-14! 326,-4! 340,30! 338,170! 156,190!", stone, shade=(12, 10),
            inner=L("182,80 196,120 178,150", 4, deep) + L("316,92 306,124 320,142", 4, deep))
    f.shape("164,98! 170,74! 200,78! 220,46! 256,52! 292,6! 318,12! 326,40! 300,82! 252,104! 200,112!", "#C8641E", shade=NO, rim=NO, inner=S("184,92! 206,90! 228,62! 262,66! 294,26! 310,32! 292,72! 248,92! 206,100!", amber) + S("226,84! 240,72! 266,76! 286,54! 280,72! 246,86!", "#FFE9A0"))
    # Back of the hand.
    slab("110,186! 164,130! 330,118! 412,172! 428,256! 372,322! 152,334! 84,268!", cracks=("330,120 312,150 338,176", "112,250 142,262 138,290", "412,230 384,244"), shade=(14, 16))
    f.shape("150,150! 196,138! 178,166!", light(stone, .25), shade=NO, rim=NO, line=0.1)
    # The eye.
    f.glow(252, 226, 110, amber, .45)
    f.shape("160,232! 204,186 262,176 312,190 350,226! 308,262 252,274 202,264", "#3E2A3A", shade=NO, rim=NO)
    f.shape(oval(256, 226, 41, 42), amber, shade=(6, 7), inner=S(oval(256, 226, 26), "#FFE08A") + S("250,192! 262,192! 268,226 262,260! 250,260! 244,226", INK) + S(oval(242, 208, 7), "#FFFFFF"))
    slab("146,206! 200,160! 268,150! 336,170! 362,210! 316,196! 256,186! 200,200!", shade=(5, 7))
    # Four fingers for legs; one lifted mid-step.
    fingers = (("92,250! 142,286! 126,340! 66,348! 40,302!", "44,318! 104,326! 98,420! 84,486! 36,486! 28,420!", (36, 452, 40)),
               ("160,300! 226,296! 232,366! 196,394! 152,378!", "152,362! 222,366! 222,440! 212,492! 154,492! 146,430!", (158, 456, 44)),
               ("262,298! 328,292! 346,350! 320,384! 270,378!", "272,362! 340,354! 354,420! 346,474! 292,480! 278,430!", (296, 442, 42)),
               ("362,276! 418,240! 470,290! 456,336! 398,342!", "404,322! 462,306! 494,376! 494,440! 446,448! 422,390!", (450, 406, 36)))
    for a, b, (x, y, w) in fingers:
        slab(a, shade=(8, 8))
        slab(b, shade=(9, 8), cracks=(f"{x + 6},{y - 60} {x + 22},{y - 50} {x + 34},{y - 58}",))
        f.shape(f"{x},{y}! {x + w},{y - 2}! {x + w - 4},{y + 30}! {x + 6},{y + 31}!", light(stone, .35), shade=NO, rim=NO, line=4)
    f.flat("352,150! 364,140 384,150 392,166 372,176", "#7FA05A")
    return f


def artisan_golem():
    """A workbench that got tired of waiting and followed the job home."""
    f = Figure()
    wood, steel, gold, cyan, red = "#B8743F", "#7C9BBC", "#F0BC4A", "#7FE7FF", "#D2503C"
    far = dark(wood, .35)
    # Saw for a tail.
    f.shape("438,196! 456,168! 500,20! 456,30! 440,64! 446,72! 432,86! 438,96! 424,110! 430,120! 416,134! 420,184!", "#D5DEEE", shade=(5, 3))
    f.shape("404,206! 416,160 446,152 466,172 462,212!", red, shade=(5, 6), inner=S(oval(438, 184, 10), INK))
    # Far legs.
    f.shape(ribbon("214,320 196,380 218,452", [40, 34, 30]), far, shade=(4, 5))
    f.shape("192,448! 236,448! 248,484! 186,484!", dark(steel, .35), shade=(3, 4))
    f.shape(ribbon("390,320 402,390 388,450", [40, 34, 30]), far, shade=(4, 5))
    f.shape("368,446! 412,446! 422,482! 360,482!", dark(steel, .35), shade=(3, 4))
    # Tools on top.
    f.shape(ribbon("330,190 338,120", [15, 13]), gold, shade=(3, 3), line=4.5)
    f.shape("298,90! 312,82! 366,88! 384,76! 386,112! 368,122! 312,122! 298,116!", steel, shade=(5, 7))
    f.shape("212,196! 214,164! 236,146 262,150 268,166! 290,166! 294,196!", dark(wood, .25), shade=(5, 6), inner=S("240,196! 254,150! 264,150! 252,196!", "#D5DEEE"))
    for s in ("250,146 234,128 250,112 266,122 258,134", "272,152 288,138 282,122 268,130"):
        f.ink(s, 9)
        f.ink(s, 4.5, "#F2D9A8")
    # Bench body with drawers.
    f.shape("152,222! 446,222! 440,346! 164,346!", wood, shade=(10, 12), inner=L("160,238 446,238", 6, dark(wood, .5)))
    for x, y, w, h in ((178, 248, 116, 40), (178, 296, 116, 40), (310, 248, 112, 88)):
        f.shape(box(x, y, w, h), light(wood, .18), shade=(4, 5), rim=(3, 3), line=4)
    f.shape(oval(236, 268, 8), gold, shade=(2, 2), line=3.5)
    f.shape("212,302! 262,302! 262,312! 212,312!", INK, shade=NO, rim=NO, line=3, inner="")
    f.shape("214,306! 232,308! 228,350! 208,346!", cyan, shade=(3, 3), line=4)
    # Hanging square and brush.
    f.shape("330,262! 344,262! 344,308! 394,308! 394,322! 330,322!", "#D5DEEE", shade=(2, 3), line=4, inner="".join(L(f"{x},316 {x},322", 3) for x in (354, 366, 378)))
    f.shape(oval(384, 274, 14), gold, shade=(3, 4), line=4, inner=S(oval(384, 274, 5), INK))
    f.shape("132,190! 470,190! 474,224! 128,224!", light(wood, .12), shade=(5, 8), inner="".join(L(s, 4, dark(wood, .4)) for s in ("160,204 236,206", "270,212 346,204", "372,208 450,206")))
    # Near legs: front paw up.
    f.shape(ribbon("184,334 110,372 130,424", [48, 42, 32]), wood, shade=(6, 8), inner=L("120,346 124,388", 4, dark(wood, .5)))
    f.shape(oval(112, 372, 13), gold, shade=(3, 3), line=4)
    f.turn(12, 130, 430)
    f.shape("108,420! 154,420! 166,456! 98,456!", steel, shade=(4, 5))
    f.turn()
    f.shape(ribbon("418,334 446,396 428,460", [50, 42, 34]), wood, shade=(6, 8))
    f.shape(oval(445, 392, 13), gold, shade=(3, 3), line=4)
    f.shape("404,454! 452,454! 466,492! 394,492!", steel, shade=(4, 5))
    # Vise head on a screw neck.
    f.shape(ribbon("168,250 118,212", [54, 50]), dark(steel, .3), shade=(4, 6), inner="".join(L(f"{x},{y} {x + 26},{y - 44}", 5, dark(steel, .6)) for x, y in ((108, 236), (122, 248), (136, 260))))
    f.shape("22,238! 40,222! 128,216! 150,238! 142,276! 118,292! 40,286! 22,268!", steel, shade=(7, 9))
    f.shape(ribbon("88,190 88,232", [22, 22]), "#D5DEEE", shade=(4, 0), inner="".join(L(f"76,{y} 100,{y - 5}", 4, "#7A8AAA") for y in (198, 208, 218, 228)))
    f.shape("14,120! 34,96! 104,88! 142,112! 146,160! 126,184! 28,188! 14,172!", steel, shade=(9, 11), inner=L("22,166 140,160", 5, dark(steel, .5)))
    f.shape(" ".join(f"{x},{188 + (12 if i % 2 else 0)}!" for i, x in enumerate(range(26, 136, 12))) + " 126,178! 26,180!", "#D5DEEE", shade=NO, rim=NO, line=4)
    f.shape(" ".join(f"{x},{222 - (12 if i % 2 else 0)}!" for i, x in enumerate(range(34, 134, 12))) + " 130,234! 34,236!", "#D5DEEE", shade=NO, rim=NO, line=4)
    f.shape(ribbon("88,94 88,50", [18, 18]), "#D5DEEE", shade=(4, 0))
    f.shape(ribbon("40,58 134,40", [13, 13]), gold, shade=(2, 4), line=4.5)
    f.shape(oval(38, 58, 12), red, shade=(3, 3), line=4.5)
    f.shape(oval(137, 40, 12), red, shade=(3, 3), line=4.5)
    f.shape(oval(56, 136, 20), "#FFFFFF", shade=NO, rim=NO, inner=S(oval(50, 140, 10), INK))
    f.shape(oval(108, 132, 18), "#FFFFFF", shade=NO, rim=NO, inner=S(oval(102, 136, 9), INK))
    f.shape("30,122! 74,108! 80,120! 32,134!", dark(steel, .4), shade=NO, rim=NO, line=4)
    f.shape("90,112! 128,108! 130,118! 92,124!", dark(steel, .4), shade=NO, rim=NO, line=4)
    return f


def digital_automaton():
    """An old computer that outgrew the keyboard and grew its own hands."""
    f = Figure()
    case, cyan, navy, cable, grip = "#E3D6B4", "#4AF0FF", "#1F4660", "#3F7F9C", "#F2F6FA"
    # Stand.
    f.shape("186,404! 326,404! 344,462! 168,462!", dark(case, .25), shade=(8, 8), inner="".join(L(f"{x},420 {x + (x - 256) * .08:.0f},450", 5, dark(case, .6)) for x in range(206, 312, 20)))
    f.shape("128,456 256,446 384,456 400,488! 112,488!", case, shade=(6, 9))
    # Six cables, six tools.
    f.shape(ribbon("150,160 90,150 62,96", [24, 22, 20]), cable, shade=(4, 5))
    f.shape(ribbon("362,160 420,150 452,106", [24, 22, 20]), cable, shade=(4, 5))
    f.shape(ribbon("150,250 80,270 50,222", [24, 22, 20]), cable, shade=(4, 5))
    f.shape(ribbon("362,250 432,270 462,226", [24, 22, 20]), cable, shade=(4, 5))
    f.shape(ribbon("150,320 110,392 60,380", [24, 22, 20]), cable, shade=(4, 5))
    f.shape(ribbon("362,320 402,392 450,384", [24, 22, 20]), cable, shade=(4, 5))
    # Tools: brush, pencil, spanner, floppy, mouse, mug.
    f.turn(-14, 54, 70)
    f.shape(box(48, 24, 12, 96), "#D9803C", shade=(3, 0), line=4)
    f.shape("42,30! 66,30! 68,2 54,-22! 40,2", "#FF6FA8", shade=(4, 4), line=4)
    f.turn(18, 460, 70)
    f.shape(box(450, -2, 18, 116), "#FFD24A", shade=(5, 0), line=4)
    f.shape("450,-2! 459,-34! 468,-2!", "#F6E2BE", shade=NO, rim=NO, line=4, inner=S("454,-18! 459,-34! 464,-18!", INK))
    f.turn(-20, 40, 200)
    f.shape("32,240! 34,170! 16,154 14,130 28,116! 30,142! 50,142! 52,116! 66,130 64,154 46,170! 48,240!", "#B9C7DB", shade=(4, 5), line=4.5)
    f.turn(10, 474, 196)
    f.shape("442,140! 500,140! 508,148! 508,210! 442,210!", "#4A6AD0", shade=(5, 6), inner=S(box(456, 140, 34, 22), "#D5DEEE") + S(box(476, 144, 8, 14), INK) + S(box(454, 176, 44, 34), "#F7F2E2"))
    f.turn()
    f.ink("30,404 10,430 34,452 70,470 116,476", 5, INK)
    f.shape("14,364 32,348 60,356 66,384 50,408 26,410 10,392", grip, shade=(5, 6), inner=L("20,378 60,372", 4) + L("38,352 40,374", 4))
    f.shape("448,346! 498,346! 494,404! 454,404!", "#D2503C", shade=(6, 6), inner=S(box(446, 362, 56, 12), "#FFFFFF"))
    f.ink("498,358 516,362 514,386 496,388", 7, "#D2503C")
    for x, y, a in ((58, 92, -14), (454, 100, 18), (48, 218, -20), (466, 218, 10), (60, 384, 80), (452, 380, -80)):
        f.turn(a, x, y)
        f.shape(f"{x - 20},{y - 12} {x},{y - 18} {x + 20},{y - 12} {x + 22},{y + 10} {x},{y + 20} {x - 22},{y + 10}", grip, shade=(4, 5), line=4.5, inner="".join(L(f"{x + q},{y - 14} {x + q},{y + 3}", 3.5) for q in (-8, 3, 13)))
    f.turn()
    # Monitor.
    f.shape("150,86! 172,60! 344,60! 362,86! 376,300! 136,300!", dark(case, .3), shade=NO, rim=NO)
    f.shape("128,88! 146,72! 366,72! 384,88! 392,316! 374,336! 138,336! 120,316!", case, shade=(12, 14), inner=S(oval(360, 316, 6), "#6FE08A") + L("148,316 220,316", 6, dark(case, .5)) + S(box(262, 308, 74, 14), dark(case, .5)))
    f.shape("154,112! 168,98! 344,98! 358,112! 362,280! 346,294! 166,294! 150,280!", "#143A54", shade=NO, rim=NO, inner="".join(S(box(140, y, 240, 3), "#1F5674") for y in range(100, 300, 12)))
    f.glow(256, 196, 120, cyan, .3)
    # Pixel face: one eye busy, one eye winking.
    for x, y, w, h in ((190, 142, 40, 10), (180, 152, 10, 34), (230, 152, 10, 34), (190, 186, 40, 10), (206, 160, 16, 18), (276, 170, 14, 12), (290, 158, 34, 12), (324, 170, 14, 12), (194, 222, 14, 14), (208, 236, 14, 14), (222, 250, 76, 14), (298, 236, 14, 14), (312, 222, 14, 14), (276, 134, 50, 10)):
        f.flat(box(x, y, w, h), cyan)
    f.flat("162,112! 214,108! 170,170! 162,170!", "#FFFFFF", .16)
    # Aerial and keyboard bib.
    f.ink("256,72 226,14", 9)
    f.ink("256,72 226,14", 4, "#D5DEEE")
    f.ink("262,72 296,20", 9)
    f.ink("262,72 296,20", 4, "#D5DEEE")
    f.shape(oval(224, 12, 11), "#FF6A5A", shade=(3, 3), line=4)
    f.shape(oval(298, 18, 11), "#FF6A5A", shade=(3, 3), line=4)
    f.shape("150,344! 362,344! 386,410! 126,410!", dark(case, .12), shade=(5, 8), inner="".join(S(box(148 + r * -4 + c * (22 + r * .9), 353 + r * 18, 16, 11), "#FFFFFF" if (r, c) not in ((0, 0), (1, 8)) else cyan) for r in range(3) for c in range(10)))
    return f


def banshee():
    """A jellyfish that heard its own echo down there and has been screaming ever since."""
    f = Figure()
    blue, foam, deep, pink = "#4C8CC4", "#B5F4FF", "#23456E", "#8A2A6A"
    # Trailing stingers.
    for s, w, c in (("140,250 60,330 96,410 30,480", 15, dark(blue, .15)), ("330,270 420,320 400,410 476,470", 15, dark(blue, .15)), ("180,290 130,370 168,430 120,496", 15, foam), ("310,290 350,370 318,430 372,498", 15, foam),
                    ("230,310 214,390 250,430 226,500", 17, blue), ("280,310 292,370 268,420 292,494", 15, blue)):
        f.shape(ribbon(s, [w + 8, w, w - 2, 5]), c, shade=(3, 4), line=4.5)
    # Frilled skirt.
    f.shape("104,250! 130,300 156,276! 178,330 206,296! 230,350 256,302! 284,350 308,296! 336,328 358,274! 386,298 410,246! 330,200 180,200", foam, shade=(7, 10), inner="".join(L(s, 4, "#6FB6D8") for s in ("134,290 140,250", "180,316 184,262", "230,334 232,270", "284,334 282,270", "334,314 328,262", "382,288 376,250")))
    # Bell.
    f.shape("84,236 72,150 116,58 196,10 262,2 330,14 402,62 440,150 428,236! 398,258 372,238! 346,268 316,248! 286,276 256,252! 226,276 196,248! 166,268 140,238! 112,258", blue, shade=(14, 16),
            inner=L("120,190 124,110 176,54", 9, foam, .7) + "".join(S(oval(x, y, rx, ry), foam, .55) for x, y, rx, ry in ((214, 40, 22, 11), (290, 34, 16, 8), (346, 62, 14, 9), (388, 120, 9, 14), (408, 170, 7, 11))))
    # The scream.
    f.shape("256,130 300,144 314,196 304,262 280,316 256,330 232,316 208,262 198,196 212,144", pink, shade=NO, rim=NO, inner=S("214,262 256,238 298,262 288,310 256,330 224,310", "#F06AA8") + S("204,136! 308,136! 300,162 256,154 212,162", "#FFFFFF") + L("256,264 256,320", 4, "#B83A7A"))
    for w in pair("134,124! 164,92 206,104 212,130! 186,146 152,144"):
        f.shape(w, "#F4FEFF", shade=NO, rim=NO)
    f.shape(oval(184, 124, 8), INK, shade=NO, rim=NO, line=1)
    f.shape(oval(328, 124, 8), INK, shade=NO, rim=NO, line=1)
    for w in pair("120,112! 150,76 206,84! 164,96"):
        f.shape(w, deep, shade=NO, rim=NO, line=4)
    for w in pair("150,152 140,186 152,206 166,186"):
        f.shape(w, foam, shade=(3, 4), line=4)
    # Two arms clapped to its own cheeks.
    for right in (False, True):
        g = flip if right else (lambda s: s)
        f.shape(ribbon(g("112,262 88,300 98,340 136,350 168,326 188,270"), [28, 32, 32, 30, 27, 22]), blue, shade=(5, 6))
        f.shape(g("170,274 162,232 170,204 182,206 184,226! 190,196 202,194 204,222! 214,200 224,206 220,240 208,276 190,288"), foam, shade=(5, 5), line=4.5)
    return f


def crypt_sentinel():
    """A hermit crab that found the mausoleum empty and has guarded it ever since."""
    f = Figure()
    stone, crab, fire, moss = "#8C8AAE", "#E2703A", "#FFC24A", "#7FA85A"
    # Far legs.
    for s in ("310,380 410,360 470,470", "270,390 350,400 384,484"):
        f.shape(ribbon(s, [34, 30, 7]), dark(crab, .3), shade=(4, 6))
    # Mausoleum, worn at an angle.
    f.turn(9, 320, 220)
    f.shape("188,150! 462,150! 466,346! 186,346!", stone, shade=(16, 8), inner=L("416,160 416,346", 5, dark(stone, .5)) + "".join(L(s, 4, dark(stone, .45)) for s in ("420,200 462,200", "420,250 462,250", "440,200 440,250", "420,300 462,300", "430,250 430,300")))
    f.shape("250,346! 250,220 270,190 304,178 338,190 358,220 358,346!", "#7A2A1E", shade=NO, rim=NO, inner=S("262,346! 280,270 304,216 328,270 346,346!", "#F0852E") + S("280,346! 304,262 328,346!", fire))
    f.glow(304, 280, 110, "#FFA24A", .5)
    for x in (270, 292, 316, 338):
        f.ink(f"{x},196 {x},346", 7)
    f.ink("252,250 356,250", 7)
    for x in (202, 372):
        f.shape(box(x, 164, 36, 182), light(stone, .2), shade=(9, 0), inner=L(f"{x + 13},170 {x + 13},346", 4, dark(stone, .35)) + L(f"{x + 24},170 {x + 24},346", 4, dark(stone, .35)))
        f.shape(box(x - 8, 152, 52, 18), light(stone, .2), shade=(4, 5))
    f.shape("168,152! 170,126! 324,32! 480,126! 482,152!", light(stone, .1), shade=(8, 10), inner=S("222,130! 324,66! 428,130!", dark(stone, .35)))
    f.shape(oval(324, 106, 19), light(stone, .25), shade=(3, 4), line=4, inner=S(oval(317, 104, 5), INK) + S(oval(331, 104, 5), INK) + L("318,117 330,117", 4))
    f.shape("306,40! 310,16 324,4 338,16 342,40!", stone, shade=(4, 4))
    f.shape(oval(324, -4, 11), stone, shade=(3, 3), line=4)
    f.shape("420,96! 446,104 482,130 488,164! 470,156 462,180! 450,150 430,150", moss, shade=(4, 5), line=4)
    f.turn()
    f.shape("150,318 230,330 350,352 442,352 446,378 350,396 220,392 150,364", moss, shade=(5, 8), line=4.5)
    # Body peering out from under the step.
    f.shape("86,320 150,292 226,312 266,360 254,412 196,440 124,428 84,384", crab, shade=(11, 12), inner="".join(S(oval(x, y, r), light(crab, .35)) for x, y, r in ((214, 346, 8), (232, 372, 6), (206, 376, 5))))
    # Near legs.
    for s in ("230,404 300,396 330,492", "190,420 236,420 252,494"):
        f.shape(ribbon(s, [36, 32, 7]), crab, shade=(5, 7), inner="")
    # Eye stalks and face.
    f.shape(ribbon("128,316 116,256", [22, 18]), crab, shade=(4, 4))
    f.shape(ribbon("172,310 184,246", [22, 18]), crab, shade=(4, 4))
    for x, y in ((112, 240), (190, 230)):
        f.shape(oval(x, y, 25, 27), "#FFF6E0", shade=(4, 5), inner=S(oval(x - 8, y + 2, 11, 13), INK) + S(oval(x - 12, y - 4, 4), "#FFFFFF"))
    f.shape("80,222! 104,206 142,226! 140,238! 104,222 84,234!", dark(crab, .35), shade=NO, rim=NO, line=4)
    f.shape("162,224! 194,198 222,212! 220,224! 192,212 168,236!", dark(crab, .35), shade=NO, rim=NO, line=4)
    f.ink("116,366 142,356 174,366", 6)
    for s in ("124,378 118,396", "142,374 140,396", "160,376 164,396"):
        f.ink(s, 5)
    # Shield claw, raised.
    f.shape(ribbon("104,392 46,372 50,300", [36, 34, 32]), crab, shade=(5, 6))
    f.shape("20,300 -6,240 -2,176 34,128! 38,176 46,212! 62,170 82,152! 104,200 98,262 70,306", crab, shade=(10, 11), inner="".join(S(oval(x, y, r), light(crab, .35)) for x, y, r in ((24, 240, 8), (44, 262, 6), (72, 236, 7))))
    # Small claw on the ground.
    f.shape(ribbon("132,414 96,446", [32, 28]), crab, shade=(4, 5))
    f.shape("112,440 104,476 66,494 22,484! 56,470 44,466! 20,456 46,434 86,424", crab, shade=(6, 7))
    return f


def wraith_general():
    """There is nobody left in the uniform, and it still outranks you."""
    f = Figure()
    coat, green, gold, white, steel = "#5558A8", "#7CFFB8", "#F0C04A", "#EDEBFA", "#D5DEF2"
    f.turn(dy=56)
    # Coat tails torn into smoke.
    f.shape("196,300 130,340 60,344! 98,366 40,404! 98,404 50,464! 124,440 120,494! 186,446 214,490! 246,436 296,464! 306,400 344,392! 338,320", dark(coat, .3), shade=(9, 11),
            inner="".join(L(s, 6, green, .55) for s in ("190,350 120,390", "214,376 150,440", "250,370 230,440", "296,360 296,420")))
    f.shape("186,296 150,356 92,400! 158,402 136,452! 206,424 236,330", coat, shade=(8, 10), inner=L("196,316 164,384 120,396", 7, gold))
    f.shape("280,300 300,352 372,398! 340,406 366,446! 296,420 262,340", coat, shade=(8, 10), inner=L("290,310 312,368 356,398", 7, gold))
    # Rear arm: baton hand on the hip.
    f.shape("172,196 126,206 86,262 96,292 128,298 160,262 194,246", dark(coat, .18), shade=(8, 9))
    f.shape("92,264 128,262 188,302 178,332 156,336 98,298", dark(coat, .18), shade=(6, 8))
    f.shape("150,292! 176,288! 192,330! 164,342!", gold, shade=(4, 5), line=4.5)
    f.shape("172,300 200,298 216,312 208,334 182,340 170,326", white, shade=(4, 5), line=4.5, inner=L("190,308 208,312", 3.5) + L("188,320 208,322", 3.5))
    # Coat.
    f.shape("170,186 210,158 296,158 344,190 334,250 314,336! 186,336! 178,260", coat, shade=(12, 14), inner=S("212,150! 288,150! 270,250 266,336! 232,336! 228,250", white) + L("250,190 250,336", 4, "#9A98C8"))
    for w in ("210,162! 176,188 204,240 236,262! 240,200!", "290,162! 326,190 296,240 262,262! 260,200!"):
        f.shape(w, gold, shade=(4, 6), line=4.5)
    for y in (276, 298, 320):
        f.shape(oval(214, y, 6), gold, shade=NO, rim=NO, line=3.5)
        f.shape(oval(286, y, 6), gold, shade=NO, rim=NO, line=3.5)
    f.shape("184,330! 318,330! 322,356! 180,356!", "#C8405A", shade=(4, 5))
    f.shape("234,326! 268,326! 270,360! 232,360!", gold, shade=(3, 4), line=4.5)
    # Medals.
    for x, c in ((300, "#C8405A"), (318, "#4AB0E0")):
        f.shape(f"{x},224! {x + 13},224! {x + 11},246! {x + 2},246!", c, shade=NO, rim=NO, line=3)
        f.shape(oval(x + 6.5, 254, 9), gold, shade=(2, 3), rim=NO, line=3.5)
    # Cold fire where the head should be: loose tongues with nothing between them.
    f.glow(252, 80, 130, green, .5)
    for s, core in (("214,168! 176,146 164,106 178,70 160,34! 206,58 212,96 206,124 234,168!", "214,160! 188,134 184,104 192,72! 200,106 198,134 224,164!"),
                    ("290,168! 330,150 346,110 332,76 352,38! 304,58 296,100 304,126 270,168!", "290,160! 320,134 326,106 320,78! 308,110 310,134 280,164!"),
                    ("236,172! 212,130 232,96 222,58 244,16! 262,50 254,78 284,104 290,138 268,172!", "244,168! 230,134 246,106 242,74! 252,100 268,120 270,146 262,168!")):
        f.shape(s, green, shade=(6, 7), deep=.35, inner=S(core, "#F0FFF6"))
    f.shape("190,158! 252,184! 312,158! 322,190! 254,212! 182,190!", gold, shade=(4, 6), inner=L("196,174 252,196 310,174", 4, dark(gold, .45)))
    # Moustache and monocle, both holding position.
    f.shape("252,126! 280,110 312,126 350,102! 340,144 292,154 252,140! 212,154 164,144 154,102! 192,126 224,110", "#7A4FA8", shade=(3, 6), line=5)
    f.shape(oval(214, 76, 19, 21), "#14382E", shade=NO, rim=NO, line=4.5)
    f.flat(oval(217, 78, 8, 10), "#F0FFF6")
    f.ink("190,56! 236,64!", 7)
    f.ink("314,80 344,130 330,196", 4, gold)
    f.shape(oval(290, 74, 27), gold, shade=NO, rim=NO, line=5, inner=S(oval(290, 74, 19), "#2C4660") + S(oval(290, 77, 8, 10), "#F0FFF6") + S("276,64! 284,58! 281,70! 275,76!", "#D8FFF0"))
    # Flames that found the way round the brim.
    for s in ("176,40! 122,20 112,-22 78,-52! 134,-46 150,-14 158,-40! 190,-10 200,40!", "310,40! 356,8 348,-34 372,-70! 394,-30 384,-8 402,-26! 408,10 380,44!", "176,160! 142,146 132,122 108,118! 122,154 148,176 180,176!"):
        f.shape(s, green, shade=(4, 5), deep=.35, line=4.5)
    # Bicorne.
    f.turn(-9, 250, 30, 0, 2)
    f.shape("90,52! 130,42 160,-8 250,-40 340,-8 372,42 412,52! 384,72 320,58 250,50 180,58 118,72", coat, shade=(9, 11), inner=L("108,54 150,40 180,10 250,-14 322,10 352,40 394,54", 8, gold))
    f.shape(oval(250, 16, 20), "#C8405A", shade=(4, 5), inner=S(oval(250, 16, 10), gold))
    f.shape("244,-4! 222,-32 244,-52 272,-34 256,-4!", green, shade=(5, 6), deep=.35, inner=L("248,-46 250,-10", 4, "#2E9A6A"))
    f.turn(dy=56)
    # Sword arm.
    f.shape("488,-46! 500,-44! 484,90 440,178! 420,168! 466,80", steel, shade=(6, 2))
    f.shape("324,190 366,196 406,178 432,190 432,218 382,250 326,244", coat, shade=(8, 10))
    f.shape("394,170! 422,164! 440,206! 412,222!", gold, shade=(4, 5), line=4.5)
    f.shape(ribbon("404,152 440,176 470,184", [11, 11]), gold, shade=(2, 3), line=4.5)
    f.shape("420,176 442,162 462,172 464,196 444,212 424,204", white, shade=(4, 5), line=4.5, inner=L("438,170 448,190", 3.5) + L("428,180 440,202", 3.5))
    f.ink("462,178 474,200 446,216", 5, gold)
    for w in ("150,196! 172,166 212,164 220,186 204,206! 194,232! 186,210! 174,238! 168,212! 152,236!", "354,200! 332,168 292,164 286,186 302,206! 312,232! 320,210! 332,238! 338,212! 352,238!"):
        f.shape(w, gold, shade=(5, 7), line=4.5)
    return f


def storm_herald():
    """The eagle that arrives ten seconds before the thunder does."""
    f = Figure()
    blue, cloud, bolt, white, horn = "#3F74D6", "#C9D3EC", "#FFE45C", "#F2F5FF", "#F2A93A"
    # Far wing.
    f.shape("150,200 150,120 176,40! 210,-40! 226,-4! 268,-46! 272,-4! 316,-20! 304,24! 340,30! 300,120 230,220", dark(blue, .28), shade=(7, 9), inner="".join(L(s, 4, dark(blue, .7)) for s in ("226,-4 196,110", "272,-4 216,130", "304,24 230,150")))
    f.shape("132,190 112,160 126,132 116,106 136,86 128,56 148,38 144,6 166,-12 176,-44 204,-50 220,-28 208,-4 216,22 196,42 200,72 184,92 190,124 178,150 184,190", dark(cloud, .2), shade=(8, 9), inner="".join(L(s, 5, "#6A74A4") for s in ("150,60 166,54 176,66", "140,118 156,112 166,124")))
    # Tail made of lightning.
    f.glow(410, 400, 84, bolt, .35)
    for s in ("320,322! 420,340! 400,366! 500,384! 392,398! 406,376! 312,366!", "310,344! 384,388! 360,406! 456,462! 338,436! 354,414! 286,376!", "290,350! 334,414! 308,424! 368,498! 268,444! 288,430! 256,376!"):
        f.shape(s, bolt, shade=(5, 7), deep=.35)
    # Body.
    f.shape("84,212 126,186 186,210 262,250 332,306 344,352 300,382 226,378 156,340 108,290", blue, shade=(12, 15), inner="".join(L(s, 4, dark(blue, .55)) for s in ("190,300 204,316 222,306", "226,322 240,338 258,328", "262,340 276,356 294,344", "216,346 230,360 246,352")))
    # Legs and the bolt it is about to deliver.
    f.shape("186,340 226,346 232,386 206,404 178,384", dark(blue, .15), shade=(6, 7))
    f.shape("250,356 288,362 286,394 262,410 238,392", blue, shade=(6, 7))
    f.shape("84,420! 200,404! 188,426! 306,406! 398,436! 262,452! 274,432! 150,456! 158,438! 40,452!", bolt, shade=(4, 7), deep=.35)
    for x, y in ((206, 398), (262, 402)):
        for s in (f"{x - 8},{y - 6} {x - 34},{y + 14} {x - 30},{y + 44}! {x - 20},{y + 22} {x + 2},{y + 8}", f"{x - 6},{y - 4} {x - 10},{y + 22} {x + 2},{y + 50}! {x + 10},{y + 22} {x + 12},{y}", f"{x + 2},{y - 6} {x + 26},{y + 12} {x + 34},{y + 40}! {x + 18},{y + 24} {x - 2},{y + 8}"):
            f.shape(s, horn, shade=(3, 4), line=4.5)
    # Near wing: cloud in front, feathers behind.
    f.shape("186,250 236,140 330,44! 352,72! 420,30! 414,84! 476,76! 452,124! 504,136! 464,170! 502,200! 446,212! 470,248! 410,246! 418,282! 350,282 280,300 210,292", blue, shade=(12, 13),
            inner="".join(L(s, 5, dark(blue, .55)) for s in ("414,84 300,190", "452,124 316,214", "464,170 320,238", "446,212 310,258", "410,246 306,274")) + "".join(S(s, bolt) for s in ("420,30! 414,84! 396,66!", "476,76! 452,124! 440,96!", "504,136! 464,170! 460,146!", "502,200! 446,212! 460,190!", "470,248! 410,246! 440,228!")))
    f.shape("176,250 164,216 186,188 186,156 218,140 222,106 256,94 268,60 302,54 326,24 358,32 364,64 344,84 340,116 312,130 306,164 278,178 276,212 248,226 242,258 214,274 188,270", cloud, shade=(9, 12), inner="".join(L(s, 5, "#8C9AC4") for s in ("206,204 226,196 238,208", "246,148 266,142 276,154", "292,94 310,88 320,100")))
    # Ruff and head, beak wide.
    f.shape("66,188! 92,152 146,140 188,166 200,204! 182,200 188,232! 162,222 158,256! 134,234 118,262! 104,234 78,244! 82,216", white, shade=(8, 10))
    f.shape("52,166 66,124 108,104 156,116 176,150 164,192 124,212 78,204", white, shade=(9, 11))
    f.shape("150,122! 214,96! 184,126! 216,132! 172,150!", white, shade=(4, 6))
    f.shape("86,140! 50,130 14,146 2,190! 24,172 54,170 84,176!", horn, shade=(5, 7), inner=L("32,150 40,156", 4))
    f.shape("84,174! 54,172 32,180! 42,188 64,196 80,204!", "#C8324A", shade=NO, rim=NO, line=4)
    f.shape("88,190! 62,196 34,190! 38,216 70,224 96,206!", horn, shade=(4, 5))
    f.shape("90,142! 128,140! 122,162 104,166!", bolt, shade=NO, rim=NO, inner=S(oval(110, 152, 6), INK))
    f.shape("78,132! 136,124! 138,140! 86,146!", "#7C8CC0", shade=NO, rim=NO, line=4)
    return f


def treasury_haunter():
    """Died at coin 9,998. Lost count. Started again."""
    f = Figure()
    ghost, gold, wood, pale = "#6CC795", "#FFD24A", "#8A4A34", "#D9FFE6"
    # Open lid.
    f.shape("300,258! 296,160 330,100 400,84 462,112 490,180 484,276!", wood, shade=(12, 10), inner=S("326,262! 326,180 350,132 400,116 446,138 462,190 458,270!", "#4A2430"))
    f.shape(ribbon("306,262 304,168 336,110 400,92 456,118 484,184 478,276", [18] * 7), gold, shade=(4, 5), line=4.5)
    # Ghost pouring out of the hoard.
    f.shape("170,372 124,320 92,240 84,150 110,72 156,34 168,4 138,-26! 200,-28 236,-2 262,38 298,82 312,150 300,220 328,290 392,330 380,392! 200,400!", ghost, shade=(16, 14), inner=L("112,170 126,92 180,50", 9, pale, .7))
    for s, r in (("108,238 180,286 296,232", 8), ("116,266 196,334 312,266", 10)):
        f.shape(ribbon(s, [13, 13]), gold, shade=(3, 3), line=4)
    f.shape(oval(192, 302, 25), "#E2506A", shade=(6, 7), line=5, inner=S("178,296! 192,284! 206,296! 192,312!", "#FF9AAC"))
    # Face behind a jeweller's glass.
    f.shape("98,190 128,180 166,192 210,186 238,196 232,222 190,232 140,232 104,216", "#23503E", shade=NO, rim=NO, inner=S("150,182! 172,186! 170,212! 150,210!", "#FFFFFF") + S("174,186! 196,184! 194,210! 174,212!", "#FFFFFF"))
    f.shape("112,122! 140,98 168,120! 162,142 142,148 120,142", pale, shade=NO, rim=NO, inner=S(oval(146, 128, 8), INK))
    f.shape("104,112! 136,80 170,104! 168,118! 138,98 110,124!", dark(ghost, .5), shade=NO, rim=NO, line=4)
    f.shape(oval(226, 124, 47), gold, shade=(6, 7), inner=S(oval(226, 124, 37), pale) + S(oval(214, 130, 23), "#3E8A5E") + S(oval(212, 132, 14), INK) + S(oval(204, 120, 7), "#FFFFFF") + S("236,92! 252,98! 226,158! 212,154!", "#FFFFFF", .45))
    f.shape(ribbon("268,110 300,92 312,98", [16, 14]), gold, shade=(2, 3), line=4.5)
    f.shape("184,66! 234,50 272,72! 266,84! 232,66 190,80!", dark(ghost, .5), shade=NO, rim=NO, line=4)
    # Coins piled in the chest.
    f.shape("152,352 184,326 230,340 262,316 312,322 350,300 402,316 440,306 482,340 492,372! 144,372!", gold, shade=(8, 10), inner="".join(f'<path d="{oval(x, y, 17, 11)}" fill="#FFE88A" stroke="#A86A1E" stroke-width="4"/>' for x, y in ((190, 346), (226, 358), (268, 340), (304, 352), (342, 326), (374, 348), (410, 332), (448, 340), (460, 362), (334, 364))))
    # Hugging arm.
    f.shape("296,222 350,226 402,262 416,300 390,318 362,302 330,276 284,268", ghost, shade=(8, 9))
    f.shape("378,286 408,282 432,298 436,330 424,338 414,318! 414,346 400,350 394,322! 388,348 374,346 370,314", ghost, shade=(5, 6), line=4.5)
    f.shape(ribbon("396,326 414,322", [10, 10]), gold, shade=NO, rim=NO, line=3.5)
    # Chest.
    f.shape("144,366! 492,366! 480,488! 158,488!", wood, shade=(12, 12), inner="".join(L(s, 5, dark(wood, .5)) for s in ("150,404 490,404", "152,444 486,444")))
    for x in (166, 432):
        f.shape(f"{x},366! {x + 40},366! {x + 38},488! {x + 2},488!", gold, shade=(5, 0), line=4.5)
    f.shape("138,358! 498,358! 496,384! 140,384!", gold, shade=(4, 7))
    f.shape("290,364! 350,364! 348,414 320,432 292,414", gold, shade=(5, 7), inner=S(oval(320, 388, 8), INK) + S("316,390! 324,390! 327,410! 313,410!", INK))
    # Inspecting hand with the coin.
    f.shape("112,262 78,290 46,340 60,372 92,372 124,336 148,300", ghost, shade=(8, 9))
    f.shape("38,336 72,330 84,346 74,360 34,380 8,362 2,320 16,300", ghost, shade=(5, 7), inner="")
    f.shape(oval(32, 280, 34, 37), gold, shade=(6, 7), inner=f'<path d="{oval(32, 280, 23, 26)}" fill="none" stroke="#A86A1E" stroke-width="4"/>' + L("32,266 32,294", 6, "#A86A1E"))
    f.shape("6,336 0,304 10,286 24,290 24,316 34,320 40,296 54,292 60,306 52,334 34,350", ghost, shade=(4, 5), line=4.5)
    return f


def dawn_warden():
    """Night watch on the east wall. Four in the morning is his favourite part of the job."""
    f = Figure()
    orange, red, cream, plum, stone, steel = "#EE9A3A", "#D9384A", "#FFF0B8", "#8A3A78", "#8E88A8", "#CFD9EC"
    # Tail.
    for s, c in (("180,300 110,250 74,160 96,70 22,130 2,240 50,340 140,370", plum), ("190,310 130,280 94,200 108,124 40,190 34,280 84,350 160,374", red), ("196,330 146,310 110,250 114,190 66,250 78,320 120,362 180,380", orange)):
        f.shape(s, c, shade=(9, 10), inner=L("150,336 " + ("60,280 34,200 60,120" if c == plum else "84,300 66,240 84,180" if c == red else "112,310 92,270 98,232"), 5, light(c, .35)))
    # Halberd, held upright.
    f.shape(ribbon("430,470 430,60", [15, 15]), "#8A5238", shade=(4, 0))
    f.shape("424,70! 418,20 432,-34! 446,20 438,70!", steel, shade=(6, 2))
    f.shape("436,58! 486,38! 512,90 502,150! 476,128 436,122!", steel, shade=(7, 8), inner=L("494,62 496,124", 5, "#8C9ABF"))
    f.shape("426,76! 408,66 396,92! 410,104 426,106!", steel, shade=(4, 5))
    f.shape("420,122! 442,122! 442,146! 420,146!", orange, shade=(3, 3), line=4.5)
    f.shape("436,142! 484,166! 462,180! 474,212! 438,192!", red, shade=(4, 5), line=4.5)
    # Wall.
    f.shape("90,436! 466,436! 466,494! 90,494!", stone, shade=(8, 10), inner="".join(L(s, 5, dark(stone, .5)) for s in ("90,464 466,464", "160,436 160,464", "250,464 250,494", "330,436 330,464", "390,464 390,494")))
    # Legs.
    for x in (206, 268):
        f.shape(ribbon(f"{x},372 {x + 4},426", [22, 16]), "#F2C04A", shade=(4, 3), line=4.5)
        f.shape(f"{x - 6},418! {x + 14},418! {x + 46},436! {x + 40},444! {x + 14},436! {x + 6},446! {x - 2},436! {x - 24},446! {x - 28},438!", "#F2C04A", shade=(2, 4), line=4.5)
    # Body, chest out.
    f.shape("126,330 160,270 206,210 226,130 266,96 312,104 334,150 350,210 368,268 350,336 294,384 214,390 152,372", orange, shade=(14, 15))
    f.shape("160,372 186,400! 208,384 230,408! 250,386 280,402! 296,380 326,376 330,350 180,350", cream, shade=(5, 7), line=4.5)
    # Breastplate.
    f.shape("262,212 330,206 362,262 350,326 300,356 244,346 226,290", steel, shade=(10, 12), inner=L("296,216 310,280 292,350", 5, "#8C9ABF") + S(burst(312, 284, 28, 14, 8), "#F2B43A"))
    f.shape(ribbon("250,214 200,280 190,340", [15, 15]), "#8A5238", shade=(3, 4), line=4.5)
    # Hackle feathers.
    f.shape("234,110 316,120 348,190 372,220! 338,216 342,248! 308,226 296,256! 272,228 246,256! 240,224 204,240! 218,180", cream, shade=(7, 10), inner="".join(L(s, 4, "#C99A4A") for s in ("250,160 240,210", "278,160 274,214", "306,160 316,212")))
    # Head thrown back, mid-crow.
    f.turn(-26, 290, 110)
    f.shape("214,54! 200,14 226,8! 232,-26 262,-8! 284,-34 298,0! 326,-12 326,30 310,64", red, shade=(6, 7))
    f.shape("222,110 220,64 256,36 304,44 324,82 312,122 270,140 234,134", cream, shade=(8, 10))
    f.shape("312,64! 350,56 386,74! 352,86 316,92!", "#F2C04A", shade=(3, 5))
    f.shape("310,92! 330,96 328,108 310,112!", "#8A1F2E", shade=NO, rim=NO, line=4)
    f.shape("310,106! 340,108 362,124! 332,132 304,124!", "#F2C04A", shade=(3, 4))
    f.shape("290,124 314,122 322,154 306,172 288,154", red, shade=(4, 6), line=4.5)
    f.ink("266,84 280,74 296,84", 7)
    f.ink("262,66 284,58", 6)
    f.turn()
    # Wing on the shaft, feathers hanging.
    wing = mix(orange, red, .35)
    f.shape("186,262 214,232 248,240 270,286 330,300 398,274 432,262! 456,276 450,296 424,306! 440,316 420,328! 372,336 340,344! 336,362! 306,356 288,350! 280,378! 254,366 238,352! 226,376! 204,352 184,310", wing, shade=(8, 10),
            inner=L("232,268 262,312 330,322 404,298", 5, dark(orange, .5)) + L("212,284 236,326 262,344", 5, dark(orange, .5)) + L("422,284 446,286", 4))
    return f


def threshold_keeper():
    """A door that has heard every excuse and would first like you to wipe your feet."""
    f = Figure()
    door, frame, brass, pink = "#7E58B0", "#B9A8D8", "#F0BC4A", "#FFB8F0"
    # Doormat and boots.
    f.shape("76,470! 124,440! 388,440! 436,470! 430,494! 82,494!", "#C98A4A", shade=(6, 10), inner="".join(L(f"{x},486 {x},496", 4, "#7A4A2A") for x in range(92, 430, 14)) + L("120,464 392,464", 5, "#7A4A2A"))
    # Frame.
    f.shape("124,450! 116,180 150,70 256,10 362,70 396,180 388,450!", frame, shade=(14, 12), inner="".join(L(s, 5, dark(frame, .4)) for s in ("116,230 160,230", "116,320 160,320", "354,230 398,230", "354,320 398,320", "134,104 178,134", "378,104 334,134", "194,36 214,82", "318,36 298,82")))
    f.shape("228,4! 284,4! 278,74! 234,74!", light(frame, .3), shade=(6, 7), inner=L("250,24 258,20 258,56", 6, "#6A4A8A"))
    f.shape("158,450! 154,190 182,110 256,68 330,110 358,190 354,450!", pink, shade=NO, rim=NO, inner=S("330,100 360,190 356,450! 330,450!", "#FFF4FF"))
    # Door leaf, a hand's width open.
    f.shape("158,450! 154,190 182,110 256,68 312,94 330,130! 336,470! 158,456!", door, shade=(12, 14), inner="".join(L(s, 5, dark(door, .5)) for s in ("200,90 200,460", "248,66 248,460", "294,80 296,470")))
    f.glow(346, 280, 80, pink, .4)
    for y in (150, 400):
        f.shape(f"154,{y}! 262,{y + 3} 282,{y + 14} 262,{y + 25} 154,{y + 26}!", brass, shade=(4, 6), line=4.5, inner=S(oval(172, y + 13, 4), INK) + S(oval(216, y + 14, 4), INK))
    # Shuttered windows for eyes.
    for x, s in ((178, 1), (258, -1)):
        f.shape(f"{x},236! {x + 1},206 {x + 28},190 {x + 55},206 {x + 56},236!", "#2E1A4A", shade=NO, rim=NO, inner=S(oval(x + 32, 226, 17), "#FFF4FF") + S(oval(x + 35, 230, 8), INK) + S(f"{x - 4},186! {x + 60},186! {x + 60},{210 + s * -6}! {x - 4},{210 + s * 6}!", light(door, .25)) + L(f"{x - 4},{210 + s * 6} {x + 60},{210 + s * -6}", 6))
        f.shape(box(x - 5, 234, 66, 12), brass, shade=(3, 4), line=4.5)
    # Knocker nose and letterbox mouth.
    f.shape(oval(246, 268, 19), brass, shade=(5, 6))
    f.put(f'<path d="{oval(246, 300, 27, 31)}" fill="none" stroke="{INK}" stroke-width="20"/><path d="{oval(246, 300, 27, 31)}" fill="none" stroke="{brass}" stroke-width="10"/>')
    f.shape(oval(246, 270, 11), light(brass, .3), shade=(3, 4), line=4)
    f.shape("188,344! 306,350! 304,384! 190,378!", brass, shade=(4, 6), inner=S("200,354! 296,359! 295,372! 201,367!", INK))
    f.turn(6, 260, 370)
    f.shape("214,362! 282,362! 282,410! 214,410!", "#FFF6E4", shade=(3, 4), line=4.5, inner=L("214,362 248,388 282,362", 4, "#B9A08A") + S(oval(248, 392, 7), "#D9384A"))
    f.turn()
    # Stop hand.
    f.shape(ribbon("130,300 70,318 52,250", [36, 34, 30]), frame, shade=(6, 8))
    f.shape("28,248! 82,240! 84,262! 34,270!", brass, shade=(3, 4), line=4.5)
    f.shape("30,246 18,206 12,162 22,154 32,164 36,190! 34,142 46,134 56,144 56,188! 62,146 74,142 82,152 78,196! 92,176 104,180 102,196 84,232 80,244", light(frame, .35), shade=(6, 7), inner=L("40,212 64,206", 4, dark(frame, .4)))
    # Key hand.
    f.shape(ribbon("384,290 448,300 452,356", [36, 34, 30]), frame, shade=(6, 8))
    f.put(f'<path d="{oval(454, 424, 24)}" fill="none" stroke="{INK}" stroke-width="17"/><path d="{oval(454, 424, 24)}" fill="none" stroke="{brass}" stroke-width="8"/>')
    for a, c in ((26, brass), (-4, "#D5DEEE"), (-30, "#E87AC0")):
        f.turn(a, 454, 440)
        f.shape("448,444! 460,444! 460,480! 472,480! 472,490! 460,490! 460,496! 474,496! 474,508! 448,508!", c, shade=(3, 3), line=4)
        f.shape(oval(454, 446, 11), c, shade=(3, 3), line=4, inner=S(oval(454, 446, 4), INK))
    f.turn()
    f.shape("432,348! 474,346! 476,366! 432,368!", brass, shade=(3, 4), line=4.5)
    f.shape("430,364 476,362 486,384 478,410 450,416 428,402", light(frame, .35), shade=(5, 6), inner="".join(L(f"{x},384 {x},406", 4) for x in (446, 460, 472)))
    return f


def shepherd_of_sleep():
    """Counts people."""
    f = Figure()
    wool, face, cap, lilac, moon = "#E4E0F6", "#6C6CB4", "#5A56B0", "#B4B0E0", "#FFE9A0"
    # Shepherd's crook, standing in the grass beside it.
    for w, c in ((25, INK), (15, "#B87A48")):
        f.back.append(f'<path d="{f.d("478,488 478,300 478,130 478,84 466,46 434,24 402,38 392,72 412,98", False)}" fill="none" stroke-width="38" stroke-linecap="round"/>')
        f.ink("478,488 478,300 478,130 478,84 466,46 434,24 402,38 392,72 412,98", w, c)
    f.ink("474,480 474,300 474,130 474,88 462,50 434,30 406,42", 4, "#E2AE78")
    for y in (112, 124, 136):
        f.ink(f"469,{y} 487,{y - 4}", 6, cap)
    # Legs.
    for x, c in ((214, dark(face, .3)), (386, dark(face, .3)), (182, face), (344, face)):
        f.shape(f"{x},380! {x + 40},380! {x + 36},440 {x + 40},488! {x - 2},488! {x + 4},440", c, shade=(7, 4), inner=S(f"{x - 4},466! {x + 44},466! {x + 44},492! {x - 4},492!", dark(face, .6)) + L(f"{x + 20},468 {x + 20},488", 4))
    # Fleece.
    f.shape("150,230 152,188 190,176 206,144 250,150 280,124 316,146 356,136 380,168 422,176 426,214 460,238 448,276 470,310 444,342 446,382 404,390 380,420 340,404 304,428 268,406 228,424 200,396 160,392 158,350 128,326 142,286 124,256", wool, shade=(16, 18),
            inner="".join(L(s, 6, "#A8A2D4") for s in ("250,210 270,196 290,210 286,230", "336,206 358,196 376,212 368,232", "226,286 248,274 266,290 260,310", "308,290 330,276 352,292 346,314", "392,286 412,276 428,292", "262,352 284,340 302,356 296,372", "350,350 372,340 390,356")))
    f.shape("444,250 462,232 488,230 504,246 502,270 482,282 456,276", wool, shade=(5, 6), inner=L("470,248 484,246 490,258", 4.5, "#A8A2D4"))
    # A lamb already counted.
    f.shape("250,150 246,118 276,104 300,88 328,98 352,92 372,116 366,146 330,162 284,164", light(wool, .4), shade=(6, 8), inner=L("310,118 326,112 338,124", 4.5, "#A8A2D4"))
    f.shape("240,146 228,120 246,104 270,110 282,136 270,158 250,160", lilac, shade=(5, 6), inner=L("240,134 248,140 256,134", 4) + L("246,150 254,150", 3.5))
    f.shape("262,112 284,108 296,122 280,130", lilac, shade=(3, 4), line=4)
    # Head, nodding.
    f.turn(-10, 120, 260)
    f.shape("150,236 192,226 220,248 206,274 168,270", face, shade=(5, 7), inner=S("166,244 190,240 204,252 190,262", "#E8A8C8"))
    f.shape("56,238 76,206 126,196 166,218 172,266 148,318 112,350 72,346 48,314 48,272", face, shade=(10, 13), inner=S("48,316 80,330 124,332 112,356 60,352", lilac))
    f.ink("60,270 72,280 86,272", 6)
    f.ink("110,268 126,280 144,268", 6)
    f.ink("114,280 110,290", 4)
    f.ink("134,280 138,290", 4)
    f.ink("66,322 74,328 78,340 90,334", 5)
    f.ink("84,322 90,320", 5)
    # Nightcap.
    f.shape("48,226! 66,150 128,104 196,96 236,130 246,190 238,220! 214,196 206,160 184,150 178,186 170,222!", cap, shade=(10, 11), inner="".join(S(burst(x, y, 9, 4, 5), moon) for x, y in ((98, 172), (134, 134), (142, 186), (184, 122), (226, 166))))
    f.shape("38,226 48,206 110,190 170,204 184,224 172,244 110,228 52,248", wool, shade=(5, 7))
    f.shape(oval(240, 230, 19), wool, shade=(5, 6))
    f.turn()
    # Snore bubble.
    f.shape(oval(38, 370, 30, 31), "#A8D4FF", shade=(5, 6), deep=.25, inner=S(oval(28, 358, 7, 9), "#FFFFFF"))
    return f


def sunrise_herald():
    """The sun has not quite got up yet, but it can already play the trumpet."""
    f = Figure()
    sun, gold, brass, coat, cream, sky = "#F2743A", "#FFCB52", "#FFD98A", "#C23A6A", "#FFF0D0", "#4A5FC0"
    # Rays over the horizon of the collar.
    for n, far, near, col in ((8, 200, 138, gold), (9, 160, 122, sun)):
        rays = [(196 - r * math.cos(math.pi * i / (2 * n)), 210 - r * math.sin(math.pi * i / (2 * n)), True) for i in range(2 * n + 1) for r in [far if i % 2 else near]]
        f.shape(rays, col, shade=(6, 8))
    # Back arm on the hip.
    f.shape("132,270 84,286 56,336 70,362 98,360 122,330 150,320", dark(coat, .2), shade=(7, 8))
    f.shape("64,336 96,334 150,364 144,392 122,394 68,362", dark(coat, .2), shade=(5, 7))
    # Legs, mid-march.
    f.shape(ribbon("176,396 142,436 96,452", [44, 34, 28]), sky, shade=(6, 7))
    f.shape("112,428! 96,474! 74,498 48,494 54,474 74,440!", "#7A3A2A", shade=(5, 5))
    f.shape(ribbon("226,396 280,420 274,462", [46, 38, 30]), sky, shade=(6, 7))
    f.shape("252,450! 294,448! 300,470 330,482 332,496! 252,496!", "#7A3A2A", shade=(5, 6))
    # Tabard.
    f.shape("134,264 258,264 280,330 276,412! 250,398! 232,420! 210,400! 188,422! 166,400! 138,412! 120,330", coat, shade=(11, 13), inner=L("120,340 280,340", 10, gold) + S("154,412! 154,390 200,350 246,390 246,420!", gold) + S("172,420! 200,372 228,420!", cream))
    # Head: half a sun.
    f.shape("72,252! 66,180 104,102 196,68 288,102 326,180 320,252!", gold, shade=(14, 14), inner=S("66,252! 76,226 160,214 240,226 326,214 326,260!", sun, .55))
    for x in (120, 268):
        f.flat(oval(x, 212, 30, 24), "#F2603A", .75)
    f.shape("270,186 306,176 336,196 334,232 300,244 268,226", mix(gold, sun, .35), shade=(5, 6))
    f.ink("146,166 170,150 196,168", 8)
    f.ink("240,166 262,150 286,162", 8)
    f.shape("140,128! 184,110 200,120! 184,128 148,142!", sun, shade=NO, rim=NO, line=4)
    f.shape("236,118! 260,106 292,122! 286,134! 258,120 240,130!", sun, shade=NO, rim=NO, line=4)
    f.shape("208,170 232,168 242,192 226,204 206,196", mix(gold, sun, .25), shade=(4, 5), line=4.5)
    # Cloud ruff.
    f.shape("36,262 44,236 74,240 96,222 126,242 160,232 186,250 216,234 246,248 276,232 304,248 334,242 354,264 338,288 304,286 282,304 246,290 214,308 180,292 146,306 116,290 80,300 60,282", cream, shade=(7, 10), inner="".join(L(s, 5, "#E0A88A") for s in ("108,262 124,254 138,264", "196,270 214,262 230,272", "282,262 298,256 310,266")))
    # Trumpet and banner.
    f.shape("330,234! 424,210! 424,330! 402,312! 380,338! 358,318! 336,344!", sky, shade=(7, 9), inner=L("336,248 424,226", 6, gold) + S("358,318! 354,276 380,254 408,268 402,312!", gold) + S("368,300! 380,272 394,298!", cream))
    f.shape("268,228! 440,184! 470,150 490,124! 512,224! 480,210 444,204! 272,242!", brass, shade=(4, 9), inner=L("286,234 446,194", 4, "#C98A2A"))
    f.shape(oval(500, 174, 14, 50), "#B8702A", shade=NO, rim=NO)
    f.shape(oval(268, 236, 10, 14), brass, shade=(3, 4), line=4.5)
    # Front arm.
    f.shape("252,286 300,292 352,262 378,262 376,290 316,334 258,332", coat, shade=(8, 9))
    f.shape("344,254! 366,246! 384,280! 360,294!", gold, shade=(3, 4), line=4.5)
    f.shape("360,250 358,226 372,206 390,200 408,206 412,226 400,250 380,268", cream, shade=(5, 6), inner="".join(L(s, 4) for s in ("378,212 384,226", "390,208 396,224", "402,210 406,222")))
    return f


def the_absolver():
    """One toll, and every chain in the room lets go."""
    f = Figure()
    ivory, gold, steel, warm = "#EDE8F8", "#F2BE4E", "#8C93B4", "#FFE9A0"

    def link(x, y, a, r=(15, 23), arc=None):
        f.turn(a, x, y)
        d = arc or oval(x, y, *r)
        f.back.append(f'<path d="{d}" {f.tf} fill="none" stroke-width="28"/>')
        for w, c in ((20, INK), (10, steel)):
            f.put(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
        f.turn()

    # Snapped chain, held high.
    for x, y, a in ((96, 48, 80), (136, 40, 96), (174, 54, 122), (420, 48, 100), (380, 38, 84), (342, 52, 58)):
        link(x, y, a)
    link(212, 76, 150, arc="M198 62A15 22 0 1 0 224 66")
    link(300, 80, 30, arc="M288 66A15 22 0 1 0 314 70")
    # Links already on the way down.
    link(66, 420, 40)
    link(448, 402, -35)
    link(30, 346, -20, arc="M16 332A15 22 0 1 0 42 336")
    # Arms from the yoke.
    for right in (False, True):
        g = flip if right else (lambda s: s)
        f.shape(g("190,160 140,196 84,190 52,150 56,96 92,92 96,138 118,152 150,130 176,120"), ivory, shade=(9, 11), inner=L(g("84,190 104,150"), 5, "#A8A2C8"))
        f.shape(g("44,98! 98,92! 102,122! 50,130!"), gold, shade=(4, 5), line=4.5)
        f.shape(g("46,96 38,66 52,42 80,36 104,46 108,74 98,96"), ivory, shade=(5, 7), inner="".join(L(g(s), 4) for s in ("60,40 62,66", "78,36 78,64", "94,42 94,66")))
    # The bell, mid-swing.
    f.turn(7, 256, 130)
    f.shape(ribbon("256,390 256,452", [18, 22]), steel, shade=(5, 0))
    f.shape(oval(256, 462, 33, 31), gold, shade=(8, 9))
    f.shape("88,400 256,376 424,400 410,432 256,450 102,432", dark(gold, .6), shade=NO, rim=NO)
    f.shape("192,132 256,112 320,132 346,170 356,260 380,346 432,402! 420,424! 340,412 256,408 172,412 92,424! 80,402! 132,346 156,260 166,170", ivory, shade=(18, 14),
            inner=S("40,380! 160,356 256,350 352,356 472,380! 472,450! 40,450!", gold) + L("92,376 256,352 420,376", 5, dark(gold, .5)) + S("150,176 256,150 362,176 360,200 256,174 152,200", gold) + "".join(L(f"{x},{y} {x + 10},{y + 14} {x + 22},{y}", 5, dark(gold, .45)) for x, y in ((130, 392), (178, 384), (228, 380), (278, 380), (326, 384), (372, 392))))
    # A calm face cast in the bronze.
    for w in pair("180,240! 206,218 238,232! 208,230 184,250!"):
        f.shape(w, gold, shade=NO, rim=NO, line=4)
    f.ink("186,262 208,276 234,264", 8)
    f.ink("278,264 304,276 326,262", 8)
    f.shape("250,236! 262,236! 268,282 276,298 256,306 236,298 244,282", ivory, shade=(5, 4), line=4.5)
    f.ink("226,324 256,336 286,324", 7)
    f.ink("244,346 268,346", 4, "#A8A2C8")
    # Yoke.
    f.shape("216,130! 220,84 256,66 292,84 296,130!", gold, shade=(7, 8), inner=S(oval(256, 102, 13), INK))
    f.shape("150,116! 176,104! 336,104! 362,116! 362,142! 336,150! 176,150! 150,142!", "#9A5A3E", shade=(7, 9), inner=L("160,128 352,128", 4, "#5E3226"))
    for x in (188, 310):
        f.shape(box(x, 98, 16, 58), gold, shade=(4, 5), line=4.5)
    f.turn()
    return f


def warden_of_seasons():
    """Paints every autumn leaf by hand and is, once again, behind schedule."""
    f = Figure()
    bark, green, orange, rust, moss, tin = "#8E6546", "#7FAE4A", "#F28A34", "#D9502E", "#B9C46A", "#B9C7DB"
    # Crown: finished on the left, still green on the right.
    f.shape("226,190 140,214 88,196 38,186 30,136 58,98 66,52 116,40 146,-4 206,4 250,-26 306,-10 352,-20 388,18 440,28 452,76 490,108 476,156 440,180 400,208 340,196 290,210", green, shade=(16, 18),
            inner=S("0,240! 0,-40! 240,-40! 252,8 226,34 264,62 232,92 270,124 236,150 262,180 220,240!", orange) + "".join(S(s, rust) for s in ("70,128 92,112 112,130 92,146", "120,70 142,54 160,74 140,90", "180,130 202,114 218,134 198,148", "176,34 196,22 210,40 192,52", "118,170 138,158 152,176 134,188"))
            + "".join(S(s, dark(green, .3)) for s in ("310,44 332,30 348,50 328,64", "380,84 402,70 418,90 398,104", "318,120 340,106 354,128 334,140", "400,140 420,128 434,146 416,158")) + "".join(L(s, 5, dark(green, .45)) for s in ("352,8 372,22 376,42", "440,66 450,86 442,106")) + "".join(L(s, 5, rust) for s in ("66,92 56,116 64,140", "128,28 116,48 122,64")))
    for x, h in ((244, 34), (262, 22)):
        f.shape(f"{x - 8},176 {x - 7},{176 + h} {x},{188 + h} {x + 7},{176 + h} {x + 8},176", orange, shade=(2, 3), rim=NO, line=4)
    # Branches into the crown.
    f.shape("212,236! 196,196 152,160! 168,154! 214,180 236,204 250,150! 266,150! 268,200 308,172 344,150! 356,160! 318,192 300,236!", bark, shade=(6, 8))
    # Far arm with the paint pot.
    f.shape("296,266 352,268 396,302 414,340 394,352 372,322 340,304 296,308", dark(bark, .2), shade=(6, 8))
    f.ink("362,382 384,346 428,346 450,382", 13)
    f.ink("362,382 384,346 428,346 450,382", 5, tin)
    f.shape("356,378! 456,378! 446,458! 366,458!", tin, shade=(10, 8), inner=S("350,372! 462,372! 462,392 446,398 440,424 428,424 424,398 400,396 394,412 384,412 380,396 350,392!", orange))
    f.shape("356,378 406,366 456,378 406,390", orange, shade=NO, rim=(2, 3), line=4.5)
    f.shape("384,342 398,330 420,334 428,350 416,358 392,358", dark(bark, .2), shade=(3, 4), line=4.5, inner=L("402,336 402,356", 3.5) + L("414,338 414,356", 3.5))
    # Trunk walking on its roots.
    f.shape("208,214 256,206 304,216 316,280 312,350 330,404 384,440 412,488! 360,474 338,490! 316,452 290,438 280,490! 252,462 236,490! 216,448 192,452 168,492! 150,464 104,486! 130,434 176,398 190,340 188,270", bark, shade=(16, 13),
            inner="".join(L(s, 5, dark(bark, .5)) for s in ("290,232 300,290 292,360 316,420", "268,390 262,440", "214,392 196,430 160,456", "300,330 306,350")) + S("270,400 288,392 296,412 280,424", dark(bark, .55)))
    f.shape("300,424 334,414 372,434 340,440 330,452", moss, shade=(3, 4), line=4)
    # Face: squinting at the last brush stroke.
    f.shape(oval(214, 282, 19, 17), "#FFF6DC", shade=NO, rim=NO, inner=S(oval(208, 276, 9), INK) + S("190,284! 240,292! 240,304! 190,304!", dark(bark, .15)))
    f.shape(oval(266, 280, 18, 16), "#FFF6DC", shade=NO, rim=NO, inner=S(oval(260, 274, 9), INK) + S("240,290! 290,284! 290,304! 240,304!", dark(bark, .15)))
    f.shape("184,266! 190,246 214,240 236,258! 214,258", moss, shade=(3, 4), line=4.5)
    f.shape("246,254! 264,234 290,238 300,258! 276,254", moss, shade=(3, 4), line=4.5)
    f.shape("246,280! 230,298 190,304 154,290! 160,312 206,326 250,316 262,298!", light(bark, .2), shade=(4, 6))
    f.shape("158,294! 138,272 148,254! 166,274!", green, shade=(3, 4), line=4)
    f.shape("236,334 268,318 304,336 298,376 286,364 276,398 262,374 246,408 236,378 218,392 216,356", moss, shade=(6, 8), inner=L("240,350 264,344 284,352", 5, INK))
    # Near arm and the long brush.
    f.turn(8, 90, 240)
    f.shape(ribbon("86,372 88,170", [13, 15]), "#E8C98A", shade=(4, 0))
    f.shape(box(74, 136, 28, 38), tin, shade=(6, 0), line=4.5)
    f.shape("74,138! 66,104 80,74 82,48! 104,78 110,106 102,138!", orange, shade=(6, 7), inner=S("70,138! 72,118 84,126 94,116 106,138!", "#F6E2BE"))
    f.turn()
    f.shape("212,376 160,382 104,358 72,306 78,272 108,276 122,310 152,334 206,332", bark, shade=(8, 9), inner=L("134,370 146,336", 4, dark(bark, .5)))
    f.shape("66,286 62,262 78,248 104,250 116,268 106,290 84,298", bark, shade=(4, 5), line=4.5, inner=L("68,262 104,264", 3.5) + L("68,274 102,277", 3.5))
    # First leaves down.
    f.shape("36,404! 58,384 86,392 92,410! 68,420", orange, shade=(3, 4), line=4.5, inner=L("44,404 84,406", 3.5, rust))
    return f


def windup_top():
    """Hasn't stood still long enough to find out what the room looks like."""
    f = Figure()
    red, gold, cream, steel, skin = "#DA3A52", "#FFD25A", "#FFF1D0", "#B8C6DA", "#FFE3B0"
    # Spin trail on the floor.
    for s, w in (("120,470 200,496 330,494 420,464", 9), ("170,452 230,468 300,466 346,452", 7)):
        f.ink(s, w + 9)
        f.ink(s, w, "#7C86C8")
    f.turn(15, 256, 470)
    # Arms thrown out by the spin.
    f.shape(ribbon("96,250 44,232 4,260", [22, 18, 17]), steel, shade=(4, 5))
    f.shape(ribbon("406,250 422,228 436,196", [22, 18, 17]), steel, shade=(4, 5))
    f.shape("6,240 20,262 14,286 -8,300 -34,292 -40,268! -30,270 -34,250 -20,240 -14,250", cream, shade=(4, 5), line=4.5, inner=L("-26,272 -14,268", 3.5) + L("-20,284 -10,276", 3.5))
    f.turn(15, 256, 470, -66, 0)
    f.shape("484,184 482,160 498,140 510,112! 520,136 536,128 546,150 534,178 508,196", cream, shade=(4, 5), line=4.5, inner=L("516,146 510,158", 3.5) + L("532,152 520,164", 3.5))
    f.turn(15, 256, 470)
    # Point.
    f.shape("214,392! 298,392! 270,446 256,478! 242,446", steel, shade=(10, 4), inner=L("224,412 288,412", 5, "#7A8AAA"))
    # Body in painted bands.
    f.shape("256,96 340,106 412,158 440,226 420,286 352,350 298,398! 214,398! 160,350 92,286 72,226 100,158 172,106", red, shade=(20, 14),
            inner=S("60,176 160,150 352,150 452,176 460,206 352,186 160,186 52,206", gold) + S("50,262 140,300 256,314 372,300 462,262 430,320 340,340 256,346 172,340 82,320", gold) + S("150,344 256,366 362,344 340,376 256,386 172,376", cream)
            + "".join(S(burst(x, y, 12, 5, 5), cream) for x, y in ((150, 134), (206, 122), (306, 122), (362, 134))))
    # Face panel.
    f.shape("162,206 208,190 304,190 350,206 356,248 330,284 256,298 182,284 156,248", skin, shade=(7, 8))
    for x, sgn in ((212, 1), (302, -1)):
        f.shape(oval(x, 226, 31), "#FFFFFF", shade=NO, rim=NO)
        f.ink(" ".join(f"{x + sgn * r * math.cos(r * .52):.1f},{226 + r * math.sin(r * .52):.1f}" for r in [q * .9 for q in range(1, 28)]), 5, "#5A3AA8")
    f.ink("176,190 200,178 226,186", 7)
    f.ink("288,182 316,174 338,190", 7)
    f.shape("216,266 236,260 256,268 276,260 300,266 288,284 256,290 228,284", "#7A1F3A", shade=NO, rim=NO, line=4.5)
    f.shape("262,274 288,270 296,300 282,314 264,302", "#FF8AA0", shade=(3, 4), line=4.5, inner=L("276,280 280,300", 3.5, "#C84A6A"))
    # Stem and winding key.
    f.shape("212,108! 222,78! 290,78! 300,108! 256,116", gold, shade=(7, 7))
    f.shape(box(244, 34, 24, 48), steel, shade=(8, 0))
    f.shape("256,40 232,46 206,34 192,8 206,-20 232,-26 250,-8 262,-8 280,-26 306,-20 320,8 306,34 280,46", steel, shade=(8, 8), inner=S(oval(222, 6, 13), INK) + S(oval(290, 6, 13), INK))
    f.turn()
    for s in ("30,108 48,72 82,46", "8,170 10,142 18,120", "476,330 462,366 436,392"):
        f.ink(s, 14)
        f.ink(s, 6, gold)
    return f


def blossom_dryad():
    """Shoots seeds, not arrows. By May you will see where she missed."""
    f = Figure()
    leaf, pink, bark, skin, petal = "#6FBE72", "#FF9AC8", "#96683E", "#B9DD8E", "#FFD0E6"

    def bloom(x, y, r, col=pink):
        f.shape(" ".join(f"{x + q * math.cos(math.radians(a - 90)):.1f},{y + q * math.sin(math.radians(a - 90)):.1f}" for i in range(5) for a, q in ((72 * i - 36, r * .5), (72 * i - 18, r * .98), (72 * i, r * .86), (72 * i + 18, r * .98))), col, shade=(3, 4), rim=(2, 3), line=4,
                inner=S(oval(x, y, r * .26), "#FFE08A") + "".join(L(f"{x + r * .3 * math.sin(math.radians(a)):.1f},{y - r * .3 * math.cos(math.radians(a)):.1f} {x + r * .55 * math.sin(math.radians(a)):.1f},{y - r * .55 * math.cos(math.radians(a)):.1f}", 3, "#D9508A") for a in range(0, 360, 72)))

    # Bow: one living branch.
    f.shape(ribbon("322,16 384,56 420,130 424,220 414,310 372,382 306,414", [9, 15, 19, 22, 19, 15, 9]), bark, shade=(5, 4), inner="")
    f.shape("404,96! 430,72 458,80! 442,104 416,112!", leaf, shade=(4, 5), line=4.5)
    f.shape("404,330! 436,336 448,364! 418,362 398,348!", leaf, shade=(4, 5), line=4.5)
    # Trunk below the waist, roots gripping the ground.
    f.shape("172,304 236,300 246,350 238,396 262,440 320,462 344,490! 288,486 262,494! 232,466 212,494! 188,464 150,492! 138,474 84,490! 112,456 156,432 170,384 158,340", bark, shade=(12, 12), inner="".join(L(s, 5, dark(bark, .5)) for s in ("216,340 206,400 232,452", "188,380 184,430 152,466")))
    # Hair behind.
    f.shape("200,42 150,20 104,36 90,76 50,92 42,140 66,170 48,210 72,250 112,250 128,284 162,268 176,224 204,190", pink, shade=(12, 14), inner="".join(L(s, 5, "#D9609A") for s in ("96,108 116,100 130,114", "84,170 104,162 118,178", "110,220 126,212 140,222", "130,64 150,58 162,72")))
    # String and seed arrow.
    f.ink("322,16 176,196 306,414", 5, "#FFF4DC")
    # Bow arm.
    f.shape("214,196 300,186 396,192 402,214 300,222 218,238", skin, shade=(5, 9))
    f.shape("346,186! 384,186! 384,218! 346,222!", leaf, shade=(4, 5), line=4.5)
    # Dress of petals and leaves.
    f.shape("160,190 210,182 236,206 234,262 246,312 164,312 166,254 150,220", leaf, shade=(9, 11), inner=L("200,200 206,300", 4, dark(leaf, .5)) + L("176,236 204,250 228,234", 4, dark(leaf, .5)))
    for s in ("170,296! 124,320 110,372! 152,366 188,322!", "238,296! 276,316 290,360! 248,356 220,320!", "184,294! 156,346 164,398! 200,372 214,316!", "206,294! 200,352 226,396! 252,356 240,304!"):
        f.shape(s, petal, shade=(6, 8), inner=L(" ".join((s.split()[0], s.split()[2])), 4, "#F28ABF"))
    f.shape("152,292 204,304 250,290 250,310 204,324 154,312", bark, shade=(3, 5), line=4.5)
    # Head in profile.
    f.shape(ribbon("196,206 204,160", [30, 28]), skin, shade=(5, 5))
    f.shape("162,70 208,52 248,66 262,102 278,126! 262,134 264,150 254,168 222,176 184,162 164,124", skin, shade=(8, 10))
    f.shape("184,122! 154,102 118,104! 134,128 176,142!", skin, shade=(4, 5), line=4.5)
    f.shape("222,104! 238,92 256,100! 254,120 238,122", "#FFFFFF", shade=NO, rim=NO, line=4.5, inner=S(oval(246, 108, 8, 10), "#C83A80") + S(oval(248, 108, 4, 5), INK))
    f.ink("218,104 208,98", 5)
    f.ink("220,86 238,76 256,86", 5)
    f.ink("240,150 252,152 262,148", 5)
    f.flat(oval(226, 138, 11, 7), "#F29A9A", .7)
    # Fringe and blossoms.
    f.shape("156,128! 148,76 172,36 216,22 256,40 268,78! 240,66 216,78 196,72 180,96", pink, shade=(7, 9), inner=L("176,70 196,50 220,46", 5, "#D9609A"))
    for x, y, r in ((236, 36, 26), (190, 22, 23), (146, 62, 28), (68, 96, 24), (62, 224, 22), (134, 272, 21)):
        bloom(x, y, r, petal if x in (190, 68, 134) else pink)
    # Arrow on top, then the drawing arm.
    f.shape(ribbon("170,198 446,196", [8, 8]), bark, shade=(0, 3), line=4.5)
    f.shape("440,180 466,176 500,196! 466,216 440,212 432,196", "#F2B84A", shade=(4, 6), inner=L("446,196 484,196", 4, "#A8682A"))
    f.shape("168,200 128,240 96,238 88,212 112,190 160,182 190,186 190,210", skin, shade=(6, 9))
    f.shape("166,186 184,176 204,184 206,206 190,218 170,212", skin, shade=(3, 4), line=4.5, inner=L("186,190 202,192", 3.5) + L("186,202 200,203", 3.5))
    f.shape("394,182 414,174 434,182 436,214 418,230 398,220", skin, shade=(4, 5), line=4.5, inner="".join(L(f"414,{y} 434,{y}", 3.5) for y in (192, 203, 214)))
    bloom(330, 24, 22)
    bloom(320, 410, 20, petal)
    return f


def rain_keeper():
    """Lends out weather by the jar and expects the jar back."""
    f = Figure()
    skin, belly, leaf, rain, gold = "#3F86C0", "#CDEFFB", "#6FB85A", "#9FE3FF", "#F2C04A"
    # Leaf umbrella.
    f.shape(ribbon("76,330 72,200 110,90 236,40", [15, 15, 14, 14]), dark(leaf, .2), shade=(4, 4))
    f.shape("12,96 34,34 110,-14 220,-36 330,-26 420,10 480,72 488,126! 454,106 438,136! 398,98 364,120! 318,82 270,104! 220,80 168,112! 138,88 96,126! 70,104 26,136!", leaf, shade=(12, 15),
            inner="".join(L(s, 6, dark(leaf, .4)) for s in ("236,-30 96,122", "236,-30 168,106", "236,-30 270,100", "236,-30 364,116", "236,-30 438,132", "236,-30 28,120")))
    for x, y in ((26, 166), (168, 142), (438, 170), (484, 158)):
        f.shape(f"{x},{y - 20}! {x + 11},{y + 2} {x},{y + 14} {x - 11},{y + 2}", rain, shade=(3, 4), rim=(2, 2), line=4)
    # Back feet and thighs.
    for right in (False, True):
        g = (lambda s: flip(s, 262)) if right else (lambda s: s)
        f.shape(g("150,330 88,340 62,396 84,446 150,466 186,430"), dark(skin, .12), shade=(9, 11), inner=S(g("88,372 108,364 114,384 98,394"), light(skin, .3)) + S(g("82,408 96,404 98,420 86,424"), light(skin, .3)))
        f.shape(g("168,448 120,440 74,450 30,462! 44,476 24,490! 62,488 76,494! 100,484 134,492! 178,482"), skin, shade=(6, 8))
    # Great pale belly.
    f.shape("150,244 262,226 374,244 402,330 384,424 330,474 262,484 194,474 140,424 122,330", skin, shade=(14, 16), inner=S("262,250 338,266 362,340 346,420 300,466 262,472 224,466 178,420 162,340 186,266", belly) + "".join(L(s, 5, "#8FC4DC") for s in ("190,360 262,376 334,360", "186,404 262,422 338,404")))
    # Wide head.
    f.shape("150,150 172,112 214,108 238,136 286,136 310,108 352,112 374,150 408,186 412,226 372,264 262,278 152,264 112,226 116,186", skin, shade=(12, 14), inner=S("108,222 190,246 262,250 334,246 416,222 400,270 262,290 124,270", belly) + "".join(S(oval(x, y, r, r * .8), light(skin, .3)) for x, y, r in ((262, 156, 9), (240, 146, 5), (284, 146, 5), (392, 190, 6), (132, 192, 6))))
    f.ink("110,220 152,240 200,238 262,246 324,238 372,240 414,220", 7)
    f.ink("250,196 246,202", 6)
    f.ink("276,196 280,202", 6)
    for x in (192, 332):
        f.shape(oval(x, 150, 33, 31), gold, shade=(5, 6), inner=S(oval(x, 154, 22, 9), INK) + S(oval(x - 10, 148, 5), "#FFFFFF") + S(f"{x - 40},110! {x + 40},110! {x + 40},140! {x - 40},140!", dark(skin, .1)) + L(f"{x - 40},140 {x + 40},140", 6))
    # Key on a cord.
    f.ink("168,270 220,312 262,322 306,312 356,270", 11)
    f.ink("168,270 220,312 262,322 306,312 356,270", 4, "#E8D2A0")
    f.shape("252,328! 272,328! 272,372! 288,372! 288,386! 272,386! 272,392! 252,392!", gold, shade=(4, 3), line=4.5)
    f.shape(oval(262, 330, 16), gold, shade=(4, 5), line=4.5, inner=S(oval(262, 330, 6), INK))
    # Umbrella hand.
    f.shape("148,262 108,278 74,312 84,344 116,340 156,312", skin, shade=(7, 9))
    f.shape("90,304 84,282 62,278 48,290 46,316 58,336 86,338 98,324", skin, shade=(4, 5), line=4.5, inner="".join(L(s, 4) for s in ("50,294 82,296", "50,308 84,310", "54,322 84,324")))
    # The jar, with somebody's thunderstorm in it.
    f.glow(420, 330, 110, rain, .4)
    f.shape("376,286! 464,286! 464,298 486,318 488,392 470,412! 370,412! 352,392 354,318 376,298", "#5FA8D8", shade=(6, 8), deep=.25,
            inner=S("362,332 380,310 404,316 420,302 446,312 474,326 474,350 440,356 400,354 368,354", "#F2F6FF") + S("424,350! 404,378! 418,378! 408,402! 440,368! 426,368! 438,350!", gold) + "".join(L(f"{x},{y} {x - 5},{y + 14}", 5, "#E4FAFF") for x, y in ((382, 364), (392, 384), (456, 364), (466, 382))) + S("360,320! 370,312! 368,396! 360,390!", "#FFFFFF", .6))
    f.shape("370,262! 470,262! 472,288! 368,288!", "#B8743F", shade=(5, 6), inner=L("372,276 468,276", 4, "#7A4A2A"))
    f.shape("366,264 330,300 322,360 344,396 372,392 372,360 366,332 384,300", skin, shade=(7, 9))
    f.shape("344,372 384,366 420,374 426,384 412,390! 434,394 436,406 418,410! 424,420 410,428 370,424 344,404", skin, shade=(4, 6), line=4.5)
    return f


def living_vault():
    """Best guard dog in the city. It swallowed the key years ago and is very smug about it."""
    f = Figure()
    steel, gold, dark_steel, pale, red = "#5F8AC6", "#FFD24A", "#3D5A90", "#C9D6EA", "#C8405A"
    # Key for a tail.
    f.shape("430,216! 442,204! 468,150! 484,158! 456,216! 444,228!", gold, shade=(4, 4))
    f.shape(oval(486, 124, 32), gold, shade=(7, 8), inner=S(oval(486, 124, 13), INK))
    f.shape("462,166! 446,158! 440,170! 456,178!", gold, shade=(2, 3), line=4.5)
    # Hindquarters.
    f.shape("330,190 420,196 464,236 474,320 450,392 340,392", steel, shade=(14, 12), inner=L("372,196 372,392", 5, dark_steel) + "".join(S(oval(388, y, 5), dark_steel) for y in (220, 270, 320, 370)))
    f.shape("376,308 430,296 470,322 476,380 450,418 392,418 370,370", steel, shade=(9, 11), inner=S(oval(426, 356, 17), gold) + S(oval(426, 356, 7), dark_steel))
    f.shape("392,410! 456,406! 462,450! 484,464 494,492! 382,492! 388,462!", dark_steel, shade=(7, 6), inner="".join(S(f"{x},476! {x + 18},476! {x + 9},494!", pale) for x in (396, 428, 460)))
    # Forelegs, planted wide.
    for s, x in (("236,360! 320,360! 338,424 336,470! 250,470!", 238), ("52,360! 136,360! 134,470! 44,470! 36,420", 26)):
        f.shape(s, steel, shade=(10, 6), inner=L(f"{x + 14},420 {x + 98},420", 6, dark_steel))
        f.shape(f"{x + 10},458 {x + 58},450 {x + 108},458 {x + 118},492! {x},492!", dark_steel, shade=(6, 8), inner="".join(S(f"{x + q},476! {x + q + 18},476! {x + q + 9},494!", pale) for q in (14, 48, 82)))
    # Chest between them.
    f.shape("110,350! 270,350! 252,424 190,440 128,424", dark_steel, shade=(8, 9))
    # Lower jaw: a drawer full of coins.
    f.shape("40,318! 338,318! 346,396! 330,412! 48,412! 32,396!", steel, shade=(9, 11), inner=L("50,392 330,392", 5, dark_steel))
    f.shape("62,300! 316,300! 322,356! 56,356!", "#5A2A3A", shade=NO, rim=NO)
    f.shape("66,340 92,322 130,330 164,314 204,326 240,314 282,326 312,342 312,360! 66,360!", gold, shade=(5, 7), inner="".join(f'<path d="{oval(x, y, 15, 9)}" fill="#FFE88A" stroke="#A86A1E" stroke-width="4"/>' for x, y in ((98, 342), (136, 346), (170, 334), (208, 344), (246, 334), (284, 346))))
    f.shape("36,354! 344,354! 348,380! 32,380!", pale, shade=(5, 6))
    for x, h in ((52, 62), (292, 62), (112, 28), (232, 28)):
        f.shape(f"{x},356! {x + 34},356! {x + 22},{356 - h}! {x + 12},{356 - h}!", "#FFFFFF", shade=(5, 0), rim=NO)
    # Safe for a head: side, then front.
    f.shape("346,66! 398,92! 398,292! 346,306!", dark_steel, shade=NO, rim=(3, 4), inner=S(box(360, 116, 24, 44), pale) + S(box(360, 210, 24, 44), pale))
    f.shape("40,66! 70,40! 382,60! 398,92! 346,70!", light(steel, .3), shade=NO, rim=NO)
    f.shape("30,82! 46,64! 338,64! 354,82! 354,290! 338,308! 46,308! 30,290!", steel, shade=(13, 15), inner=f'<path d="M58 92H326V282H58Z" fill="none" stroke="{dark_steel}" stroke-width="6"/>' + "".join(S(oval(x, y, 6), pale) for x, y in ((46, 80), (338, 80), (46, 292), (338, 292))))
    # Ears that are hinges.
    for s in ("34,84! 6,96 -2,150 14,186! 46,150!", "318,72! 344,24 380,20! 388,64 356,104!"):
        f.shape(s, dark_steel, shade=(5, 7))
    # Dial eyes, one brow raised.
    for x, y, a in ((112, 152, 40), (262, 146, -30)):
        f.shape(oval(x, y, 41), pale, shade=(5, 6), inner="".join(L(f"{x + 30 * math.cos(q * math.pi / 6):.1f},{y + 30 * math.sin(q * math.pi / 6):.1f} {x + 38 * math.cos(q * math.pi / 6):.1f},{y + 38 * math.sin(q * math.pi / 6):.1f}", 4) for q in range(12)))
        f.shape(oval(x, y, 22), INK, shade=NO, rim=NO, inner=S(oval(x - 7, y - 8, 7), "#FFFFFF"))
        f.turn(a, x, y)
        f.shape(f"{x - 5},{y - 40}! {x + 5},{y - 40}! {x},{y - 24}!", red, shade=NO, rim=NO, line=3)
        f.turn()
    f.shape("60,104! 156,122! 154,142! 58,128!", dark_steel, shade=(3, 4))
    f.shape("214,112! 304,82! 312,100! 220,132!", dark_steel, shade=(3, 4))
    # Wheel nose and jowls.
    for a in range(0, 180, 45):
        f.turn(a + 12, 188, 212)
        f.shape(box(142, 206, 92, 12), gold, shade=(2, 3), line=4.5)
        f.turn()
    f.put(f'<path d="{oval(188, 212, 32)}" fill="none" stroke="{INK}" stroke-width="20"/><path d="{oval(188, 212, 32)}" fill="none" stroke="{gold}" stroke-width="10"/>')
    f.shape(oval(188, 212, 14), gold, shade=(4, 5), line=4.5)
    f.shape("188,250! 220,262 290,250 336,262 344,318 316,332 236,312 188,284! 140,312 60,332 36,318 42,262 90,250 156,262", light(steel, .15), shade=(8, 10), inner="".join(S(oval(x, y, 4.5), dark_steel) for x, y in ((82, 284), (104, 276), (106, 294), (270, 276), (294, 284), (272, 294))))
    return f


def ghost_captain():
    """Went down with the ship so thoroughly that nobody can say where one ends."""
    f = Figure()
    hull, sail, amber, rope, foam = "#3F7F96", "#CFE9E6", "#FFC86A", "#D9B06A", "#A8E4EA"
    navy, wine = "#4A5AA0", "#A83A5A"
    # Bowsprit, masts and rigging.
    f.shape(ribbon("380,330 506,232", [17, 9]), "#8A5A44", shade=(3, 4))
    f.shape(ribbon("236,380 236,20", [19, 15]), "#8A5A44", shade=(6, 0))
    f.ink("240,60 500,236", 4, rope)
    f.ink("230,70 40,300", 4, rope)
    f.shape("300,96! 340,176 410,226 478,246! 420,262 380,286 340,300! 326,200", sail, shade=(8, 9), inner=L("330,150 400,236", 4, "#8FBCC0") + S("384,240! 402,236 398,256 382,258", "#33617A"))
    # Pennant.
    f.shape("232,-40! 180,-54 150,-34 112,-44! 126,-26 108,-12! 150,-8 184,-22 232,-10!", wine, shade=(4, 6), line=4.5)
    f.shape(ribbon("236,20 236,-50", [12, 10]), "#8A5A44", shade=(4, 0), line=4.5)
    # Mainsail with the captain's face in it.
    f.shape("104,96! 236,82 366,96! 384,160 388,230 372,296! 350,282 338,330! 316,300 300,352! 276,312 254,372! 232,318 206,356! 186,306 160,338! 144,290 112,308! 92,230 92,160", sail, shade=(16, 14),
            inner=L("170,100 160,150", 4, "#8FBCC0") + L("320,100 332,150", 4, "#8FBCC0") + S("330,262! 350,256 352,276 334,280", "#33617A") + S("116,250! 130,246 132,262 118,264", "#33617A"))
    f.shape(ribbon("84,96 390,96", [19, 19]), "#8A5A44", shade=(0, 6))
    for x in (96, 376):
        f.ink(f"{x - 6},86 {x - 6},106", 5, rope)
    # Eye, patch, nose, whiskers.
    f.glow(178, 184, 56, amber, .6)
    f.shape("138,184! 160,160 200,162 214,188! 196,208 158,206", "#33617A", shade=NO, rim=NO, inner=S(oval(178, 184, 17), amber) + S(oval(180, 185, 8), INK) + S(oval(173, 178, 4), "#FFFFFF"))
    f.shape("128,164! 166,140 214,158! 212,172! 168,156 136,176!", "#6E94A4", shade=NO, rim=NO, line=4)
    f.ink("104,140 254,178 384,150", 6, "#7A4A3A")
    f.shape("252,160! 320,152! 322,194 292,216 256,202", wine, shade=(4, 6), inner=L("262,170 310,164", 3.5, "#F0A0B0") + L("266,192 306,196", 3.5, "#F0A0B0"))
    f.shape("226,170 246,178 258,218 240,232 216,226 214,206", mix(sail, "#6FB0B8", .35), shade=(4, 5), line=4.5)
    f.shape("236,234! 270,226 306,246 344,228! 336,264 296,276 236,254! 176,276 136,264 128,228! 164,246 204,226", "#F4FFFC", shade=(4, 7), line=4.5, inner=L("250,244 312,258", 3.5, "#8FBCC0") + L("222,244 160,258", 3.5, "#8FBCC0"))
    # Tricorn on the masthead.
    f.shape("96,86! 74,50 104,30 164,40! 176,-6 236,-20 296,-6 308,40! 368,30 398,50 376,86! 310,74 236,96 162,74", navy, shade=(11, 11), inner=L("92,66 160,56 236,76 312,56 380,66", 8, amber))
    f.shape(oval(236, 34, 23, 22), "#F4FFFC", shade=(4, 5), line=4.5, inner=S(oval(228, 32, 5, 6), INK) + S(oval(244, 32, 5, 6), INK) + L("228,46 244,46", 4))
    # Hull with a grin of gunports.
    f.shape("20,296! 92,300! 104,344! 330,346 400,316 462,300! 448,376 404,440 330,470 140,470 70,438 36,372", hull, shade=(16, 16),
            inner="".join(L(s, 5, dark(hull, .5)) for s in ("36,370 200,384 450,362", "60,412 200,424 420,408")) + S("300,440! 326,418! 340,434! 362,420! 356,452! 320,466!", "#1E3A4E"))
    f.shape("12,284! 96,288! 96,308! 14,306!", amber, shade=(3, 5), line=4.5)
    f.shape("98,340! 330,342 400,312 470,292! 466,312 402,334 332,362 100,360!", amber, shade=(3, 5), line=4.5)
    for x, y in ((56, 334), (150, 396), (216, 400), (282, 398), (348, 388)):
        f.glow(x, y, 30, amber, .5)
        f.shape(box(x - 13, y - 12, 26, 24), "#FFDF9A", shade=NO, rim=NO, line=5)
    # Arms over the rail: lantern astern, spyglass ahead.
    f.shape("112,356 74,346 40,310 10,262 -10,268 -4,306 28,358 80,392 118,392", foam, shade=(7, 9))
    f.ink("-16,264 -16,290", 5)
    f.glow(-14, 322, 44, amber, .8)
    f.shape("-34,300! -2,300! 4,344! -40,344!", "#FFE9A8", shade=NO, rim=NO, inner=S("-18,308 -8,328 -18,340 -28,328", "#F2852E"))
    f.shape("-38,300! -18,284! 2,300!", navy, shade=(2, 3), line=4.5)
    f.shape(box(-42, 342, 48, 10), navy, shade=(2, 3), line=4.5)
    f.shape("-30,256 -22,240 0,236 16,248 16,268 -2,280 -26,274", foam, shade=(4, 5), line=4.5, inner=L("-20,256 -18,272", 3.5) + L("-6,252 -4,274", 3.5))
    f.shape("350,366 394,364 432,340 456,302 478,316 470,356 424,398 360,402", foam, shade=(7, 9))
    f.shape(ribbon("420,318 476,286", [20, 24]), "#8A5A44", shade=(3, 4), line=4.5)
    f.shape(ribbon("468,291 526,258", [30, 36]), amber, shade=(4, 5), line=4.5, inner=L("516,246 530,274", 5, "#A8743A"))
    f.shape("446,312 442,290 458,276 480,280 488,300 474,318", foam, shade=(4, 5), line=4.5, inner=L("456,290 474,288", 3.5) + L("458,302 476,300", 3.5))
    # Mist for a sea.
    f.shape("-30,470 0,444 44,452 70,434 112,452 150,440 190,458 236,444 280,460 324,446 366,458 404,438 444,452 486,442 520,470 486,488 400,482 330,496 240,484 150,496 60,482 0,490", foam, shade=(6, 9), inner="".join(L(s, 5, "#5FA8B8") for s in ("40,470 80,462 110,472", "200,474 240,466 276,476", "370,470 410,462 440,472")))
    return f


def festival_jester():
    """Has been waiting in that box since last year with exactly one joke."""
    f = Figure()
    red, gold, violet, face, steel = "#DB3A50", "#FFD75E", "#7448D0", "#FFEBD2", "#C2CCE0"
    f.turn(dy=44)
    # Lid, thrown back.
    f.shape("84,330! 22,214! 176,176! 236,304!", violet, shade=(8, 9), inner=S("98,314! 50,226! 166,198! 214,292!", dark(violet, .3)) + S(burst(132, 254, 26, 11, 5, -14), gold))
    f.shape("90,326! 236,300! 330,326! 180,360!", "#2E1A4A", shade=NO, rim=NO)
    # Spring.
    for i in range(9):
        q = i / 8
        x, y = 206 + 14 * math.sin(q * 2.2) + 70 * q * q, 392 - 116 * q
        f.turn(26 * q, x, y)
        f.back.append(f'<path d="{oval(x, y, 44, 15)}" {f.tf} fill="none" stroke-width="28"/>')
        for w, c in ((19, INK), (10, steel)):
            f.put(f'<path d="{oval(x, y, 44, 15)}" fill="none" stroke="{c}" stroke-width="{w}"/>')
        f.turn()
    # Box.
    f.turn(dy=44)
    f.shape("76,330! 226,362! 226,494! 88,452!", violet, shade=(6, 8), inner=S("76,330! 226,362! 226,382! 76,350!", gold) + S("80,434! 226,474! 226,494! 80,454!", gold) + S("150,366! 186,414! 156,452! 118,398!", red))
    f.shape("226,362! 346,326! 338,446! 226,494!", red, shade=(9, 8), inner=S("226,362! 346,326! 346,346! 226,382!", gold) + S("226,474! 346,428! 346,448! 226,496!", gold) + S(burst(284, 412, 30, 13, 5, -12), gold))
    f.shape(oval(332, 402, 11), steel, shade=(3, 3), line=4.5)
    f.shape(ribbon("332,402 374,392 374,430", [11, 11, 11]), steel, shade=(3, 3), line=4.5)
    f.shape(oval(376, 438, 15), gold, shade=(4, 5), line=4.5)
    # Arms flung wide.
    f.turn(dy=62)
    f.shape("250,196 190,206 132,166 100,132 124,110 160,132 200,158 254,154", red, shade=(8, 9), inner=L("190,206 204,156", 8, gold) + L("134,166 160,130", 8, gold))
    f.shape("318,206 372,250 440,246 474,220 456,192 424,206 386,200 344,166", violet, shade=(8, 9), inner=L("370,250 386,200", 8, gold) + L("432,248 424,204", 8, gold))
    f.shape("88,148! 78,128 100,102 126,90! 142,112 116,140!", gold, shade=(4, 5), line=4.5)
    f.shape("90,120 62,128 34,112 40,100 60,102! 34,82 26,64 38,58 62,78! 52,52 60,38 72,46 84,72! 90,54 104,54 108,78 116,96 108,112", "#FFFFFF", shade=(5, 7), line=4.5)
    f.shape("448,180! 470,188 484,222 480,248! 456,250 446,212!", gold, shade=(4, 5), line=4.5)
    f.shape("470,196 480,168 472,148 484,142 498,164! 506,136 520,138 518,170! 538,152 548,162 532,186! 552,186 554,200 526,210 510,232 484,238", "#FFFFFF", shade=(5, 7), line=4.5)
    # Torso and ruff.
    f.turn(18, 290, 200, 0, 62)
    f.shape("236,150 332,150 340,214 326,252 246,252 230,214", red, shade=(9, 10), inner=S("284,140! 350,140! 350,260! 284,260!", violet) + "".join(S(oval(284, y, 8), gold) for y in (196, 224)))
    f.shape("284,190! 262,176 244,196! 234,170 206,180! 212,156 190,146! 224,130 284,124 344,130 378,146! 356,156 362,180! 334,170 324,196! 306,176!", gold, shade=(6, 8), inner="".join(L(s, 4, "#C9802A") for s in ("250,140 238,170", "284,140 284,176", "318,140 330,170")))
    # Face: long, sly, two-toned.
    f.shape("222,48 284,20 346,48 350,96 330,134 300,160 284,170 268,160 238,134 218,96", face, shade=(9, 11), inner=S("284,0! 360,0! 360,180! 284,180!", "#FFC9A8"))
    f.shape("236,82! 252,62 272,82! 252,92", "#FFFFFF", shade=NO, rim=NO, line=4.5, inner=S(oval(256, 79, 6), INK))
    f.shape("298,78! 316,54 336,76! 316,90", "#FFFFFF", shade=NO, rim=NO, line=4.5, inner=S(oval(318, 74, 6), INK))
    f.flat("252,44! 258,58! 246,58!", violet)
    f.flat("246,100! 252,96! 258,100! 252,118!", violet)
    f.flat("310,98! 316,94! 322,98! 316,116!", red)
    f.shape(oval(286, 100, 13), red, shade=(3, 4), line=4.5)
    f.shape("236,114! 262,126 306,126 334,110! 326,142 292,156 254,146", "#7A1F3A", shade=NO, rim=NO, line=4.5, inner=S("230,108! 262,124 306,124 338,104! 332,124 300,138 262,138 240,128", "#FFFFFF"))
    # Three horns, three bells.
    f.shape("218,62! 206,10 160,-6 112,30 98,70! 84,10 124,-46 196,-50 262,-14 288,34!", violet, shade=(9, 10))
    f.shape("352,60! 372,20 412,18 432,60 436,92! 462,40 446,-18 386,-46 318,-20 280,34!", gold, shade=(9, 10))
    f.shape("246,50! 236,-10 262,-58 320,-78! 312,-40 326,0 326,48! 284,30", red, shade=(8, 10))
    f.shape("214,66! 246,40 284,32 322,38 356,62! 352,78 318,56 284,50 248,58 220,82!", face, shade=(3, 5), line=4.5)
    for x, y in ((98, 78), (438, 100), (326, -78)):
        f.shape(oval(x, y, 17), gold, shade=(5, 5), line=4.5, inner=L(f"{x - 12},{y + 3} {x + 12},{y + 3}", 3.5) + S(oval(x, y + 8, 3.5), INK))
    f.turn()
    return f


def second_wind():
    """A kite that tore, got stitched, and went straight back up."""
    f = Figure()
    teal, cream, coral, gold, wind = "#4FC0AE", "#F2FFF8", "#FF8466", "#FFD25A", "#BFEFF2"
    # Gust underneath.
    for s in ("500,440 380,476 270,440 196,404 150,436 172,468 200,450", "470,364 420,400 356,390 316,356", "110,496 200,500 290,480"):
        w = [2, 22, 28, 27, 24, 20, 12] if s.startswith("500") else [2, 20, 18, 2]
        f.shape(ribbon(s, w), wind, shade=(3, 7), deep=.3)
    # Tail.
    f.shape(ribbon("214,384 150,372 92,392 56,350 88,300 60,250 24,226", [12, 11, 10, 9, 9, 8, 7]), cream, shade=(2, 3), line=4.5)
    for x, y, a, c in ((146, 374, 8, coral), (66, 372, 60, gold), (80, 288, -70, coral), (34, 232, 40, gold)):
        f.turn(a, x, y)
        f.shape(f"{x},{y}! {x - 34},{y - 22}! {x - 32},{y + 20}!", c, shade=(3, 4), line=4.5)
        f.shape(f"{x},{y}! {x + 34},{y - 20}! {x + 32},{y + 22}!", c, shade=(3, 4), line=4.5)
        f.shape(oval(x, y, 8), c, shade=(2, 2), line=4.5)
        f.turn()
    # Sail: four panels, bellied by the wind.
    f.shape("350,-30! 330,60 470,170! 380,240 218,392! 184,280 100,118! 220,70", teal, shade=(16, 14), inner=S("350,-30! 290,150! 470,170! 500,0!", cream) + S("290,150! 100,118! 180,300! 218,392!", cream) + L("350,-30 290,150 218,392", 6, dark(teal, .5)) + L("100,118 290,150 470,170", 6, dark(teal, .5)))
    # Streamers on the crossbar, thrown up like arms.
    for x, y, pts in ((100, 118, ("40,70 20,20 48,-20", "52,96 -6,84 -30,40", "56,120 6,130 -30,110")), (470, 170, ("508,110 500,60 526,20", "520,150 540,110 556,90", "520,184 544,186 560,160"))):
        for s, c in zip(pts, (coral, gold, wind)):
            f.shape(ribbon(f"{x},{y} {s}", [15, 13, 10, 4]), c, shade=(3, 4), line=4.5)
        f.shape(oval(x, y, 14), gold, shade=(4, 4), line=4.5)
    # The tear, closed with somebody's shirt.
    f.shape("352,186! 420,172! 404,232 366,262!", coral, shade=(4, 5), line=4.5, inner="".join(S(oval(x, y, 5), "#FFE0C8") for x, y in ((374, 204), (396, 194), (380, 230), (402, 214))))
    for a, b in (("344,196", "360,194"), ("350,222", "368,218"), ("358,246", "374,242"), ("372,174", "376,190"), ("398,168", "402,184"), ("402,200", "422,204"), ("390,228", "406,238")):
        f.ink(f"{a} {b}", 5)
    # Face.
    f.shape(oval(236, 162, 31, 34), "#FFFFFF", shade=NO, rim=NO, inner=S(oval(248, 150, 17, 19), "#2E6A8A") + S(oval(250, 148, 9, 11), INK) + S(oval(244, 140, 5), "#FFFFFF"))
    f.shape(oval(318, 160, 27, 30), "#FFFFFF", shade=NO, rim=NO, inner=S(oval(328, 148, 15, 17), "#2E6A8A") + S(oval(330, 146, 8, 10), INK) + S(oval(324, 139, 5), "#FFFFFF"))
    f.shape("196,122! 236,106 270,130! 266,144! 234,124 202,138!", dark(teal, .55), shade=NO, rim=NO, line=4)
    f.shape("294,128! 320,104 352,116! 350,130! 320,120 300,142!", dark(teal, .55), shade=NO, rim=NO, line=4)
    f.shape("214,214! 262,226 320,204! 316,244 280,274 240,262", "#8A2A4A", shade=NO, rim=NO, inner=S("208,206! 262,226 326,196! 320,222 266,244 222,234", "#FFFFFF") + S("246,264 270,250 296,262 270,284", "#FF7A8A"))
    # Snapped string.
    f.ink("290,276 316,330 300,352 330,372", 4, cream)
    return f


def iron_notary():
    """A typewriter that has your promise in triplicate."""
    f = Figure()
    iron, paper, cyan, gold, red, key = "#6F79AE", "#F6EFD9", "#8FE8FF", "#E9BC5A", "#D9384E", "#F4EDDC"
    # Contract coming off the platen.
    f.shape("150,150! 156,-20! 330,-30 372,-20! 362,150!", paper, shade=(12, 6), inner=L("196,6 318,2", 9, "#5A5A78") + "".join(L(s, 5, "#9A93A8") for s in ("182,30 340,28", "180,46 330,44", "180,62 342,60", "180,78 300,76")) + L("190,104 204,92 214,108 228,94 244,106 266,98", 5, "#3A5AB0"))
    f.shape(burst(322, 98, 23, 18, 10), red, shade=(4, 5), line=4.5, inner=S(oval(322, 98, 10), dark(red, .35)))
    # Carriage.
    f.shape("56,136! 456,136! 456,184! 56,184!", dark(iron, .45), shade=(4, 14), inner=L("60,150 452,150", 5, light(iron, .3)))
    for x in (30, 456):
        f.shape(box(x, 142, 28, 36), gold, shade=(5, 7), inner="".join(L(f"{x + q},144 {x + q},176", 3.5, dark(gold, .5)) for q in (8, 15, 22)))
    f.shape(ribbon("74,140 40,110 22,74", [12, 11, 10]), "#D5DEEE", shade=(3, 3), line=4.5)
    f.shape(oval(20, 68, 13), red, shade=(3, 4), line=4.5)
    # Feet.
    for x in (92, 344):
        f.shape(f"{x},450! {x + 76},450! {x + 88},494! {x - 12},494!", gold, shade=(6, 8), inner="".join(L(f"{x + q},474 {x + q},494", 4) for q in (14, 38, 62)))
    # Body.
    f.shape("96,176! 416,176! 430,300 466,420! 456,462! 56,462! 46,420! 82,300", iron, shade=(18, 14), inner=L("100,196 412,196", 5, gold) + L("60,440 452,440", 5, gold))
    # Type basket under the eyes.
    f.shape("152,284 256,196 360,284 332,316 180,316", "#2A2C4A", shade=NO, rim=NO, inner="".join(L(f"256,340 {256 + 98 * math.cos(math.radians(a)):.1f},{312 + 92 * math.sin(math.radians(a)):.1f}", 5, "#C9D4EE") for a in range(196, 350, 14)))
    # Ribbon spools for eyes.
    f.shape("150,204! 362,204! 362,216! 150,216!", red, shade=NO, rim=NO, line=4)
    for x, look in ((146, 6), (366, -6)):
        f.shape(oval(x, 226, 50), dark(iron, .2), shade=(6, 7), inner=S(oval(x, 226, 39), "#F4FBFF") + "".join(L(f"{x + 40 * math.cos(math.radians(a)):.1f},{226 + 40 * math.sin(math.radians(a)):.1f} {x + 49 * math.cos(math.radians(a)):.1f},{226 + 49 * math.sin(math.radians(a)):.1f}", 5, cyan) for a in range(15, 360, 30)))
        f.shape(oval(x + look, 236, 19), cyan, shade=NO, rim=NO, inner=S(oval(x + look, 236, 10), INK) + S(oval(x + look - 6, 229, 5), "#FFFFFF"))
    f.shape("88,176! 192,206! 190,226! 88,204!", iron, shade=(3, 5))
    f.shape("424,176! 320,206! 322,226! 424,204!", iron, shade=(3, 5))
    # Keyboard grin.
    f.shape("98,318 256,334 414,318 440,412 256,432 72,412", "#3A2440", shade=NO, rim=NO)
    for r, (n, y, x0, x1) in enumerate(((8, 344, 124, 388), (9, 372, 112, 400), (8, 400, 116, 396))):
        for i in range(n):
            x = x0 + (x1 - x0) * i / (n - 1)
            f.shape(oval(round(x, 1), round(y + 9 - 9 * ((x - 256) / 150) ** 2, 1), 14, 12.5), key if (r, i) not in ((0, 7), (2, 0)) else red, shade=(2, 4), rim=NO, line=4)
    # Stamp arm, about to come down.
    f.shape(ribbon("86,330 26,340 -8,276", [36, 32, 28]), iron, shade=(6, 8))
    f.shape(oval(22, 336, 17), gold, shade=(4, 5), line=4.5)
    f.turn(-16, -10, 220)
    f.shape("-22,164 -10,142 8,142 20,164 12,190! 12,250! -14,250! -14,190!", "#A8583E", shade=(6, 6))
    f.shape("-38,250! 36,250! 42,282! -44,282!", gold, shade=(4, 6))
    f.shape(box(-40, 282, 78, 12), red, shade=NO, rim=NO)
    f.shape("-30,214 -26,196 0,190 26,196 32,216 26,238 0,244 -24,238", "#C9D4EE", shade=(4, 6), line=4.5, inner=L("0,206 28,206", 4) + L("2,220 30,220", 4) + L("0,233 26,233", 4))
    f.turn()
    # Pen arm.
    f.shape(ribbon("428,330 490,350 520,290", [36, 32, 28]), iron, shade=(6, 8))
    f.shape(oval(490, 344, 17), gold, shade=(4, 5), line=4.5)
    f.shape("498,296! 508,298! 526,264 546,240! 534,238! 556,206 562,176! 548,180! 562,140 556,84! 512,104 482,142 474,184! 488,180! 476,214 484,250!", cyan, shade=(6, 7), inner=L("503,296 512,210 546,108", 5, "#F4FFFF") + "".join(L(s, 3.5, "#4E9AB8") for s in ("512,212 488,196", "510,236 536,220", "520,180 548,160", "522,172 500,150")))
    f.shape("492,296! 510,300! 494,334!", gold, shade=NO, rim=NO, line=4)
    f.shape("490,270 502,254 526,256 536,274 530,296 508,302 492,290", "#C9D4EE", shade=(4, 6), line=4.5, inner=L("492,274 514,276", 4) + L("494,287 512,289", 4))
    return f


def choir_conductor():
    """A pipe organ in tails. The choir has never been late, because it lives on his head."""
    f = Figure()
    coat, pink, gold, wood, face = "#A8386E", "#FF9AD5", "#F2CE74", "#7E4456", "#F6DDC2"
    # Coat tails, swung out behind.
    f.shape("206,330 150,366 78,376 26,420! 96,424 66,462! 150,456 214,420 250,370", dark(coat, .2), shade=(9, 11), inner=L("196,356 130,400 90,412", 5, pink))
    # Podium and legs.
    f.shape("140,466! 372,466! 390,494! 122,494!", wood, shade=(8, 9), inner=L("134,480 380,480", 4, gold))
    f.shape(ribbon("226,360 206,410 184,452", [48, 38, 30]), "#5A3A6E", shade=(6, 7))
    f.shape("164,442! 204,446! 206,470! 128,470! 136,456", "#3E2A52", shade=(4, 5))
    f.shape(ribbon("272,360 306,410 312,452", [48, 38, 30]), "#5A3A6E", shade=(6, 7))
    f.shape("296,444! 332,444! 340,456 372,462 372,470! 294,470!", "#3E2A52", shade=(4, 5))
    # Pipes: each one has its own singer.
    f.shape("96,150! 100,40! 342,40! 346,150!", dark(wood, .4), shade=NO, rim=NO)
    for x, y, w in ((116, 44, 34), (151, 14, 34), (186, -18, 36), (256, -18, 36), (291, 14, 34), (326, 44, 34), (221, -48, 40)):
        f.shape(box(x - w / 2, y, w, 150 - y), "#D9D3F0", shade=(10, 0), inner=S(box(x - w / 2, y + 86 if y < 40 else y + 70, w, 9), gold))
        f.shape(oval(x, y, w / 2, 8), "#5A4A86", shade=NO, rim=NO, line=4.5)
        f.shape(oval(x, y + 52, w * .24, w * .32), "#A8245E", shade=NO, rim=NO, line=3.5, inner=S(oval(x, y + 60, w * .17, 5), "#FF9AB4"))
        f.ink(f"{x - w * .34},{y + 33} {x - w * .2},{y + 28} {x - w * .07},{y + 33}", 3.5)
        f.ink(f"{x + w * .07},{y + 33} {x + w * .2},{y + 28} {x + w * .34},{y + 33}", 3.5)
    # Free hand, holding the altos back.
    f.shape("186,226 130,250 76,236 44,206 64,180 94,200 130,206 176,186", dark(coat, .12), shade=(8, 9))
    f.shape("56,214! 36,196 62,166 84,184!", "#FFFFFF", shade=(3, 4), line=4.5)
    f.shape("44,190 16,190 -8,172 -4,160 16,166! -12,146 -12,132 4,132 22,150! 12,126 20,114 32,124 42,146! 48,130 60,132 62,152 64,172", "#FFFFFF", shade=(5, 6), line=4.5)
    # Coat and shirt.
    f.shape("176,198 222,186 272,198 296,226 288,300 286,376! 246,350 214,378! 190,340 172,290 164,226", coat, shade=(12, 14), inner=S("206,184! 256,184! 252,260 238,344! 214,260", "#FFF6F0") + "".join(S(oval(234, y, 4.5), wood) for y in (246, 270, 294)))
    f.shape("204,190! 190,226 222,300 236,336! 226,260 216,210!", pink, shade=(3, 4), line=4.5)
    f.shape("254,190! 276,222 260,290 240,336! 246,260 246,210!", pink, shade=(3, 4), line=4.5)
    # Organ-case head.
    f.shape("150,150! 164,128 221,112 278,128 292,150! 284,190 262,222 226,236 188,222 160,192", face, shade=(10, 12), inner=S("176,196 200,188! 226,196 250,188! 272,192 262,228 226,244 186,226", mix(face, "#C98A7A", .35)))
    f.shape("86,122! 356,122! 350,140! 316,150! 294,160 221,146 148,160 126,150! 92,140!", wood, shade=(6, 8), inner=L("92,132 350,132", 5, gold))
    f.shape("168,164! 188,150 214,164! 212,172! 188,160 174,176!", wood, shade=NO, rim=NO, line=3.5)
    f.shape("234,164! 260,148 282,160! 278,170! 260,158 238,172!", wood, shade=NO, rim=NO, line=3.5)
    f.ink("178,178 192,184 206,178", 5)
    f.ink("242,176 256,182 270,174", 5)
    f.shape("220,166 232,166 244,196 230,204 214,196", face, shade=(3, 4), line=4.5)
    f.shape(oval(232, 217, 10, 9), "#8A1F4E", shade=NO, rim=NO, line=4.5)
    f.shape("234,244! 204,228 194,254! 206,270 234,252! 262,270 276,252! 264,228!", "#FFFFFF", shade=(3, 4), line=4.5)
    # Baton arm at the top of the beat.
    f.shape(ribbon("432,96 512,-20", [9, 5]), "#FFFFFF", shade=NO, line=4.5)
    f.shape("266,200 324,232 374,212 414,160 440,134 410,108 380,134 346,170 316,178 282,184", coat, shade=(9, 10))
    f.shape("384,118! 404,100 442,132 428,152!", "#FFFFFF", shade=(3, 4), line=4.5)
    f.shape("400,112 398,84 414,70 440,72 452,90 446,116 426,130", "#FFFFFF", shade=(4, 6), line=4.5, inner=L("420,74 434,96", 4) + L("408,82 424,104", 4))
    return f


def bond_guardian():
    """A padlock and his key. He holds the line; she is the only one who can talk him out of it."""
    f = Figure()
    blue, pink, steel, pale, gold = "#4E78D0", "#FF9AD0", "#C9D4EE", "#F0EAFF", "#F2C65A"
    # Legs.
    for s, b in (("170,400! 242,400! 238,462! 168,462!", "150,452 200,444 246,456 252,494! 140,494!"), ("282,400! 354,400! 358,462! 288,462!", "274,456 322,444 372,452 384,494! 270,494!")):
        f.shape(s, dark(blue, .25), shade=(8, 4))
        f.shape(b, steel, shade=(8, 10))
    # Shackle.
    d = "M174 210V84A88 88 0 0 1 350 84V210"
    f.back.append(f'<path d="{d}" fill="none" stroke-width="58"/>')
    for w, c, off in ((49, INK, 0), (39, dark(steel, .4), 0), (29, steel, -3), (8, "#FFFFFF", -10)):
        f.put(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" transform="translate({off} {off})"/>')
    # Far arm, hand up beside the key.
    f.shape("372,226 430,214 474,250 474,300 446,322 416,296 420,268 380,278", dark(blue, .15), shade=(9, 10))
    f.shape("440,300! 484,292! 490,322! 444,330!", gold, shade=(4, 5), line=4.5)
    f.shape("440,324 484,316 500,340 492,374 462,388 436,372 430,346", steel, shade=(6, 8), inner="".join(L(s, 4) for s in ("448,352 450,374", "464,352 466,378", "480,346 482,372")))
    # Body.
    f.shape("138,190 262,176 386,190 408,222 404,330 380,404 322,428 262,434 202,428 144,404 120,330 116,222", blue, shade=(18, 18), inner="".join(S(oval(x, y, 7), pale) for x, y in ((146, 214), (378, 214), (370, 390), (154, 390))) + L("138,366 262,386 386,366", 6, dark(blue, .5)))
    # Broad, patient face.
    f.shape("166,236 262,220 358,236 366,300 322,340 262,348 202,340 158,300", pale, shade=(8, 10))
    f.shape(oval(212, 270, 15, 18), INK, shade=NO, rim=NO, line=1, inner=S(oval(208, 263, 5.5), "#FFFFFF"))
    f.shape(oval(312, 270, 15, 18), INK, shade=NO, rim=NO, line=1, inner=S(oval(308, 263, 5.5), "#FFFFFF"))
    f.shape("180,240! 236,250! 236,264! 182,256!", dark(blue, .3), shade=NO, rim=NO, line=4)
    f.shape("344,240! 288,250! 288,264! 342,256!", dark(blue, .3), shade=NO, rim=NO, line=4)
    f.shape("250,268 262,260 274,268 270,284! 278,310! 246,310! 254,284!", INK, shade=NO, rim=NO, line=1)
    f.ink("226,322 244,330 280,330 298,322", 6)
    # The key, sitting on his head inside the shackle.
    f.shape(ribbon("246,176 214,190 206,216", [15, 14, 13]), pink, shade=(3, 4), line=4.5)
    f.shape(ribbon("278,176 306,190 314,216", [15, 14, 13]), pink, shade=(3, 4), line=4.5)
    f.shape(oval(204, 220, 14, 10), gold, shade=(3, 3), line=4.5)
    f.shape(oval(316, 220, 14, 10), gold, shade=(3, 3), line=4.5)
    f.shape("248,104! 276,104! 276,140! 300,140! 300,154! 288,154! 288,164! 276,164! 276,184! 248,184!", pink, shade=(5, 4))
    f.shape(ribbon("252,118 224,130 208,108", [12, 11, 11]), pink, shade=(2, 3), line=4.5)
    f.shape(oval(204, 102, 10), gold, shade=(3, 3), line=4.5)
    f.shape("262,112 218,82 210,46 232,24 262,38 292,24 314,46 306,82", pink, shade=(7, 9))
    f.shape("262,96 230,74 228,52 242,42 262,54 282,42 296,52 294,74", "#FFF0F6", shade=NO, rim=NO, line=4.5)
    f.shape(oval(249, 66, 5, 7), INK, shade=NO, rim=NO, line=1)
    f.shape(oval(275, 66, 5, 7), INK, shade=NO, rim=NO, line=1)
    f.ink("254,79 262,84 270,79", 4)
    # Shield they both answer for.
    f.turn(dx=-26, dy=22)
    f.shape("18,232! 60,238 104,210! 150,238 192,232! 196,330 164,420 105,470! 46,420 14,330", gold, shade=(8, 10))
    f.shape("36,252! 66,256 104,234! 144,256 174,252! 178,328 150,404 105,446! 60,404 32,328", pink, shade=(7, 9), line=4.5, inner=S("0,200! 105,200! 105,480! 0,480!", blue))
    f.shape("105,384! 58,340 62,304 84,298 105,316! 126,298 148,304 152,340", "#FFFFFF", shade=(6, 7), line=4.5, inner=S("98,340 105,332 112,340 109,350! 114,366! 96,366! 101,350!", INK))
    f.turn()
    # Near arm over the rim.
    f.shape("158,196 122,190 86,196 60,212 56,236 96,248 134,240 156,246", blue, shade=(8, 10))
    f.shape("50,204! 74,198! 80,246! 56,250!", gold, shade=(4, 5), line=4.5)
    f.shape("60,204 32,198 10,212 4,240 14,268 40,274 60,258", steel, shade=(6, 8), line=4.5, inner=L("22,244 20,270", 4) + L("36,246 36,274", 4) + L("8,236 24,240", 4))
    return f


FIGURES = {
    "auto_pawn": clockwork_pawn,
    "auto_scout": scout_sentinel,
    "bone_collector": bone_collector,
    "auto_clockwork": clockwork_automaton,
    "god_scripture": cursed_scripture,
    "crystal_golem": crystal_golem,
    "hired_golem": hired_golem,
    "quest_boss_stone_golem_shard": golem_shard,
    "quest_boss_artisan_trial": artisan_golem,
    "quest_boss_digital_craftsman": digital_automaton,
    "banshee": banshee,
    "crypt_guardian": crypt_sentinel,
    "wraith_commander": wraith_general,
    "storm_herald": storm_herald,
    "shadow_treasury_haunter": treasury_haunter,
    "dawn_warden": dawn_warden,
    "threshold_keeper": threshold_keeper,
    "sleep_warden": shepherd_of_sleep,
    "sunrise_herald": sunrise_herald,
    "absolver": the_absolver,
    "season_warden": warden_of_seasons,
    "windup_top": windup_top,
    "blossom_dryad": blossom_dryad,
    "rain_keeper": rain_keeper,
    "living_vault": living_vault,
    "ghost_captain": ghost_captain,
    "festival_jester": festival_jester,
    "second_wind": second_wind,
    "iron_notary": iron_notary,
    "choir_conductor": choir_conductor,
    "bond_guardian": bond_guardian,
}
