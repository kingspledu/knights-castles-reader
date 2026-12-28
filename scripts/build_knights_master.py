import json
import os

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader'
DATA_DIR = os.path.join(PROJ, 'data')
ASIDE_PWD = r'C:\Users\고보민\.aside\u\0\sessions\2026-12-28_M3WDq34jEanMtEOk'
os.makedirs(DATA_DIR, exist_ok=True)

STYLE_PREFIX = (
    "Ultra-realistic 35mm Kodak Portra 400 documentary photograph, natural daylight, "
    "historically authentic Medieval Europe (11th-15th century) textures, subtle film grain, "
    "zero fantasy elements, zero modern zippers or synthetic fabrics, crisp optical sharpness."
)

CHARACTERS = [
    {"id": "c01_jack", "name": "Jack", "ko": "잭 (안내자 · 8세)", "category": "guides", "height_cm": 130,
     "era": "Modern Field Guide", "pages": [2, 3, 6, 8, 12, 13],
     "hist_note": "8세 소년(130cm), 동그란 뿔테 안경, 갈색 단발, 성채 견학용 올리브색 면 재킷과 캔버스 배낭·노트북 지참.",
     "token": "8-year-old boy Jack (130cm tall), neat brown hair, round tortoise-shell glasses, curious studious expression, wearing olive cotton field jacket over burgundy crew-neck shirt, khaki trousers, sturdy brown leather boots, carrying a worn canvas backpack and small notebook"},
    {"id": "c02_annie", "name": "Annie", "ko": "애니 (안내자 · 7세)", "category": "guides", "height_cm": 122,
     "era": "Modern Field Guide", "pages": [2, 3, 6, 7, 12, 13],
     "hist_note": "7세 소녀(122cm), 금발 양갈래 땋은 머리, 밝고 모험적인 표정, 베이지 니트 가디건과 코듀로이 오버올.",
     "token": "7-year-old girl Annie (122cm tall), blonde hair in twin braids, bright adventurous smile, wearing warm beige knit cardigan over cream cotton blouse, forest-green corduroy overalls, sturdy brown leather lace-up boots"},
    {"id": "c03_king", "name": "Medieval King", "ko": "중세 국왕", "category": "nobility", "height_cm": 180,
     "era": "13th–14th c. Europe", "pages": [3, 4, 6, 8],
     "hist_note": "중세 봉건제의 정점인 국왕. 심플한 금관(서클릿), 진홍색 모직 튜닉과 담비 모피 망토, 과장 없는 고증 복식.",
     "token": "dignified 45-year-old medieval European king (180cm tall), trimmed beard, simple authentic gold circlet crown, deep crimson wool tunic with gold-embroidered trim, fur-lined wool mantle, leather belt, natural medieval nobility bearing"},
    {"id": "c04_lord", "name": "Castle Lord (Baron)", "ko": "성주 (봉건 영주)", "category": "nobility", "height_cm": 178,
     "era": "13th c. Europe", "pages": [3, 4, 5, 6, 11],
     "hist_note": "성과 영지를 다스리는 봉건 영주. 남색·황토색 고급 모직 튜닉, 가죽 허리띠와 파우치, 인장 반지.",
     "token": "42-year-old medieval castle lord (178cm tall), weathered noble face, short beard, wearing navy blue dyed wool surcoat over linen undertunic, embossed leather belt with brass buckle and pouch, wool hose, leather turnshoes"},
    {"id": "c05_lady", "name": "Lady of the Castle", "ko": "성주 부인 (귀족 여성)", "category": "nobility", "height_cm": 165,
     "era": "13th–14th c. Europe", "pages": [3, 6, 7],
     "hist_note": "영주가 부재중일 때 성을 관리하고 지휘하던 중세 귀족 여성. 흰 아마포 윔플·베일, 진녹색 모직 블리오 드레스.",
     "token": "36-year-old medieval castle lady (165cm tall), calm authoritative expression, white linen wimple and veil, deep forest-green wool gown with fitted sleeves and woven belt, carrying ring of iron castle keys"},
    {"id": "c06_plate_knight", "name": "Late Medieval Plate Knight", "ko": "후기 판금갑옷 기사", "category": "knights", "height_cm": 182,
     "era": "14th–15th c. Europe", "pages": [8, 9, 10, 11],
     "hist_note": "14~15세기 관절형 강철 판금갑옷(Full Plate Armor)과 바이저 투구 착용. 판타지 뿔·스파이크 일절 금지.",
     "token": "32-year-old late medieval European knight (182cm tall) wearing historically accurate 15th-century articulated burnished steel full plate armor with visored bascinet helmet held under arm, riveted steel gauntlets, authentic matte steel finish, no fantasy spikes"},
    {"id": "c07_mail_knight", "name": "Early Chain Mail Knight", "ko": "초기 사슬갑옷 기사", "category": "knights", "height_cm": 179,
     "era": "12th–13th c. Europe", "pages": [8, 9, 10, 11],
     "hist_note": "12~13세기 무릎 길이 사슬갑옷(Hauberk), 패딩 감베손, 문장 수놓은 아마포 서코트, 평두 그레이트 헬름.",
     "token": "30-year-old 13th-century medieval knight (179cm tall) wearing riveted iron chain mail hauberk and coif over padded gambeson, weathered cream linen surcoat with simple red cross heraldry, leather sword belt, heater shield"},
    {"id": "c08_joust_knight", "name": "Tournament Jousting Knight", "ko": "마상창시합 기사", "category": "knights", "height_cm": 181,
     "era": "14th c. Europe", "pages": [7, 8, 9, 10],
     "hist_note": "마상창시합용 강화 갑옷, 뭉툭한 시합용 목제 랜스(Coronel tip), 화려한 문장 천(Caparison).",
     "token": "34-year-old tournament jousting knight (181cm tall) in 14th-century steel tournament plate armor with blue-and-gold heraldic tabard, holding long painted wooden jousting lance with blunted coronel tip and heraldic shield"},
    {"id": "c09_squire", "name": "Teenage Squire", "ko": "종자 (스콰이어 · 16세)", "category": "knights", "height_cm": 168,
     "era": "13th–14th c. Europe", "pages": [6, 8, 9, 10],
     "hist_note": "14~21세 기사 수련생. 기사의 갑옷·말·무기를 관리하며 실전 훈련 수행. 패딩 감베손과 목검/방패.",
     "token": "16-year-old medieval squire (168cm tall), earnest focused face, wearing quilted linen gambeson tunic, leather belt, wool hose, carrying polished steel helmet and leather shield strap for his knight"},
    {"id": "c10_page", "name": "Young Castle Page", "ko": "어린 시동 (페이지 · 10세)", "category": "knights", "height_cm": 138,
     "era": "13th–14th c. Europe", "pages": [6, 8],
     "hist_note": "7~14세 귀족 소년 시동. 예절·승마·체스·연회 시중을 배우며 기사 수업을 시작함.",
     "token": "10-year-old medieval castle page boy (138cm tall), neatly cropped hair, wearing rust-colored wool belted tunic over cream linen shirt, wool stockings, leather turnshoes, carrying wooden trencher platter"},
    {"id": "c11_longbowman", "name": "English Longbowman", "ko": "장궁병 (롱보우맨)", "category": "soldiers", "height_cm": 176,
     "era": "14th c. Europe", "pages": [5, 10, 11],
     "hist_note": "성벽 총안과 전장에서 활약한 주목(Yew) 장궁병. 패딩 잭, 철제 케틀 투구, 가죽 화살통.",
     "token": "28-year-old medieval English longbowman (176cm tall), lean muscular build, wearing iron kettle hat helmet, quilted wool jack, leather bracer on forearm, holding tall 6-foot yew wood longbow and leather quiver of goose-feathered arrows"},
    {"id": "c12_crossbowman", "name": "Castle Crossbowman", "ko": "석궁병 (크로스보우맨)", "category": "soldiers", "height_cm": 174,
     "era": "13th–14th c. Europe", "pages": [5, 10, 11],
     "hist_note": "성채 방어 핵심 병종인 석궁병. 가죽·사슬 방어구와 목제·강철 석궁(Crossbow) 및 볼트 화살통.",
     "token": "31-year-old medieval castle crossbowman (174cm tall) wearing steel skullcap helmet, padded leather brigandine vest over wool tunic, holding authentic wooden-and-steel medieval crossbow with belt quiver of short iron bolts"},
    {"id": "c13_footsoldier", "name": "Medieval Foot Soldier", "ko": "중세 보병 (창병)", "category": "soldiers", "height_cm": 175,
     "era": "13th–14th c. Europe", "pages": [5, 10, 11],
     "hist_note": "성문 경비 및 공성전에 참여하는 일반 보병. 철모, 패딩 튜닉, 나무 방패, 장창 또는 할버드.",
     "token": "29-year-old medieval foot soldier (175cm tall), rugged weathered face, wearing simple steel helmet, rough brown padded gambeson, leather belt, holding wooden ash-shaft spear and round wooden buckler"},
    {"id": "c14_armorer", "name": "Master Armorer & Blacksmith", "ko": "대장장이 · 갑옷 장인", "category": "craftsmen", "height_cm": 177,
     "era": "14th c. Europe", "pages": [4, 6, 9, 10],
     "hist_note": "맞춤형 판금갑옷과 검·말편자를 단조하는 숙련 대장장이. 두꺼운 가죽 앞치마, 그을음 묻은 아마포 셔츠, 망치.",
     "token": "44-year-old medieval master armorer blacksmith (177cm tall), soot-smudged forearms, thick dark leather apron over rolled-sleeve coarse linen shirt, holding iron forging hammer and tongs"},
    {"id": "c15_mason", "name": "Master Castle Stonemason", "ko": "성채 석공 마스터", "category": "craftsmen", "height_cm": 174,
     "era": "12th–13th c. Europe", "pages": [4, 5],
     "hist_note": "석조 성채를 설계·축조하는 마스터 석공. 양피지 설계도, 나무 컴퍼스, 석회암 먼지 묻은 모직 튜닉.",
     "token": "48-year-old medieval master stonemason (174cm tall), limestone dust on hands, wearing gray-brown wool tunic, linen coif cap, leather tool belt with iron chisel and wooden mason square"},
    {"id": "c16_siege_engineer", "name": "Siege Engineer & Cannoneer", "ko": "공성 기술자 · 화포병", "category": "soldiers", "height_cm": 176,
     "era": "14th–15th c. Europe", "pages": [11, 12],
     "hist_note": "트레뷰셋 투석기와 초기 화약 대포(Bombard)를 다루는 중세 말 공성 기술자.",
     "token": "40-year-old late medieval siege engineer (176cm tall), wearing sturdy dark wool doublet, leather gloves and apron, holding wooden caliper and coiled slow-match beside bronze bombard"},
    {"id": "c17_serf_man", "name": "Medieval Peasant Farmer (Serf)", "ko": "중세 농노 (남성 농부)", "category": "villagers", "height_cm": 170,
     "era": "12th–14th c. Europe", "pages": [3, 6, 7],
     "hist_note": "영주의 땅을 경작하는 농노. 무염색 거친 모직 튜닉, 밀짚모자/아마포 후드, 목제 괭이·낫.",
     "token": "38-year-old medieval peasant serf farmer (170cm tall), sun-tanned face, wearing undyed coarse oatmeal wool tunic tied with hemp rope belt, muddy wool hose, worn leather boots, holding wooden farm rake"},
    {"id": "c18_serf_woman", "name": "Medieval Peasant Woman", "ko": "중세 농노 (여성)", "category": "villagers", "height_cm": 160,
     "era": "12th–14th c. Europe", "pages": [3, 6, 7],
     "hist_note": "빵 굽기·방적·가축 돌보기를 담당한 중세 농촌 여성. 아마포 앞치마와 머리수건, 소박한 갈색 모직 드레스.",
     "token": "34-year-old medieval peasant woman (160cm tall), wearing white linen headwrap, homespun brown wool kirtle dress with coarse linen apron, carrying woven willow basket of rye loaves and herbs"},
    {"id": "c19_cook", "name": "Castle Head Cook", "ko": "성채 주방장", "category": "castle_staff", "height_cm": 171,
     "era": "13th–14th c. Europe", "pages": [6, 7],
     "hist_note": "거대한 벽난로 꼬치구이와 스튜를 책임지는 성채 주방장. 흰 아마포 모자와 앞치마, 대형 철제 국자.",
     "token": "46-year-old medieval castle head cook (171cm tall), jovial ruddy face, wearing white linen coif cap, flour-dusted linen apron over coarse wool tunic, holding long iron roasting ladle"},
    {"id": "c20_minstrel", "name": "Traveling Minstrel", "ko": "음유시인 (민스트럴)", "category": "entertainers", "height_cm": 173,
     "era": "13th–14th c. Europe", "pages": [6, 7],
     "hist_note": "영웅담과 기사도 노래를 부르며 성과 축제를 순회하는 음유시인. 목제 류트(Lute)와 천연 염색 망토.",
     "token": "27-year-old medieval traveling minstrel (173cm tall), expressive friendly face, wearing ochre and forest-green natural-dyed wool tunic with hooded liripipe cape, holding authentic wooden pear-shaped medieval lute"},
    {"id": "c21_jester", "name": "Court Jester", "ko": "궁정 광대 (제스터)", "category": "entertainers", "height_cm": 166,
     "era": "14th c. Europe", "pages": [6, 7],
     "hist_note": "연회와 축제에서 재치 있는 노래와 곡예를 펼치는 궁정 광대. 천연 염색 적·황 모직 의상과 방울 모자.",
     "token": "30-year-old medieval court jester (166cm tall), witty cheerful expression, wearing authentic natural-dyed muted crimson and ochre wool parti-colored tunic with soft cloth belled hood and wooden bauble staff"},
    {"id": "c22_merchant", "name": "Medieval Fair Merchant", "ko": "중세 시장 상인", "category": "villagers", "height_cm": 172,
     "era": "13th–14th c. Europe", "pages": [3, 7, 12],
     "hist_note": "향신료·비단·양모 직물을 거래하는 중세 상인. 모피 트리밍 모직 외투, 가죽 동전 주머니, 황동 저울.",
     "token": "43-year-old medieval merchant (172cm tall), wearing burgundy wool chaperon hood and fur-trimmed wool cloak, leather coin purse at belt, holding small brass balance scale and spice pouch"},
    {"id": "c23_monk", "name": "Medieval Monastery Monk", "ko": "수도원 수도사 (필사자)", "category": "clergy", "height_cm": 171,
     "era": "12th–14th c. Europe", "pages": [3, 8, 13],
     "hist_note": "중세 학문과 채식 필사본(Illuminated Manuscript)을 보존한 수도사. 갈색 거친 모직 수도복, 깃펜과 양피지.",
     "token": "50-year-old medieval Benedictine monk (171cm tall), tonsured hair, gentle scholarly expression, wearing coarse brown wool hooded habit tied with rope cord, holding goose quill pen and illuminated parchment manuscript"},
    {"id": "c24_herald", "name": "Tournament Herald", "ko": "문장관 (헤럴드)", "category": "castle_staff", "height_cm": 175,
     "era": "14th c. Europe", "pages": [7, 8, 9],
     "hist_note": "기사의 방패 문장(Coat of Arms)을 식별하고 마상창시합을 선언하는 문장관. 문장 타바드와 두루마리.",
     "token": "35-year-old medieval tournament herald (175cm tall), crisp noble posture, wearing embroidered heraldic wool tabard over linen tunic, holding wax-sealed parchment scroll and brass herald trumpet"}
]

BACKGROUNDS = [
    {"id": "bg01_norman_motte", "name": "Norman Motte-and-Bailey Castle", "ko": "노르만 목조 모트-앤-베일리 성", "era": "11th c.", "pages": [4],
     "hist_note": "11세기 초기 성채: 인공 흙언덕(Motte) 위 목조 망루와 아래 울타리(Bailey)·해자 구조.",
     "token": "11th-century Norman motte-and-bailey castle on a grassy earthen mound with timber keep tower, wooden palisade walls, muddy courtyard bailey, surrounding water-filled ditch"},
    {"id": "bg02_concentric_castle", "name": "Stone Concentric Castle", "ko": "석조 동심원 성 (외성·내성)", "era": "13th c.", "pages": [4, 5, 12],
     "hist_note": "이중 석벽과 둥근 탑, 넓은 해자, 도개교를 갖춘 13세기 완숙기 석조 성채.",
     "token": "majestic 13th-century stone concentric medieval castle with double rings of crenellated limestone curtain walls, round watchtowers, wide water-filled moat, wooden drawbridge"},
    {"id": "bg03_gatehouse_drawbridge", "name": "Castle Gatehouse, Drawbridge & Portcullis", "ko": "성문 · 도개교 · 철격자문", "era": "13th–14th c.", "pages": [5, 11],
     "hist_note": "해자 위 도개교(Drawbridge), 쇠창살 철격자문(Portcullis), 위쪽 살인구멍(Murder Holes) 방어 구조.",
     "token": "fortified medieval stone castle gatehouse with heavy iron-grated portcullis raised halfway, timber drawbridge with iron chains spanning moat, arrow loops flanking twin stone towers"},
    {"id": "bg04_battlements", "name": "Castle Battlements & Arrow Loops", "ko": "성벽 흉벽과 총안(화살구멍)", "era": "13th–14th c.", "pages": [5, 10, 11],
     "hist_note": "병사들이 몸을 숨기며 활을 쏘는 흉벽(Crenellations)과 좁은 수직 총안(Arrow Loops).",
     "token": "high limestone castle battlements wall-walk with crenellated merlons, narrow vertical arrow loops overlooking green valley and distant forest, iron braziers"},
    {"id": "bg05_stone_keep", "name": "Central Stone Keep", "ko": "중앙 주성채 (석조 킵)", "era": "12th–13th c.", "pages": [4, 5, 6],
     "hist_note": "영주 가족이 거주하며 최후의 방어선 역할을 하는 두꺼운 사각 석조 주성채(Keep).",
     "token": "massive 12th-century square limestone castle keep rising above inner bailey courtyard, narrow arched windows, external stone stairway, weathered medieval masonry"},
    {"id": "bg06_great_hall", "name": "Castle Great Hall Feast", "ko": "성채 대연회장 (그레이트 홀)", "era": "13th–14th c.", "pages": [6, 7],
     "hist_note": "골풀(rushes) 깐 돌바닥, 긴 목제 식탁, 벽면 모직 태피스트리, 대형 벽난로와 촛불.",
     "token": "grand medieval castle Great Hall with high timber beam ceiling, woven wool tapestries on limestone walls, rush-strewn stone floor, long oak trestle banquet tables with pewter goblets and crackling stone hearth"},
    {"id": "bg07_castle_kitchen", "name": "Medieval Castle Kitchen", "ko": "성채 대형 주방", "era": "13th–14th c.", "pages": [6],
     "hist_note": "거대한 벽난로 쇠꼬치, 무쇠 솥, 허브 다발, 참나무 조리대가 있는 분주한 중세 주방.",
     "token": "bustling medieval stone castle kitchen with massive walk-in fireplace hearth, iron spit turning over embers, hanging copper cauldrons, dried herbs, oak prep tables with bread loaves"},
    {"id": "bg08_solar_bedroom", "name": "Lord & Lady's Solar Chamber", "ko": "영주 부부의 침실 (솔라)", "era": "13th–14th c.", "pages": [6],
     "hist_note": "추위를 막는 두꺼운 휘장 침대, 나무 궤짝, 태피스트리, 작은 아치형 창문.",
     "token": "cozy medieval castle solar bedchamber with heavy draped wool canopy bed, carved oak clothing chest, woven wall tapestry, stone fireplace, arched window with wooden shutters"},
    {"id": "bg09_dungeon", "name": "Stone Castle Dungeon", "ko": "성채 지하 감옥 (던전)", "era": "13th c.", "pages": [5, 6],
     "hist_note": "두꺼운 석벽과 철창, 횃불 불빛이 비치는 차가운 지하 석실.",
     "token": "dim medieval limestone castle basement dungeon chamber with heavy iron-barred oak door, damp stone arches, straw on stone floor, warm flickering iron wall sconce torch"},
    {"id": "bg10_courtyard_bailey", "name": "Inner Bailey Courtyard & Stables", "ko": "성 안뜰(베일리)과 마구간", "era": "13th–14th c.", "pages": [4, 6, 8],
     "hist_note": "대장간·마구간·우물·무기고가 모여 자급자족하던 성채 내부 안뜰.",
     "token": "lively medieval castle inner bailey courtyard with cobblestone path, timber-framed horse stables, stone well, hay carts, chickens, surrounded by tall limestone curtain walls"},
    {"id": "bg11_blacksmith_forge", "name": "Medieval Armorer's Forge", "ko": "갑옷 대장간 (포지)", "era": "14th c.", "pages": [6, 9, 10],
     "hist_note": "화덕·풀무·모루·담금질 물통과 제작 중인 판금갑옷 부품들이 놓인 중세 대장간.",
     "token": "authentic 14th-century medieval armorer blacksmith forge with glowing charcoal hearth, leather bellows, heavy iron anvil, steel plate armor pieces and tongs on timber workbench"},
    {"id": "bg12_medieval_village", "name": "Feudal Manor Village & Fields", "ko": "봉건 영지 마을과 농지", "era": "12th–14th c.", "pages": [3, 6],
     "hist_note": "초가지붕 흙벽 오두막(Wattle-and-Daub), 3포제 경작지, 멀리 언덕 위 석조 성.",
     "token": "medieval European feudal village with thatched-roof wattle-and-daub cottages, muddy dirt lanes, plowed strip farmland fields, sheep grazing, distant stone castle on hilltop"},
    {"id": "bg13_market_fair", "name": "Medieval Festival & Market Fair", "ko": "중세 축제와 정기 시장", "era": "13th–14th c.", "pages": [7],
     "hist_note": "천막 가판대, 향신료·직물·도자기 상인, 악사와 구경꾼이 모인 활기찬 중세 장터.",
     "token": "vibrant medieval market fair outside castle walls with striped linen merchant tents, wooden stalls displaying wool cloth, pottery, and spices, festive banners fluttering in daylight"},
    {"id": "bg14_jousting_lists", "name": "Tournament Jousting Lists", "ko": "마상창시합 경기장 (리스트)", "era": "14th c.", "pages": [7, 8, 10],
     "hist_note": "중앙 목제 울타리(Tilt barrier), 귀족 관람석 파빌리온, 문장 깃발이 늘어선 마상창시합장.",
     "token": "medieval tournament jousting lists arena with central timber tilt barrier, colorful heraldic pavilion tents, tiered wooden spectator stands, pennants waving under crisp sky"},
    {"id": "bg15_chapel_dubbing", "name": "Castle Stone Chapel", "ko": "성채 예배당 (기사 서임식)", "era": "13th–14th c.", "pages": [6, 8],
     "hist_note": "기사가 서임 전날 밤 철야 기도를 올리던 아치형 석조 예배당과 스테인드글라스.",
     "token": "serene medieval stone castle chapel interior with vaulted stone ceiling, tall narrow lancet stained-glass windows, beeswax altar candles, carved oak pews"},
    {"id": "bg16_training_yard", "name": "Knight Training Yard (Quintain)", "ko": "기사 훈련장 (퀸테인 표적)", "era": "13th–14th c.", "pages": [8, 10],
     "hist_note": "회전 목제 표적(Quintain), 목검 훈련대, 활쏘기 과녁이 설치된 성채 훈련장.",
     "token": "dusty medieval castle training yard with rotating wooden quintain jousting dummy, straw archery targets, wooden weapon racks, timber fence beside stone castle wall"},
    {"id": "bg17_siege_field", "name": "Medieval Siege Camp & Trebuchet", "ko": "공성 진지와 트레뷰셋 투석기", "era": "13th–14th c.", "pages": [11],
     "hist_note": "성채 외곽 들판에 세워진 거대한 목조 평형추 트레뷰셋, 공성탑, 방패벽(Mantlet)과 군막.",
     "token": "historical medieval siege encampment in misty meadow facing distant stone castle, towering timber counterweight trebuchet, wheeled wooden siege tower, canvas pavilions, defensive timber mantlets"},
    {"id": "bg18_gunpowder_breach", "name": "Late Medieval Bombard Battery", "ko": "중세 말 화약 대포(봄바드) 진지", "era": "15th c.", "pages": [12],
     "hist_note": "석조 성벽 시대의 종말을 알린 15세기 초기 주철·청동 대포(Bombard)와 석제 포탄.",
     "token": "15th-century late medieval artillery position with heavy cast-iron bombard cannon mounted on oak timber carriage, stacked carved stone cannonballs, wisp of black powder smoke, distant weathered stone castle"},
    {"id": "bg19_monastery_scriptorium", "name": "Monastery Scriptorium", "ko": "수도원 필사실 (스크립토리움)", "era": "12th–14th c.", "pages": [3, 13],
     "hist_note": "아치형 창문 빛 아래 경사진 목제 책상, 양피지 두루마리, 채식 필사본이 놓인 수도원 필사실.",
     "token": "quiet medieval monastery scriptorium with sloped oak writing desks, illuminated parchment manuscripts, inkwells, goose quills, natural daylight streaming through stone arched windows"},
    {"id": "bg20_museum_armor_hall", "name": "Modern Medieval Museum Armor Hall", "ko": "현대 박물관 중세 갑옷·성채 전시실", "era": "Modern Research", "pages": [1, 2, 12, 13],
     "hist_note": "잭과 애니가 자료를 조사하는 박물관 중세 전시관: 유리 케이스 속 실제 판금갑옷, 검, 성채 축소 모형.",
     "token": "bright modern museum Arms and Armor exhibition hall with glass display cases holding authentic medieval steel plate armor, historical swords, heraldic banners, and detailed stone castle architectural scale model"}
]

with open(os.path.join(DATA_DIR, 'characters.json'), 'w', encoding='utf-8') as f:
    json.dump({'characters': CHARACTERS}, f, ensure_ascii=False, indent=2)
with open(os.path.join(DATA_DIR, 'backgrounds.json'), 'w', encoding='utf-8') as f:
    json.dump({'backgrounds': BACKGROUNDS}, f, ensure_ascii=False, indent=2)

# Build 46 consistency prompts (24 characters + 2 height lineups + 20 backgrounds)
CONS_PROMPTS = []
for ch in CHARACTERS:
    CONS_PROMPTS.append({
        'id': ch['id'],
        'type': 'character',
        'name': ch['name'],
        'prompt': (
            f"Character consistency reference turnaround sheet on clean neutral light-gray studio backdrop, "
            f"3 full-body views side by side (front view, three-quarter view, side profile view) plus 1 upper-body portrait close-up on the right, "
            f"exact same person across all views: {ch['token']}. "
            f"{STYLE_PREFIX} No text labels, no watermarks inside the character area."
        )
    })

# 2 Height comparison lineups
CONS_PROMPTS.append({
    'id': 'lineup_1_nobility_knights',
    'type': 'lineup',
    'name': 'Height Lineup 1: Knights, Nobility & Soldiers (182cm → 165cm)',
    'prompt': (
        "Full-body height comparison lineup photograph on clean neutral studio backdrop with subtle horizontal height scale lines in background, "
        "standing side by side facing forward from tallest on left to shorter on right: "
        "1) 182cm Late Medieval Plate Knight in burnished steel armor, "
        "2) 180cm Medieval King in crimson wool tunic and gold circlet, "
        "3) 179cm Early Chain Mail Knight in hauberk and linen surcoat, "
        "4) 177cm Master Blacksmith Armorer in leather apron, "
        "5) 176cm English Longbowman with yew longbow, "
        "6) 168cm Teenage Squire in quilted gambeson, "
        "7) 165cm Lady of the Castle in forest-green wool gown and white linen wimple. "
        f"Exact relative height proportions strictly preserved. {STYLE_PREFIX} No text labels."
    )
})
CONS_PROMPTS.append({
    'id': 'lineup_2_castle_life_guides',
    'type': 'lineup',
    'name': 'Height Lineup 2: Castle Life, Villagers & Guides (175cm → 122cm)',
    'prompt': (
        "Full-body height comparison lineup photograph on clean neutral studio backdrop with subtle horizontal height scale lines in background, "
        "standing side by side facing forward from tallest on left to shortest on right: "
        "1) 175cm Tournament Herald in embroidered tabard, "
        "2) 173cm Traveling Minstrel with wooden lute, "
        "3) 171cm Castle Head Cook in white linen apron, "
        "4) 170cm Medieval Peasant Serf Farmer in coarse oatmeal wool tunic, "
        "5) 160cm Medieval Peasant Woman in linen headwrap and brown kirtle, "
        "6) 138cm 10-year-old Castle Page boy in rust wool tunic, "
        "7) 130cm 8-year-old Jack with round glasses, olive field jacket, canvas backpack, "
        "8) 122cm 7-year-old Annie with blonde twin braids, beige knit cardigan, green corduroy overalls. "
        f"Exact relative height proportions strictly preserved. {STYLE_PREFIX} No text labels."
    )
})

for bg in BACKGROUNDS:
    CONS_PROMPTS.append({
        'id': bg['id'],
        'type': 'background',
        'name': bg['name'],
        'prompt': (
            f"Architectural & location consistency 2x2 four-view reference sheet (4 equal panels separated by thin clean white borders: "
            f"top-left wide establishing shot, top-right medium architectural detail, bottom-left interior/alternate angle, bottom-right golden-hour lighting view) "
            f"of the exact same historically authentic location: {bg['token']}. "
            f"Uninhabited location reference without foreground characters. {STYLE_PREFIX} No text labels."
        )
    })

out_cons = {'count': len(CONS_PROMPTS), 'sheets': CONS_PROMPTS}
with open(os.path.join(DATA_DIR, 'consistency_prompts.json'), 'w', encoding='utf-8') as f:
    json.dump(out_cons, f, ensure_ascii=False, indent=2)

# Also stage a copy to Aside PWD for immediate Phase 2 generation!
if os.path.exists(ASIDE_PWD):
    with open(os.path.join(ASIDE_PWD, 'knights_consistency_46.json'), 'w', encoding='utf-8') as f:
        json.dump(out_cons, f, ensure_ascii=False, indent=2)

print(f"Built {len(CHARACTERS)} characters, {len(BACKGROUNDS)} backgrounds, {len(CONS_PROMPTS)} consistency prompts (staged to Aside PWD).")
