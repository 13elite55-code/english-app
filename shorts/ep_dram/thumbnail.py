"""D램과 콘덴서 편 썸네일: thumbnail_1280x720.png, thumbnail_1080x1920.png"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR = os.path.join(HERE, '..', 'assets', 'characters')
BG = (12, 25, 42); YEL = (255, 214, 64); WHITE = (245, 248, 252); DARK = (25, 22, 20)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(s): return ImageFont.truetype(FONT, s, index=1)
def spr(n, h):
    im = Image.open(os.path.join(CHAR, n)).convert('RGBA')
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def background(w, h):
    im = Image.new('RGB', (w, h), BG); d = ImageDraw.Draw(im); rnd = random.Random(3)
    # 가운데 은은한 빛
    glow = Image.new('L', (w, h), 0); ImageDraw.Draw(glow).ellipse((w * .15, h * .1, w * .85, h * .9), fill=70)
    im.paste((40, 70, 120), (0, 0), glow.filter(ImageFilter.GaussianBlur(min(w, h) / 5)))
    bolt = [(0, 0), (14, 0), (8, 16), (18, 16), (-2, 44), (4, 22), (-6, 22)]
    for _ in range(int(w * h / 30000)):
        x, y, s, a = rnd.randint(0, w), rnd.randint(0, h), rnd.uniform(1, 2.2), rnd.uniform(-.4, .4)
        d.polygon([(x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s) for px, py in bolt], fill=(30, 50, 80))
    return im

def outlined(d, xy, s, size, fill, stroke=8, anchor='la'):
    d.text(xy, s, font=F(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(8, 14, 26))

def ram_stick(w):
    h = int(w * 0.27); im = Image.new('RGBA', (w, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w, h), int(w * .02), fill=(20, 120, 70), outline=(10, 60, 35), width=max(3, w // 160))
    n = 4; cw = w * 0.19; gap = (w - n * cw) / (n + 1)
    for k in range(n):
        x = gap + k * (cw + gap)
        d.rounded_rectangle((x, h * .14, x + cw, h * .62), 4, fill=(28, 28, 32))
        d.text((x + cw / 2, h * .38), 'DRAM', font=F(int(cw * .2)), fill=(170, 170, 180), anchor='mm')
    pins = 40
    for k in range(pins):
        x = w * .03 + k * (w * .94 / pins)
        if abs(x - w * .55) < w * .015: continue
        d.rectangle((x, h * .76, x + w * .94 / pins * .6, h - 3), fill=(230, 185, 60))
    d.rectangle((w * .55 - w * .012, h * .74, w * .55 + w * .012, h + 2), fill=(0, 0, 0, 0))
    return im.rotate(-6, resample=Image.BICUBIC, expand=True)

def tag(d, xy, text, size, fill, tcol):
    tw = d.textlength(text, font=F(size)); x, y = xy
    d.rounded_rectangle((x, y, x + tw + size * 1.0, y + size * 1.55), size * .45, fill=fill)
    d.text((x + size * .5, y + size * .77), text, font=F(size), fill=tcol, anchor='lm')

def wide():
    W, H = 1280, 720; im = background(W, H); d = ImageDraw.Draw(im)
    tag(d, (48, 40), '전기 삼총사 · 반도체 특집', 30, YEL, DARK)
    outlined(d, (48, 112), 'D램의 정체는', 78, WHITE)
    outlined(d, (40, 205), '콘덴서?!', 168, YEL, stroke=10)
    d.rounded_rectangle((48, 440, 650, 520), 20, fill=(255, 255, 255))
    d.text((349, 480), '노트북 메모리 = 전부 D램?', font=F(42), fill=DARK, anchor='mm')
    d.text((52, 556), 'D의 뜻 · 리프레시 · S램 · SSD까지 1분 정리', font=F(32), fill=(190, 205, 225))
    stick = ram_stick(470); im.paste(stick, (770, 40), stick)
    for n, h, x, y in (('capy_idle.png', 300, 700, 410), ('peng_idle.png', 290, 880, 425), ('eel_talk.png', 390, 1045, 330)):
        s = spr(n, h); im.paste(s, (x, y + (720 - y - h) if y + h > 720 else y), s)
    d.rectangle((0, 708, W, 720), fill=YEL)
    im.save(os.path.join(HERE, 'thumbnail_1280x720.png'))

def tall():
    W, H = 1080, 1920; im = background(W, H); d = ImageDraw.Draw(im)
    d.text((W // 2, 120), '전기기능사 · 반도체 특집', font=F(46), fill=(225, 230, 240), anchor='mm')
    outlined(d, (W // 2, 320), 'D램의 정체는', 110, WHITE, anchor='mm')
    outlined(d, (W // 2, 520), '콘덴서?!', 230, YEL, stroke=12, anchor='mm')
    stick = ram_stick(820); im.paste(stick, ((W - stick.width) // 2, 700), stick)
    d.rounded_rectangle((90, 1030, 990, 1140), 26, fill=(255, 255, 255))
    d.text((W // 2, 1085), '노트북 메모리 = 전부 D램?', font=F(56), fill=DARK, anchor='mm')
    for n, h, x in (('capy_idle.png', 420, 30), ('peng_idle.png', 400, 390), ('eel_talk.png', 500, 760)):
        s = spr(n, h); im.paste(s, (x, 1760 - h), s)
    d.rectangle((0, 1880, W, 1920), fill=YEL)
    im.save(os.path.join(HERE, 'thumbnail_1080x1920.png'))

if __name__ == '__main__':
    wide(); tall(); print('ok')
