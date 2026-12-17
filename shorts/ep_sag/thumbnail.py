"""순간전압강하 편 썸네일   python3 thumbnail.py"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from thumb import *

def wave(w):
    h = int(w * .42); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(w * .04), fill=(18, 30, 54), outline=YEL, width=max(4, w // 110))
    x0, x1, yc, A = w * .06, w * .94, h * .5, h * .32
    def env(p):
        if .38 < p < .42: return 1 - .7 * (p - .38) / .04
        if .58 < p < .62: return .3 + .7 * (p - .58) / .04
        return .3 if .42 <= p <= .58 else 1
    pts = [(x, yc - A * env((x - x0) / (x1 - x0)) * math.sin(2 * math.pi * 7 * (x - x0) / (x1 - x0))) for x in range(int(x0), int(x1))]
    d.line(pts, fill=BLUE, width=max(4, w // 90))
    xa, xb = x0 + .38 * (x1 - x0), x0 + .62 * (x1 - x0)
    d.rectangle((xa, h * .1, xb, h * .9), outline=RED, width=max(4, w // 110))
    d.text(((xa + xb) / 2, h * .17), '뚝!', font=F(int(w * .075)), fill=RED, anchor='mm')
    return im.rotate(-4, resample=Image.BICUBIC, expand=True)

make(os.path.dirname(os.path.abspath(__file__)), '전기 삼총사 · 반도체 특집', '0.1초 만에', '공장이 멈춘다?!',
     '정전보다 무서운 순간전압강하', '원인 · 피해 · UPS 대책까지 1분 정리', wave)
print('ok')
