"""전기기사 이론 (실사 테마) — 회로이론: 최대 전력 전달 조건   python3 render.py [--preview 3,20]
배경: 사용자 제공 AI 생성 이미지(assets/photo/engineers_ref.png). 선임(Aoede) · 신입(Puck)"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = (18, 38, 72); LIME = (196, 232, 36); SKY = (70, 150, 240); CARD = (255, 255, 255)
SOFT = (238, 242, 248); RED = (220, 60, 70); TXT = (30, 40, 60); GRAYT = (110, 120, 140)
OFF = 300                                       # 사진을 아래로 내려 위쪽을 칠판 영역으로 사용

LINES = [
    ('sun', '전기기사 이론! 오늘은 회로이론 단골, 최대 전력 전달 조건이에요.'),
    ('new', '문제! 기전력 100V, 내부저항은 10Ω! 이 전원에 부하 R을 달면, 전력이 최대가 되는 R은?'),
    ('new', '음, 저항이 작을수록 전류가 많이 흐르니까, 0Ω 아닌가요?'),
    ('sun', '아니에요. R이 0이면 부하 전압이 0이라 전력도 0. R이 너무 크면 전류가 거의 안 흘러서, 또 0이에요.'),
    ('new', '그럼 그 사이 어딘가에 최대가 있겠네요!'),
    ('sun', '맞아요. P = E²R ÷ (r + R)². 미분해서 0이 되는 곳은, 부하저항이 내부저항과 같을 때예요.'),
    ('sun', '그래서 R은 10Ω. 최대 전력은 E² ÷ 4r, 10000 ÷ 40, 250W예요.'),
    ('new', '정리! 부하저항이 내부저항과 같을 때 최대 전력! 그리고 이때 효율은 50%!'),
]
CAST_PHOTO = {'sun': dict(name='선임', color=LIME, text=(225, 245, 160)),
              'new': dict(name='신입', color=SKY, text=(175, 212, 255))}

def make_bg():
    bg = Image.new('RGB', (W, H), (246, 248, 251))
    ph = Image.open(os.path.join(ROOT, 'assets', 'photo', 'engineers_ref.png')).convert('RGB').resize((W, H), Image.LANCZOS)
    bg.paste(ph, (0, OFF))
    fade = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fade)
    for y in range(H):
        a = 255 if y < 840 else max(0, int(255 * (1 - (y - 840) / 110)))
        if a: fd.line((0, y, W, y), fill=a)
    bg.paste(Image.new('RGB', (W, H), (246, 248, 251)), (0, 0), fade)
    d = ImageDraw.Draw(bg); d.rectangle((0, 0, W, 150), fill=NAVY); d.rectangle((0, 150, W, 158), fill=LIME)
    return bg

# 말하는 사람 옆 이름표 (얼굴 옆, 판넬과 겹치지 않는 위치)
MARK = {'sun': (40, 1060), 'new': (850, 960)}
def overlay(fr, t, who, speaking):
    if who is None: return
    d = ImageDraw.Draw(fr); x, y = MARK[who]; col = CAST_PHOTO[who]['color']
    rr(d, (x, y, x + 190, y + 64), 32, fill=NAVY, outline=col, width=4)
    ctext(d, (x + 70, y + 32), CAST_PHOTO[who]['name'], 30, (255, 255, 255))
    for k in range(3):
        hgt = 10 + (22 * abs(math.sin(t * 9 + k * 1.3)) if speaking else 4)
        cx = x + 130 + k * 16; d.rectangle((cx, y + 32 - hgt / 2, cx + 8, y + 32 + hgt / 2), fill=col)

# ---------- 칠판 요소 ----------
def card(h, outline=None):
    im, d = layer(h + 10)
    rr(d, (64, 8, 1024, h + 8), 26, fill=(205, 212, 225)); rr(d, (56, 0, 1016, h), 26, fill=CARD, outline=outline or (210, 218, 230), width=3)
    return im, d

def title():
    im, d = layer(260)
    rr(d, (56, 0, 1016, 250), 30, fill=NAVY)
    rr(d, (96, 30, 470, 82), 26, fill=LIME); ctext(d, (283, 56), '전기기사 이론 · 회로이론', 28, NAVY)
    ctext(d, (536, 150), '최대 전력 전달 조건', 78, (255, 255, 255))
    d.rectangle((300, 205, 772, 212), fill=LIME)
    return im

def resistor(d, x0, y, x1, col, w=6):
    n = 6; pts = [(x0, y)]
    for k in range(1, 2 * n):
        pts.append((x0 + (x1 - x0) * k / (2 * n), y + (18 if k % 2 else -18)))
    pts.append((x1, y)); d.line(pts, fill=col, width=w, joint='curve')

def circuit():
    im, d = card(370)
    ctext(d, (536, 44), '기전력 E = 100V · 내부저항 r = 10Ω', 34, TXT)
    L, R_, T, B = 150, 880, 130, 320
    # 전원 박스(점선)
    for x in range(110, 520, 24): d.line((x, 92, x + 12, 92), fill=GRAYT, width=3); d.line((x, 345, x + 12, 345), fill=GRAYT, width=3)
    for y in range(92, 345, 24): d.line((110, y, 110, y + 12), fill=GRAYT, width=3); d.line((520, y, 520, y + 12), fill=GRAYT, width=3)
    ctext(d, (470, 300), '전원', 26, GRAYT)
    d.line((L, T, L, 190), fill=TXT, width=6); d.line((L, 250, L, B), fill=TXT, width=6)
    d.line((L - 40, 190, L + 40, 190), fill=TXT, width=7); d.line((L - 22, 250, L + 22, 250), fill=TXT, width=7)
    ctext(d, (L + 60, 220), 'E', 40, NAVY, 'lm')
    d.line((L, T, 260, T), fill=TXT, width=6); resistor(d, 260, T, 420, NAVY); ctext(d, (340, T + 44), 'r = 10Ω', 30, NAVY)
    d.line((420, T, R_, T), fill=TXT, width=6); d.line((R_, T, R_, 160), fill=TXT, width=6)
    rr(d, (R_ - 34, 160, R_ + 34, 280), 10, fill=(255, 248, 200), outline=(200, 160, 0), width=5)
    d.line((R_ - 60, 270, R_ + 60, 170), fill=RED, width=5); d.polygon([(R_ + 66, 162), (R_ + 40, 170), (R_ + 56, 190)], fill=RED)
    ctext(d, (R_ - 80, 220), '부하 R', 32, RED, 'rm')
    d.line((R_, 280, R_, B), fill=TXT, width=6); d.line((L, B, R_, B), fill=TXT, width=6)
    return im

def answer(fixed):
    def f():
        im, d = card(160, RED if fixed else None)
        ctext(d, (96, 44), '신입의 답', 28, GRAYT, 'lm'); ctext(d, (96, 108), 'R = 0Ω  (전류가 제일 크니까)', 44, TXT, 'lm')
        if fixed:
            d.line((90, 112, 700, 104), fill=RED, width=7)
            rr(d, (740, 22, 990, 76), 16, fill=RED); ctext(d, (865, 49), '전력 = 0W', 30, (255, 255, 255))
        return im
    return f

def extremes():
    im, d = layer(320)
    for x, head, a, b in ((56, 'R → 0', '부하 전압 V = 0', 'P = V·I = 0'), (546, 'R → ∞', '전류 I ≈ 0', 'P = V·I ≈ 0')):
        rr(d, (x + 8, 8, x + 478, 318), 24, fill=(205, 212, 225)); rr(d, (x, 0, x + 470, 310), 24, fill=CARD, outline=(210, 218, 230), width=3)
        rr(d, (x, 0, x + 470, 80), 24, fill=NAVY); d.rectangle((x, 50, x + 470, 80), fill=NAVY)
        ctext(d, (x + 235, 42), head, 44, LIME); ctext(d, (x + 235, 150), a, 36, TXT); ctext(d, (x + 235, 230), b, 40, RED)
    return im

RMAX, PMAX = 60, 280
GX0, GX1, GY0, GY1 = 170, 960, 60, 330
def gx(Rv): return GX0 + (GX1 - GX0) * Rv / RMAX
def gy(Pv): return GY1 - (GY1 - GY0) * Pv / PMAX
def P_of(Rv): return 100 ** 2 * Rv / (10 + Rv) ** 2

def curve():
    im, d = card(390)
    d.line((GX0, GY1, GX1 + 20, GY1), fill=GRAYT, width=3); d.line((GX0, GY0 - 20, GX0, GY1), fill=GRAYT, width=3)
    ctext(d, (GX1 + 30, GY1 + 30), 'R (Ω)', 26, GRAYT, 'rm'); ctext(d, (GX0 - 14, GY0 - 10), 'P (W)', 26, GRAYT, 'rm')
    for Rv in (0, 10, 20, 40, 60): ctext(d, (gx(Rv), GY1 + 26), str(Rv), 24, GRAYT)
    pts = [(gx(Rv / 10), gy(P_of(Rv / 10))) for Rv in range(0, 601)]
    d.line(pts, fill=SKY, width=7)
    ctext(d, (gx(2), GY1 - 40), 'R→0: 0W', 24, RED, 'lm'); ctext(d, (gx(58), gy(P_of(58)) - 34), 'R→∞: 0W 쪽', 24, RED, 'rm')
    return im

def peak():
    im, d = layer(400)
    x, y = gx(10), gy(250)
    for yy in range(int(y), GY1, 16): d.line((x, yy, x, yy + 8), fill=RED, width=4)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=RED)
    rr(d, (x + 30, y - 30, x + 300, y + 26), 14, fill=LIME); ctext(d, (x + 165, y - 2), 'R = r 에서 최대!', 28, NAVY)
    return im

def frow(segs, size=46, box=None, h=86):
    def f():
        im, d = layer(h)
        if box: rr(d, (80, 4, 1000, h - 4), 18, fill=box)
        tot = sum(d.textlength(t, font=F(size)) for t, _ in segs); x = 540 - tot / 2
        for t, c in segs: d.text((x, h // 2), t, font=F(size), fill=c, anchor='lm'); x += d.textlength(t, font=F(size))
        return im
    return f

def big_navy(txt, sub):
    def f():
        im, d = layer(200); rr(d, (56, 0, 1016, 190), 28, fill=NAVY)
        ctext(d, (536, 78), txt, 70, LIME); ctext(d, (536, 150), sub, 30, (210, 220, 240)); return im
    return f

def sum_row(k, label, val, col):
    def f():
        im, d = layer(120)
        rr(d, (64, 8, 1024, 118), 22, fill=(205, 212, 225)); rr(d, (56, 0, 1016, 110), 22, fill=CARD, outline=col, width=5)
        rr(d, (56, 0, 120, 110), 22, fill=col); d.rectangle((90, 0, 120, 110), fill=col); ctext(d, (88, 55), str(k), 40, NAVY if col == LIME else (255, 255, 255))
        ctext(d, (150, 55), label, 38, TXT, 'lm'); ctext(d, (990, 55), val, 46, NAVY, 'rm'); return im
    return f

N = len(LINES)
WH = (255, 255, 255)
BLOCKS = [
    (0, 2, 180, title, 0),
    (1, 3, 460, circuit, 0.2),
    (2, 3, 180, answer(False), 0.2),
    (3, 4, 180, answer(True), 0),
    (3, 4, 380, extremes, 1.4),
    (4, 6, 180, curve, 0),
    (5, 6, 180, peak, 7.2),
    (5, 6, 600, frow([('P = ', TXT), ('E²R', SKY), (' ÷ (r + R)²', TXT)], 52), 0.6),
    (5, 6, 700, frow([('dP/dR = 0  →  ', WH), ('R = r', LIME)], 48, box=NAVY), 5.6),
    (6, 7, 180, big_navy('R = r = 10Ω', '부하저항 = 내부저항'), 0),
    (6, 7, 400, frow([('P', TXT), ('max', TXT), (' = E² ÷ 4r', NAVY)], 52), 1.6),
    (6, 7, 500, frow([('= 100² ÷ (4 × 10)', TXT)], 48), 3.4),
    (6, 7, 600, frow([('= 10000 ÷ 40 = ', WH), ('250W', LIME)], 52, box=NAVY, h=100), 5.0),
    (7, N, 180, big_navy('최대 전력 전달', '전기기사 이론 · 한 줄 정리'), 0),
    (7, N, 400, sum_row(1, '조건', 'R = r', LIME), 0.3),
    (7, N, 530, sum_row(2, '최대 전력', 'E² ÷ 4r', SKY), 1.6),
    (7, N, 660, sum_row(3, '이때 효율', '50%', RED), 4.0),
]

THEME = dict(bg=make_bg(), hdr_main=(255, 255, 255), hdr_sub=(190, 205, 230), bar=LIME, sub_fill=NAVY,
             sprites=False, overlay=overlay, cast=CAST_PHOTO, sub_y=1690)
if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '회로이론 · 최대 전력 전달 조건', 'max_power_transfer_short.mp4',
        header_main='전기기사 이론', gap=0.3, tail=1.5, theme=THEME)
