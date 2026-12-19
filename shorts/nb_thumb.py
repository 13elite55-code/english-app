"""노트 디자인 썸네일 (세로 1080x1920 + 가로 1280x720). 기출=분홍, 찌릿이 개념=초록"""
import os
import notebook as nb
from notebook import *

def _bg(Wd, Hd, step, top, mx):
    im = Image.new('RGB', (Wd, Hd), nb.P['bg']); d = ImageDraw.Draw(im)
    for y in range(top, Hd, step): d.line((0, y, Wd, y), fill=nb.P['line'], width=2)
    d.line((mx, 0, mx, Hd), fill=nb.P['margin'], width=3)
    return im, d

def _char(n, h):
    s = Image.open(os.path.join(CHAR, n)).convert('RGBA'); return s.resize((int(s.width * h / s.height), h), Image.LANCZOS)

def make(here, kind, title_v, title_h, sub, stamp_txt, q_v, q_h, formula_txt, big):
    nb.use(kind)
    # 세로
    v, d = _bg(1080, 1920, 64, 40, 70)
    def put(img, y, s=1.0, x=0):
        r = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS) if s != 1 else img; v.paste(r, (x, int(y)), r)
    put(sticky(title_v, sub, size=120)(), 120)
    put(stamp(stamp_txt, x=780, rot=7, size=54)(), 450)
    put(navy_box(q_v, size=72)(), 620)
    put(formula(formula_txt, 56, 140)(), 910)
    d.text((540, 1210), big, font=F(140), fill=STAMP, anchor='mm', stroke_width=8, stroke_fill=(255, 255, 255))
    for n, h, x in (('capy_idle.png', 420, 40), ('peng_idle.png', 400, 390), ('eel_talk.png', 500, 735)):
        s = _char(n, h); v.paste(s, (x, 1880 - h), s)
    v.save(os.path.join(here, 'thumbnail_1080x1920.png'))
    # 가로
    im, d = _bg(1280, 720, 48, 30, 52)
    def put2(img, x, y, s):
        r = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS); im.paste(r, (x, y), r)
    put2(sticky([title_h], sub, size=104)(), -10, 24, .7)
    put2(navy_box([q_h], size=54)(), -10, 250, .7)
    put2(formula(formula_txt, 56, 140)(), -10, 370, .7)
    put2(stamp(stamp_txt, x=780, rot=-5, size=54)(), -190, 500, .7)
    for n, h, x, y in (('capy_idle.png', 270, 780, 440), ('peng_idle.png', 260, 940, 455), ('eel_talk.png', 340, 1090, 380)):
        s = _char(n, h); im.paste(s, (x, y), s)
    words = big.split(' ', 1)
    d.text((1010, 110), words[0], font=F(84), fill=NAVY, anchor='mm')
    sz = 120
    while d.textlength(words[1], font=F(sz)) > 500: sz -= 6
    d.text((1010, 235), words[1], font=F(sz), fill=STAMP, anchor='mm', stroke_width=6, stroke_fill=(255, 255, 255))
    im.save(os.path.join(here, 'thumbnail_1280x720.png'))
