"""전기 삼총사 쇼츠 공통 렌더 엔진 (ep_dram 편의 레이아웃·캐릭터·자막을 그대로 따름)

에피소드 스크립트는 LINES / BLOCKS / 제목을 정해서 run() 을 부른다.
  LINES  = [(화자, 자막), ...]            화자: 'peng' | 'eel' | 'capy'
  voice/NN.wav                           LINES 순서대로 01, 02, ...
  BLOCKS = [(나타나는 줄, 사라지는 줄, y, 그리기 함수, 지연초), ...]
"""
import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
CHAR = os.path.join(ROOT, 'assets', 'characters')
W, H, FPS = 1080, 1920, 30
BG = (12, 25, 42)
YEL = (255, 214, 64); BLUE = (77, 163, 255); ORG = (255, 150, 60)
GRN = (88, 214, 141); RED = (235, 80, 100); WHITE = (240, 244, 250)
PANEL = (22, 36, 62); INK = (25, 22, 20); GRAY = (150, 160, 180)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
_fc = {}
def F(s):
    if s not in _fc: _fc[s] = ImageFont.truetype(FONT, s, index=1)
    return _fc[s]

CAST = {   # 목소리(Speko · Google Gemini TTS): 펭귄 Zephyr, 뱀장어 Kore, 카피바라 Charon
    'peng': dict(name='펭귄', color=YEL, text=WHITE),
    'eel':  dict(name='뱀장어', color=BLUE, text=(150, 205, 255)),
    'capy': dict(name='카피바라', color=ORG, text=(255, 195, 140)),
}
SR = 24000

# ---------------- 그리기 도우미 (에피소드에서 사용) ----------------
def rr(d, box, r, fill=None, outline=None, width=0):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def ctext(d, xy, s, size, fill, anchor='mm'):
    d.text(xy, s, font=F(size), fill=fill, anchor=anchor)

def layer(h):
    im = Image.new('RGBA', (W, h), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def heading(txt):
    def f():
        im, d = layer(90); ctext(d, (W // 2, 45), txt, 64, YEL); return im
    return f

def title_card(title, sub):
    def f():
        im, d = layer(220); rr(d, (48, 2, 1032, 216), 30, fill=YEL)
        ctext(d, (W // 2, 80), title, 104, INK); ctext(d, (W // 2, 180), sub, 40, (40, 35, 30)); return im
    return f

def info_panel(head, rows, col=GRN):
    """rows: [(왼쪽 라벨, 오른쪽 값, 값 색)]"""
    def f():
        h = 80 + len(rows) * 95 + 20
        im, d = layer(h); rr(d, (48, 0, 1032, h - 4), 26, fill=PANEL, outline=col, width=6)
        ctext(d, (W // 2, 52), head, 40, col)
        for k, (lab, val, vc) in enumerate(rows):
            y = 105 + k * 95
            ctext(d, (88, y + 38), lab, 38, WHITE, 'lm')
            rr(d, (395, y, 990, y + 76), 16, fill=(16, 28, 50), outline=(210, 220, 235), width=4)
            ctext(d, (692, y + 38), val, 34, vc)
        return im
    return f

def text_line(txt, size=46, col=WHITE):
    def f():
        im, d = layer(int(size * 1.7)); ctext(d, (W // 2, int(size * .85)), txt, size, col); return im
    return f

def wrong_box(wrong, right):
    def f():
        im, d = layer(200); rr(d, (48, 0, 1032, 196), 24, fill=(64, 20, 34), outline=RED, width=6)
        ctext(d, (W // 2, 40), '★ 여기서 많이 헷갈림', 32, (255, 220, 225))
        ctext(d, (W // 2 - 20, 98), wrong, 40, (255, 120, 140))
        tw = d.textlength(wrong, font=F(40)); d.line((W // 2 - 20 - tw / 2, 100, W // 2 - 20 + tw / 2, 100), fill=(255, 120, 140), width=4)
        ctext(d, (W // 2 + tw / 2 + 10, 96), '×', 52, (255, 90, 110), 'lm')
        ctext(d, (W // 2, 158), right + '  O', 44, (255, 110, 130)); return im
    return f

TBL_X = [48, 330, 680, 1032]
def tbl_row(cells, h=78, hl=None, header=False, size=34):
    def f():
        im, d = layer(h)
        for k in range(3):
            fill = (40, 60, 95) if header else PANEL
            if hl == k: fill = (90, 75, 20)
            d.rectangle((TBL_X[k], 0, TBL_X[k + 1], h - 1), fill=fill, outline=(210, 220, 235), width=3)
            ctext(d, ((TBL_X[k] + TBL_X[k + 1]) // 2, h // 2), cells[k], size, YEL if hl == k else WHITE)
        return im
    return f

def sum_row(label, val, col):
    def f():
        im, d = layer(100); rr(d, (48, 0, 1032, 96), 22, fill=PANEL, outline=col, width=5)
        ctext(d, (85, 48), label, 38, col, 'lm'); ctext(d, (1000, 48), val, 36, WHITE, 'rm'); return im
    return f

def yellow_card(*lines, size=46):
    def f():
        h = 40 + len(lines) * int(size * 1.25)
        im, d = layer(h + 6); rr(d, (48, 0, 1032, h), 24, fill=YEL)
        for k, ln in enumerate(lines):
            ctext(d, (W // 2, 20 + int(size * 1.25) * (k + .5)), ln, size, INK)
        return im
    return f

def panel(h, col=(210, 220, 235), width=4):
    im, d = layer(h); rr(d, (48, 0, 1032, h - 4), 24, fill=PANEL, outline=col, width=width); return im, d

def arrow(d, x0, y, x1, col=WHITE, w=6):
    d.line((x0, y, x1 - 14, y), fill=col, width=w); d.polygon([(x1, y), (x1 - 20, y - 13), (x1 - 20, y + 13)], fill=col)

def sine(d, x0, x1, yc, amp, col, w=5, cycles=2.0, env=None):
    pts = []
    for x in range(int(x0), int(x1)):
        p = (x - x0) / (x1 - x0); a = amp * (env(p) if env else 1)
        pts.append((x, yc - a * math.sin(2 * math.pi * cycles * p)))
    d.line(pts, fill=col, width=w)

# ---------------- 엔진 ----------------
def _read_wav(p):
    with wave.open(p) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    idx = np.nonzero(np.abs(x) > 0.01)[0]
    if len(idx): x = x[max(0, idx[0] - 600): idx[-1] + 1200]
    return x / (np.abs(x).max() + 1e-6) * 0.85

def _make_bg():
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im); rnd = random.Random(7)
    bolt = [(0, 0), (14, 0), (8, 16), (18, 16), (-2, 44), (4, 22), (-6, 22)]
    for _ in range(34):
        x, y, s = rnd.randint(20, W - 40), rnd.randint(150, H - 60), rnd.uniform(0.9, 1.7)
        a = rnd.uniform(-0.4, 0.4)
        d.polygon([(x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s) for px, py in bolt], fill=(22, 38, 60))
    return im

def _ease(p): p = max(0.0, min(1.0, p)); return 1 - (1 - p) ** 3

def _wrap(d, s, size, maxw):
    if d.textlength(s, font=F(size)) <= maxw: return [s]
    words = s.split(' '); best = None
    for i in range(1, len(words)):
        a, b = ' '.join(words[:i]), ' '.join(words[i:])
        m = max(d.textlength(a, font=F(size)), d.textlength(b, font=F(size)))
        if best is None or m < best[0]: best = (m, [a, b])
    return best[1]

def run(here, lines, blocks, header_sub, out_name, header_main='전기기능사 · 1분 개념',
        gap=0.25, start=0.3, tail=1.3, theme=None):
    """theme(선택): bg(Image), hdr_main, hdr_sub, bar, sub_fill 색 — 없으면 기본 남색 테마"""
    th = dict(hdr_main=(225, 230, 240), hdr_sub=(165, 175, 192), bar=YEL, sub_fill=(0, 0, 0))
    th.update(theme or {})
    cast = dict(CAST); cast.update(th.get('cast', {}))   # 실사 테마 등에서 화자 이름·색 교체
    clips = [_read_wav(os.path.join(here, 'voice', f'{i + 1:02d}.wav')) for i in range(len(lines))]
    starts, t = [], start
    for c in clips:
        starts.append(t); t += len(c) / SR + gap
    total = t + tail

    def line_at(t):
        cur = None
        for i, s in enumerate(starts):
            if t >= s: cur = i
        return cur

    def env(i, lt):
        c = clips[i]; a = int(lt * SR)
        if a < 0 or a >= len(c): return 0.0
        seg = c[max(0, a - 400): a + 400]; return float(np.sqrt((seg ** 2).mean()))

    bg = th['bg'] if th.get('bg') is not None else _make_bg()
    hdr, hd = layer(150)
    ctext(hd, (W // 2, 72), header_main, 42, th['hdr_main']); ctext(hd, (W // 2, 120), header_sub, 26, th['hdr_sub'])
    bc = {}
    def block_img(i):
        if i not in bc: bc[i] = blocks[i][3]()
        return bc[i]

    load = lambda n: Image.open(os.path.join(CHAR, n)).convert('RGBA')
    spr = {k: load(f'{k}_idle.png') for k in CAST}
    eel_talk = load('eel_talk.png').resize(spr['eel'].size, Image.LANCZOS)
    pos = {'capy': (33, 1074), 'peng': (420, 1115), 'eel': (837, 1096)}
    sc = {}
    def scaled(img, s, key):
        k = (key, round(s, 3))
        if k not in sc: sc[k] = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS)
        return sc[k]

    subc = {}
    def subtitle(li):
        if li in subc: return subc[li]
        who, txt = lines[li]
        im, d = layer(170); col, tcol = cast[who]['color'], cast[who]['text']
        rr(d, (38, 36, 1042, 166), 26, fill=th['sub_fill'], outline=col, width=5)
        nm = cast[who]['name']; tw = d.textlength(nm, font=F(24))
        rr(d, (64, 6, 64 + tw + 30, 46), 12, fill=col); ctext(d, (64 + 15 + tw / 2, 26), nm, 24, (20, 20, 25))
        size = 44; ls = _wrap(d, txt, size, 930)
        if len(ls) > 1: size = 40; ls = _wrap(d, txt, size, 930)
        for k, ln in enumerate(ls):
            ctext(d, (W // 2, 101 + (k - (len(ls) - 1) / 2) * 50), ln, size, tcol)
        subc[li] = im; return im

    def frame(t):
        fr = bg.copy(); fr.paste(hdr, (0, 0), hdr)
        ImageDraw.Draw(fr).rectangle((0, 0, int(W * t / total), 12), fill=th['bar'])
        li = line_at(t)
        if li is not None:
            for i, (a, b, y, fn, dl) in enumerate(blocks):
                if not (a <= li < b): continue
                at = starts[a] + dl
                if t < at: continue
                p = _ease((t - at) / 0.32); im = block_img(i)
                if p < 1:
                    s = 0.92 + 0.08 * p
                    im2 = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR)
                    im2.putalpha(im2.getchannel('A').point(lambda v: int(v * p)))
                    fr.paste(im2, (int((W - im2.width) / 2), int(y + (im.height - im2.height) / 2 + 20 * (1 - p))), im2)
                else:
                    fr.paste(im, (0, y), im)
        if not th.get('sprites', True):
            spk = li is not None and starts[li] <= t <= starts[li] + len(clips[li]) / SR
            if th.get('overlay'): th['overlay'](fr, t, lines[li][0] if li is not None else None, spk)
        for k in (('capy', 'peng', 'eel') if th.get('sprites', True) else ()):
            img, key = spr[k], k
            speaking = li is not None and lines[li][0] == k and starts[li] <= t <= starts[li] + len(clips[li]) / SR
            s = 1.0; dy = 2.5 * math.sin(t * 2.2 + {'capy': 1, 'peng': 3, 'eel': 5}[k])
            if speaking:
                s = 1.08; dy = -14 * abs(math.sin((t - starts[li]) * 7.5))
                if k == 'eel' and env(li, t - starts[li]) > 0.06: img, key = eel_talk, 'eel_talk'
            x, y = pos[k]; im = scaled(img, s, key)
            fr.paste(im, (int(x + spr[k].width / 2 - im.width / 2), int(y + spr[k].height - im.height + dy)), im)
        if li is not None:
            sub = subtitle(li); fr.paste(sub, (0, th.get('sub_y', 1470)), sub)
        return fr

    os.makedirs(os.path.join(here, 'build'), exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[1] == '--preview':
        for ts in sys.argv[2].split(','):
            frame(float(ts)).save(os.path.join(here, 'build', f'preview_{ts}.png'))
        print('TOTAL', round(total, 2), 'starts', [round(s, 2) for s in starts]); return

    mix = np.zeros(int(total * SR) + SR, np.float32)
    for s, c in zip(starts, clips):
        a = int(s * SR); mix[a:a + len(c)] += c
    mix = mix[:int(total * SR)]; mix /= max(1.0, np.abs(mix).max() / 0.95)
    aud = os.path.join(here, 'build', 'audio.wav')
    with wave.open(aud, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    out = os.path.join(here, out_name)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-i', aud, '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print('done', out, round(total, 2))
