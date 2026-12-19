"""기출 고난도 문제(분홍 노트) — 실효값 220V, 최댓값은 왜 311V?   python3 render.py [--preview 3,20]"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import notebook as nb; nb.use('pink')
from notebook import *

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = [
    ('peng', '기출 고난도 문제! 우리 집 콘센트 220V, 정말 220V일까?'),
    ('eel',  '문제! 실효값 220V 교류의 최댓값은?'),
    ('capy', '220V라고... 써 있으니까... 220V~'),
    ('peng', '땡! 정답은 약 311V! 220에 √2를 곱해야 해!'),
    ('eel',  '교류는 계속 오르내려! 위로 311V, 아래로 −311V까지!'),
    ('peng', '실효값은, 같은 저항에서 직류와 똑같은 열을 내는 값이야!'),
    ('eel',  '사인파를 제곱해서 평균 내면 최댓값²의 절반! 루트를 씌우면 Vm ÷ √2!'),
    ('peng', '그래서 220 × 1.414 ≈ 311! 지난번엔 √3, 이번엔 √2!'),
    ('eel',  '실효값 × √2 = 최댓값! 이것만 기억하자!'),
]
GREEN_INK = (40, 150, 90)

def dashed(d, x0, x1, y, col, w=4, seg=18):
    x = x0
    while x < x1:
        d.line((x, y, min(x + seg, x1), y), fill=col, width=w); x += seg * 2

def sine_card(h=460):
    def f():
        im, d = paper(h)
        yc = h // 2 + 10; A = h * .36; x0, x1 = 215, 790
        d.line((x0, yc, x1, yc), fill=(170, 170, 190), width=3); d.line((x0, 40, x0, h - 30), fill=(170, 170, 190), width=3)
        sine(d, x0, x1, yc, A, BLUE_LINE, w=7, cycles=1.5)
        dashed(d, x0, 980, yc - A, PEN); dashed(d, x0, 980, yc + A, PEN)
        ctext(d, (x0 - 12, yc - A), '+311V', 30, PEN, 'rm'); ctext(d, (x0 - 12, yc + A), '−311V', 30, PEN, 'rm')
        yr = yc - A / math.sqrt(2)
        dashed(d, x0, 980, yr, GREEN_INK, w=5)
        rr(d, (805, yr + 10, 985, yr + 58), 12, fill=(225, 245, 232)); ctext(d, (895, yr + 34), '실효값 220V', 28, GREEN_INK)
        ctext(d, (x0 - 12, yc), '0', 28, (120, 120, 140), 'rm')
        return im
    return f

def heater(d, x, y, col):
    rr(d, (x, y, x + 200, y + 110), 18, fill=(60, 60, 70))
    pts = [(x + 20 + k * 20, y + 55 + (22 if k % 2 else -22)) for k in range(9)]
    d.line(pts, fill=(255, 120, 60), width=7)
    for k in range(3):
        fx = x + 45 + k * 55
        d.polygon([(fx, y - 10), (fx + 18, y - 55), (fx + 36, y - 10)], fill=(255, 150, 40))
        d.polygon([(fx + 9, y - 10), (fx + 18, y - 35), (fx + 27, y - 10)], fill=(255, 220, 80))

def heat_card():
    im, d = paper(440)
    for x, title, kind in ((110, '직류 220V', 'dc'), (580, '교류 실효값 220V', 'ac')):
        ctext(d, (x + 195, 50), title, 36, NAVY)
        if kind == 'dc': d.line((x + 40, 130, x + 350, 130), fill=STICKY_SH, width=8)
        else: sine(d, x + 40, x + 350, 130, 45, BLUE_LINE, w=6, cycles=2)
        heater(d, x + 95, 260, None)
    ctext(d, (540, 300), '=', 90, STAMP)
    rr(d, (330, 385, 750, 430), 14, fill=(255, 240, 170)); ctext(d, (540, 407), '똑같이 따뜻하다!', 32, PEN)
    return im

def square_card():
    im, d = paper(360)
    ctext(d, (110, 40), '전압을 제곱하면 (항상 +)', 28, nb.P['sub'], 'lm')
    yb = 300; A = 200; x0, x1 = 150, 960
    d.line((x0, yb, x1, yb), fill=(170, 170, 190), width=3)
    pts = [(x, yb - A * math.sin(2 * math.pi * 1.5 * (x - x0) / (x1 - x0)) ** 2) for x in range(x0, x1)]
    d.polygon(pts + [(x1, yb), (x0, yb)], fill=(220, 232, 252)); d.line(pts, fill=BLUE_LINE, width=6)
    dashed(d, x0, x1, yb - A, PEN, 3); ctext(d, (x0 - 10, yb - A), 'Vm²', 30, PEN, 'rm')
    dashed(d, x0, x1, yb - A / 2, GREEN_INK, 5)
    rr(d, (690, yb - A / 2 - 56, 960, yb - A / 2 - 8), 12, fill=(225, 245, 232)); ctext(d, (825, yb - A / 2 - 32), '평균 = Vm² ÷ 2', 28, GREEN_INK)
    return im

def link_cards():
    im, d = layer(250)
    for x, big, t1, t2, col in ((70, '√2', '실효값 → 최댓값', '220V → 311V', BLUE_INK), (560, '√3', 'Y결선 선간전압', '220V → 380V', PEN)):
        rr(d, (x + 6, 10, x + 456, 246), 24, fill=nb.P['shadow']); rr(d, (x, 0, x + 450, 236), 24, fill=PAPER, outline=col, width=5)
        ctext(d, (x + 225, 70), big, 80, col); ctext(d, (x + 225, 150), t1, 34, NAVY); ctext(d, (x + 225, 200), t2, 30, nb.P['sub'])
    return im

N = len(LINES)
Y = STICKY
BLOCKS = [
    (0, 3, 176, sticky(['실효값과', '최댓값'], '기출 고난도 문제', size=88), 0),
    (0, 3, 452, stamp('220 쓰면 오답!', x=760, rot=7), 0.9),
    (1, 3, 622, navy_box([[('실효값 ', W_), ('220V', Y), (' 교류의', W_)], [('최댓값은 ', W_), ('220? 311?', Y)]]), 0),
    (2, 3, 868, answer_card('써 있는 대로 220V'), 0.2),
    (3, 4, 176, answer_card('써 있는 대로 220V', '정답 ≈ 311V (√2배)'), 0),
    (3, 4, 410, sine_card(460), 1.0),
    (4, 5, 176, tab('교류는 오르내린다'), 0),
    (4, 5, 290, sine_card(560), 0.2),
    (5, 6, 176, tab('실효값이란?'), 0),
    (5, 6, 290, heat_card, 0.2),
    (5, 6, 770, formula('같은 열을 내는 값 = 실효값', 48, 120), 1.6),
    (6, 7, 176, tab('공식으로 풀기'), 0),
    (6, 7, 280, square_card, 0.2),
    (6, 7, 660, deriv_paper('공식으로 풀기 (Vm = 최댓값)'), 0.2),
    (6, 7, 715, drow([('제곱의 평균 = ', NAVY), ('Vm² ÷ 2', GREEN_INK)]), 0.8),
    (6, 7, 795, drow([('실효값 = √(Vm² ÷ 2)', NAVY)]), 3.4),
    (6, 7, 875, drow([('= Vm ÷ √2', W_)], 46, box=STAMP), 5.2),
    (6, 7, 955, drow([('→ ', NAVY), ('Vm = √2 × 실효값', PEN)], 46, box=(255, 240, 170)), 6.4),
    (7, 8, 176, tab('숫자를 넣으면'), 0),
    (7, 8, 300, formula('220 × √2 ≈ 220 × 1.414 ≈ 311V', 46, 140), 0.2),
    (7, 8, 500, link_cards, 2.4),
    (8, N, 176, sticky(['최댓값 = √2 × 실효값', '220V → 약 311V'], '기출 고난도 문제 · 한 줄 정리', size=70), 0),
    (8, N, 560, tab('같이 외우기'), 0.5),
    (8, N, 670, nb_row(['', '공식', '220V일 때'], header=True, h=84, size=34), 0.7),
    (8, N, 754, nb_row(['최댓값', 'Vm', '≈ 311V'], h=84, size=34), 0.9),
    (8, N, 838, nb_row(['실효값', 'Vm ÷ √2', '220V'], hl=1, h=84, size=34), 1.1),
    (8, N, 922, nb_row(['평균값', '2Vm ÷ π', '≈ 198V'], h=84, size=34), 1.3),
]

if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '실효값 220V, 최댓값은 왜 311V?', 'rms_peak_short.mp4',
        header_main='전기기능사 기출 고난도 문제', gap=0.22, tail=1.4, theme=nb.theme())
