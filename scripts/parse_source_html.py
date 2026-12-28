import json
import os
import re
import urllib.request
from bs4 import BeautifulSoup

PROJ = r'C:\Users\고보민\.gemini\antigravity\scratch\knights-castles-reader'
DATA_DIR = os.path.join(PROJ, 'data')
os.makedirs(DATA_DIR, exist_ok=True)

URL = 'https://kingspledu.github.io/knights-castles-fact-reader/'

# Original Magic Tree House Fact Tracker #2: Knights and Castles (115p) chapter page ranges
CHAPTER_PAGE_RANGES = [
    (1, 'A Note from Mary Pope Osborne', 8, 9),
    (2, 'Dear Readers', 10, 11),
    (3, '1. The Middle Ages', 12, 23),
    (4, '2. The Age of Castles', 24, 35),
    (5, '3. Protecting the Castle', 36, 43),
    (6, '4. Castle Life', 44, 59),
    (7, '5. Festivals and Fairs', 60, 67),
    (8, '6. Knights', 68, 79),
    (9, '7. Armor', 80, 87),
    (10, '8. Weapons', 88, 95),
    (11, '9. Battles and Sieges', 96, 105),
    (12, '10. The End of the Age of Castles', 106, 111),
    (13, 'Doing More Research', 112, 115),
]


def clean_sentence_text(s):
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def extract_sentences_from_p(p_el):
    """Extract individual sentences from a <p class='numbered'> using .sentence-number spans."""
    clone = BeautifulSoup(str(p_el), 'html.parser').find('p')
    for lbl in clone.select('.paragraph-label'):
        lbl.decompose()
    for ref in clone.select('.fact-ref'):
        ref.decompose()

    sn_spans = clone.select('.sentence-number')
    if not sn_spans:
        txt = clean_sentence_text(clone.get_text(' '))
        return [txt] if txt else []

    # Replace each .sentence-number span with a unique delimiter
    DELIM = '<<<SENT_SPLIT>>>'
    for sp in sn_spans:
        sp.replace_with(DELIM)

    # Preserve *italics* for <em>/<i>
    for em in clone.find_all(['em', 'i']):
        em.replace_with(f"*{em.get_text(' ', strip=True)}*")

    raw = clone.get_text(' ')
    parts = [clean_sentence_text(x) for x in raw.split(DELIM)]
    # Drop leading bare subsection heading before the first sentence-number if present
    if 'subsection-heading' in (p_el.get('class') or []) and len(parts) > 1:
        parts = parts[1:]
    return [x for x in parts if x]


def main():
    raw_path = os.path.join(DATA_DIR, 'source_raw.html')
    if not os.path.exists(raw_path):
        html = urllib.request.urlopen(URL, timeout=25).read().decode('utf-8', 'replace')
        with open(raw_path, 'w', encoding='utf-8') as f:
            f.write(html)
    else:
        html = open(raw_path, encoding='utf-8').read()

    soup = BeautifulSoup(html, 'html.parser')
    ch_els = soup.select('.chapter')
    assert len(ch_els) == 13, f'Expected 13 chapters, got {len(ch_els)}'

    chapters_out = []
    total_sentences = 0

    for idx, ch_el in enumerate(ch_els, 1):
        _, ch_title, p_start, p_end = CHAPTER_PAGE_RANGES[idx - 1]
        headings = []
        for h in ch_el.select('h2, h3, h4'):
            ht = clean_sentence_text(h.get_text(' '))
            if ht and ht not in headings:
                headings.append(ht)

        sentences = []
        paragraphs = []
        for p in ch_el.find_all('p'):
            if not p.select('.sentence-number'):
                continue
            sents = extract_sentences_from_p(p)
            if sents:
                paragraphs.append(' '.join(sents))
                sentences.extend(sents)

        # Map each sentence proportionally to its original printed page within [p_start, p_end]
        n = len(sentences)
        span = p_end - p_start + 1
        sent_objs = []
        for i, stxt in enumerate(sentences):
            orig_p = p_start + int((i * span) / max(1, n))
            if orig_p > p_end:
                orig_p = p_end
            sent_objs.append({
                'text': stxt,
                'orig_page': orig_p,
            })

        total_sentences += n
        chapters_out.append({
            'book_page': idx,
            'chapter': ch_title,
            'orig_page_start': p_start,
            'orig_page_end': p_end,
            'orig_page_range': f'p.{p_start}–{p_end}' if p_start != p_end else f'p.{p_start}',
            'headings': headings,
            'body_paragraphs': paragraphs,
            'sentences': sent_objs,
            'sidebars': [],
            'captions': [],
        })
        print(f'  Ch.{idx:02d} ({p_start}–{p_end}): {ch_title} -> {n} sentences')

    out = {
        'title': 'Knights and Castles',
        'subtitle': 'Magic Tree House Fact Tracker #2 — Complete 620-Sentence Photorealistic Edition',
        'source_url': URL,
        'total_chapters': len(chapters_out),
        'total_sentences': total_sentences,
        'pages': chapters_out,
    }
    out_path = os.path.join(DATA_DIR, 'book_text.json')
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f'\nSaved {out_path} | Chapters: {len(chapters_out)} | Total sentences: {total_sentences}')


if __name__ == '__main__':
    main()
