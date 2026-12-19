"""오답노트 #2 썸네일 — #1 표지와 같은 구성 (포스트잇 · 도장 · 남색 문제 · 초록 공식 · 캐릭터)   python3 thumbnail.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *

def cover(Wd, Hd, scale, ox, oy, char_y, char_h):
    bg = Image.new('RGB', (Wd, Hd), PINK); d = ImageDraw.Draw(bg)
    for y in range(int(40 * scale), Hd, int(64 * scale)): d.line((0, y, Wd, y), fill=LINE, width=2)
    d.line((int(70 * scale), 0, int(70 * scale), Hd), fill=MARGIN, width=3)
    def put(img, y):
        im = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS); bg.paste(im, (ox, int(oy + y * scale)), im)
    put(sticky(['Y결선', '선간전압'], '오답노트 #2 · 단골 문제', size=120)(), 0)
    put(stamp('440 쓰면 오답!', x=780, rot=7, size=54)(), 330)
    put(navy_box([[('상전압 ', (255, 255, 255)), ('220V', STICKY), ('이면', (255, 255, 255))],
                  [('선간전압은 ', (255, 255, 255)), ('440? 380?', STICKY)]], size=76)(), 500)
    put(formula('220 × √3 ≈ 380V', 60, 140)(), 790)
    for n, h, x in (('capy_idle.png', char_h, .04), ('peng_idle.png', int(char_h * .95), .36), ('eel_talk.png', int(char_h * 1.2), .68)):
        s = Image.open(os.path.join(CHAR, n)).convert('RGBA'); s = s.resize((int(s.width * h / s.height), h), Image.LANCZOS)
        bg.paste(s, (int(Wd * x), char_y - h), s)
    return bg

v = cover(1080, 1920, 1.0, 0, 120, 1880, 420); vd = ImageDraw.Draw(v)
vd.text((540, 1210), '왜 √3배?', font=F(150), fill=STAMP, anchor='mm', stroke_width=8, stroke_fill=(255, 255, 255))
v.save(os.path.join(HERE, 'thumbnail_1080x1920.png'))

# 가로: 왼쪽 표지 요소, 오른쪽 캐릭터
im = Image.new('RGB', (1280, 720), PINK); d = ImageDraw.Draw(im)
for y in range(30, 720, 48): d.line((0, y, 1280, y), fill=LINE, width=2)
d.line((52, 0, 52, 720), fill=MARGIN, width=3)
def put(img, x, y, s):
    r = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS); im.paste(r, (x, y), r)
put(sticky(['Y결선 선간전압'], '오답노트 #2 · 단골 문제', size=104)(), -10, 24, .7)
put(navy_box([[('상전압 220V → 선간전압은 ', (255, 255, 255)), ('440? 380?', STICKY)]], size=54)(), -10, 250, .7)
put(formula('220 × √3 ≈ 380V', 60, 140)(), -10, 370, .7)
put(stamp('440 쓰면 오답!', x=780, rot=-5, size=54)(), -190, 500, .7)
for n, h, x, y in (('capy_idle.png', 270, 780, 440), ('peng_idle.png', 260, 940, 455), ('eel_talk.png', 340, 1090, 380)):
    s = Image.open(os.path.join(CHAR, n)).convert('RGBA'); s = s.resize((int(s.width * h / s.height), h), Image.LANCZOS); im.paste(s, (x, y), s)
d.text((1010, 110), '왜', font=F(90), fill=NAVY, anchor='mm')
d.text((1010, 230), '√3배?', font=F(120), fill=STAMP, anchor='mm', stroke_width=6, stroke_fill=(255, 255, 255))
im.save(os.path.join(HERE, 'thumbnail_1280x720.png'))
print('ok')
