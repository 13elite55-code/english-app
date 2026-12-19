"""전기로 읽는 주식 지도 편 썸네일   python3 thumbnail.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from thumb import *

def chart(w):
    """4대 산업 2×2 타일 (순위·수익률을 뜻하지 않도록 같은 크기)"""
    h = int(w * .42); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    tiles = (('메모리', 'D램 · HBM', BLUE), ('전력반도체', 'IGBT · SiC', YEL),
             ('배터리', '직류 저장', (88, 214, 141)), ('전력기기', '변압기', (255, 150, 60)))
    tw, th, g = w * .48, h * .47, w * .04
    for k, (n, sub, col) in enumerate(tiles):
        x = (k % 2) * (tw + g); y = (k // 2) * (th + h * .06)
        d.rounded_rectangle((x, y, x + tw, y + th), int(w * .03), fill=(16, 28, 50, 240), outline=col, width=max(4, w // 90))
        d.text((x + tw / 2, y + th * .4), n, font=F(int(w * .06)), fill=col, anchor='mm')
        d.text((x + tw / 2, y + th * .76), sub, font=F(int(w * .036)), fill=(190, 205, 225), anchor='mm')
    cx, cy, s = w * .5, h * .5, w / 600
    bolt = [(0, 0), (40, 0), (24, 44), (52, 44), (-6, 120), (12, 60), (-16, 60)]
    d.polygon([(cx - 12 * s + x * s, cy - 42 * s + y * s) for x, y in bolt], fill=YEL, outline=(8, 14, 26), width=max(3, w // 150))
    return im

make(os.path.dirname(os.path.abspath(__file__)), '전기 삼총사 · 주식 특집', '전기를 알면', '주식이 보인다?!',
     '반도체 · 전기차 · 전력기기 지도', '※ 공부용 산업 정리 · 투자 권유 아님', chart)
print('ok')
