"""시리즈 공통 썸네일 (가로 1280x720 + 세로 1080x1920). ep_dram/thumbnail.py 스타일."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
CHAR = os.path.join(ROOT, 'assets', 'characters')
BG = (12, 25, 42); YEL = (255, 214, 64); WHITE = (245, 248, 252); DARK = (25, 22, 20)
BLUE = (77, 163, 255); RED = (235, 80, 100)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def F(s): return ImageFont.truetype(FONT, s, index=1)
def spr(n, h):
    im = Image.open(os.path.join(CHAR, n)).convert('RGBA')
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def background(w, h):
    im = Image.new('RGB', (w, h), BG); d = ImageDraw.Draw(im); rnd = random.Random(3)
    glow = Image.new('L', (w, h), 0); ImageDraw.Draw(glow).ellipse((w * .15, h * .1, w * .85, h * .9), fill=70)
    im.paste((40, 70, 120), (0, 0), glow.filter(ImageFilter.GaussianBlur(min(w, h) / 5)))
    bolt = [(0, 0), (14, 0), (8, 16), (18, 16), (-2, 44), (4, 22), (-6, 22)]
    for _ in range(int(w * h / 30000)):
        x, y, s, a = rnd.randint(0, w), rnd.randint(0, h), rnd.uniform(1, 2.2), rnd.uniform(-.4, .4)
        d.polygon([(x + (px * math.cos(a) - py * math.sin(a)) * s, y + (px * math.sin(a) + py * math.cos(a)) * s) for px, py in bolt], fill=(30, 50, 80))
    return im

def outlined(d, xy, s, size, fill, stroke=8, anchor='la'):
    d.text(xy, s, font=F(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(8, 14, 26))

def make(here, tag, line1, line2, pill, sub, graphic):
    """graphic(width) -> RGBA 이미지"""
    W, H = 1280, 720; im = background(W, H); d = ImageDraw.Draw(im)
    tw = d.textlength(tag, font=F(30)); d.rounded_rectangle((48, 40, 48 + tw + 30, 86), 14, fill=YEL)
    d.text((63, 63), tag, font=F(30), fill=DARK, anchor='lm')
    outlined(d, (48, 112), line1, 78, WHITE)
    size = 168
    while d.textlength(line2, font=F(size)) > 700: size -= 4
    outlined(d, (40, 205 + (168 - size) // 2), line2, size, YEL, stroke=10)
    pw = d.textlength(pill, font=F(42)) + 60
    d.rounded_rectangle((48, 440, 48 + pw, 520), 20, fill=(255, 255, 255)); d.text((48 + pw / 2, 480), pill, font=F(42), fill=DARK, anchor='mm')
    d.text((52, 556), sub, font=F(32), fill=(190, 205, 225))
    g = graphic(460); im.paste(g, (780, 40), g)
    for n, h, x, y in (('capy_idle.png', 300, 700, 410), ('peng_idle.png', 290, 880, 425), ('eel_talk.png', 390, 1045, 330)):
        s = spr(n, h); im.paste(s, (x, y), s)
    d.rectangle((0, 708, W, 720), fill=YEL)
    im.save(os.path.join(here, 'thumbnail_1280x720.png'))

    W, H = 1080, 1920; im = background(W, H); d = ImageDraw.Draw(im)
    d.text((W // 2, 120), '전기기능사 · ' + tag.split('·')[-1].strip(), font=F(46), fill=(225, 230, 240), anchor='mm')
    outlined(d, (W // 2, 320), line1, 110, WHITE, anchor='mm')
    size = 230
    while d.textlength(line2, font=F(size)) > 960: size -= 4
    outlined(d, (W // 2, 520), line2, size, YEL, stroke=12, anchor='mm')
    g = graphic(820); im.paste(g, ((W - g.width) // 2, 700), g)
    pw = d.textlength(pill, font=F(56)) + 80
    d.rounded_rectangle((W / 2 - pw / 2, 1030 + 20, W / 2 + pw / 2, 1140 + 20), 26, fill=(255, 255, 255))
    d.text((W // 2, 1105), pill, font=F(56), fill=DARK, anchor='mm')
    for n, h, x in (('capy_idle.png', 420, 30), ('peng_idle.png', 400, 390), ('eel_talk.png', 500, 760)):
        s = spr(n, h); im.paste(s, (x, 1760 - h), s)
    d.rectangle((0, 1880, W, 1920), fill=YEL)
    im.save(os.path.join(here, 'thumbnail_1080x1920.png'))
