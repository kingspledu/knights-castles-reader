import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader'
DATA_DIR = os.path.join(PROJ, 'data')
SRC_INDEX = r'C:\Users\고보민\.gemini\antigravity\scratch\mummies-pyramids-reader\index.html'

VOCAB_DICT = {
    'knight': {'phon': '/naɪt/', 'def': '기사 — 중세 유럽에서 갑옷을 입고 말을 타며 영주와 왕을 섬기던 전사'},
    'castle': {'phon': '/ˈkæs.əl/', 'def': '성채 — 적의 공격을 막기 위해 두꺼운 벽과 탑으로 지은 영주의 요새이자 거처'},
    'feudalism': {'phon': '/ˈfjuː.də.lɪ.zəm/', 'def': '봉건제 — 왕이 영주에게 땅을 주고, 영주와 기사가 충성과 군역으로 보답하던 중세 사회 제도'},
    'lord': {'phon': '/lɔːrd/', 'def': '영주 — 왕에게 땅과 성을 받아 영지를 다스리던 귀족'},
    'serf': {'phon': '/sɜːrf/', 'def': '농노 — 영주의 땅에 매여 농사를 짓고 보호를 받던 중세 농민'},
    'peasant': {'phon': '/ˈpez.ənt/', 'def': '농민 — 중세 마을에서 농사나 수공업을 하며 살던 일반 백성'},
    'manor': {'phon': '/ˈmæn.ər/', 'def': '장원 — 성채와 농지, 마을을 모두 포함한 영주의 영지'},
    'motte': {'phon': '/mɒt/', 'def': '모트 — 초기 노르만 목조 성에서 망루를 세우기 위해 인공적으로 쌓은 흙언덕'},
    'bailey': {'phon': '/ˈbeɪ.li/', 'def': '베일리 — 성벽 안쪽의 마당(안뜰)으로 마구간·대장간·병사가 모여 있던 공간'},
    'keep': {'phon': '/kiːp/', 'def': '주성채(킵) — 성 중앙에서 가장 튼튼하고 높은 석조 탑으로 영주 가족이 거주하던 최후의 방어선'},
    'moat': {'phon': '/moʊt/', 'def': '해자 — 적의 접근을 막기 위해 성 둘레에 깊게 파서 물을 채운 도랑'},
    'drawbridge': {'phon': '/ˈdrɔː.brɪdʒ/', 'def': '도개교 — 적이 다가오면 쇠사슬로 들어 올릴 수 있는 성문 앞 목제 다리'},
    'portcullis': {'phon': '/pɔːrtˈkʌl.ɪs/', 'def': '철격자문 — 성문 위에서 수직으로 내려 적을 막는 무거운 쇠창살 문'},
    'battlement': {'phon': '/ˈbæt.əl.mənt/', 'def': '흉벽 — 성벽 꼭대기에 요철 모양으로 쌓아 병사가 몸을 숨기며 싸우던 방어벽'},
    'turret': {'phon': '/ˈtʌr.ɪt/', 'def': '소탑 — 성벽 모서리나 탑 위에 설치한 작은 감시용 탑'},
    'dungeon': {'phon': '/ˈdʌn.dʒən/', 'def': '지하 감옥 — 주성채 아래 어둡고 차가운 석실에 죄수를 가두던 공간'},
    'tapestry': {'phon': '/ˈtæp.ə.stri/', 'def': '태피스트리 — 찬 돌벽의 외풍을 막고 방을 장식하기 위해 걸던 두꺼운 직조 벽걸이'},
    'trencher': {'phon': '/ˈtren.tʃər/', 'def': '트렌처 — 중세 연회에서 접시 대신 사용하던 두껍고 딱딱한 묵은 빵 조각'},
    'solar': {'phon': '/ˈsoʊ.lər/', 'def': '솔라 — 성채 위층에 마련된 영주 부부의 개인 침실 겸 거실'},
    'minstrel': {'phon': '/ˈmɪn.strəl/', 'def': '음유시인 — 류트나 하프를 연주하며 영웅담과 노래를 들려주던 순회 악사'},
    'jester': {'phon': '/ˈdʒes.tər/', 'def': '궁정 광대 — 연회와 축제에서 재치 있는 농담과 곡예로 즐거움을 주던 예능인'},
    'tournament': {'phon': '/ˈtʊr.nə.mənt/', 'def': '마상 시합 대회 — 기사들이 무술과 명예를 겨루던 중세 대규모 무예 축제'},
    'joust': {'phon': '/dʒaʊst/', 'def': '마상창시합 — 두 기사가 말을 타고 달려 긴 목제 창(랜스)으로 상대방을 맞히는 경기'},
    'page': {'phon': '/peɪdʒ/', 'def': '시동(페이지) — 7세 무렵부터 성에서 예절과 기본 무술을 배우던 기사 견습 소년'},
    'squire': {'phon': '/skwaɪər/', 'def': '종자(스콰이어) — 14세 무렵부터 기사의 갑옷과 말을 돌보며 실전을 익히던 수련생'},
    'chivalry': {'phon': '/ˈʃɪv.əl.ri/', 'def': '기사도 — 용기·명예·약자 보호·충성을 중시하던 중세 기사의 행동 규범'},
    'dubbing': {'phon': '/ˈdʌb.ɪŋ/', 'def': '기사 서임식 — 왕이나 영주가 검으로 어깨를 가볍게 두드리며 기사로 임명하는 의식'},
    'heraldry': {'phon': '/ˈher.əl.dri/', 'def': '문장학 — 투구를 쓴 기사를 식별하기 위해 방패와 깃발에 그리던 가문 상징 체계'},
    'armor': {'phon': '/ˈɑːr.mər/', 'def': '갑옷 — 전투에서 몸을 보호하기 위해 입던 사슬갑옷이나 강철 판금갑옷'},
    'chainmail': {'phon': '/ˈtʃeɪn.meɪl/', 'def': '사슬갑옷 — 수천 개의 작은 쇠고리를 엮어 만든 유연한 중세 초기 갑옷'},
    'hauberk': {'phon': '/ˈhɔː.bɜːrk/', 'def': '호버크 — 무릎 길이의 긴 소매 사슬갑옷 튜닉'},
    'plate': {'phon': '/pleɪt/', 'def': '판금 — 14~15세기 기사의 전신을 감싸도록 단조한 강철 갑옷 판'},
    'visor': {'phon': '/ˈvaɪ.zər/', 'def': '바이저 — 투구 앞면을 여닫아 얼굴을 보호하던 강철 안면 가리개'},
    'gauntlet': {'phon': '/ˈɡɔːnt.lət/', 'def': '건틀릿 — 기사의 손과 손목을 보호하던 관절형 강철 장갑'},
    'lance': {'phon': '/læns/', 'def': '랜스 — 말을 탄 기사가 돌격할 때 사용하는 3~4m 길이의 목제 장창'},
    'longbow': {'phon': '/ˈlɒŋ.boʊ/', 'def': '장궁 — 주목으로 만든 약 1.8m 길이의 강력한 중세 영국 활'},
    'crossbow': {'phon': '/ˈkrɒs.boʊ/', 'def': '석궁 — 기계식 방아쇠로 짧은 쇠화살(볼트)을 발사하는 활'},
    'trebuchet': {'phon': '/ˌtreb.jʊˈʃeɪ/', 'def': '트레뷰셋 — 무거운 평형추의 무게를 이용해 거대한 돌을 성벽으로 날리던 중세 투석기'},
    'siege': {'phon': '/siːdʒ/', 'def': '공성전 — 성을 포위하고 투석기·공성탑 등으로 성벽을 돌파하는 장기 전투'},
    'belfry': {'phon': '/ˈbel.fri/', 'def': '공성탑 — 바퀴가 달려 성벽까지 밀고 올라가던 거대한 목조 이동 탑'},
    'gunpowder': {'phon': '/ˈɡʌn.paʊ.dər/', 'def': '화약 — 대포의 발명을 이끌어 석조 성채 시대의 종말을 가져온 폭발성 가루'},
    'cannon': {'phon': '/ˈkæn.ən/', 'def': '대포(봄바드) — 화약의 힘으로 무거운 돌포탄을 쏴 두꺼운 석벽을 무너뜨리던 화기'},
    'quintain': {'phon': '/ˈkwɪn.tən/', 'def': '퀸테인 — 기사가 말을 타고 창으로 찌르면 회전하며 되받아치는 훈련용 목제 표적'},
    'monastery': {'phon': '/ˈmɒn.ə.ster.i/', 'def': '수도원 — 중세 수도사들이 기도하며 고대 서적을 필사·보존하던 학문의 중심지'},
}

def main():
    book = json.load(open(os.path.join(DATA_DIR, 'book_text.json'), encoding='utf-8'))
    scenes = json.load(open(os.path.join(DATA_DIR, 'scenes.json'), encoding='utf-8'))['scenes']

    toc = []
    for pg in book['pages']:
        toc.append({
            'chapter': pg['chapter'],
            'page': pg['book_page'],
            'orig_page_range': pg['orig_page_range'],
        })

    bundle = {
        'title': 'Knights and Castles',
        'subtitle': 'Magic Tree House Fact Tracker #2 — Complete 620-Sentence Photorealistic Reader',
        'toc': toc,
        'pages': book['pages'],
        'scenes': scenes,
    }
    with open(os.path.join(DATA_DIR, 'reader_bundle.js'), 'w', encoding='utf-8') as f:
        f.write('window.READER_DATA = ' + json.dumps(bundle, ensure_ascii=False) + ';\n')

    with open(os.path.join(DATA_DIR, 'vocab_dict.js'), 'w', encoding='utf-8') as f:
        f.write('window.VOCAB_DICT = ' + json.dumps(VOCAB_DICT, ensure_ascii=False) + ';\n')

    # Ensure empty manifest exists initially if not yet cropped
    man_path = os.path.join(DATA_DIR, 'illustrations_manifest.js')
    if not os.path.exists(man_path):
        with open(man_path, 'w', encoding='utf-8') as f:
            f.write('window.ILLUSTRATIONS_MANIFEST = {};\n')

    # Build index.html cleanly from mummies-pyramids-reader/index.html
    s = open(SRC_INDEX, encoding='utf-8').read()
    reps = [
        ('Mummies and Pyramids — Original Text Reader (115p · 596 Scenes)',
         'Knights and Castles — Original Text Reader (115p · 620 Scenes)'),
        ('🏺 Mummies &amp; Pyramids', '🏰 Knights &amp; Castles'),
        ('전권 115쪽 검증 텍스트 · 596장면 1:1 전면 재제작', '전권 13장 620문장 · 1문장 1삽화 1:1 전면 재제작'),
        ('예: pharaoh, pyramid, natron, Tutankhamun, hieroglyphs',
         '예: knight, castle, moat, trebuchet, joust, armor'),
        ('Scene 1 / 596', 'Scene 1 / 620'),
        ('data/reader_bundle.js?v=597', 'data/reader_bundle.js?v=620'),
        ('data/vocab_dict.js?v=596', 'data/vocab_dict.js?v=620'),
        ('data/illustrations_manifest.js?v=596', 'data/illustrations_manifest.js?v=620'),
        ("'mp_", "'kc_"),
        ("parseInt(localStorage.getItem('kc_page') || '2', 10)", "parseInt(localStorage.getItem('kc_page') || '1', 10)"),
        ('p.book_page >= 2 && p.book_page <= 12', 'p.book_page >= 1 && p.book_page <= 13'),
    ]
    for old, new in reps:
        s = s.replace(old, new)

    assert 'data/illustrations_manifest.js?v=620' in s, 'Manifest ref broken!'
    assert 'renderSentenceRefBadge(sc)' in s, 'Sentence ref badge missing!'
    with open(os.path.join(PROJ, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(s)

    print(f"Built reader_bundle.js ({len(scenes)} scenes), vocab_dict.js ({len(VOCAB_DICT)} entries), and index.html OK!")

if __name__ == '__main__':
    main()
