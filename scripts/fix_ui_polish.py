import json
import os
import re

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader'
DATA_DIR = os.path.join(PROJ, 'data')

# 1. Fix TOC items in reader_bundle.js (add 'title' key) and TOC display in index.html
rb_path = os.path.join(DATA_DIR, 'reader_bundle.js')
raw_rb = open(rb_path, encoding='utf-8').read()
prefix, rest = raw_rb.split('=', 1)
rb = json.loads(rest.strip().rstrip(';'))
for t in rb['toc']:
    t['title'] = t.get('chapter') or t.get('title') or ''
with open(rb_path, 'w', encoding='utf-8') as f:
    f.write(prefix.strip() + ' = ' + json.dumps(rb, ensure_ascii=False) + ';\n')

idx_path = os.path.join(PROJ, 'index.html')
idx_s = open(idx_path, encoding='utf-8').read()
idx_s = idx_s.replace('data/reader_bundle.js?v=620', 'data/reader_bundle.js?v=621')
idx_s = idx_s.replace('<span>${t.title}</span><span>p. ${t.page}</span>', '<span>${t.title || t.chapter}</span><span>${t.orig_page_range || ("p. " + t.page)}</span>')
with open(idx_path, 'w', encoding='utf-8') as f:
    f.write(idx_s)

# 2. Enrich consistency_bundle.js so every field used by consistency.html is populated (0 undefined)
cb_path = os.path.join(DATA_DIR, 'consistency_bundle.js')
raw_cb = open(cb_path, encoding='utf-8').read()
cprefix, crest = raw_cb.split('=', 1)
cb = json.loads(crest.strip().rstrip(';'))

CAT_KO = {
    'guides': '안내자 (Guides)',
    'nobility': '왕족·영주 (Nobility)',
    'knights': '기사·수련생 (Knights)',
    'soldiers': '병사·공성병 (Soldiers)',
    'craftsmen': '장인·석공 (Craftsmen)',
    'villagers': '마을 주민·상인 (Villagers)',
    'castle_staff': '성채 직속 (Castle Staff)',
    'entertainers': '예능인 (Entertainers)',
    'clergy': '수도사 (Clergy)',
}
for c in cb['characters']:
    c['group'] = CAT_KO.get(c.get('category', ''), c.get('category', 'Character'))
    c['age'] = c.get('ko', c['name'])
    c['historical_notes'] = c.get('hist_note', '')
    c['prompt_token'] = c.get('token', '')

for b in cb['backgrounds']:
    b['description'] = b.get('hist_note', '')
    b['prompt_token'] = b.get('token', '')

with open(cb_path, 'w', encoding='utf-8') as f:
    f.write(cprefix.strip() + ' = ' + json.dumps(cb, ensure_ascii=False) + ';\n')

# 3. Fix consistency.html: lineup filenames, history rules, background era filters, cache-bust
cons_path = os.path.join(PROJ, 'consistency.html')
cs = open(cons_path, encoding='utf-8').read()

cs = cs.replace('assets/lineups/lineup_1_pharaohs_explorers.jpg', 'assets/lineups/lineup_1_nobility_knights.jpg')
cs = cs.replace('assets/lineups/lineup_2_royals_society_guides.jpg', 'assets/lineups/lineup_2_castle_life_guides.jpg')
cs = re.sub(r'<h2>키 비교 라인업 1[^<]*</h2>', '<h2>키 비교 라인업 1 — 기사 · 왕족 · 영주 · 병사 (182cm → 165cm)</h2>', cs)
cs = re.sub(r'<h2>키 비교 라인업 2[^<]*</h2>', '<h2>키 비교 라인업 2 — 성채 주민 · 농노 · 잭 &amp; 애니 (175cm → 122cm)</h2>', cs)
cs = cs.replace('data/consistency_bundle.js?v=1', 'data/consistency_bundle.js?v=2')
cs = cs.replace('배경 이름 · 시대 · 선박/해역 검색...', '배경 이름 · 시대 · 성채/전장 검색...')
cs = cs.replace("localStorage.getItem('mp_theme')", "localStorage.getItem('kc_theme')")
cs = cs.replace("localStorage.setItem('mp_theme'", "localStorage.setItem('kc_theme'")

# Replace History rules block
new_rules = """    <div class="rules-grid">
      <div class="rule-card"><h3>1. 성채 건축 변천 고증 (11~15세기)</h3><p>11세기 초기 노르만 목조 모트-앤-베일리(Motte-and-Bailey) 성과 12~14세기 석조 동심원 성(Concentric Castle), 해자·도개교·철격자문·총안(Arrow Loops)의 구조를 시대별로 정확히 구분했습니다.</p></div>
      <div class="rule-card"><h3>2. 사슬갑옷 vs 판금갑옷 시대 구분</h3><p>12~13세기 사슬갑옷(Hauberk)·서코트와 14~15세기 관절형 강철 판금갑옷(Full Plate Armor)을 명확히 분리하고, 판타지 뿔 투구·스파이크·과장된 대검을 전면 금지했습니다.</p></div>
      <div class="rule-card"><h3>3. 실제 중세 공성 병기와 화포 고증</h3><p>평형추 트레뷰셋(Trebuchet), 이동식 목조 공성탑(Belfry), 주목 장궁·석궁, 그리고 석조 성채 시대의 종말을 알린 15세기 초기 화약 대포(Bombard)를 역사 다큐멘터리 톤으로 재현했습니다.</p></div>
      <div class="rule-card"><h3>4. 중세 성채와 봉건 마을의 일상</h3><p>골풀(rushes) 깐 대연회장, 태피스트리, 묵은 빵 접시(trencher), 천연 염색 양모·아마포 의복을 철저히 반영하고 현대 지퍼·합성섬유를 배제했습니다.</p></div>
      <div class="rule-card"><h3>5. Jack &amp; Annie 중세 성채 견학 복장</h3><p>얼굴·연령·신장(130cm/122cm)은 시리즈 전체와 동일하게 유지하되, 박물관·중세 성채 탐방에 어울리는 올리브 재킷과 베이지 가디건·코듀로이 오버올로 신규 시트를 제작했습니다.</p></div>
      <div class="rule-card"><h3>6. 전권 620문장 · v4 3×2(1:1) · 원본 쪽수 표기</h3><p>전권 13장 620문장 전체를 1문장=1장(640×640 1:1) · 3×2 워터마크 격리 및 연속 동일 화각 0%로 제작하고, 모든 문장에 원본 책 챕터와 쪽수를 표시했습니다.</p></div>
    </div>"""
cs = re.sub(r'    <div class="rules-grid">.*?</div>\s*</section>', new_rules + '\n  </section>', cs, flags=re.S)

# Replace background era filters
old_era_block = """const bgEras = ['ALL', 'Old Kingdom / Pyramids', 'New Kingdom / Tombs', '1922 / Modern Egypt'];
function matchEra(bg, cat) {
  if (cat === 'ALL') return true;
  const e = bg.era.toLowerCase();
  if (cat === 'Old Kingdom / Pyramids') return e.includes('old kingdom') || e.includes('ancient egypt');
  if (cat === '1922 / Modern Egypt') return e.includes('1922') || e.includes('modern') || e.includes('present') || e.includes('1822');
  return e.includes('new kingdom');
}"""
new_era_block = """const bgEras = ['ALL', '11th–13th c. Early Castles', '13th–15th c. Knights & Life', 'Modern Research'];
function matchEra(bg, cat) {
  if (cat === 'ALL') return true;
  const e = bg.era.toLowerCase();
  if (cat === 'Modern Research') return e.includes('modern');
  if (cat === '11th–13th c. Early Castles') return e.includes('11th') || e.includes('12th') || e === '13th c.';
  return !e.includes('modern') && !(e.includes('11th') || e.includes('12th') || e === '13th c.');
}"""
assert old_era_block in cs, 'Missing old_era_block in consistency.html'
cs = cs.replace(old_era_block, new_era_block)

with open(cons_path, 'w', encoding='utf-8') as f:
    f.write(cs)

print('Fixed TOC in index.html + reader_bundle.js, and fixed lineups/metadata/filters/rules in consistency.html + consistency_bundle.js!')
