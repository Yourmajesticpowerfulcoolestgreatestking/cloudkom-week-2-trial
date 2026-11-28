import re
import unicodedata

with open('Baginni pig.txt', 'r', encoding='utf-8') as f:
    raw_text = f.read()

def clean_unicode(text):
    text = unicodedata.normalize('NFC', text)
    replacements = {
        '\u2018': "'",
        '\u2019': "'",
        '\u201c': '"',
        '\u201d': '"',
        '\u2013': '–',
        '\u2014': '—',
        '\u2026': '...',
        '\xa0': ' '
    }
    for k, v in replacements.items():
        text = text.replace(k, v)
    return text

# Extract canonical TOC titles
toc_match = re.search(r'Preface\s+A note on sources\s+(.*?)\s+\*\*Preface\*\*', raw_text, re.DOTALL)
toc_titles = {}
if toc_match:
    for n, t in re.findall(r'(\d+)\.\s+([^\n\d]+?)(?=\s+\d+\.|\Z)', toc_match.group(1)):
        ct = clean_unicode(' '.join(t.split()))
        toc_titles[int(n)] = ct

custom_titles = {
    2: "Beam me up...",
    86: "Art for art's sake",
    90: "Something we know not what",
    100: "The Nest Café"
}

# Match all 100 experiments
exp_matches = list(re.finditer(r'\*\*(\d+)\.\s+([^\*]+)\*\*', raw_text))

all_parsed = []

for i, m in enumerate(exp_matches):
    num = int(m.group(1))
    title_raw = clean_unicode(' '.join(m.group(2).split()))
    canonical_title = custom_titles.get(num, toc_titles.get(num, title_raw))
    
    start = m.end()
    end = exp_matches[i+1].start() if i+1 < len(exp_matches) else len(raw_text)
    raw_body = raw_text[start:end].strip()
    
    # 1. Extract 'See also'
    see_also_m = re.search(r'See also\s+(.+)$', raw_body, re.DOTALL | re.I)
    see_also_raw = see_also_m.group(1).strip() if see_also_m else ""
    body_no_sa = raw_body[:see_also_m.start()].strip() if see_also_m else raw_body
    
    # 2. Check for Source
    source_m = re.search(r'\n\s*(Sources?:[^\n]+(?:\n(?!\s*\n)[^\n]+)*)', body_no_sa, re.I)
    
    # Special fixes for multi-line broken sources like Exp 8, Exp 41, Exp 75
    if num == 8:
        # Source: Euthyphro by Plato (380 BCE)
        src_text = "Source: Euthyphro by Plato (380 BCE)"
        # split around source
        scenario_raw = body_no_sa.split('Source:')[0].strip()
        discussion_raw = body_no_sa.split('BCE)')[1].strip()
    elif num == 41:
        src_text = "Source: Book two of An Essay Concerning Human Understanding by David Hume (1748)"
        scenario_raw = body_no_sa.split('Source:')[0].strip()
        discussion_raw = body_no_sa.split('How important is experience')[1].strip()
        discussion_raw = "How important is experience " + discussion_raw
    elif num == 75:
        src_text = "Source: Book two of The Republic by Plato (360 BCE)"
        scenario_raw = body_no_sa.split('Source:')[0].strip()
        discussion_raw = body_no_sa.split('BCE)')[1].strip()
    elif source_m:
        src_text = ' '.join(source_m.group(1).split())
        scenario_raw = body_no_sa[:source_m.start()].strip()
        discussion_raw = body_no_sa[source_m.end():].strip()
    else:
        src_text = None
        # For no source experiments, let's keep the full body text as scenario + discussion
        # Let's inspect where scenario ends
        scenario_raw = None
        discussion_raw = body_no_sa
        
    all_parsed.append({
        'num': num,
        'title': canonical_title,
        'source': src_text,
        'has_source': src_text is not None,
        'scenario': scenario_raw,
        'discussion': discussion_raw,
        'see_also': see_also_raw
    })

print(f"Parsed {len(all_parsed)} experiments.")
for p in all_parsed[:10]:
    print(f"[{p['num']:03d}] {p['title']} | has_src={p['has_source']}")
