"""전기 삼총사 쇼츠 — 전기로 읽는 주식 지도 (반도체·전기차·전력기기)   python3 render.py [--preview 3,20]
※ 공부용 산업 정리이며 투자 권유가 아님."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from engine import *

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = [
    ('peng', '전기 삼총사 왔다! 오늘은 전기로 읽는 주식 지도 편!'),
    ('eel',  '반도체, 전기차 주식! 전기가 흐르는 길을 따라가면 한눈에 보여!'),
    ('peng', '첫째, 메모리! D램과 HBM을 만드는 삼성전자, SK하이닉스!'),
    ('eel',  '둘째, 전력반도체! 인버터 속 스위치를 만드는 인피니언, 온세미 같은 회사야!'),
    ('peng', '셋째, 배터리! 전기차에 직류 전기를 담는 LG에너지솔루션, 삼성SDI!'),
    ('eel',  '넷째, 전력기기! AI 데이터센터가 전기를 엄청 먹어서, 변압기 주문이 밀려들었어!'),
    ('peng', 'HD현대일렉트릭, LS일렉트릭, 효성중공업이 대표적이야!'),
    ('capy', '그럼... 이름에 반도체만 들어가면... 다 오르는 거네~'),
    ('peng', '땡! 같은 테마라도 실적과 수주는 회사마다 달라! 이건 공부용, 투자 권유가 아니야!'),
    ('eel',  '전기가 흐르는 길을 알면, 산업이 보인다!'),
]

def node(d, x, y, w, name, sub, col):
    rr(d, (x, y, x + w, y + 104), 18, fill=(16, 28, 50), outline=col, width=5)
    ctext(d, (x + w // 2, y + 38), name, 32, col); ctext(d, (x + w // 2, y + 78), sub, 22, GRAY)

def power_map():
    im, d = panel(420, GRN, 6)
    ctext(d, (W // 2, 44), '전기가 흐르는 길 = 산업 지도', 36, GRN)
    ctext(d, (80, 108), '① 데이터센터', 26, WHITE, 'lm')
    for k, (n, s, c) in enumerate((('발전소', '전기 생산', GRAY), ('변압기', '전력기기', ORG), ('AI 서버', 'D램 · HBM', BLUE))):
        node(d, 80 + k * 320, 130, 260, n, s, c)
        if k: arrow(d, 80 + k * 320 - 56, 182, 80 + k * 320 - 6, WHITE, 5)
    ctext(d, (80, 268), '② 전기차', 26, WHITE, 'lm')
    for k, (n, s, c) in enumerate((('배터리', '직류 저장', GRN), ('인버터', '전력반도체', YEL), ('모터', '바퀴 회전', GRAY))):
        node(d, 80 + k * 320, 290, 260, n, s, c)
        if k: arrow(d, 80 + k * 320 - 56, 342, 80 + k * 320 - 6, WHITE, 5)
    return im

def sector(num, name, concept, comps, col):
    def f():
        im, d = panel(165, col, 6)
        d.ellipse((76, 32, 176, 132), fill=col); ctext(d, (126, 80), str(num), 56, INK)
        ctext(d, (210, 52), name, 42, col, 'lm'); ctext(d, (992, 52), concept, 28, GRAY, 'rm')
        ctext(d, (210, 116), comps, 32, WHITE, 'lm')
        return im
    return f

def checks():
    im, d = panel(170, YEL, 5)
    ctext(d, (W // 2, 42), '공부할 때 볼 것', 32, YEL)
    for k, s in enumerate(('실적', '수주잔고', '기술력', '경쟁')):
        x = 90 + k * 230
        rr(d, (x, 80, x + 200, 142), 16, fill=(16, 28, 50), outline=WHITE, width=3); ctext(d, (x + 100, 111), s, 32, WHITE)
    return im

def title_big():
    im, d = layer(220); rr(d, (48, 2, 1032, 216), 30, fill=YEL)
    ctext(d, (W // 2, 82), '전기로 읽는 주식 지도', 88, INK); ctext(d, (W // 2, 180), '반도체 · 전기차 · 전력기기', 40, (40, 35, 30)); return im

N = len(LINES)
CARDS = [sector(1, '메모리', 'D램 · HBM', '삼성전자 · SK하이닉스', BLUE),
         sector(2, '전력반도체', 'IGBT · SiC 스위치', '인피니언 · 온세미 등', YEL),
         sector(3, '배터리', '직류 전기 저장', 'LG에너지솔루션 · 삼성SDI', GRN),
         sector(4, '전력기기', '변압기 · 배전', 'HD현대일렉트릭 · LS일렉트릭 · 효성중공업', ORG)]
BLOCKS = [
    (0, N, 1000, text_line('※ 공부용 산업 정리 · 투자 권유 아님', 26, GRAY), 0),
    (0, 2, 176, title_big, 0),
    (1, 2, 430, power_map, 0.3),
    (2, 7, 190, heading('전기 4대 산업'), 0),
    (2, 7, 280, CARDS[0], 0.2), (3, 7, 455, CARDS[1], 0.2), (4, 7, 630, CARDS[2], 0.2), (5, 7, 805, CARDS[3], 0.3),
    (7, 9, 190, heading('여기서 함정!'), 0),
    (7, 9, 290, wrong_box('반도체 이름이면 다 오른다', '땡! 실적·수주는 회사마다 다름'), 0.6),
    (8, 9, 520, checks, 1.2),
    (8, 9, 720, yellow_card('공부용 정리 · 투자 권유 아님', size=42), 4.0),
    (9, N, 190, heading('한 줄 정리'), 0),
    (9, N, 290, sum_row('메모리', 'D램 · HBM', BLUE), 0.0),
    (9, N, 400, sum_row('전력반도체', '인버터 스위치', YEL), 0.25),
    (9, N, 510, sum_row('배터리', '직류 저장', GRN), 0.5),
    (9, N, 620, sum_row('전력기기', '변압기 · 배전', ORG), 0.75),
    (9, N, 740, yellow_card('전기 흐름 = 산업 지도!', size=46), 1.1),
]

if __name__ == '__main__':
    run(HERE, LINES, BLOCKS, '전기 삼총사 | 특집: 전기로 읽는 주식 지도', 'electric_stocks_short.mp4', gap=0.22, tail=1.4)
