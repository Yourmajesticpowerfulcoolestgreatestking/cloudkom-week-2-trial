import os
import re
import html
import unicodedata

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

def slugify(title):
    t = title.lower()
    t = unicodedata.normalize('NFKD', t).encode('ASCII', 'ignore').decode('utf-8')
    t = re.sub(r"['’´`]", "", t)
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t

def clean_paragraphs(text_block):
    if not text_block:
        return []
    raw_blocks = [b.strip() for b in re.split(r'\n\s*\n', text_block) if b.strip()]
    cleaned_paras = []
    for b in raw_blocks:
        unwrapped = ' '.join(b.split())
        if not cleaned_paras:
            cleaned_paras.append(unwrapped)
        else:
            prev = cleaned_paras[-1]
            ends_sentence = prev[-1] in '.!?"\')' or prev.endswith('BCE)') or prev.endswith('CE)') or prev.endswith('...')
            starts_lower = unwrapped[0].islower()
            if (not ends_sentence) or starts_lower:
                cleaned_paras[-1] = prev + ' ' + unwrapped
            else:
                cleaned_paras.append(unwrapped)
    return cleaned_paras

CSS_CONTENT = """
:root {
  --bg-color: #f8fafc;
  --card-bg: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #475569;
  --text-muted: #64748b;
  --accent: #2563eb;
  --accent-hover: #1d4ed8;
  --accent-light: #eff6ff;
  --border: #e2e8f0;
  --border-focus: #3b82f6;
  --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.07), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
  --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.08), 0 4px 6px -4px rgba(0, 0, 0, 0.04);
  --radius: 12px;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-serif: "Georgia", "Cambria", "Times New Roman", serif;
}

@media (prefers-color-scheme: dark) {
  :root {
    --bg-color: #0f172a;
    --card-bg: #1e293b;
    --text-primary: #f1f5f9;
    --text-secondary: #cbd5e1;
    --text-muted: #94a3b8;
    --accent: #3b82f6;
    --accent-hover: #60a5fa;
    --accent-light: #1e3a8a;
    --border: #334155;
    --border-focus: #60a5fa;
    --shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.4);
  }
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: var(--font-sans);
  background-color: var(--bg-color);
  color: var(--text-primary);
  line-height: 1.7;
  padding: 2rem 1rem;
  transition: background-color 0.2s ease, color 0.2s ease;
}

.container {
  max-width: 800px;
  margin: 0 auto;
}

.card {
  background: var(--card-bg);
  border-radius: var(--radius);
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
  padding: 2.5rem 2rem;
  margin-bottom: 2rem;
}

h1 {
  font-size: 1.85rem;
  font-weight: 700;
  color: var(--text-primary);
  line-height: 1.3;
  margin-bottom: 0.5rem;
}

h2 {
  font-size: 1.35rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-top: 1.5rem;
  margin-bottom: 0.75rem;
  border-bottom: 2px solid var(--accent);
  padding-bottom: 0.3rem;
  display: inline-block;
}

.subtitle {
  color: var(--text-muted);
  font-size: 1rem;
  margin-bottom: 1.5rem;
}

p {
  margin-bottom: 1.25rem;
  color: var(--text-secondary);
  font-size: 1.05rem;
  text-align: justify;
}

.nav-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  margin: 1.5rem 0;
  padding: 0.75rem 0;
  border-top: 1px solid var(--border);
  border-bottom: 1px solid var(--border);
  flex-wrap: wrap;
}

.nav-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  text-decoration: none;
  color: var(--accent);
  font-weight: 500;
  font-size: 0.92rem;
  padding: 0.4rem 0.85rem;
  border-radius: 6px;
  background: var(--accent-light);
  border: 1px solid transparent;
  transition: all 0.15s ease;
}

.nav-btn:hover {
  background: var(--accent);
  color: #ffffff;
  border-color: var(--accent);
}

.nav-btn.disabled {
  opacity: 0.4;
  pointer-events: none;
  background: transparent;
  color: var(--text-muted);
}

.source-box {
  background: var(--accent-light);
  border-left: 4px solid var(--accent);
  padding: 1rem 1.25rem;
  margin: 1.75rem 0;
  border-radius: 0 8px 8px 0;
  font-size: 0.95rem;
  color: var(--text-secondary);
}

.source-box strong {
  color: var(--text-primary);
}

.see-also-section {
  margin-top: 2rem;
  padding-top: 1.5rem;
  border-top: 1px dashed var(--border);
}

.see-also-title {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.75rem;
}

.see-also-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 0.75rem;
}

.see-also-card {
  display: block;
  text-decoration: none;
  background: var(--bg-color);
  border: 1px solid var(--border);
  padding: 0.75rem 1rem;
  border-radius: 8px;
  color: var(--text-primary);
  font-size: 0.92rem;
  font-weight: 500;
  transition: all 0.15s ease;
}

.see-also-card:hover {
  border-color: var(--accent);
  background: var(--accent-light);
  color: var(--accent);
  transform: translateY(-2px);
  box-shadow: var(--shadow);
}

.search-container {
  margin: 1.5rem 0 2rem 0;
}

.search-input {
  width: 100%;
  padding: 0.85rem 1.25rem;
  border-radius: 8px;
  border: 1px solid var(--border);
  background: var(--card-bg);
  color: var(--text-primary);
  font-size: 1rem;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.search-input:focus {
  border-color: var(--border-focus);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
}

.toc-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 1rem;
}

.toc-card {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  text-decoration: none;
  color: var(--text-primary);
  transition: all 0.15s ease;
}

.toc-card:hover {
  border-color: var(--accent);
  background: var(--accent-light);
  transform: translateY(-2px);
  box-shadow: var(--shadow);
}

.toc-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 2.2rem;
  height: 2.2rem;
  background: var(--accent);
  color: #ffffff;
  border-radius: 6px;
  font-size: 0.85rem;
  font-weight: 700;
  flex-shrink: 0;
}

.toc-title {
  font-size: 0.98rem;
  font-weight: 500;
  color: var(--text-primary);
}

.collapsible {
  background: var(--bg-color);
  border: 1px solid var(--border);
  border-radius: 8px;
  margin-bottom: 1.25rem;
  overflow: hidden;
}

.collapsible-header {
  padding: 1rem 1.25rem;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  justify-content: space-between;
  align-items: center;
  user-select: none;
}

.collapsible-header:hover {
  background: var(--accent-light);
}

.collapsible-content {
  padding: 1.25rem;
  border-top: 1px solid var(--border);
  background: var(--card-bg);
}

footer {
  text-align: center;
  color: var(--text-muted);
  font-size: 0.85rem;
  margin-top: 2rem;
}
"""

JS_INDEX_SCRIPT = """
function toggleCollapsible(id) {
  const content = document.getElementById(id);
  const arrow = document.getElementById(id === 'preface-content' ? 'preface-arrow' : 'sources-arrow');
  if (content.style.display === 'none') {
    content.style.display = 'block';
    arrow.textContent = '▲';
  } else {
    content.style.display = 'none';
    arrow.textContent = '▼';
  }
}

function filterExperiments() {
  const query = document.getElementById('search-input').value.toLowerCase().trim();
  const cards = document.querySelectorAll('.toc-card');
  let visibleCount = 0;

  cards.forEach(card => {
    const title = card.getAttribute('data-title');
    const num = card.getAttribute('data-num');
    const paddedNum = num.padStart(3, '0');

    if (!query || title.includes(query) || num === query || paddedNum === query) {
      card.style.display = 'flex';
      visibleCount++;
    } else {
      card.style.display = 'none';
    }
  });

  document.getElementById('no-results').style.display = visibleCount === 0 ? 'block' : 'none';
}
"""

def generate_html_files():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    source_file = os.path.join(base_dir, 'Baginni pig.txt')
    output_dir = os.path.join(base_dir, 'thought_experiments_html')
    os.makedirs(output_dir, exist_ok=True)

    with open(source_file, 'r', encoding='utf-8') as f:
        raw_text = f.read()

    text = clean_unicode(raw_text)

    text = text.replace(
        'Source: Book two of An Essay Understanding by David Hume (1748) \n \nConcerning \n \nHuman \n \n    How important is experience',
        'Source: Book two of An Essay Concerning Human Understanding by David Hume (1748)\n\nHow important is experience'
    )
    text = text.replace(
        'Source: Book two of The Republic by Plato (360 \n \nBCE) \n \n    It is tempting',
        'Source: Book two of The Republic by Plato (360 BCE)\n\nIt is tempting'
    )
    text = text.replace(
        'Source: Euthyphro by Plato (380 \n \nBCE) \n \n    When I was at school',
        'Source: Euthyphro by Plato (380 BCE)\n\nWhen I was at school'
    )

    preface_match = re.search(r'\*\*Preface\*\*\s+(.*?)\s+\*\*A note on sources\*\*', text, re.DOTALL)
    preface_text = preface_match.group(1).strip() if preface_match else ""

    note_on_sources_match = re.search(r'\*\*A note on sources\*\*\s+(.*?)\s+\*\*1\.', text, re.DOTALL)
    note_on_sources_text = note_on_sources_match.group(1).strip() if note_on_sources_match else ""

    toc_match = re.search(r'Preface\s+A note on sources\s+(.*?)\s+\*\*Preface\*\*', text, re.DOTALL)
    toc_titles = {}
    if toc_match:
        for n, t in re.findall(r'(\d+)\.\s+([^\n\d]+?)(?=\s+\d+\.|\Z)', toc_match.group(1)):
            toc_titles[int(n)] = ' '.join(t.split())

    custom_titles = {
        2: "Beam me up...",
        86: "Art for art's sake",
        90: "Something we know not what",
        100: "The Nest Café"
    }

    exp_matches = list(re.finditer(r'\*\*(\d+)\.\s+([^\*]+)\*\*', text))
    experiments = []

    for i, m in enumerate(exp_matches):
        num = int(m.group(1))
        title_raw = ' '.join(m.group(2).split())
        canonical_title = custom_titles.get(num, toc_titles.get(num, title_raw))
        
        start = m.end()
        end = exp_matches[i+1].start() if i+1 < len(exp_matches) else len(text)
        raw_exp = text[start:end].strip()
        
        slug = f"{num:03d}-{slugify(canonical_title)}.html"
        
        experiments.append({
            'num': num,
            'title': canonical_title,
            'slug': slug,
            'raw_text': raw_exp
        })

    exp_map = {e['num']: e for e in experiments}

    # 1. Generate 100 entry HTML files
    for i, exp in enumerate(experiments):
        num = exp['num']
        title = exp['title']
        slug = exp['slug']
        raw = exp['raw_text']

        see_also_m = re.search(r'See also\s+(.+)$', raw, re.DOTALL | re.I)
        see_also_items = []
        if see_also_m:
            sa_str = ' '.join(see_also_m.group(1).split())
            items = re.findall(r'(\d+)\.\s+([^\d]+?)(?=\s+\d+\.|\Z)', sa_str)
            for ref_num_str, ref_title in items:
                ref_num = int(ref_num_str)
                if ref_num in exp_map:
                    t = exp_map[ref_num]
                    see_also_items.append((t['num'], t['title'], t['slug']))
                else:
                    see_also_items.append((ref_num, ref_title.strip(), "#"))
            body_no_sa = raw[:see_also_m.start()].strip()
        else:
            body_no_sa = raw

        src_refined = re.search(
            r'(Sources?:.+?(?:\([^\)]*(?:\d{3,4}|BCE|edn|Press|1971)[^\)]*\)|radio broadcast|history of theology|on the internet|Middle Ages))',
            body_no_sa,
            re.DOTALL | re.I
        )

        if src_refined:
            src_raw = src_refined.group(1).strip()
            src_clean = re.sub(r'^Sources?:\s*', '', src_raw, flags=re.I)
            src_text = ' '.join(src_clean.split())
            before_src = body_no_sa[:src_refined.start()].strip()
            after_src = body_no_sa[src_refined.end():].strip()
        else:
            src_text = None
            before_src = body_no_sa
            after_src = ""

        scenario_paras = clean_paragraphs(before_src)
        discussion_paras = clean_paragraphs(after_src)

        prev_exp = experiments[i - 1] if i > 0 else None
        next_exp = experiments[i + 1] if i < len(experiments) - 1 else None

        prev_link_html = f'<a href="{prev_exp["slug"]}" class="nav-btn">← {prev_exp["num"]:03d}. {html.escape(prev_exp["title"])}</a>' if prev_exp else '<span class="nav-btn disabled">← Previous</span>'
        index_link_html = '<a href="index.html" class="nav-btn">☰ Index</a>'
        next_link_html = f'<a href="{next_exp["slug"]}" class="nav-btn">{next_exp["num"]:03d}. {html.escape(next_exp["title"])} →</a>' if next_exp else '<span class="nav-btn disabled">Next →</span>'

        nav_bar_html = f"""<div class="nav-bar">
  <div>{prev_link_html}</div>
  <div>{index_link_html}</div>
  <div>{next_link_html}</div>
</div>"""

        scenario_html = "\n".join(f"<p>{html.escape(p)}</p>" for p in scenario_paras)
        discussion_html = "\n".join(f"<p>{html.escape(p)}</p>" for p in discussion_paras) if discussion_paras else ""

        source_html = f"""<div class="source-box">
  <strong>Source:</strong> <em>{html.escape(src_text)}</em>
</div>""" if src_text else ""

        see_also_html = ""
        if see_also_items:
            cards = "\n".join(f'<a href="{sa[2]}" class="see-also-card"><strong>{sa[0]:03d}.</strong> {html.escape(sa[1])}</a>' for sa in see_also_items)
            see_also_html = f"""<div class="see-also-section">
  <div class="see-also-title">See Also:</div>
  <div class="see-also-grid">
    {cards}
  </div>
</div>"""

        entry_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{num:03d}. {html.escape(title)} - The Pig That Wants to Be Eaten</title>
  <style>
{CSS_CONTENT}
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <div class="subtitle">The Pig That Wants to Be Eaten • Thought Experiment #{num:03d}</div>
      <h1>{num:03d}. {html.escape(title)}</h1>
      
      {nav_bar_html}

      <div class="content">
        {scenario_html}
        {source_html}
        {discussion_html}
      </div>

      {see_also_html}

      {nav_bar_html}
    </div>
    <footer>
      The Pig That Wants to Be Eaten by Julian Baggini
    </footer>
  </div>
</body>
</html>"""
        file_path = os.path.join(output_dir, slug)
        with open(file_path, 'w', encoding='utf-8') as f_out:
            f_out.write(entry_html)

    # 2. Generate index.html
    preface_html = "\n".join(f"<p>{html.escape(p)}</p>" for p in clean_paragraphs(preface_text))
    note_sources_html = "\n".join(f"<p>{html.escape(p)}</p>" for p in clean_paragraphs(note_on_sources_text))

    toc_cards_html = "\n".join(
        f'<a href="{exp["slug"]}" class="toc-card" data-title="{html.escape(exp["title"].lower())}" data-num="{exp["num"]}">'
        f'<span class="toc-num">{exp["num"]:03d}</span>'
        f'<span class="toc-title">{html.escape(exp["title"])}</span>'
        f'</a>'
        for exp in experiments
    )

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>The Pig That Wants to Be Eaten - 100 Thought Experiments</title>
  <style>
{CSS_CONTENT}
  </style>
</head>
<body>
  <div class="container">
    <div class="card">
      <h1>The Pig That Wants to Be Eaten</h1>
      <div class="subtitle">And Ninety-Nine Other Thought Experiments • By Julian Baggini</div>

      <div class="collapsible">
        <div class="collapsible-header" onclick="toggleCollapsible('preface-content')">
          <span>📖 Preface</span>
          <span id="preface-arrow">▼</span>
        </div>
        <div id="preface-content" class="collapsible-content" style="display: none;">
          {preface_html}
        </div>
      </div>

      <div class="collapsible">
        <div class="collapsible-header" onclick="toggleCollapsible('sources-content')">
          <span>📚 A Note on Sources</span>
          <span id="sources-arrow">▼</span>
        </div>
        <div id="sources-content" class="collapsible-content" style="display: none;">
          {note_sources_html}
        </div>
      </div>

      <h2>Table of Contents</h2>
      <p style="margin-top: 0.5rem;">Browse all 100 thought experiments or use the instant filter below:</p>

      <div class="search-container">
        <input type="text" id="search-input" class="search-input" placeholder="🔍 Search by title, number, or keyword (e.g. 'demon', 'pig', '5', 'morality')..." oninput="filterExperiments()">
      </div>

      <div id="toc-grid" class="toc-grid">
        {toc_cards_html}
      </div>

      <div id="no-results" style="display: none; text-align: center; padding: 2rem; color: var(--text-muted);">
        No thought experiments match your search query.
      </div>
    </div>

    <footer>
      The Pig That Wants to Be Eaten by Julian Baggini • 100 Thought Experiments
    </footer>
  </div>

  <script>
{JS_INDEX_SCRIPT}
  </script>
</body>
</html>"""

    index_path = os.path.join(output_dir, 'index.html')
    with open(index_path, 'w', encoding='utf-8') as f_out:
        f_out.write(index_html)

    print(f"Generated 100 entry HTML files + index.html in '{output_dir}'.")

if __name__ == '__main__':
    generate_html_files()
