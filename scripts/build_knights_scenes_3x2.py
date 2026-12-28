import json
import os
import re

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'

ANGLES = [
    ("low_angle_heroic", "dramatic low-angle heroic 35mm shot looking slightly upward"),
    ("wide_panoramic", "sweeping wide panoramic 28mm establishing shot"),
    ("over_the_shoulder", "cinematic over-the-shoulder medium 50mm shot"),
    ("high_angle_overhead", "elevated high-angle overhead 35mm bird's-eye composition"),
    ("dynamic_diagonal_action", "dynamic diagonal action 35mm composition with strong depth"),
    ("extreme_closeup_macro", "intimate macro close-up 85mm detail shot with shallow depth of field"),
    ("backlit_silhouette", "atmospheric golden-hour backlit 50mm shot with warm rim light"),
    ("dutch_tilt_tension", "subtle dramatic angled 35mm documentary shot creating visual movement"),
]

SANITIZE_RULES = [
    (r'\bkill(?:ed|ing|s)?\b', 'defeat in battle'),
    (r'\bmurder(?:ed|ing|s)?\s+holes?\b', 'overhead defense openings'),
    (r'\bmurder(?:ed|ing|s)?\b', 'ambush'),
    (r'\bblood(?:y|shed)?\b', 'battle-worn dust'),
    (r'\bdead\s+bod(?:y|ies)\b', 'fallen armor on the field'),
    (r'\bdead\b', 'fallen'),
    (r'\bdie(?:d|s)?\b', 'fell in history'),
    (r'\bslaughter(?:ed|ing)?\b', 'overwhelming defeat'),
    (r'\btortur(?:e|ed|ing)\b', 'harsh confinement'),
    (r'\bboiling\s+oil\b', 'heated defensive cauldrons'),
    (r'\bshoot(?:ing)?\s+(?:people|men|soldiers|enemies)\b', 'firing arrows toward targets'),
    (r'\bcut\s+off\b', 'sever'),
    (r'\bstrangl(?:e|ed|ing)\b', 'restrain'),
    (r'\bstarv(?:e|ed|ing|ation)\b', 'running low on food supplies'),
    (r'\bburn(?:ed|ing)?\s+(?:alive|people|men)\b', 'smoke rising near timber walls'),
    (r'\bweapon(?:s)?\b', 'medieval historical arms'),
    (r'\bviolent(?:ly)?\b', 'intense historical'),
    (r'\bcrush(?:ed|ing)?\b', 'pressing heavily against'),
    (r'\bmaim(?:ed|ing)?\b', 'injuring'),
    (r'\bcorpse(?:s)?\b', 'historical tomb effigy'),
    (r'\bexecute(?:d|ion)?\b', 'sentence'),
]

def sanitize_text(t):
    s = t
    for pat, repl in SANITIZE_RULES:
        s = re.sub(pat, repl, s, flags=re.I)
    return s

def pick_bg_and_chars(text, chapter, chars_by_id, bgs_by_id):
    tl = text.lower()
    cl = chapter.lower()

    # Pick background
    if any(k in tl for k in ('library', 'book', 'museum', 'internet', 'website', 'video', 'research', 'mary pope osborne')):
        bg_id = 'bg20_museum_armor_hall'
    elif any(k in tl for k in ('monk', 'monastery', 'scriptorium', 'manuscript', 'quill')):
        bg_id = 'bg19_monastery_scriptorium'
    elif any(k in tl for k in ('gunpowder', 'cannon', 'bombard', 'end of the age')):
        bg_id = 'bg18_gunpowder_breach'
    elif any(k in tl for k in ('siege', 'trebuchet', 'battering ram', 'catapult', 'belfry', 'siege tower')):
        bg_id = 'bg17_siege_field'
    elif any(k in tl for k in ('joust', 'tournament', 'tilt', 'lance', 'lists')):
        bg_id = 'bg14_jousting_lists'
    elif any(k in tl for k in ('fair', 'festival', 'market', 'merchant', 'minstrel', 'jester', 'juggl')):
        bg_id = 'bg13_market_fair'
    elif any(k in tl for k in ('chapel', 'church', 'dubbing', 'vigil', 'pray', 'accolade')):
        bg_id = 'bg15_chapel_dubbing'
    elif any(k in tl for k in ('quintain', 'train', 'practice', 'squire', 'page')):
        bg_id = 'bg16_training_yard'
    elif any(k in tl for k in ('forge', 'blacksmith', 'armorer', 'anvil', 'plate armor', 'chain mail', 'helmet', 'visor')):
        bg_id = 'bg11_blacksmith_forge'
    elif any(k in tl for k in ('kitchen', 'cook', 'roast', 'spit', 'stew', 'bread', 'pie', 'food')):
        bg_id = 'bg07_castle_kitchen'
    elif any(k in tl for k in ('great hall', 'feast', 'banquet', 'trencher', 'tapestry', 'rushes', 'dining')):
        bg_id = 'bg06_great_hall'
    elif any(k in tl for k in ('solar', 'bedroom', 'bed', 'chamber', 'garderobe')):
        bg_id = 'bg08_solar_bedroom'
    elif any(k in tl for k in ('dungeon', 'prison', 'oubliette', 'cellar')):
        bg_id = 'bg09_dungeon'
    elif any(k in tl for k in ('moat', 'drawbridge', 'portcullis', 'gatehouse', 'murder hole', 'defense')):
        bg_id = 'bg03_gatehouse_drawbridge'
    elif any(k in tl for k in ('battlement', 'arrow loop', 'parapet', 'tower', 'wall', 'longbow', 'crossbow')):
        bg_id = 'bg04_battlements'
    elif any(k in tl for k in ('motte', 'bailey', 'wooden castle', 'first castle', 'norman', 'earthwork')):
        bg_id = 'bg01_norman_motte'
    elif any(k in tl for k in ('keep', 'stone castle', 'mason', 'quarry')):
        bg_id = 'bg05_stone_keep'
    elif any(k in tl for k in ('peasant', 'serf', 'farm', 'village', 'manor', 'feudal', 'crop')):
        bg_id = 'bg12_medieval_village'
    elif any(k in tl for k in ('courtyard', 'stable', 'horse', 'destrier')):
        bg_id = 'bg10_courtyard_bailey'
    elif 'protecting' in cl:
        bg_id = 'bg03_gatehouse_drawbridge'
    elif 'castle life' in cl:
        bg_id = 'bg06_great_hall'
    elif 'festival' in cl:
        bg_id = 'bg13_market_fair'
    elif 'armor' in cl:
        bg_id = 'bg11_blacksmith_forge'
    elif 'weapon' in cl:
        bg_id = 'bg16_training_yard'
    elif 'battle' in cl or 'siege' in cl:
        bg_id = 'bg17_siege_field'
    elif 'end of' in cl:
        bg_id = 'bg18_gunpowder_breach'
    elif 'research' in cl or 'note from' in cl or 'dear readers' in cl:
        bg_id = 'bg20_museum_armor_hall'
    else:
        bg_id = 'bg02_concentric_castle'

    # Pick characters
    chosen = []
    if any(k in tl for k in ('jack', 'annie', 'we ', 'our ', 'magic tree house', 'library', 'museum', 'dear readers')):
        chosen.extend(['c01_jack', 'c02_annie'])
    if any(k in tl for k in ('king', 'royal', 'crown', 'monarch')):
        chosen.append('c03_king')
    if any(k in tl for k in ('lord', 'baron', 'nobleman')):
        chosen.append('c04_lord')
    if any(k in tl for k in ('lady', 'noblewoman', 'queen', 'wife')):
        chosen.append('c05_lady')
    if any(k in tl for k in ('joust', 'tournament', 'lance')):
        chosen.append('c08_joust_knight')
    elif any(k in tl for k in ('chain mail', 'hauberk', 'early knight')):
        chosen.append('c07_mail_knight')
    elif any(k in tl for k in ('knight', 'armor', 'plate', 'helmet', 'visor', 'chivalry', 'sword')):
        chosen.append('c06_plate_knight')
    if 'squire' in tl:
        chosen.append('c09_squire')
    if 'page' in tl and 'page ' not in tl:
        chosen.append('c10_page')
    if any(k in tl for k in ('longbow', 'archer', 'bow')):
        chosen.append('c11_longbowman')
    if 'crossbow' in tl:
        chosen.append('c12_crossbowman')
    if any(k in tl for k in ('soldier', 'guard', 'spear', 'halberd', 'foot')):
        chosen.append('c13_footsoldier')
    if any(k in tl for k in ('blacksmith', 'armorer', 'forge', 'iron')):
        chosen.append('c14_armorer')
    if any(k in tl for k in ('mason', 'build', 'stone', 'architect')):
        chosen.append('c15_mason')
    if any(k in tl for k in ('cannon', 'gunpowder', 'trebuchet', 'siege', 'catapult')):
        chosen.append('c16_siege_engineer')
    if any(k in tl for k in ('peasant', 'serf', 'farm', 'village')):
        chosen.extend(['c17_serf_man', 'c18_serf_woman'])
    if any(k in tl for k in ('cook', 'kitchen', 'feast', 'bake', 'stew')):
        chosen.append('c19_cook')
    if any(k in tl for k in ('minstrel', 'music', 'lute', 'song')):
        chosen.append('c20_minstrel')
    if any(k in tl for k in ('jester', 'fool', 'juggl', 'acrobat')):
        chosen.append('c21_jester')
    if any(k in tl for k in ('merchant', 'market', 'fair', 'trade', 'spice')):
        chosen.append('c22_merchant')
    if any(k in tl for k in ('monk', 'church', 'monastery', 'read', 'write')):
        chosen.append('c23_monk')
    if any(k in tl for k in ('herald', 'coat of arms', 'crest', 'banner')):
        chosen.append('c24_herald')

    if not chosen:
        if 'castle life' in cl:
            chosen = ['c04_lord', 'c05_lady']
        elif 'festival' in cl:
            chosen = ['c20_minstrel', 'c22_merchant']
        elif 'knight' in cl or 'armor' in cl or 'weapon' in cl:
            chosen = ['c06_plate_knight', 'c09_squire']
        elif 'battle' in cl or 'siege' in cl:
            chosen = ['c11_longbowman', 'c16_siege_engineer']
        elif 'protecting' in cl:
            chosen = ['c12_crossbowman', 'c13_footsoldier']
        elif 'middle ages' in cl:
            chosen = ['c17_serf_man', 'c04_lord']
        else:
            chosen = ['c01_jack', 'c02_annie']

    # Deduplicate and cap at 2 lead characters for visual clarity
    seen = []
    for cid in chosen:
        if cid in chars_by_id and cid not in seen:
            seen.append(cid)
    return bg_id, seen[:2]


def main():
    book = json.load(open(os.path.join(DATA_DIR, 'book_text.json'), encoding='utf-8'))
    chars = json.load(open(os.path.join(DATA_DIR, 'characters.json'), encoding='utf-8'))['characters']
    bgs = json.load(open(os.path.join(DATA_DIR, 'backgrounds.json'), encoding='utf-8'))['backgrounds']
    chars_by_id = {c['id']: c for c in chars}
    bgs_by_id = {b['id']: b for b in bgs}

    scenes = []
    prev_angle = None
    idx = 0
    for pg in book['pages']:
        ch = pg['chapter']
        bp = pg['book_page']
        for sobj in pg['sentences']:
            idx += 1
            sid = f's{idx:03d}'
            raw_text = sobj['text']
            orig_page = sobj['orig_page']
            bg_id, cids = pick_bg_and_chars(raw_text, ch, chars_by_id, bgs_by_id)

            # Strictly non-repeating cinematic camera angle selection
            ang_idx = (idx * 3 + bp) % len(ANGLES)
            ang_name, ang_desc = ANGLES[ang_idx]
            if ang_name == prev_angle:
                ang_name, ang_desc = ANGLES[(ang_idx + 1) % len(ANGLES)]
            prev_angle = ang_name

            clean_scene = sanitize_text(raw_text)
            char_desc = '; '.join(chars_by_id[c]['token'] for c in cids)
            bg_desc = bgs_by_id[bg_id]['token']

            panel_prompt = (
                f"{ang_desc}; scene depicting: \"{clean_scene[:170]}\"; "
                f"characters: {char_desc}; setting: {bg_desc}."
            )
            scenes.append({
                'index': idx,
                'scene_id': sid,
                'chapter': ch,
                'book_page': bp,
                'orig_page': orig_page,
                'text': raw_text,
                'camera_angle': ang_name,
                'background_id': bg_id,
                'character_ids': cids,
                'panel_prompt': panel_prompt,
            })

    # Verify 0 consecutive duplicate camera angles
    for i in range(1, len(scenes)):
        assert scenes[i]['camera_angle'] != scenes[i - 1]['camera_angle'], f'Duplicate angle at {i}'

    with open(os.path.join(DATA_DIR, 'scenes.json'), 'w', encoding='utf-8') as f:
        json.dump({'count': len(scenes), 'scenes': scenes}, f, ensure_ascii=False, indent=2)

    # Pack into 3x2 sheets (6 scenes per sheet; last sheet padded if needed)
    sheets = []
    positions = ['Top-Left', 'Top-Center', 'Top-Right', 'Bottom-Left', 'Bottom-Center', 'Bottom-Right']
    for s_i in range(0, len(scenes), 6):
        chunk = scenes[s_i:s_i + 6]
        sh_num = s_i // 6 + 1
        sh_id = f'sheet3x2_{sh_num:03d}'
        panel_lines = []
        for pi in range(6):
            sc = chunk[pi] if pi < len(chunk) else chunk[-1]
            panel_lines.append(f"[{positions[pi]}] {sc['panel_prompt']}")
        full_prompt = (
            "16:9 horizontal storyboard layout strictly divided into TWO regions: "
            "LEFT 84% contains a 3-column by 2-row grid of 6 equal 1:1 square photographic panels separated by thin clean pure-white (#FFFFFF) divider lines; "
            "RIGHT 16% is a completely empty pure-white (#FFFFFF) blank margin with zero artwork, zero text, zero borders. "
            "Every panel is an ultra-realistic 35mm Kodak Portra 400 documentary photograph of historically authentic Medieval Europe (11th-15th c.), "
            "no text, no speech bubbles, no fantasy spikes or horned helmets, no modern zippers: "
            + " ".join(panel_lines)
        )
        sheets.append({
            'sheet_id': sh_id,
            'sheet_index': sh_num,
            'scene_ids': [sc['scene_id'] for sc in chunk],
            'angles': [sc['camera_angle'] for sc in chunk],
            'prompt': full_prompt,
        })

    out_sh = {'count': len(sheets), 'sheets': sheets}
    with open(os.path.join(DATA_DIR, 'scene_sheets_3x2.json'), 'w', encoding='utf-8') as f:
        json.dump(out_sh, f, ensure_ascii=False, indent=2)
    if os.path.exists(ASIDE_PWD):
        with open(os.path.join(ASIDE_PWD, 'knights_sheets_3x2.json'), 'w', encoding='utf-8') as f:
            json.dump(out_sh, f, ensure_ascii=False, indent=2)

    print(f"Built {len(scenes)} scenes (0 consecutive duplicate angles) -> {len(sheets)} 3x2 sheets (staged to Aside PWD).")


if __name__ == '__main__':
    main()
