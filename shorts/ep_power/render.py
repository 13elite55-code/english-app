"""전기 삼총사 쇼츠 — 전력반도체(IGBT·SiC)와 인버터   python3 render.py [--preview 3,20]"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = [
    ('peng', '전기 삼총사 왔다! 오늘은 전력반도체 편!'),
    ('eel',  '메모리가 기억하는 반도체라면, 전력반도체는 전기를 바꾸는 반도체야!'),
    ('capy', '전기를... 바꾼다고...? 동전 바꾸듯이...?'),
    ('peng', '비슷해! 직류를 교류로 바꾸면 인버터, 교류를 직류로 바꾸면 컨버터!'),
    ('eel',  '전기차 배터리는 직류, 모터는 교류! 그래서 인버터가 꼭 필요해!'),
    ('peng', '인버터 속 스위치가 1초에 수천 번 켜졌다 꺼지면서 교류를 만들어!'),
    ('eel',  '그 스위치가 바로 IGBT! 높은 전압, 큰 전류도 거뜬해!'),
    ('capy', '그럼... IGBT면... 다 되는 거네~'),
    ('peng', '땡! 요즘 전기차는 손실이 적고 열에 강한 SiC를 많이 써!'),
    ('eel',  '휴대폰 고속충전기엔 질화갈륨, GaN! 작고 빠르게 켜졌다 꺼져!'),
    ('peng', '전력반도체는 전기의 변신 스위치! 인버터는 직류를 교류로!'),
]

def conv_panel(name, ac_first, col):
    def f():
        im, d = panel(190, col, 6)
        ctext(d, (88, 45), name, 40, col, 'lm')
        ctext(d, (992, 45), '교류 → 직류' if ac_first else '직류 → 교류', 38, WHITE, 'rm')
        def ac(x0, x1): sine(d, x0, x1, 125, 38, BLUE, cycles=2)
        def dc(x0, x1): d.line((x0, 125, x1, 125), fill=YEL, width=6)
        (ac if ac_first else dc)(150, 430); arrow(d, 470, 125, 600); (dc if ac_first else ac)(640, 920)
        ctext(d, (290, 170), '교류(AC)' if ac_first else '직류(DC)', 24, GRAY)
        ctext(d, (780, 170), '직류(DC)' if ac_first else '교류(AC)', 24, GRAY)
        return im
    return f

def ev_chain():
    im, d = panel(200, BLUE, 6)
    for name, sub, x, col in (('배터리', '직류 DC', 80, YEL), ('인버터', '변신!', 420, GRN), ('모터', '교류 AC', 760, BLUE)):
        rr(d, (x, 40, x + 240, 160), 20, fill=(16, 28, 50), outline=col, width=5)
        ctext(d, (x + 120, 82), name, 40, col); ctext(d, (x + 120, 132), sub, 28, GRAY)
    arrow(d, 330, 100, 410); arrow(d, 670, 100, 750)
    return im

def pwm():
    im, d = panel(300, YEL, 6)
    ctext(d, (W // 2, 44), '스위치 켜짐·꺼짐을 1초에 수천 번 → 교류 모양!', 32, YEL)
    x0, x1, yc, A = 100, 980, 180, 90
    n = 36; w = (x1 - x0) / n
    for k in range(n):
        v = math.sin(2 * math.pi * (k + .5) / n)
        pw = abs(v) * w * 0.9
        cx = x0 + (k + .5) * w
        y = yc - A if v > 0 else yc + A
        d.rectangle((cx - pw / 2, min(y, yc), cx + pw / 2, max(y, yc)), fill=(60, 110, 190))
    sine(d, x0, x1, yc, A * 0.85, YEL, w=6, cycles=1)
    d.line((x0, yc, x1, yc), fill=GRAY, width=2)
    return im

N = len(LINES)
BLOCKS = [
    (0, 3, 176, title_card('전력반도체', 'IGBT · SiC · 인버터'), 0),
    (1, 3, 420, info_panel('반도체 두 가족', [('메모리 반도체', '정보를 기억 (D램)', BLUE), ('전력반도체', '전기를 바꾸고 제어', YEL)], GRN), 0),
    (3, 4, 190, heading('인버터 vs 컨버터'), 0),
    (3, 4, 290, conv_panel('인버터', False, YEL), 0.6), (3, 4, 500, conv_panel('컨버터 (정류기)', True, BLUE), 3.2),
    (4, 6, 190, heading('전기차 속 인버터'), 0), (4, 6, 290, ev_chain, 0.2), (5, 6, 520, pwm, 0),
    (6, 10, 190, heading('스위치 삼총사'), 0),
    (6, 10, 290, tbl_row(['', '특징', '어디에?'], header=True), 0.2),
    (6, 10, 368, tbl_row(['IGBT', '고전압·대전류', '산업용·전동차']), 0.4),
    (8, 10, 446, tbl_row(['SiC', '손실↓ 열에 강함', '전기차·급속충전'], hl=0), 0),
    (9, 10, 524, tbl_row(['GaN', '작고 빠름', '휴대폰 고속충전기'], hl=0), 0),
    (8, 10, 640, wrong_box('IGBT면 다 된다', '땡! 용도별로 골라 쓴다'), 1.0),
    (10, N, 190, heading('한 줄 정리'), 0),
    (10, N, 290, sum_row('전력반도체', '전기를 바꾸는 스위치', YEL), 0.1),
    (10, N, 405, sum_row('인버터 / 컨버터', '직류→교류 / 교류→직류', GRN), 0.5),
    (10, N, 520, sum_row('IGBT · SiC · GaN', '고전압 · 전기차 · 충전기', BLUE), 0.9),
    (10, N, 640, yellow_card('전력반도체 = 전기의 변신 스위치!', size=44), 1.4),
]

if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '전기 삼총사 | 반도체 특집: 전력반도체와 인버터', 'power_semiconductor_short.mp4', gap=0.22, tail=1.0)
