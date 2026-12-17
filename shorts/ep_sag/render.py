"""전기 삼총사 쇼츠 — 반도체 공장과 순간전압강하   python3 render.py [--preview 3,20]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = [
    ('peng', '전기 삼총사 왔다! 오늘은 반도체 공장 특집!'),
    ('eel',  '반도체 공장이 제일 무서워하는 건, 정전보다 순간전압강하야!'),
    ('capy', '순간... 전압... 강하...? 잠깐 조는 거...?'),
    ('peng', '비슷해! 전압이 아주 잠깐 푹 꺼졌다가 돌아오는 거야!'),
    ('eel',  '원인은 낙뢰, 선로 고장, 큰 전동기가 한꺼번에 켜질 때!'),
    ('peng', '0.1초만 흔들려도 장비가 멈추고, 웨이퍼를 버릴 수 있어!'),
    ('capy', '그럼... 잠깐이니까... 괜찮은 거 아냐~?'),
    ('peng', '땡! 반도체 공정에선 그 잠깐이 치명적이야!'),
    ('eel',  '그래서 UPS가 배터리로 전기를 바로 이어 줘!'),
    ('eel',  'UPS 속은 정류기, 축전지, 인버터! 기사 시험에도 나와!'),
    ('peng', '정전만 막으면 끝이 아니다! 순간전압강하엔 UPS!'),
]

def sag_graph():
    im, d = panel(480, YEL, 6)
    ctext(d, (88, 46), '전압 파형', 38, YEL, 'lm')
    ctext(d, (992, 46), '정상의 10~90%로 잠깐 뚝', 30, WHITE, 'rm')
    x0, x1, yc, A = 100, 980, 230, 120
    def envf(p):
        if 0.40 < p < 0.44: return 1 - 0.6 * (p - 0.40) / 0.04
        if 0.60 < p < 0.64: return 0.4 + 0.6 * (p - 0.60) / 0.04
        return 0.4 if 0.44 <= p <= 0.60 else 1.0
    for yy in (yc - A, yc + A):
        for xx in range(x0, x1, 24): d.line((xx, yy, xx + 12, yy), fill=GRAY, width=2)
    sine(d, x0, x1, yc, A, BLUE, w=6, cycles=9, env=envf)
    xa, xb = x0 + 0.42 * (x1 - x0), x0 + 0.62 * (x1 - x0)
    d.rectangle((xa, yc - A - 20, xb, yc + A + 20), outline=RED, width=4)
    ctext(d, ((xa + xb) / 2, yc + A + 48), '순간전압강하!', 34, (255, 120, 140))
    ctext(d, (x0 + 120, yc + A + 48), '정상', 30, GRAY); ctext(d, (x1 - 120, yc + A + 48), '다시 정상', 30, GRAY)
    ctext(d, (W // 2, 440), '※ 정전 = 0으로 끊김  /  순간전압강하 = 낮아졌다 금방 복귀', 24, (160, 170, 190))
    return im

def causes():
    im, d = layer(130)
    for k, (txt, col) in enumerate((('낙뢰', YEL), ('선로 고장', BLUE), ('큰 전동기 기동', ORG))):
        x = 48 + k * 334
        rr(d, (x, 0, x + 316, 120), 22, fill=PANEL, outline=col, width=5)
        ctext(d, (x + 158, 60), txt, 40, col)
    return im

def damage():
    im, d = panel(150, RED, 5)
    for k, txt in enumerate(('0.1초 흔들림', '장비 정지', '웨이퍼 폐기')):
        x = 90 + k * 320
        ctext(d, (x + 120, 73), txt, 38, WHITE if k < 2 else (255, 120, 140))
        if k < 2: arrow(d, x + 245, 73, x + 315, RED)
    return im

def ups():
    im, d = panel(380, GRN, 6)
    ctext(d, (W // 2, 46), 'UPS 속 구조 (평소엔 충전, 전압이 꺼지면 축전지가 즉시 공급)', 28, GRN)
    boxes = [('한전', 'AC', 70, WHITE), ('정류기', 'AC→DC', 300, YEL), ('인버터', 'DC→AC', 580, YEL), ('장비', '안정!', 830, WHITE)]
    for name, sub, x, col in boxes:
        rr(d, (x, 100, x + 180, 210), 18, fill=(16, 28, 50), outline=col, width=4)
        ctext(d, (x + 90, 138), name, 36, col); ctext(d, (x + 90, 185), sub, 26, GRAY)
    for xa, xb in ((250, 300), (480, 580), (760, 830)): arrow(d, xa, 155, xb)
    # 축전지
    rr(d, (420, 270, 640, 350), 18, fill=(16, 28, 50), outline=BLUE, width=4)
    ctext(d, (530, 310), '축전지 (배터리)', 32, BLUE)
    d.line((530, 155, 530, 270), fill=BLUE, width=5); d.ellipse((523, 148, 537, 162), fill=BLUE)
    return im

N = len(LINES)
BLOCKS = [
    (0, 3, 176, title_card('순간전압강하', '반도체 공장 · 전력품질'), 0),
    (1, 3, 420, info_panel('반도체 공장이 무서워하는 것', [('정전', '전기가 완전히 끊김', WHITE), ('순간전압강하', '잠깐 푹 꺼졌다 복귀', YEL)], RED), 0),
    (3, 4, 190, heading('순간전압강하란?'), 0), (3, 4, 290, sag_graph, 0.2),
    (4, 8, 190, heading('원인과 피해'), 0), (4, 8, 290, causes, 0.2),
    (5, 8, 445, damage, 0), (7, 8, 620, wrong_box('잠깐이니까 괜찮다', '땡! 그 잠깐이 치명적'), 0),
    (8, 10, 190, heading('대책: UPS (무정전전원장치)'), 0), (8, 10, 290, ups, 0.2),
    (9, 10, 690, yellow_card('UPS 3요소 = 정류기 + 축전지 + 인버터', size=40), 0.3),
    (10, N, 190, heading('한 줄 정리'), 0),
    (10, N, 290, sum_row('순간전압강하', '잠깐 푹 꺼졌다 복귀', YEL), 0.1),
    (10, N, 405, sum_row('원인', '낙뢰 · 선로 고장 · 전동기 기동', BLUE), 0.5),
    (10, N, 520, sum_row('대책', 'UPS (정류기+축전지+인버터)', GRN), 0.9),
    (10, N, 640, yellow_card('정전만 막으면 끝이 아니다!'), 1.4),
]

if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '전기 삼총사 | 반도체 특집: 순간전압강하', 'voltage_sag_short.mp4')
