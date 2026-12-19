"""전기 삼총사 오답노트 #2 — Y결선 선간전압은 왜 √3배?   python3 render.py [--preview 3,20]
디자인: 오답노트 #1(콘덴서 직렬)과 같은 분홍 노트 배경 · 노란 포스트잇 · 빨간 도장 · 남색 문제 박스 · 초록 공식 박스"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

HERE = os.path.dirname(os.path.abspath(__file__))
PINK = (249, 229, 234); LINE = (236, 211, 219); MARGIN = (214, 186, 222)
NAVY = (29, 42, 66); STICKY = (248, 217, 92); STICKY_SH = (214, 178, 70)
STAMP = (226, 72, 72); MINT = (110, 205, 140); PEN = (220, 50, 60); PAPER = (255, 251, 252)
PURP = (120, 100, 140)

LINES = [
    ('peng', '오답노트 2번! 오늘은 Y결선 선간전압! 시험에 진짜 자주 나와!'),
    ('eel',  '문제! Y결선에서 상전압이 220V면, 선간전압은?'),
    ('capy', '음... 선이 두 개니까... 두 배... 440V~'),
    ('peng', '땡! 정답은 약 380V! 두 배가 아니라 √3배야!'),
    ('eel',  '헷갈리는 이유! 상전압은 코일 하나에 걸린 전압, 선간전압은 선과 선 사이 전압이거든!'),
    ('peng', '선 사이엔 코일 두 개가 걸리는데, 두 전압의 방향이 120° 어긋나 있어!'),
    ('eel',  '그래서 그냥 더하면 안 돼! 화살표로 계산하면 √3배, 약 1.73배!'),
    ('peng', '220 × 1.73 ≈ 380! 우리 집 220V, 공장 380V가 바로 이거야!'),
    ('eel',  '짝꿍 공식! Y결선은 전압이 √3배, Δ결선은 전류가 √3배!'),
    ('peng', 'Y는 전압, Δ는 전류! √3 붙는 자리만 기억하자!'),
]

def notebook_bg():
    im = Image.new('RGB', (W, H), PINK); d = ImageDraw.Draw(im)
    for y in range(40, H, 64): d.line((0, y, W, y), fill=LINE, width=2)
    d.line((70, 0, 70, H), fill=MARGIN, width=3)
    return im

# ---------- 노트 디자인 요소 ----------
def sticky(lines, sub, size=96):
    def f():
        h = 60 + len(lines) * int(size * 1.15) + 70
        im, d = layer(h + 14)
        rr(d, (78, 12, 1002, h + 12), 28, fill=STICKY_SH); rr(d, (78, 0, 1002, h), 28, fill=STICKY)
        for k, ln in enumerate(lines):
            ctext(d, (540, 40 + int(size * 1.15) * (k + .5)), ln, size, INK)
        ctext(d, (540, h - 50), sub, 38, (45, 38, 30))
        return im
    return f

def stamp(txt, x=640, rot=7, size=46):
    def f():
        im, d = layer(170)
        s, sd = layer(170)
        tw = sd.textlength(txt, font=F(size))
        rr(sd, (x - tw / 2 - 34 + 6, 45 + 8, x + tw / 2 + 34 + 6, 135 + 8), 18, fill=(180, 120, 130, 160))
        rr(sd, (x - tw / 2 - 34, 45, x + tw / 2 + 34, 135), 18, fill=STAMP)
        ctext(sd, (x, 90), txt, size, (255, 255, 255))
        return s.rotate(rot, resample=Image.BICUBIC, center=(x, 90))
    return f

def rich(d, cx, cy, segs, size):
    tot = sum(d.textlength(t, font=F(size)) for t, _ in segs); x = cx - tot / 2
    for t, c in segs:
        d.text((x, cy), t, font=F(size), fill=c, anchor='lm'); x += d.textlength(t, font=F(size))

def navy_box(rows, size=66):
    """rows: [[(텍스트, 색), ...], ...]"""
    def f():
        h = 50 + len(rows) * int(size * 1.3)
        im, d = layer(h + 4); rr(d, (60, 0, 1020, h), 30, fill=NAVY)
        for k, segs in enumerate(rows): rich(d, 540, 25 + int(size * 1.3) * (k + .5), segs, size)
        return im
    return f

def formula(txt, size=52, h=130):
    def f():
        im, d = layer(h + 4); rr(d, (90, 0, 990, h), 24, fill=NAVY, outline=MINT, width=8)
        ctext(d, (540, h // 2), txt, size, (255, 255, 255)); return im
    return f

def paper(h, outline=NAVY):
    im, d = layer(h + 10)
    rr(d, (72, 10, 1008, h + 8), 26, fill=(225, 200, 210)); rr(d, (66, 0, 1002, h), 26, fill=PAPER, outline=outline, width=5)
    return im, d

def answer_card(fixed):
    def f():
        im, d = paper(190)
        ctext(d, (110, 52), '카피바라의 답', 32, PURP, 'lm')
        ctext(d, (110, 125), '선이 2개니까 220 × 2 = 440V', 46, NAVY, 'lm')
        if fixed:
            tw = d.textlength('선이 2개니까 220 × 2 = 440V', font=F(46))
            d.line((100, 128, 120 + tw, 118), fill=PEN, width=7)
            rr(d, (640, 22, 980, 82), 16, fill=STAMP); ctext(d, (810, 52), '정답 ≈ 380V (√3배)', 30, (255, 255, 255))
        return im
    return f

def coil(d, p0, p1, col, w=6, n=5):
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; px, py = -uy, ux
    a, b = .3, .75; pts = [(x0, y0), (x0 + ux * L * a, y0 + uy * L * a)]
    for k in range(1, 2 * n):
        t = a + (b - a) * k / (2 * n); s = 22 if k % 2 else -22
        pts.append((x0 + ux * L * t + px * s, y0 + uy * L * t + py * s))
    pts += [(x0 + ux * L * b, y0 + uy * L * b), (x1, y1)]
    d.line(pts, fill=col, width=w, joint='curve')

def y_diagram():
    im, d = paper(600)
    ctext(d, (540, 50), 'Y결선 (별 모양)', 40, NAVY)
    c = (430, 340); R = 220; tips = {}
    for name, ang in (('a', -90), ('b', 150), ('c', 30)):
        t = (c[0] + R * math.cos(math.radians(ang)), c[1] + R * math.sin(math.radians(ang)))
        coil(d, c, t, (77, 120, 200) if name == 'a' else (120, 130, 150)); tips[name] = t
        d.ellipse((t[0] - 16, t[1] - 16, t[0] + 16, t[1] + 16), fill=NAVY)
    d.ellipse((c[0] - 12, c[1] - 12, c[0] + 12, c[1] + 12), fill=NAVY); ctext(d, (c[0] - 40, c[1] + 4), 'N', 30, NAVY)
    # 선간전압 (a-b 사이 점선)
    (ax, ay), (bx, by) = tips['a'], tips['b']
    for k in range(14):
        if k % 2: continue
        p, q = k / 14, (k + 1) / 14
        d.line((ax + (bx - ax) * p, ay + (by - ay) * p, ax + (bx - ax) * q, ay + (by - ay) * q), fill=PEN, width=7)
    rr(d, (650, 170, 990, 270), 18, fill=(230, 240, 255), outline=(77, 120, 200), width=4)
    ctext(d, (820, 202), '상전압', 34, (40, 80, 170)); ctext(d, (820, 245), '코일 1개 = 220V', 26, NAVY)
    rr(d, (650, 300, 990, 400), 18, fill=(255, 232, 235), outline=PEN, width=4)
    ctext(d, (820, 332), '선간전압', 34, PEN); ctext(d, (820, 375), '선과 선 사이 = ?', 26, NAVY)
    ctext(d, (820, 470), '선 사이엔 코일 2개!', 32, NAVY)
    return im

PC, PL = (430, 420), 230
def _tip(ang): return (PC[0] + PL * math.cos(math.radians(ang)), PC[1] - PL * math.sin(math.radians(ang)))
def varrow(d, p0, p1, col, w=8):
    d.line((p0, p1), fill=col, width=w)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); s = 26
    d.polygon([p1, (p1[0] - s * math.cos(a - .4), p1[1] - s * math.sin(a - .4)), (p1[0] - s * math.cos(a + .4), p1[1] - s * math.sin(a + .4))], fill=col)

def phasor():
    im, d = paper(600)
    ctext(d, (540, 50), '전압을 화살표로 그리면', 40, NAVY)
    a, b = _tip(90), _tip(210)
    varrow(d, PC, a, (77, 120, 200)); varrow(d, PC, b, (77, 120, 200))
    ctext(d, (a[0] + 50, a[1] + 10), 'Va 220V', 32, (40, 80, 170), 'lm'); ctext(d, (b[0] - 10, b[1] + 40), 'Vb 220V', 32, (40, 80, 170))
    d.arc((PC[0] - 70, PC[1] - 70, PC[0] + 70, PC[1] + 70), 150 - 360, -90, fill=STAMP, width=5)
    ctext(d, (PC[0] + 62, PC[1] - 28), '120°', 34, STAMP)
    rr(d, (700, 200, 990, 300), 18, fill=(230, 240, 255), outline=(77, 120, 200), width=4)
    ctext(d, (845, 250), '방향이 다르다!', 32, (40, 80, 170))
    return im

def phasor_diff():
    im, d = layer(610)
    a, b = _tip(90), _tip(210)
    off = 10  # paper() 위쪽 여백 보정 없음(같은 y에 겹침)
    varrow(d, b, a, PEN, 10)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    ctext(d, (mx - 120, my - 20), '선간전압', 34, PEN)
    rr(d, (700, 340, 990, 470), 18, fill=(255, 232, 235), outline=PEN, width=4)
    ctext(d, (845, 380), '길이 = √3배', 38, PEN); ctext(d, (845, 435), '≈ 1.73배', 32, NAVY)
    return im

def house_factory():
    im, d = paper(300)
    for x, name, v, kind, col in ((110, '우리 집', '220V', '상전압', (77, 120, 200)), (560, '공장', '380V', '선간전압', PEN)):
        if x < 500:
            d.polygon([(x + 30, 150), (x + 110, 80), (x + 190, 150)], fill=col); d.rectangle((x + 50, 150, x + 170, 240), fill=col)
            d.rectangle((x + 95, 190, x + 125, 240), fill=PAPER)
        else:
            d.rectangle((x + 20, 150, x + 200, 240), fill=col)
            d.polygon([(x + 20, 150), (x + 80, 110), (x + 80, 150), (x + 140, 110), (x + 140, 150), (x + 200, 110), (x + 200, 150)], fill=col)
            d.rectangle((x + 160, 60, x + 185, 120), fill=col)
        ctext(d, (x + 330, 110), name, 38, NAVY); ctext(d, (x + 330, 170), v, 56, col); ctext(d, (x + 330, 230), kind, 28, PURP)
    return im

def nb_row(cells, header=False, hl=None, h=96, size=36):
    xs = [80, 300, 650, 1000]
    def f():
        im, d = layer(h)
        for k in range(3):
            fill = NAVY if header else PAPER
            if hl == k: fill = (255, 240, 170)
            d.rectangle((xs[k], 0, xs[k + 1], h - 1), fill=fill, outline=NAVY, width=3)
            col = (255, 255, 255) if header else (PEN if hl == k else NAVY)
            ctext(d, ((xs[k] + xs[k + 1]) // 2, h // 2), cells[k], size, col)
        return im
    return f

def tab(txt):
    def f():
        im, d = layer(96); tw = d.textlength(txt, font=F(48))
        rr(d, (540 - tw / 2 - 40, 8, 540 + tw / 2 + 40, 92), 20, fill=STICKY_SH)
        rr(d, (540 - tw / 2 - 40, 0, 540 + tw / 2 + 40, 84), 20, fill=STICKY); ctext(d, (540, 42), txt, 48, INK); return im
    return f

N = len(LINES)
Q = [[('Y결선 상전압 ', (255, 255, 255)), ('220V', STICKY)], [('선간전압은 ', (255, 255, 255)), ('440?', STICKY), (' 380?', STICKY)]]
BLOCKS = [
    (0, 4, 176, sticky(['Y결선', '선간전압'], '오답노트 #2 · 단골 문제', size=88), 0),
    (0, 4, 452, stamp('440 쓰면 오답!', x=760, rot=7), 0.9),
    (1, 4, 622, navy_box(Q), 0),
    (2, 3, 868, answer_card(False), 0.2),
    (3, 4, 868, answer_card(True), 0),
    (4, 7, 176, tab('헷갈리는 이유'), 0),
    (4, 5, 290, y_diagram, 0.3),
    (5, 7, 290, phasor, 0),
    (6, 7, 290, phasor_diff, 0.6),
    (6, 7, 920, formula('그냥 더하기 ×   화살표 계산 = √3배', 44, 120), 2.0),
    (7, 8, 176, tab('실생활 속 √3'), 0),
    (7, 8, 300, formula('220 × 1.73 ≈ 380V', 60, 140), 0.2),
    (7, 8, 480, house_factory, 2.2),
    (8, N, 176, tab('짝꿍 공식'), 0),
    (8, N, 300, nb_row(['', 'Y결선', 'Δ결선'], header=True), 0.2),
    (8, N, 396, nb_row(['전압', 'V선 = √3 V상', '같다'], hl=1), 0.6),
    (8, N, 492, nb_row(['전류', '같다', 'I선 = √3 I상'], hl=2), 2.6),
    (9, N, 640, sticky(['Y는 전압 √3', 'Δ는 전류 √3'], '이것만 기억!', size=72), 0.2),
]

THEME = dict(bg=notebook_bg(), hdr_main=NAVY, hdr_sub=PURP, bar=STAMP, sub_fill=NAVY)
if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '오답노트 #2 · Y결선 선간전압은 왜 √3배?', 'y_line_voltage_short.mp4',
        header_main='전기기능사 오답노트', gap=0.2, tail=1.2, theme=THEME)
