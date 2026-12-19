"""노트 디자인 공통 요소 — 기출은 분홍 노트(pink), 일반(찌릿이)은 초록 노트(green)

    import notebook as nb; nb.use('green'); from notebook import *
    run(..., theme=nb.theme())
"""
import math
from engine import *

NAVY = (29, 42, 66); STICKY = (248, 217, 92); STICKY_SH = (214, 178, 70)
STAMP = (226, 72, 72); MINT = (110, 205, 140); PEN = (220, 50, 60); PAPER = (255, 251, 252)
BLUE_INK = (40, 80, 170); BLUE_LINE = (77, 120, 200)

PALETTES = {
    'pink':  dict(bg=(249, 229, 234), line=(236, 211, 219), margin=(214, 186, 222), shadow=(225, 200, 210), sub=(120, 100, 140)),
    'green': dict(bg=(226, 243, 231), line=(203, 228, 211), margin=(150, 200, 170), shadow=(190, 215, 200), sub=(60, 110, 85)),
}
P = dict(PALETTES['pink'])
def use(kind):
    P.clear(); P.update(PALETTES[kind])

def notebook_bg():
    im = Image.new('RGB', (W, H), P['bg']); d = ImageDraw.Draw(im)
    for y in range(40, H, 64): d.line((0, y, W, y), fill=P['line'], width=2)
    d.line((70, 0, 70, H), fill=P['margin'], width=3)
    return im

def theme():
    return dict(bg=notebook_bg(), hdr_main=NAVY, hdr_sub=P['sub'], bar=STAMP, sub_fill=NAVY)

def _fit(texts, size, maxw):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    while size > 20 and max(d.textlength(t, font=F(size)) for t in texts) > maxw: size -= 2
    return size

def sticky(lines, sub, size=96):
    def f():
        size_ = _fit(lines, size, 860); return _sticky(lines, sub, size_)
    return f

def _sticky(lines, sub, size):
    h = 60 + len(lines) * int(size * 1.15) + 70
    im, d = layer(h + 14)
    rr(d, (78, 12, 1002, h + 12), 28, fill=STICKY_SH); rr(d, (78, 0, 1002, h), 28, fill=STICKY)
    for k, ln in enumerate(lines):
        ctext(d, (540, 40 + int(size * 1.15) * (k + .5)), ln, size, INK)
    ctext(d, (540, h - 50), sub, 38, (45, 38, 30))
    return im

def stamp(txt, x=640, rot=7, size=46):
    def f():
        s, sd = layer(170)
        tw = sd.textlength(txt, font=F(size))
        rr(sd, (x - tw / 2 - 34 + 6, 53, x + tw / 2 + 34 + 6, 143), 18, fill=(150, 120, 130, 140))
        rr(sd, (x - tw / 2 - 34, 45, x + tw / 2 + 34, 135), 18, fill=STAMP)
        ctext(sd, (x, 90), txt, size, (255, 255, 255))
        return s.rotate(rot, resample=Image.BICUBIC, center=(x, 90))
    return f

def rich(d, cx, cy, segs, size):
    tot = sum(d.textlength(t, font=F(size)) for t, _ in segs); x = cx - tot / 2
    for t, c in segs:
        d.text((x, cy), t, font=F(size), fill=c, anchor='lm'); x += d.textlength(t, font=F(size))

W_ = (255, 255, 255)
def navy_box(rows, size=66):
    """rows: [[(텍스트, 색), ...], ...]"""
    def f():
        sz = _fit([''.join(t for t, _ in r) for r in rows], size, 900)
        h = 50 + len(rows) * int(sz * 1.3)
        im, d = layer(h + 4); rr(d, (60, 0, 1020, h), 30, fill=NAVY)
        for k, segs in enumerate(rows): rich(d, 540, 25 + int(sz * 1.3) * (k + .5), segs, sz)
        return im
    return f

def formula(txt, size=52, h=130):
    def f():
        im, d = layer(h + 4); rr(d, (90, 0, 990, h), 24, fill=NAVY, outline=MINT, width=8)
        ctext(d, (540, h // 2), txt, size, W_); return im
    return f

def paper(h, outline=NAVY):
    im, d = layer(h + 10)
    rr(d, (72, 10, 1008, h + 8), 26, fill=P['shadow']); rr(d, (66, 0, 1002, h), 26, fill=PAPER, outline=outline, width=5)
    return im, d

def answer_card(wrong, fix=None, who='카피바라의 답'):
    def f():
        im, d = paper(190)
        ctext(d, (110, 52), who, 32, P['sub'], 'lm')
        ctext(d, (110, 125), wrong, 46, NAVY, 'lm')
        if fix:
            tw = d.textlength(wrong, font=F(46))
            d.line((100, 128, 120 + tw, 118), fill=PEN, width=7)
            fw = d.textlength(fix, font=F(30))
            rr(d, (980 - fw - 40, 22, 980, 82), 16, fill=STAMP); ctext(d, (980 - fw / 2 - 20, 52), fix, 30, W_)
        return im
    return f

def varrow(d, p0, p1, col, w=8):
    d.line((p0, p1), fill=col, width=w)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); s = 26
    d.polygon([p1, (p1[0] - s * math.cos(a - .4), p1[1] - s * math.sin(a - .4)), (p1[0] - s * math.cos(a + .4), p1[1] - s * math.sin(a + .4))], fill=col)

def nb_row(cells, header=False, hl=None, h=96, size=36, xs=(80, 300, 650, 1000)):
    def f():
        im, d = layer(h)
        for k in range(len(cells)):
            fill = NAVY if header else PAPER
            if hl == k: fill = (255, 240, 170)
            d.rectangle((xs[k], 0, xs[k + 1], h - 1), fill=fill, outline=NAVY, width=3)
            col = W_ if header else (PEN if hl == k else NAVY)
            ctext(d, ((xs[k] + xs[k + 1]) // 2, h // 2), cells[k], size, col)
        return im
    return f

def tab(txt):
    def f():
        im, d = layer(96); tw = d.textlength(txt, font=F(48))
        rr(d, (540 - tw / 2 - 40, 8, 540 + tw / 2 + 40, 92), 20, fill=STICKY_SH)
        rr(d, (540 - tw / 2 - 40, 0, 540 + tw / 2 + 40, 84), 20, fill=STICKY); ctext(d, (540, 42), txt, 48, INK); return im
    return f

def drow(segs, size=46, box=None):
    def f():
        im, d = layer(80)
        if box: rr(d, (100, 4, 980, 76), 16, fill=box)
        rich(d, 540, 40, segs, size); return im
    return f

def deriv_paper(title, h=390):
    def f():
        im, d = paper(h); ctext(d, (110, 40), title, 28, P['sub'], 'lm'); return im
    return f
