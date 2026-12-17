"""전기 삼총사 쇼츠 — 반도체 특집: D램과 콘덴서
python3 render.py [--preview t1,t2,...]   (preview: PNG 프레임만 저장)
"""
import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR = os.path.join(HERE, '..', 'assets', 'characters')
W, H, FPS = 1080, 1920, 30
BG = (12, 25, 42)
YEL = (255, 214, 64); BLUE = (77, 163, 255); ORG = (255, 150, 60)
GRN = (88, 214, 141); RED = (235, 80, 100); WHITE = (240, 244, 250)
PANEL = (22, 36, 62); DARK = (24, 22, 30)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
_fc = {}
def F(s):
    if s not in _fc: _fc[s] = ImageFont.truetype(FONT, s, index=1)
    return _fc[s]

# ---------------- 캐릭터 / 목소리 설정 ----------------
CAST = {
    'peng': dict(name='펭귄', color=YEL, text=WHITE, voice='Zephyr'),
    'eel':  dict(name='뱀장어', color=BLUE, text=(150, 205, 255), voice='Kore'),
    'capy': dict(name='카피바라', color=ORG, text=(255, 195, 140), voice='Charon'),
}
# (화자, 자막, TTS용 발음) — 음성 파일은 voice/NN.wav
LINES = [
    ('peng', '전기 삼총사 왔다! 오늘은 반도체 특집, D램 편!'),
    ('eel',  '지난번 콘덴서 기억나? 그게 D램의 주인공이야!'),
    ('capy', '디램... 이름부터... 졸린데...'),
    ('peng', 'D램 한 칸은, 딱 두 개로 끝!'),
    ('eel',  '트랜지스터 하나, 콘덴서 하나! 1T1C라고 해!'),
    ('capy', '문 하나에... 물통 하나... 그런 거지~'),
    ('peng', '맞아! 전하가 차 있으면 1, 비어 있으면 0!'),
    ('eel',  '전하량 Q = CV! 지난번 콘덴서 공식 그대로야!'),
    ('capy', '그럼... 한 번 채우면... 계속 1이겠네~'),
    ('peng', '땡! 콘덴서 전하는 조금씩 새어 나가!'),
    ('eel',  '그래서 64ms마다 다시 채워 줘. 이게 리프레시!'),
    ('capy', '물통에... 구멍이... 났구나...'),
    ('peng', '전원을 끄면? 전하가 빠져서 데이터도 사라져!'),
    ('eel',  '그래서 D램은 휘발성 메모리야!'),
    ('peng', '자, 문제! D램이 리프레시를 하는 이유는?'),
    ('peng', '3초 안에 골라 봐!'),
    ('eel',  '정답은 2번! 콘덴서 전하가 새어 나가서!'),
    ('capy', '우와, 똑똑이~'),
    ('peng', 'D램은 콘덴서 덩어리! 새는 전하는 리프레시로 채운다!'),
]
EXTRA = [   # 추가 장면: D램의 D / 노트북·PC 메모리 (voice/20~29.wav)
    ('peng', '그런데 D램은 왜 D램일까?'),
    ('eel',  'D는 Dynamic! 전하가 새니까 계속 다시 채워야 해서 붙은 이름이야!'),
    ('capy', '가만있으면... 안 되는... 바쁜 램이구나...'),
    ('peng', '맞아! 반대로 S램은 Static! 트랜지스터 6개라 리프레시가 필요 없어!'),
    ('eel',  '대신 비싸고 자리를 많이 차지해서, CPU 안 캐시에만 조금 써!'),
    ('peng', '그럼 노트북이랑 PC 메모리는 전부 D램일까?'),
    ('eel',  '\'메모리 16GB\'처럼 적힌 램은 전부 D램! DDR5, LPDDR5가 D램이야!'),
    ('capy', '그럼... SSD도... D램...?'),
    ('peng', '땡! SSD는 낸드플래시라서 꺼도 파일이 남아!'),
    ('eel',  '그래픽카드 메모리 GDDR도 D램이야!'),
]
INS = 14                                   # 원래 14번째 줄(휘발성) 다음에 삽입
FILES = list(range(1, INS + 1)) + list(range(20, 20 + len(EXTRA))) + list(range(INS + 1, len(LINES) + 1))
LINES = LINES[:INS] + EXTRA + LINES[INS:]
def Pa(k): return k if k < INS else k + len(EXTRA)    # 원래 줄 번호 → 새 줄 번호
def Pb(k): return k if k <= INS else k + len(EXTRA)
# 60초 버전: 쓸 음성 번호만 골라 순서대로 (퀴즈 제외)
KEEP = [1, 5, 7, 9, 10, 11, 21, 25, 26, 27, 28, 19]
_map = dict(zip(FILES, LINES))
LINES = [_map[f] for f in KEEP]; FILES = KEEP
COUNTDOWN_AFTER = None       # 퀴즈 카운트다운 없음
GAP, START, TAIL = 0.25, 0.3, 1.2

# ---------------- 오디오 / 타임라인 ----------------
SR = 24000
def read_wav(p):
    with wave.open(p) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    # 앞뒤 무음 정리
    idx = np.nonzero(np.abs(x) > 0.01)[0]
    if len(idx): x = x[max(0, idx[0] - 600): idx[-1] + 1200]
    return x / (np.abs(x).max() + 1e-6) * 0.85

clips = [read_wav(os.path.join(HERE, 'voice', f'{FILES[i]:02d}.wav')) for i in range(len(LINES))]
starts, t = [], START
CD_START = None
for i, c in enumerate(clips):
    starts.append(t); t += len(c) / SR + GAP
    if i == COUNTDOWN_AFTER:
        CD_START = t; t += 3.0
TOTAL = t + TAIL
ANSWER_T = None

def build_audio():
    n = int(TOTAL * SR) + SR
    mix = np.zeros(n, np.float32)
    for s, c in zip(starts, clips):
        a = int(s * SR); mix[a:a + len(c)] += c
    # 째깍 (카운트다운)
    tt = np.arange(int(0.07 * SR)) / SR
    tick = (np.sin(2 * np.pi * 1500 * tt) * np.exp(-tt * 60)).astype(np.float32) * 0.5
    for k in (range(3) if CD_START else []):
        for off in (0.0, 0.5):
            a = int((CD_START + k + off) * SR); mix[a:a + len(tick)] += tick * (1 if off == 0 else 0.6)
    # 정답 딩동
    tt = np.arange(int(0.6 * SR)) / SR
    for f0, d in (((880, 0.0), (1318.5, 0.12)) if ANSWER_T else ()):
        a = int((ANSWER_T - 0.25 + d) * SR)
        ch = (np.sin(2 * np.pi * f0 * tt) * np.exp(-tt * 6)).astype(np.float32) * 0.25
        mix[a:a + len(ch)] += ch
    mix = mix[:int(TOTAL * SR)]
    mix = mix / max(1.0, np.abs(mix).max() / 0.95)
    out = os.path.join(HERE, 'build', 'audio.wav')
    with wave.open(out, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return out

def envelope(i, local_t):
    c = clips[i]; a = int(local_t * SR)
    if a < 0 or a >= len(c): return 0.0
    seg = c[max(0, a - 400): a + 400]
    return float(np.sqrt((seg ** 2).mean()))

def line_at(t):
    cur = None
    for i, s in enumerate(starts):
        if t >= s: cur = i
    return cur

# ---------------- 그리기 도우미 ----------------
def rr(d, box, r, fill=None, outline=None, width=0):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def ctext(d, xy, s, size, fill, anchor='mm'):
    d.text(xy, s, font=F(size), fill=fill, anchor=anchor)

def layer(h):
    im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def make_bg():
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); rnd = random.Random(7)
    bolt = [(0, 0), (14, 0), (8, 16), (18, 16), (-2, 44), (4, 22), (-6, 22)]
    for _ in range(34):
        x, y, s = rnd.randint(20, W - 40), rnd.randint(150, H - 60), rnd.uniform(0.9, 1.7)
        a = rnd.uniform(-0.4, 0.4)
        pts = [(x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s) for px, py in bolt]
        d.polygon(pts, fill=(22, 38, 60))
    return im

# ---------------- 보드 블록 ----------------
# 블록: (나타나는 줄, 사라지는 줄, y, 그리기 함수, 지연초)
def heading(txt):
    def f():
        im, d = layer(90); ctext(d, (W // 2, 45), txt, 64, YEL); return im
    return f

def b_title():
    im, d = layer(220); rr(d, (48, 2, 1032, 216), 30, fill=YEL)
    ctext(d, (W // 2, 80), 'D램과 콘덴서', 104, (25, 22, 20))
    ctext(d, (W // 2, 180), '반도체 · 메모리', 40, (40, 35, 30)); return im

def b_intro():
    im, d = layer(300); rr(d, (48, 0, 1032, 296), 26, fill=PANEL, outline=GRN, width=6)
    ctext(d, (W // 2, 52), '전기로 기억하는 반도체, D램', 40, GRN)
    for k, (lab, val, col) in enumerate((('D램 칩 1개', '기억 칸(셀) 수십억 개', YEL), ('셀 1칸', '콘덴서에 전하를 저장', BLUE))):
        y = 105 + k * 95
        ctext(d, (88, y + 38), lab, 38, WHITE, 'lm')
        rr(d, (395, y, 990, y + 76), 16, fill=(16, 28, 50), outline=(210, 220, 235), width=4)
        ctext(d, (692, y + 38), val, 36, col)
    return im

def b_recall():
    im, d = layer(80); ctext(d, (W // 2, 40), '지난 편 그 콘덴서가 주인공!', 46, WHITE); return im

def draw_cap(d, x, y, col, w=70, lead=28):
    d.line((x, y - lead, x, y - 10), fill=col, width=6)
    d.line((x - w // 2, y - 10, x + w // 2, y - 10), fill=col, width=8)
    d.line((x - w // 2, y + 10, x + w // 2, y + 10), fill=col, width=8)
    d.line((x, y + 10, x, y + lead), fill=col, width=6)

def b_1t1c():
    im, d = layer(400); rr(d, (48, 0, 1032, 396), 26, fill=PANEL, outline=YEL, width=6)
    ctext(d, (88, 50), 'D램 셀 = 1T1C', 42, YEL, 'lm')
    ctext(d, (992, 50), '트랜지스터 1 + 콘덴서 1', 34, WHITE, 'rm')
    L = (210, 220, 235); ox = 150
    # 워드라인 / 비트라인
    d.line((ox + 200, 120, ox + 700, 120), fill=(150, 160, 180), width=5); ctext(d, (ox + 712, 120), '워드라인', 26, (150, 160, 180), 'lm')
    d.line((ox + 120, 100, ox + 120, 330), fill=(150, 160, 180), width=5); ctext(d, (ox + 120, 357), '비트라인', 26, (150, 160, 180))
    # 트랜지스터(스위치)
    y = 250
    d.line((ox + 120, y, ox + 240, y), fill=BLUE, width=6)
    d.line((ox + 240, y, ox + 240, y - 18), fill=BLUE, width=6)
    d.line((ox + 240, y - 18, ox + 340, y - 18), fill=BLUE, width=10)
    d.line((ox + 340, y - 18, ox + 340, y), fill=BLUE, width=6)
    d.line((ox + 340, y, ox + 470, y), fill=BLUE, width=6)
    d.line((ox + 240, y - 42, ox + 340, y - 42), fill=BLUE, width=8)
    d.line((ox + 290, y - 42, ox + 290, 120), fill=BLUE, width=6)
    d.ellipse((ox + 284, 114, ox + 296, 126), fill=BLUE); d.ellipse((ox + 114, y - 6, ox + 126, y + 6), fill=BLUE)
    ctext(d, (ox + 290, y + 42), '트랜지스터 = 스위치', 28, BLUE)
    # 콘덴서
    d.line((ox + 470, y, ox + 560, y), fill=YEL, width=6)
    draw_cap(d, ox + 560, y + 50, YEL, lead=50)
    gy = y + 100
    for k, ww in enumerate((60, 40, 20)):
        d.line((ox + 560 - ww // 2, gy + k * 12, ox + 560 + ww // 2, gy + k * 12), fill=YEL, width=5)
    ctext(d, (ox + 610, y + 50), '콘덴서 = 저장통', 28, YEL, 'lm')
    return im

def bucket(d, x, y, w, h, level, col=(70, 150, 255)):
    if level > 0:
        d.rectangle((x + 6, y + h - (h - 6) * level, x + w - 6, y + h - 6), fill=col)
    d.line((x, y, x, y + h), fill=WHITE, width=6); d.line((x + w, y, x + w, y + h), fill=WHITE, width=6)
    d.line((x, y + h, x + w, y + h), fill=WHITE, width=6)

def b_analogy():
    im, d = layer(150); rr(d, (48, 0, 1032, 146), 24, fill=PANEL, outline=BLUE, width=6)
    # 문
    d.rectangle((110, 25, 175, 125), fill=(150, 95, 55), outline=(90, 55, 30), width=4); d.ellipse((160, 72, 170, 82), fill=YEL)
    ctext(d, (230, 75), '→', 50, WHITE)
    bucket(d, 280, 30, 80, 95, 0.75)
    ctext(d, (420, 50), '문 = 트랜지스터', 36, BLUE, 'lm')
    ctext(d, (420, 102), '물통 = 콘덴서', 36, YEL, 'lm')
    ctext(d, (1010, 125), '※ 이해를 돕는 비유', 20, (140, 150, 170), 'rm')
    return im

def b_01():
    im, d = layer(130); rr(d, (48, 0, 1032, 126), 24, fill=PANEL, outline=(210, 220, 235), width=4)
    bucket(d, 100, 22, 64, 80, 0.85); ctext(d, (190, 62), '전하 있음 = 1', 40, WHITE, 'lm')
    bucket(d, 580, 22, 64, 80, 0.0); ctext(d, (670, 62), '전하 없음 = 0', 40, WHITE, 'lm')
    return im

def b_qcv():
    im, d = layer(180); rr(d, (48, 0, 1032, 116), 22, fill=(250, 250, 250))
    ctext(d, (W // 2, 58), 'Q = C × V', 72, (25, 22, 20))
    ctext(d, (W // 2, 150), '전하량 = 정전용량 × 전압  (같은 C라도 V가 떨어지면 Q↓)', 30, (200, 210, 225))
    return im

def b_wrong():
    im, d = layer(200); rr(d, (48, 0, 1032, 196), 24, fill=(64, 20, 34), outline=RED, width=6)
    ctext(d, (W // 2, 40), '★ 여기서 많이 헷갈림', 32, (255, 220, 225))
    s = '한 번 채우면 영원히 1'; ctext(d, (W // 2 - 20, 98), s, 40, (255, 120, 140))
    tw = d.textlength(s, font=F(40)); d.line((W // 2 - 20 - tw / 2, 100, W // 2 - 20 + tw / 2, 100), fill=(255, 120, 140), width=4)
    ctext(d, (W // 2 + tw / 2 + 10, 96), '×', 52, (255, 90, 110), 'lm')
    ctext(d, (W // 2, 158), '땡! 전하는 조금씩 샌다  O', 44, (255, 110, 130))
    return im

def b_refresh():
    im, d = layer(310); rr(d, (48, 0, 1032, 306), 24, fill=PANEL, outline=GRN, width=6)
    ctext(d, (W // 2, 44), '리프레시 = 약 64ms마다 다시 충전', 40, GRN)
    x0, x1, yt, yb = 120, 990, 95, 270
    d.line((x0, yb, x1, yb), fill=(150, 160, 180), width=3); d.line((x0, yt - 5, x0, yb), fill=(150, 160, 180), width=3)
    ctext(d, (x0 - 10, yt + 5), 'V', 26, (150, 160, 180), 'rm')
    th = yb - (yb - yt) * 0.45
    for xx in range(x0, x1, 22): d.line((xx, th, xx + 11, th), fill=(255, 120, 140), width=2)
    ctext(d, (x1, th + 18), '여기 아래면 0으로 착각!', 22, (255, 140, 155), 'rm')
    pts, per = [], 210
    for xx in range(x0, x1):
        ph = ((xx - x0) % per) / per
        v = math.exp(-ph * 0.75)
        pts.append((xx, yb - (yb - yt) * 0.95 * v))
        if (xx - x0) % per == per - 1 and xx + 1 < x1:
            pts.append((xx + 1, yb - (yb - yt) * 0.95))
    d.line(pts, fill=YEL, width=6)
    for k in range(1, 5):
        xx = x0 + k * per
        if xx < x1: ctext(d, (xx, yt - 8), '충전!', 22, GRN)
    ctext(d, (x0 + 60, yb + 20), '시간 →', 22, (150, 160, 180))
    return im

TBL_X = [48, 330, 680, 1032]
def tbl_row(cells, h=78, hl=None, header=False):
    im, d = layer(h)
    for k in range(3):
        fill = (40, 60, 95) if header else PANEL
        if hl == k: fill = (90, 75, 20)
        d.rectangle((TBL_X[k], 0, TBL_X[k + 1], h - 1), fill=fill, outline=(210, 220, 235), width=3)
        col = YEL if (hl == k) else WHITE
        ctext(d, ((TBL_X[k] + TBL_X[k + 1]) // 2, h // 2), cells[k], 36, col)
    return im

def b_volatile():
    im, d = layer(110); rr(d, (48, 0, 1032, 106), 24, fill=YEL)
    ctext(d, (W // 2, 53), '전원 OFF → 전하 탈출 → 데이터 삭제!', 42, (25, 22, 20)); return im

def b_question():
    im, d = layer(150)
    ctext(d, (W // 2, 40), 'D램이 주기적으로', 50, WHITE); ctext(d, (W // 2, 105), '리프레시하는 이유는?', 50, WHITE); return im

OPTS = ['① 전압이 너무 높아서', '② 콘덴서 전하가 새어 나가서', '③ 트랜지스터가 과열돼서', '④ 저항이 0이라서']
def b_opt(k, correct=False):
    def f():
        im, d = layer(78)
        rr(d, (130, 2, 950, 74), 18, fill=(90, 220, 140) if correct else (18, 30, 54), outline=(90, 220, 140) if correct else (210, 220, 235), width=4)
        ctext(d, (W // 2, 38), OPTS[k], 38, (15, 30, 20) if correct else WHITE); return im
    return f

def b_explain():
    im, d = layer(70); rr(d, (110, 0, 970, 64), 14, fill=PANEL, outline=YEL, width=3)
    ctext(d, (W // 2, 32), '전하가 새면 V↓ → 1이 0으로! 그래서 다시 충전', 30, YEL); return im

def b_sum(label, val, col):
    def f():
        im, d = layer(100); rr(d, (48, 0, 1032, 96), 22, fill=PANEL, outline=col, width=5)
        ctext(d, (85, 48), label, 38, col, 'lm'); ctext(d, (1000, 48), val, 36, WHITE, 'rm'); return im
    return f

def b_final():
    im, d = layer(110); rr(d, (48, 0, 1032, 106), 24, fill=YEL)
    ctext(d, (W // 2, 53), 'D램 = 콘덴서 수십억 개!', 50, (25, 22, 20)); return im

def b_dyn():
    im, d = layer(165); rr(d, (48, 0, 1032, 116), 22, fill=(250, 250, 250))
    ctext(d, (W // 2, 58), 'D = Dynamic (동적)', 64, (25, 22, 20))
    ctext(d, (W // 2, 145), '가만두면 전하가 샌다 → 계속 다시 채워야 하는 램', 32, (200, 210, 225))
    return im

def b_busy():
    im, d = layer(60); ctext(d, (W // 2, 30), '쉬지 않고 리프레시하는 "바쁜 램"', 36, ORG); return im

def b_mem(label, val, col, txtcol=(25, 22, 20)):
    def f():
        im, d = layer(100); rr(d, (48, 0, 1032, 96), 22, fill=PANEL, outline=(210, 220, 235), width=4)
        ctext(d, (85, 48), label, 38, WHITE, 'lm')
        tw = d.textlength(val, font=F(34))
        rr(d, (1000 - tw - 40, 18, 1000, 78), 16, fill=col); ctext(d, (1000 - tw / 2 - 20, 48), val, 34, txtcol)
        return im
    return f

def b_memsum():
    im, d = layer(130); rr(d, (48, 0, 1032, 126), 24, fill=YEL)
    ctext(d, (W // 2, 40), '꺼지면 사라지는 RAM = D램', 40, (25, 22, 20))
    ctext(d, (W // 2, 92), '꺼져도 남는 SSD = 낸드플래시', 40, (25, 22, 20)); return im

N = len(LINES)
BLOCKS = [
    # 0 오프닝
    (0, 1, 176, b_title, 0), (0, 1, 420, b_intro, 0.3),
    # 1-2 1T1C, 1과 0
    (1, 3, 190, heading('딱 두 개로 끝!'), 0), (1, 3, 290, b_1t1c, 0.1),
    (1, 3, 712, b_analogy, 1.8), (2, 3, 878, b_01, 0),
    # 3-5 오답 → 샌다 → 리프레시
    (3, 6, 190, heading('한 번 채우면 끝?'), 0), (4, 6, 285, b_wrong, 0), (5, 6, 500, b_refresh, 0),
    # 6 D = Dynamic
    (6, 7, 190, heading('D램의 D는?'), 0), (6, 7, 285, b_dyn, 0),
    (6, 7, 475, lambda: tbl_row(['', 'D램', 'S램'], header=True), 1.4),
    (6, 7, 553, lambda: tbl_row(['뜻', 'Dynamic 동적', 'Static 정적']), 1.6),
    (6, 7, 631, lambda: tbl_row(['리프레시', '계속 필요', '필요 없음'], hl=1), 2.0),
    (6, 7, 709, lambda: tbl_row(['쓰는 곳', 'PC·노트북 램', 'CPU 캐시']), 2.6),
    # 7-10 노트북·PC 메모리
    (7, 11, 190, heading('노트북·PC 메모리는?'), 0),
    (8, 11, 290, b_mem('메모리(RAM) 16GB', 'D램 · DDR5 / LPDDR5', YEL), 0),
    (8, 11, 400, b_mem('그래픽카드 메모리', 'D램 · GDDR', YEL), 3.5),
    (10, 11, 510, b_mem('SSD (저장공간)', '낸드플래시 · D램 아님!', RED, WHITE), 0),
    (10, 11, 620, b_mem('CPU 캐시', 'S램', BLUE), 1.2),
    (10, 11, 750, b_memsum, 2.2),
    # 11 정리
    (11, 12, 190, heading('한 줄 정리'), 0),
    (11, 12, 290, b_sum('D램 셀', '트랜지스터 1 + 콘덴서 1', YEL), 0.1),
    (11, 12, 405, b_sum('D = Dynamic', '새는 전하를 계속 리프레시', GRN), 0.5),
    (11, 12, 520, b_sum('PC·노트북 램', '전부 D램  (SSD는 낸드)', BLUE), 0.9),
    (11, 12, 640, b_final, 1.4),
]
_bc = {}
def block_img(i):
    if i not in _bc: _bc[i] = BLOCKS[i][3]()
    return _bc[i]

# ---------------- 캐릭터 ----------------
def load(n): return Image.open(os.path.join(CHAR, n)).convert('RGBA')
SPR = {k: load(f'{k}_idle.png') for k in CAST}
EEL_TALK = load('eel_talk.png').resize(SPR['eel'].size, Image.LANCZOS)
POS = {'capy': (33, 1074), 'peng': (420, 1115), 'eel': (837, 1096)}   # 어제 영상과 동일 위치
_sc = {}
def scaled(img, s, key):
    k = (key, round(s, 3))
    if k not in _sc:
        _sc[k] = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS)
    return _sc[k]

def draw_chars(fr, t, li, countdown):
    for k in ('capy', 'peng', 'eel'):
        if countdown and k == 'eel': continue
        img, key = SPR[k], k
        speaking = (li is not None and LINES[li][0] == k and not countdown and
                    starts[li] <= t <= starts[li] + len(clips[li]) / SR)
        s = 1.0; dy = 2.5 * math.sin(t * 2.2 + hash(k) % 7)
        if speaking:
            amp = envelope(li, t - starts[li])
            s = 1.08; dy = -14 * abs(math.sin((t - starts[li]) * 7.5))
            if k == 'eel' and amp > 0.06: img, key = EEL_TALK, 'eel_talk'
        if ANSWER_T and ANSWER_T <= t < ANSWER_T + 2.2 and not speaking:
            dy = -18 * abs(math.sin((t - ANSWER_T) * 9))
        x, y = POS[k]
        if countdown:
            x = {'capy': 33, 'peng': 760}[k]
        im = scaled(img, s, key)
        bx = x + SPR[k].width / 2 - im.width / 2
        by = y + SPR[k].height - im.height + dy
        fr.paste(im, (int(bx), int(by)), im)

# ---------------- 자막 ----------------
_subc = {}
def wrap(d, s, size, maxw):
    if d.textlength(s, font=F(size)) <= maxw: return [s]
    words = s.split(' '); best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        m = max(d.textlength(a, font=F(size)), d.textlength(b, font=F(size)))
        if best is None or m < best[0]: best = (m, [a, b])
    return best[1]

def subtitle(key, who, txt):
    if key in _subc: return _subc[key]
    im, d = layer(170)
    col = CAST[who]['color'] if who else (200, 205, 215)
    tcol = CAST[who]['text'] if who else WHITE
    rr(d, (38, 36, 1042, 166), 26, fill=(0, 0, 0), outline=col, width=5)
    if who:
        nm = CAST[who]['name']; tw = d.textlength(nm, font=F(24))
        rr(d, (64, 6, 64 + tw + 30, 46), 12, fill=col); ctext(d, (64 + 15 + tw / 2, 26), nm, 24, (20, 20, 25))
    size = 44
    lines = wrap(d, txt, size, 930)
    if len(lines) > 1: size = 40; lines = wrap(d, txt, size, 930)
    for k, ln in enumerate(lines):
        ctext(d, (W // 2, 101 + (k - (len(lines) - 1) / 2) * 50), ln, size, tcol)
    _subc[key] = im; return im

# ---------------- 프레임 ----------------
BGIMG = make_bg()
HDR, hd = layer(150)
ctext(hd, (W // 2, 72), '전기기능사 · 1분 개념', 42, (225, 230, 240))
ctext(hd, (W // 2, 120), '전기 삼총사 | 반도체 특집: D램과 콘덴서', 26, (165, 175, 192))
CONF = [(random.Random(i).uniform(0, W), random.Random(i + 99).uniform(-600, 0), random.Random(i + 7).choice([YEL, BLUE, GRN, RED, (255, 255, 255)]),
         random.Random(i + 3).uniform(250, 520), random.Random(i + 5).uniform(0, 6.28)) for i in range(70)]

def ease(p): p = max(0.0, min(1.0, p)); return 1 - (1 - p) ** 3

def frame(t):
    fr = BGIMG.copy()
    fr.paste(HDR, (0, 0), HDR)
    ImageDraw.Draw(fr).rectangle((0, 0, int(W * t / TOTAL), 12), fill=YEL)
    li = line_at(t)
    countdown = CD_START is not None and CD_START <= t < CD_START + 3.0
    if li is not None:
        for i, (a, b, y, fn, dl) in enumerate(BLOCKS):
            if a <= li < b:
                appear_t = starts[a] + dl
                if t < appear_t: continue
                p = ease((t - appear_t) / 0.32)
                im = block_img(i)
                if p < 1:
                    s = 0.92 + 0.08 * p
                    im2 = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR)
                    a_ = im2.getchannel('A').point(lambda v: int(v * p))
                    im2.putalpha(a_)
                    fr.paste(im2, (int((W - im2.width) / 2), int(y + (im.height - im2.height) / 2 + 20 * (1 - p))), im2)
                else:
                    fr.paste(im, (0, y), im)
    draw_chars(fr, t, li, countdown)
    d = ImageDraw.Draw(fr)
    if countdown:
        n = 3 - int(t - CD_START); ph = (t - CD_START) % 1
        r = 95 * (1.12 - 0.12 * ease(ph * 3))
        d.ellipse((540 - r, 1270 - r, 540 + r, 1270 + r), fill=YEL, outline=(255, 255, 255), width=5)
        ctext(d, (540, 1262), str(n), 120, (25, 22, 20))
        sub = subtitle('cd', None, '째깍 째깍...')
        fr.paste(sub, (0, 1470), sub)
    elif li is not None:
        sub = subtitle(li, LINES[li][0], LINES[li][1])
        fr.paste(sub, (0, 1470), sub)
    if ANSWER_T and ANSWER_T - 0.2 <= t < ANSWER_T + 2.4:
        e = t - (ANSWER_T - 0.2)
        for (x, y0, col, v, ph) in CONF:
            y = y0 + v * e; xx = x + 30 * math.sin(e * 4 + ph)
            if 0 < y < 1000: d.rectangle((xx, y, xx + 14, y + 8), fill=col)
    return fr

def main():
    os.makedirs(os.path.join(HERE, 'build'), exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        for ts in sys.argv[2].split(','):
            frame(float(ts)).save(os.path.join(HERE, 'build', f'preview_{ts}.png'))
        print('TOTAL', round(TOTAL, 2), 'starts', [round(s, 2) for s in starts]); return
    aud = build_audio()
    out = os.path.join(HERE, 'dram_capacitor_short.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-i', aud, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    nf = int(TOTAL * FPS)
    for i in range(nf):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 300 == 0: print(f'{i}/{nf}', flush=True)
    p.stdin.close(); p.wait(); print('done', out, round(TOTAL, 2))

if __name__ == '__main__':
    main()
