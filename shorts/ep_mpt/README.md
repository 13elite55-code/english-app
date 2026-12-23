# 전기기사 이론 (실사 테마) — 회로이론: 최대 전력 전달 조건

- 배경: 사용자가 준 AI 생성 이미지 (assets/photo/engineers_ref.png, Google Gemini/Veo 레퍼런스)
- 화자: 선임(여, 설명 · Aoede), 신입(남, 질문과 오답 · Puck). 말하는 사람 옆에 이름표와 음성 막대 표시
- 흐름: 문제(E = 100V, r = 10Ω) → 신입의 오답 "R = 0Ω" → R→0, R→∞ 모두 전력 0 → P–R 곡선 → P = E²R ÷ (r+R)², dP/dR = 0 → R = r → Pmax = E² ÷ 4r = 250W → 정리(효율 50%)
- 렌더: `python3 render.py` · 썸네일: `python3 thumbnail.py`
- engine.run 의 theme 에 sprites=False / overlay / cast / sub_y 옵션을 추가해서 실사 배경을 사용
- 업로드 시 YouTube "변경되거나 합성된 콘텐츠" 항목에 **예**로 표시 권장 (실사처럼 보이는 AI 인물)
