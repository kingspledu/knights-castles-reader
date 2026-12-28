import json
import os
from PIL import Image, ImageDraw

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_OUT = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk\knights_consistency_out'
QA_DIR = r'C:\Users\고보민\.gemini\antigravity\brain\1c89d56b-fde0-43a4-933c-78a628c3bcd7\scratch'
os.makedirs(QA_DIR, exist_ok=True)

for sub in ('characters', 'lineups', 'backgrounds'):
    os.makedirs(os.path.join(PROJ, 'assets', sub), exist_ok=True)

def convert_all():
    cons = json.load(open(os.path.join(DATA_DIR, 'consistency_prompts.json'), encoding='utf-8'))['sheets']
    ready = {}
    missing = []
    for sh in cons:
        sid = sh['id']
        stype = sh['type']
        sub = 'characters' if stype == 'character' else ('lineups' if stype == 'lineup' else 'backgrounds')
        src = None
        for ext in ('.webp', '.png', '.jpg'):
            cand = os.path.join(ASIDE_OUT, f'{sid}{ext}')
            if os.path.exists(cand) and os.path.getsize(cand) > 80000:
                src = cand
                break
        if not src:
            missing.append(sid)
            continue
        dst = os.path.join(PROJ, 'assets', sub, f'{sid}.jpg')
        im = Image.open(src).convert('RGB')
        if im.size != (1600, 900):
            im = im.resize((1600, 900), Image.Resampling.LANCZOS)
        im.save(dst, 'JPEG', quality=88, optimize=True)
        ready[sid] = f'assets/{sub}/{sid}.jpg'

    # Build consistency_bundle.js
    chars = json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']
    bgs = json.load(open(os.path.join(DATA_DIR, 'backgrounds.json'), encoding='utf-8'))['backgrounds']
    for c in chars:
        c['image'] = ready.get(c['id'], '')
    for b in bgs:
        b['image'] = ready.get(b['id'], '')
    lineups = [
        {'id': 'lineup_1_nobility_knights', 'title': '키 비교 라인업 1 — 기사 · 왕족 · 영주 · 병사 (182cm → 165cm)', 'image': ready.get('lineup_1_nobility_knights', '')},
        {'id': 'lineup_2_castle_life_guides', 'title': '키 비교 라인업 2 — 성채 주민 · 농노 · 잭 & 애니 (175cm → 122cm)', 'image': ready.get('lineup_2_castle_life_guides', '')},
    ]
    bundle = {'characters': chars, 'lineups': lineups, 'backgrounds': bgs}
    with open(os.path.join(DATA_DIR, 'consistency_bundle.js'), 'w', encoding='utf-8') as f:
        f.write('window.CONSISTENCY_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

    # Build 3 compact QA contact sheets (chars 24, lineups 2, bgs 20)
    def make_grid(items, cols, out_name):
        tw, th = 384, 216
        rows = (len(items) + cols - 1) // cols
        canvas = Image.new('RGB', (cols * tw, rows * (th + 22)), (22, 24, 28))
        draw = ImageDraw.Draw(canvas)
        for i, (label, rel_p) in enumerate(items):
            full_p = os.path.join(PROJ, rel_p)
            if rel_p and os.path.exists(full_p):
                im = Image.open(full_p).convert('RGB').resize((tw, th), Image.Resampling.LANCZOS)
                r, c = divmod(i, cols)
                x, y = c * tw, r * (th + 22)
                canvas.paste(im, (x, y))
                draw.text((x + 6, y + th + 4), label[:42], fill=(235, 225, 200))
        out_p = os.path.join(QA_DIR, out_name)
        canvas.save(out_p, 'JPEG', quality=86, optimize=True)
        return out_p

    q1 = make_grid([(c['id'] + ' ' + c['name'], c['image']) for c in chars], 4, 'knights_qa_chars_24.jpg')
    q2 = make_grid([(l['id'], l['image']) for l in lineups], 2, 'knights_qa_lineups_2.jpg')
    q3 = make_grid([(b['id'] + ' ' + b['name'], b['image']) for b in bgs], 4, 'knights_qa_bgs_20.jpg')
    print(f'Converted {len(ready)}/46 consistency sheets. Missing: {missing}')
    print('QA sheets:', q1, q2, q3)

if __name__ == '__main__':
    convert_all()
