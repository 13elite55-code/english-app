"""전력반도체 편 썸네일   python3 thumbnail.py"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from thumb import *

def chip(w):
    h = int(w * .45); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bx0, bx1 = w * .12, w * .88
    for k in range(7):   # 단자
        x = bx0 + (k + .5) * (bx1 - bx0) / 7
        d.rectangle((x - w * .015, h * .78, x + w * .015, h * .98), fill=(200, 200, 210))
    d.rounded_rectangle((bx0, h * .05, bx1, h * .8), int(w * .03), fill=(30, 30, 36), outline=(90, 90, 100), width=max(3, w // 150))
    for cx in (bx0 + w * .06, bx1 - w * .06):
        d.ellipse((cx - w * .025, h * .14 - w * .025, cx + w * .025, h * .14 + w * .025), fill=(120, 120, 130))
    d.text((w / 2, h * .38), 'IGBT · SiC', font=F(int(w * .1)), fill=YEL, anchor='mm')
    d.text((w / 2, h * .62), 'POWER', font=F(int(w * .06)), fill=(170, 170, 180), anchor='mm')
    s = w / 300; ox, oy = w * .86, h * .02
    bolt = [(0, 0), (40, 0), (24, 44), (52, 44), (-6, 120), (12, 60), (-16, 60)]
    d.polygon([(ox + x * s * .8, oy + y * s * .8) for x, y in bolt], fill=YEL, outline=(8, 14, 26))
    return im.rotate(-5, resample=Image.BICUBIC, expand=True)

make(os.path.dirname(os.path.abspath(__file__)), '전기 삼총사 · 반도체 특집', '전기차의 심장', '인버터?!',
     '전력반도체 = 전기 변신 스위치', 'IGBT · SiC · GaN · 직류↔교류 1분 정리', chip)
print('ok')
