"""Fight versions of the living objects: the same characters after they lost their temper."""
import math

from ink import INK, Figure, burst, dark, flip, light, mix, oval, pair, ribbon

S, L = Figure.fill, Figure.stroke
NO = (0, 0)


def box(x, y, w, h):
    return f"{x},{y}! {x + w},{y}! {x + w},{y + h}! {x},{y + h}!"


def pixels(rows, x, y, c, keep=lambda ch: ch != "."):
    """The outline of a bitmap drawn in characters, as SVG path data."""
    on = {(i, j) for j, row in enumerate(rows) for i, ch in enumerate(row) if keep(ch)}
    step = {}
    for i, j in on:
        for n, a, b in (((i, j - 1), (i, j), (i + 1, j)), ((i + 1, j), (i + 1, j), (i + 1, j + 1)), ((i, j + 1), (i + 1, j + 1), (i, j + 1)), ((i - 1, j), (i, j + 1), (i, j))):
            if n not in on:
                step.setdefault(a, []).append(b)
    d = ""
    while step:
        at = start = next(iter(step))
        d += f"M{x + at[0] * c} {y + at[1] * c}"
        while at in step:
            nxt = step[at].pop()
            if not step[at]:
                del step[at]
            at = nxt
            d += f"L{x + at[0] * c} {y + at[1] * c}"
            if at == start:
                break
        d += "Z"
    return d


def shrink(f, k, dx=0, dy=0):
    """Scale the whole drawing about the middle, for figures that reach past the canvas."""
    g = f'<g transform="translate({256 + dx} {256 + dy}) scale({k}) translate(-256 -256)">'
    f.back, f.body = [[g + "".join(part) + "</g>"] for part in (f.back, f.body)]
    return f


def golem_fragment():
    """The hand has found out where its mouth is."""
    f = Figure()
    stone, amber, ember, deep, pale = "#9090A8", "#FFB03A", "#D9541E", "#5E5C78", "#FFE9A0"

    def slab(s, col=stone, cracks=(), shade=(10, 11)):
        f.shape(s, col, shade=shade, inner="".join(L(c, 4, deep) for c in cracks))

    # Fingers, hooked and coming down. Base, middle, tip, nail.
    fingers = (
        ("106,270! 168,240! 150,150! 84,150! 66,196!", "82,164! 152,160! 146,84! 96,56! 56,92!", "60,100! 132,92! 128,60! 96,18! 28,40! 22,92! 40,126!", "26,78! 62,72! 66,112! 48,146! 28,118!"),
        ("160,240! 238,226! 232,124! 170,112! 148,160!", "164,132! 236,126! 238,44! 188,14! 152,58!", "158,64! 238,56! 232,10! 196,-34! 132,-20! 126,34!", "128,20! 168,14! 172,54! 152,90! 132,60!"),
        ("240,226! 318,240! 336,160! 310,112! 250,122!", "246,126! 318,134! 338,62! 306,12! 254,38!", "252,52! 332,68! 370,36! 362,-20! 300,-36! 258,4!", "326,16! 366,24! 362,64! 342,94! 322,56!"),
        ("316,244! 378,276! 430,204! 412,154! 346,150!", "342,160! 414,168! 446,100! 408,56! 352,80!", "362,92! 436,110! 482,94! 480,38! 410,14! 366,52!", "440,70! 478,78! 474,120! 454,148! 438,112!"))
    for a, b, c, nail in fingers:
        slab(a, dark(stone, .12))
        slab(b)
        slab(c, light(stone, .1))
        f.shape(nail, light(stone, .45), shade=(4, 5), line=4.5)
    # Thumb, swinging in from the side.
    slab("384,300! 440,262! 496,300! 480,362! 400,384!", dark(stone, .1))
    slab("436,274! 508,298! 548,238! 520,186! 466,200!")
    f.shape("470,206! 516,190! 510,146! 484,122! 460,158!", light(stone, .45), shade=(4, 5), line=4.5)
    # Rubble and the broken wrist it stands on.
    f.glow(256, 410, 96, amber, .4)
    slab("150,392! 366,392! 398,500! 116,500!", dark(stone, .15), cracks=("170,440 200,456 190,490", "340,430 326,456 344,480"))
    f.shape("120,478! 170,448! 200,476! 246,440! 290,474! 332,446! 394,480! 398,504! 116,504!", ember, shade=NO, rim=NO, inner=S("140,490! 172,466! 202,490! 246,458! 290,488! 334,464! 380,494! 380,510! 140,510!", amber))
    # Palm.
    slab("88,262! 160,222! 256,214! 352,226! 420,282! 414,360! 370,424! 260,446! 144,424! 96,350!", shade=(15, 17), cracks=("108,270 134,290 126,322", "392,300 372,318 384,344", "330,236 318,256", "160,410 172,392"))
    # Eye, wide open, hunting.
    f.glow(256, 282, 130, amber, .45)
    f.shape("148,286! 184,246 256,230 328,246 364,286! 322,318 256,328 190,318", "#3E2A3A", shade=NO, rim=NO)
    f.shape(oval(256, 280, 42), amber, shade=(6, 7), inner=S(oval(256, 280, 29), pale) + S("251,240! 261,240! 266,280 261,320! 251,320! 246,280", INK) + S(oval(240, 262, 8), "#FFFFFF"))
    slab("124,264! 178,216! 256,254! 334,216! 388,264! 330,254! 256,284! 182,254!", dark(stone, .1), shade=(5, 7))
    # Mouth split across the heel of the hand.
    f.shape("122,340! 176,352! 256,342! 336,352! 392,336! 372,396! 316,420! 256,410! 196,420! 140,396!", "#5A1C22", shade=NO, rim=NO, inner=S("150,398! 190,376! 256,384! 322,376! 366,398! 320,430! 190,430!", ember) + S("190,412! 256,394! 322,412! 256,424!", amber))
    for s in ("136,342! 166,350! 158,380!", "174,351! 208,347! 194,384!", "216,346! 250,342! 236,376!", "262,342! 298,347! 280,380!", "306,348! 338,351! 326,388!", "346,350! 378,340! 362,376!",
              "160,408! 188,418! 180,388!", "204,418! 238,412! 220,384!", "276,412! 310,418! 294,386!", "324,418! 352,406! 334,386!"):
        f.shape(s, light(stone, .5), shade=(4, 3), rim=NO, line=4.5)
    # What used to be the floor.
    for s, c in (("40,446! 92,412! 140,440! 132,506! 30,506!", stone), ("372,450! 420,416! 480,444! 490,506! 368,506!", stone), ("-6,470! 30,452! 54,480! 44,506! -12,506!", dark(stone, .2)), ("470,474! 506,456! 532,484! 528,506! 462,506!", dark(stone, .2)),
                 ("22,330! 54,316! 66,346! 34,360!", stone), ("440,392! 470,384! 476,410! 452,416!", stone), ("-10,232! 14,222! 22,246! 0,252!", dark(stone, .15))):
        slab(s, c, shade=(7, 8))
    return f


def artisan_trial():
    """Deadline day: every drawer is open and everything sharp is out."""
    f = Figure()
    wood, steel, gold, cyan, red, blade = "#B8743F", "#7C9BBC", "#F0BC4A", "#7FE7FF", "#D2503C", "#D5DEEE"
    far = dark(wood, .3)
    # Circular saw rising behind the shoulders.
    f.turn(8, 330, 150)
    f.shape(burst(330, 150, 168, 138, 20, 0, .09), blade, shade=(9, 10), inner=S(oval(330, 150, 112), light(blade, .4), .5) + f'<path d="{oval(330, 150, 96)}" fill="none" stroke="#8C9ABF" stroke-width="5"/>')
    f.turn()
    # Hind legs braced.
    f.shape(ribbon("236,386 170,408 176,468", [60, 52, 42]), far, shade=(7, 9))
    f.shape("138,456! 208,456! 224,498! 122,498!", dark(steel, .25), shade=(6, 8))
    f.shape(ribbon("366,384 430,410 414,468", [62, 54, 44]), wood, shade=(7, 9))
    f.shape(oval(424, 414, 17), gold, shade=(4, 5), line=4.5)
    f.shape("380,456! 450,456! 468,498! 366,498!", steel, shade=(6, 8))
    # Far arm: hand saw.
    f.shape(ribbon("380,200 452,212 480,142", [52, 46, 36]), far, shade=(7, 9))
    f.shape(oval(452, 208, 16), gold, shade=(4, 4), line=4.5)
    f.turn(14, 486, 110)
    teeth = " ".join(f"{454 - i * .8 - (9 if i % 2 else 0):.0f},{70 - i * 11}!" for i in range(13))
    f.shape(teeth + " 470,-66! 516,72!", blade, shade=(5, 4), inner=L("474,-40 496,60", 4, "#8C9ABF"))
    f.shape("446,66! 524,66! 532,100 520,136 486,146 454,132 444,100", red, shade=(6, 7), inner=S("470,94 502,92 506,112 488,122 470,114", INK))
    f.turn()
    f.shape("464,126 488,112 512,126 514,152 494,168 468,160 456,144", steel, shade=(5, 6), line=4.5, inner=L("474,128 500,132", 4) + L("470,142 500,147", 4))
    # Cabinet body, reared up; bench top along its back.
    f.shape("394,168! 432,182! 420,412! 384,410!", light(wood, .15), shade=(6, 8), inner=L("410,196 402,390", 4, dark(wood, .4)))
    f.shape("198,170! 396,164! 390,410! 208,412!", wood, shade=(14, 14), inner=L("214,180 220,404", 5, dark(wood, .5)))
    # Drawers shot open, contents pointing outward.
    for y, dx in ((262, 0), (338, 22)):
        x = 172 - dx
        for s, c in ((f"{x + 20},{y}! {x + 26},{y - 36}! {x + 38},{y - 36}! {x + 42},{y}!", cyan), (f"{x + 62},{y}! {x + 66},{y - 28}! {x + 60},{y - 40}! {x + 88},{y - 40}! {x + 82},{y - 28}! {x + 84},{y}!", steel), (f"{x + 108},{y}! {x + 116},{y - 44}! {x + 126},{y}!", blade), (f"{x + 142},{y}! {x + 142},{y - 32}! {x + 156},{y - 32}! {x + 156},{y}!", gold)):
            f.shape(s, c, shade=(4, 2), line=4.5)
        f.shape(f"{x},{y - 4}! {x + 196},{y - 4}! {x + 206},{y + 10}! {x - 10},{y + 10}!", dark(wood, .55), shade=NO, rim=NO)
        f.shape(f"{x - 10},{y + 6}! {x + 206},{y + 6}! {x + 200},{y + 54}! {x - 4},{y + 54}!", light(wood, .16), shade=(7, 9))
        f.shape(ribbon(f"{x + 62},{y + 26} {x + 98},{y + 38} {x + 134},{y + 26}", [9, 11, 9]), gold, shade=(2, 3), line=4.5)
    # Screw neck.
    f.shape(ribbon("286,206 238,150", [66, 62]), dark(steel, .3), shade=(5, 7), inner="".join(L(f"{214 + i * 14},{186 + i * 13} {256 + i * 14},{140 + i * 13}", 6, dark(steel, .6)) for i in range(-2, 5)))
    # Vise head, jaws at full travel.
    f.turn(-10, 170, 140)
    f.shape(ribbon("172,60 172,212", [34, 34]), blade, shade=(7, 0), inner="".join(L(f"150,{y} 194,{y - 8}", 5, "#7A8AAA") for y in range(96, 206, 12)))
    f.shape("56,210! 80,198! 262,198! 286,212! 280,254! 254,278! 92,278! 62,254!", steel, shade=(10, 12), inner=L("70,238 274,238", 5, dark(steel, .5)))
    f.shape("48,24! 78,-8! 258,-8! 288,24! 292,76! 272,100! 66,100! 44,76!", steel, shade=(13, 14), inner=L("52,80 286,80", 5, dark(steel, .5)))
    f.shape("62,92! 276,92! 270,110! " + " ".join(f"{270 - i * 14},{110 if i % 2 == 0 else 142}!" for i in range(1, 14)) + " 66,110!", blade, shade=(3, 5), line=4.5)
    f.shape("72,216! 270,216! 264,200! " + " ".join(f"{264 - i * 14},{200 if i % 2 == 0 else 170}!" for i in range(1, 14)) + " 74,200!", blade, shade=(3, 5), line=4.5)
    for x in (112, 222):
        f.glow(x, 44, 48, cyan, .5)
        f.shape(oval(x, 44, 27), "#24364E", shade=NO, rim=NO, inner=S(oval(x, 46, 18), cyan) + S(oval(x - 3, 50, 8), INK))
    f.shape("66,4! 156,34! 152,54! 64,28!", dark(steel, .45), shade=(3, 4), line=4.5)
    f.shape("270,4! 180,34! 184,54! 272,28!", dark(steel, .45), shade=(3, 4), line=4.5)
    f.shape(ribbon("170,-6 170,-32", [24, 24]), blade, shade=(5, 0), line=4.5)
    f.shape(ribbon("96,-26 244,-40", [16, 16]), gold, shade=(2, 5), line=4.5)
    for x, y in ((92, -26), (248, -40)):
        f.shape(oval(x, y, 15), red, shade=(4, 4), line=4.5)
    f.turn()
    # Near arm: the mallet, on its way down.
    f.shape(ribbon("232,272 130,342 50,302", [56, 52, 38]), wood, shade=(8, 10))
    f.shape(oval(126, 330, 18), gold, shade=(4, 5), line=4.5)
    f.turn(-28, 40, 290)
    f.shape(box(30, 196, 20, 172), gold, shade=(6, 0))
    f.shape("-26,136! 104,136! 112,150! 112,196! 104,210! -26,210! -34,196! -34,150!", steel, shade=(10, 12), inner=L("-10,136 -10,210", 6, dark(steel, .45)) + L("88,136 88,210", 6, dark(steel, .45)))
    f.shape("16,280 36,266 62,274 68,302 54,324 26,322 12,304", steel, shade=(5, 7), line=4.5, inner="".join(L(f"14,{y} 44,{y + 2}", 4) for y in (284, 298, 311)))
    f.turn()
    return shrink(f, .84, 14, 22)


def digital_craftsman():
    """It stopped waiting for input and came through the glass."""
    f = Figure()
    case, cyan, magenta, cable, grip, deep = "#E3D6B4", "#35CDE6", "#FF4FA8", "#3F7F9C", "#F2F6FA", "#123A52"
    # Cables lashing, tools still in hand.
    for s in ("150,20 70,40 24,-20", "362,20 442,40 488,-20", "150,110 50,160 -14,104", "362,110 462,160 526,104"):
        f.shape(ribbon(s, [28, 26, 22]), cable, shade=(5, 6))
    f.turn(-20, 24, -30)
    f.shape(box(16, -112, 17, 104), "#FFD24A", shade=(5, 0), line=4.5)
    f.shape("16,-112! 24,-148! 33,-112!", "#F6E2BE", shade=NO, rim=NO, line=4.5, inner=S("18,-126! 24,-148! 31,-126!", INK))
    f.turn(20, 488, -30)
    f.shape("479,12! 480,-62! 458,-80 456,-108 472,-124! 475,-94! 497,-94! 500,-124! 516,-108 514,-80 494,-62! 495,12!", "#B9C7DB", shade=(5, 6))
    f.turn(-26, -14, 96)
    f.shape(box(-21, 46, 14, 74), "#D9803C", shade=(4, 0), line=4.5)
    f.shape("-29,50! 1,50! 3,22 -14,-12! -31,22", magenta, shade=(4, 5), line=4.5)
    f.turn(18, 526, 96)
    f.shape("490,18! 554,18! 564,28! 564,92! 490,92!", "#4A6AD0", shade=(5, 6), inner=S(box(506, 18, 38, 24), "#D5DEEE") + S(box(528, 22, 9, 16), INK) + S(box(502, 56, 50, 36), "#F7F2E2"))
    f.turn()
    for x, y, a in ((26, -24, -20), (486, -24, 20), (-14, 100, -26), (526, 100, 18)):
        f.turn(a, x, y)
        f.shape(f"{x - 22},{y - 13} {x},{y - 20} {x + 22},{y - 13} {x + 24},{y + 11} {x},{y + 22} {x - 24},{y + 11}", grip, shade=(4, 5), line=4.5, inner="".join(L(f"{x + q},{y - 15} {x + q},{y + 4}", 4) for q in (-9, 3, 14)))
    f.turn()
    # The computer it used to be.
    f.shape("132,-76! 156,-104! 356,-104! 380,-76!", dark(case, .3), shade=NO, rim=(3, 4))
    f.shape("112,-62! 130,-80! 382,-80! 400,-62! 408,196! 390,216! 122,216! 104,196!", case, shade=(15, 16), inner=L("384,-80 368,-44 386,-20 366,16", 6, dark(case, .65)) + L("106,150 126,138 118,112", 6, dark(case, .65)))
    f.shape("138,-40! 152,-54! 360,-54! 374,-40! 380,180! 366,196! 146,196! 132,180!", deep, shade=NO, rim=NO, inner="".join(S(box(120, y, 280, 3), "#1F5674") for y in range(-50, 196, 12)))
    f.glow(256, 70, 170, cyan, .7)
    for s in ("138,-40! 214,-54! 170,-20! 176,16! 148,20! 136,60!", "374,-40! 316,-54! 334,-14! 366,-8! 352,30! 377,70!", "232,-54! 290,-54! 258,-18!"):
        f.shape(s, "#A8E4F6", shade=(4, 5), line=4.5, inner=L(s.split()[0] + " " + s.split()[2], 4, "#FFFFFF"))
    # Neck of loose code, still streaming out of the tube.
    neck = ("...######...", "..########..", "..########..", ".##########.", ".##########.")
    f.shape(pixels(neck, 172, 88, 14), dark(cyan, .25), shade=NO, rim=(4, 4))
    # Arms over the edge, claws down.
    arm = ("......#####", "....#######", "...########", "..#####....", "..####.....", ".######....", "########...", "########...", "########...", "##.##.##...", "##.##.##...", "##.##.##...", "ww.ww.ww...", "w..w..w....")
    for x, rows in ((-32, arm), (390, tuple(row[::-1] for row in arm))):
        f.shape(pixels(rows, x + 9, 254, 14), magenta, shade=NO, rim=NO, line=6)
        f.shape(pixels(rows, x, 248, 14), cyan, shade=(9, 10), deep=.35, inner=S(pixels(rows, x, 248, 14, lambda ch: ch == "w"), "#FFFFFF"))
    # Jaw: the keyboard, unhinged.
    f.shape("132,300! 380,300! 372,420! 140,420!", "#2A1248", shade=NO, rim=NO, inner=S(box(178, 356, 156, 70), magenta) + S(box(248, 356, 14, 70), "#C22F7C"))
    f.shape("84,404! 150,418! 256,424! 362,418! 428,404! 440,452! 366,480! 256,488! 146,480! 72,452!", case, shade=(8, 12),
            inner="".join(S(box(94 + k * 27.6, 430 + r * 20 + 12 - 14 * abs((k - 5.5) / 5.5) ** 2, 21, 14), "#FFFFFF" if (r, k) != (1, 3) else cyan) for r in range(2) for k in range(12)))
    for k in range(7):
        x = 134 + k * 36
        f.shape(f"{x},{420 - abs(k - 3) * 2}! {x + 28},{420 - abs(k - 3) * 2}! {x + 25},{384 - (k % 2) * 8}! {x + 3},{384 - (k % 2) * 8}!", "#FFFFFF", shade=(5, 3), rim=NO, line=4.5)
    # The face, now with depth.
    rows = ("##................##", "###..............###", ".####..........####.", ".##################.", "####################", "##oo############oo##", "##oooo########oooo##", "##ooooo######ooooo##", "##owwooo####ooowwo##", "##owmooo####ooomwo##",
            "###oooo##dd##oooo###", "#########dd#########", "####################", "###tt.tt.tt.tt.tt###", "###tt.tt.tt.tt.tt###", "###..............###", "##................##")
    parts = {"o": deep, "w": "#FFFFFF", "m": magenta, "d": "#1C93B4", "t": "#FFFFFF"}
    f.shape(pixels(rows, 128, 108, 14), magenta, shade=NO, rim=NO, line=6)
    f.shape(pixels(rows, 116, 102, 14), cyan, shade=(12, 14), deep=.35, inner="".join(S(pixels(rows, 116, 102, 14, lambda ch, k=k: ch == k), v) for k, v in parts.items()))
    # Pixels it shed on the way out.
    for x, y, s, col in ((96, 226, 14, cyan), (420, 214, 14, magenta), (40, 214, 12, magenta), (462, 230, 12, cyan), (252, 6, 12, magenta), (200, 40, 12, cyan), (322, 34, 14, cyan)):
        f.shape(box(x, y, s, s), col, shade=NO, rim=NO, line=4)
    return shrink(f, .8, 0, 52)


FIGURES = {
    "boss_stone_golem_shard": golem_fragment,
    "boss_artisan_trial": artisan_trial,
    "boss_digital_craftsman": digital_craftsman,
}
