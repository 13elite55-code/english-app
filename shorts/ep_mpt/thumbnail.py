"""최대 전력 전달 편 썸네일 (실사 테마)   python3 thumbnail.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *

# 세로: 영상과 같은 배경 + 큰 제목
v = make_bg(); d = ImageDraw.Draw(v)
ctext(d, (540, 75), '전기기사 이론', 52, (255, 255, 255))
rr(d, (56, 200, 1016, 560), 34, fill=NAVY)
rr(d, (300, 225, 780, 285), 30, fill=LIME); ctext(d, (540, 255), '회로이론 · 단골 문제', 32, NAVY)
ctext(d, (540, 370), '최대 전력은', 88, (255, 255, 255)); ctext(d, (540, 480), '언제?', 96, LIME)
s = Image.new('RGBA', (W, 200), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
rr(sd, (520, 50, 980, 140), 18, fill=RED); ctext(sd, (750, 95), '0Ω 쓰면 오답!', 48, (255, 255, 255))
s = s.rotate(6, resample=Image.BICUBIC, center=(750, 95)); v.paste(s, (0, 520), s)
rr(d, (56, 730, 1016, 840), 24, fill=CARD, outline=LIME, width=6); ctext(d, (536, 785), 'R = r  →  Pmax = E² ÷ 4r', 48, NAVY)
v.save(os.path.join(HERE, 'thumbnail_1080x1920.png'))

# 가로: 사진에서 두 사람 부분 + 왼쪽 글자
ph = Image.open(os.path.join(ROOT, 'assets', 'photo', 'engineers_ref.png')).convert('RGB')
crop = ph.crop((180, 760, 1480, 760 + int(1300 * 720 / 820))).resize((820, 720), Image.LANCZOS)
h = Image.new('RGB', (1280, 720), NAVY); h.paste(crop, (460, 0))
g = Image.new('L', (1280, 720), 0); gd = ImageDraw.Draw(g)
for x in range(1280): gd.line((x, 0, x, 720), fill=max(0, min(255, int(255 * (1 - (x - 460) / 160)))))
h.paste(Image.new('RGB', (1280, 720), NAVY), (0, 0), g); d = ImageDraw.Draw(h)
rr(d, (48, 50, 420, 104), 27, fill=LIME); d.text((234, 77), '전기기사 이론 · 회로이론', font=F(28), fill=NAVY, anchor='mm')
d.text((48, 140), '최대 전력은', font=F(84), fill=(255, 255, 255))
d.text((48, 250), '언제?', font=F(120), fill=LIME, stroke_width=4, stroke_fill=NAVY)
rr(d, (48, 430, 560, 510), 18, fill=CARD); d.text((304, 470), 'R = r → E² ÷ 4r', font=F(44), fill=NAVY, anchor='mm')
rr(d, (48, 545, 380, 615), 16, fill=RED); d.text((214, 580), '0Ω 쓰면 오답!', font=F(38), fill=(255, 255, 255), anchor='mm')
h.save(os.path.join(HERE, 'thumbnail_1280x720.png'))
print('ok')
