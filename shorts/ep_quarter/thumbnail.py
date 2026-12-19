"""전압 반 → 전력 ¼ 편 썸네일 (찌릿이 개념 · 초록)   python3 thumbnail.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from nb_thumb import *
make(os.path.dirname(os.path.abspath(__file__)), 'green', ['전압 반이면', '전력도 반?'], '전압 반이면 전력도 반?', '찌릿이 개념', '500W 쓰면 오답!',
     [[('220V · 1kW', STICKY), (' 전열기를', W_)], [('110V', STICKY), ('에 꽂으면?', W_)]],
     [('1kW 전열기, 110V에 꽂으면 ', W_), ('500W? 250W?', STICKY)], 'P = V² ÷ R → 250W', '정답은 ¼!')
print('ok')
