"""찌릿이 개념(초록 노트) — 전압이 반이면 전력도 반? (옴의 법칙 · P = V²/R)   python3 render.py [--preview 3,20]"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import notebook as nb; nb.use('green')
from notebook import *

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = [
    ('peng', '찌릿이 개념! 전압이 반으로 줄면, 전력도 반이 될까?'),
    ('eel',  '문제! 220V, 1kW 전열기를 110V에 꽂으면 전력은?'),
    ('capy', '전압이 반이니까... 전력도 반... 500W~'),
    ('peng', '땡! 정답은 250W! 반이 아니라 1/4이야!'),
    ('eel',  '함정은 저항! 전열기 저항은 전압이 바뀌어도 그대로야!'),
    ('peng', '옴의 법칙! I = V ÷ R! 전압이 반이면 전류도 반!'),
    ('eel',  '전력은 전압 × 전류! 반 × 반 = 1/4! 그래서 P = V² ÷ R!'),
    ('peng', '거꾸로 110V 제품을 220V에 꽂으면 4배! 그래서 타버리는 거야!'),
    ('eel',  '저항이 그대로면, 전력은 전압의 제곱에 비례! 이것만 기억하자!'),
]
GREEN_INK = (40, 150, 90)

def bars():
    im, d = paper(380)
    base = 330; top = 80
    for x, lab, val, frac, col in ((200, '220V', '1000W', 1.0, BLUE_LINE), (480, '110V (반)', '500W?', .5, (190, 190, 200)), (760, '110V 실제', '250W', .25, PEN)):
        hh = (base - top) * frac
        rr(d, (x, base - hh, x + 160, base), 14, fill=col)
        ctext(d, (x + 80, base - hh - 26), val, 34, col if col != (190, 190, 200) else (140, 140, 150))
        ctext(d, (x + 80, base + 28), lab, 28, NAVY)
    d.line((520, 230, 620, 250), fill=PEN, width=6); d.line((520, 250, 620, 230), fill=PEN, width=6)
    return im

def heater_card():
    im, d = paper(360)
    x, y = 110, 120
    rr(d, (x, y, x + 260, y + 140), 22, fill=(60, 60, 70))
    d.line([(x + 25 + k * 26, y + 70 + (26 if k % 2 else -26)) for k in range(9)], fill=(255, 120, 60), width=8)
    ctext(d, (x + 130, y - 40), '전열기', 36, NAVY)
    rr(d, (440, 70, 970, 160), 18, fill=(230, 240, 255), outline=BLUE_LINE, width=4)
    ctext(d, (705, 115), 'R = 220² ÷ 1000 = 48.4Ω', 34, BLUE_INK)
    rr(d, (440, 200, 970, 290), 18, fill=(255, 240, 170), outline=STICKY_SH, width=4)
    ctext(d, (705, 245), '110V에 꽂아도 48.4Ω 그대로!', 32, PEN)
    return im

def vir():
    im, d = paper(340)
    cx, top, bot = 290, 50, 300
    d.polygon([(cx, top), (cx - 190, bot), (cx + 190, bot)], fill=(225, 245, 232), outline=GREEN_INK)
    d.line((cx - 190, bot, cx + 190, bot), fill=GREEN_INK, width=5)
    d.line((cx - 120, 195, cx + 120, 195), fill=GREEN_INK, width=5); d.line((cx, 195, cx, bot), fill=GREEN_INK, width=5)
    ctext(d, (cx, 140), 'V', 64, NAVY); ctext(d, (cx - 70, 250), 'I', 60, NAVY); ctext(d, (cx + 70, 250), 'R', 60, NAVY)
    ctext(d, (730, 110), 'I = V ÷ R', 58, PEN)
    ctext(d, (730, 200), 'R이 그대로면', 32, NAVY); ctext(d, (730, 250), 'V 반 → I도 반!', 38, BLUE_INK)
    return im

def area():
    im, d = paper(470)
    x0, y0, Wb, Hb = 210, 70, 480, 340
    d.rectangle((x0, y0, x0 + Wb, y0 + Hb), fill=(225, 236, 252), outline=BLUE_LINE, width=5)
    d.rectangle((x0, y0 + Hb / 2, x0 + Wb / 2, y0 + Hb), fill=(255, 205, 205), outline=PEN, width=5)
    ctext(d, (x0 + Wb / 2, y0 + Hb + 32), '전압 V  →', 28, NAVY)
    ctext(d, (x0 - 20, y0 + Hb / 2), '전류 I', 28, NAVY, 'rm')
    ctext(d, (x0 + Wb * .72, y0 + Hb * .28), '1000W', 44, BLUE_INK)
    ctext(d, (x0 + Wb / 4, y0 + Hb * .75), '250W', 40, PEN)
    ctext(d, (840, 150), '넓이 = V × I', 34, NAVY); ctext(d, (840, 220), '= 전력 P', 34, NAVY)
    ctext(d, (840, 320), '½ × ½', 44, PEN); ctext(d, (840, 380), '= ¼ !', 48, PEN)
    return im

def warn_card():
    im, d = paper(400, outline=PEN)
    ctext(d, (540, 60), '110V 제품을 220V에 꽂으면?', 40, NAVY)
    rr(d, (120, 120, 960, 210), 18, fill=(255, 232, 235)); ctext(d, (540, 165), '전압 2배 → 전력 2² = 4배!', 46, PEN)
    for k in range(5):
        fx = 330 + k * 90
        d.polygon([(fx, 340), (fx + 30, 250), (fx + 60, 340)], fill=(255, 150, 40))
        d.polygon([(fx + 15, 340), (fx + 30, 290), (fx + 45, 340)], fill=(255, 220, 80))
    ctext(d, (540, 370), '과열 · 고장 · 화재 위험', 30, PEN)
    return im

N = len(LINES)
Y = STICKY
X2 = (140, 540, 940)
BLOCKS = [
    (0, 3, 176, sticky(['전압 반이면', '전력도 반?'], '찌릿이 개념', size=88), 0),
    (0, 3, 452, stamp('500W 쓰면 오답!', x=760, rot=7), 0.9),
    (1, 3, 622, navy_box([[('220V · 1kW', Y), (' 전열기를', W_)], [('110V', Y), ('에 꽂으면 전력은?', W_)]]), 0),
    (2, 3, 868, answer_card('전압 반 → 전력 반 = 500W'), 0.2),
    (3, 4, 176, answer_card('전압 반 → 전력 반 = 500W', '정답 = 250W (¼)'), 0),
    (3, 4, 410, bars, 1.0),
    (4, 5, 176, tab('함정은 저항'), 0),
    (4, 5, 290, heater_card, 0.2),
    (4, 5, 690, formula('R = V² ÷ P', 52, 120), 1.8),
    (5, 6, 176, tab('옴의 법칙'), 0),
    (5, 6, 290, vir, 0.2),
    (5, 6, 670, nb_row(['', '220V', '110V'], header=True, h=88, size=36), 1.0),
    (5, 6, 758, nb_row(['전류 I', '4.55A', '2.27A (반)'], hl=2, h=88, size=36), 1.6),
    (6, 7, 176, tab('전력 = 전압 × 전류'), 0),
    (6, 7, 290, area, 0.2),
    (6, 7, 800, formula('P = V × I = V² ÷ R', 52, 130), 3.6),
    (7, 8, 176, tab('반대로 하면?'), 0),
    (7, 8, 290, warn_card, 0.2),
    (8, N, 176, sticky(['전력 ∝ 전압²', '반이면 ¼ · 2배면 4배'], '찌릿이 개념 · 한 줄 정리', size=70), 0),
    (8, N, 560, tab('전압이 바뀌면'), 0.5),
    (8, N, 670, nb_row(['전압', '전력'], header=True, h=84, size=36, xs=X2), 0.7),
    (8, N, 754, nb_row(['½배', '¼배'], h=84, size=36, xs=X2, hl=1), 0.9),
    (8, N, 838, nb_row(['1배', '1배'], h=84, size=36, xs=X2), 1.1),
    (8, N, 922, nb_row(['2배', '4배'], h=84, size=36, xs=X2, hl=1), 1.3),
]

if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '전압이 반이면 전력도 반?', 'voltage_power_short.mp4',
        header_main='전기기능사 · 찌릿이 개념', gap=0.22, tail=1.4, theme=nb.theme())
