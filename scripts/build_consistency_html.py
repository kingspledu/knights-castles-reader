import os

SRC = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader\consistency.html'
DST = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader\consistency.html'

s = open(SRC, encoding='utf-8').read()
replacements = [
    ('Mummies and Pyramids — Character &amp; Background Consistency Bible', 'Knights and Castles — Character &amp; Background Consistency Bible'),
    ('🏺 Mummies &amp; Pyramids', '🏰 Knights &amp; Castles'),
    ('Magic Tree House Fact Tracker: <em>Mummies and Pyramids</em> — 전체 캐릭터 &amp; 모든 배경 일관성 바이블',
     'Magic Tree House Fact Tracker: <em>Knights and Castles</em> — 전체 캐릭터 &amp; 모든 배경 일관성 바이블'),
    ('고대 이집트(고·중·신왕국 &amp; 1922 발굴)', '중세 유럽(11~15세기 성채·기사·공성전)'),
    ('2종 (175cm → 122cm)', '2종 (182cm → 122cm)'),
    ('백색 아마포 의복 · 실제 방부 의식 · 피라미드 경사로 공법 · 1922 카터 발굴 검증',
     '모트-앤-베일리/동심원 성채 구분 · 사슬/판금갑옷 시대 고증 · 판타지 뿔 투구 금지 · 중세 일상 검증'),
    ('mp_cons_theme', 'kc_cons_theme'),
]
for old, new in replacements:
    s = s.replace(old, new)

with open(DST, 'w', encoding='utf-8') as f:
    f.write(s)
print('Generated', DST, len(s), 'bytes')
