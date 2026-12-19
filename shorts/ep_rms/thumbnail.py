"""실효값·최댓값 편 썸네일 (기출 · 분홍)   python3 thumbnail.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from nb_thumb import *
make(os.path.dirname(os.path.abspath(__file__)), 'pink', ['실효값과', '최댓값'], '실효값과 최댓값', '기출 고난도 문제', '220 쓰면 오답!',
     [[('실효값 ', W_), ('220V', STICKY), ('이면', W_)], [('최댓값은 ', W_), ('220? 311?', STICKY)]],
     [('실효값 220V → 최댓값은 ', W_), ('220? 311?', STICKY)], '220 × √2 ≈ 311V', '진짜 311V?')
print('ok')
