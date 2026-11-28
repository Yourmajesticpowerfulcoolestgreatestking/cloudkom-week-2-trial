import os
import json
import re
import glob
import html
import unicodedata
from build_data import parse_markdown_files, CATEGORY_CONFIG

def generate_interactive_site():
    experiments = parse_markdown_files()
    print(f"Loaded {len(experiments)} thought experiments for site generation.")
    
    os.makedirs('thought_experiments_id_html', exist_ok=True)
    
    # Save experiments_data.json
    with open('thought_experiments_id_html/experiments_data.json', 'w', encoding='utf-8') as f:
        json.dump(experiments, f, indent=2, ensure_ascii=False)
        
    data_json_str = json.dumps(experiments, ensure_ascii=False)
    cat_config_str = json.dumps(CATEGORY_CONFIG, ensure_ascii=False)
    
    # ----------------------------------------------------
    # Generate the Unified Interactive Application Portal
    # ----------------------------------------------------
    app_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Babi yang Ingin Dimakan — 100 Eksperimen Pikiran Julian Baggini</title>
  <meta name="description" content="Portal interaktif 100 eksperimen pikiran filosofis karya Julian Baggini dalam Bahasa Indonesia. Eksplorasi etika, realitas, identitas, kesadaran, dan logika.">
  
  <!-- Google Fonts: Editorial & Modern Sans -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">

  <style>
    :root {{
      --bg-base: #FAF9F6;
      --bg-surface: #FFFFFF;
      --bg-muted: #F3F0EA;
      --bg-accent-soft: #FAF6F0;
      --bg-accent-border: #E8E1D5;
      
      --text-main: #141518;
      --text-body: #2B2D33;
      --text-muted: #62656F;
      --text-faint: #90939E;
      
      --border-crisp: #E6E2D8;
      --border-subtle: #EDE9E1;
      --border-dark: #222326;
      
      --primary: #A83220;
      --primary-hover: #8D2717;
      --primary-soft: #FDF5F2;
      
      --font-serif: 'Newsreader', Georgia, serif;
      --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'Space Mono', monospace;
      
      --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.04), 0 1px 2px rgba(0, 0, 0, 0.02);
      --shadow-md: 0 4px 16px rgba(0, 0, 0, 0.06), 0 2px 4px rgba(0, 0, 0, 0.02);
      --shadow-lg: 0 16px 40px rgba(0, 0, 0, 0.12), 0 4px 12px rgba(0, 0, 0, 0.04);
      
      --radius-sm: 5px;
      --radius-md: 9px;
      --radius-lg: 14px;
      --radius-pill: 9999px;
      
      --reader-size: 1.22rem;
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html {{
      scroll-behavior: smooth;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
    }}

    body {{
      background-color: var(--bg-base);
      color: var(--text-main);
      font-family: var(--font-sans);
      line-height: 1.65;
      min-height: 100vh;
    }}

    /* Global Container */
    .catalog-container {{
      max-width: 1440px;
      margin: 0 auto;
      padding: 2.75rem 2rem 5.5rem;
    }}

    /* Header Masthead */
    header.site-header {{
      padding-bottom: 2.5rem;
      border-bottom: 1.5px solid var(--border-crisp);
      margin-bottom: 2.75rem;
    }}

    .header-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
      margin-bottom: 2rem;
    }}

    .brand-meta {{
      font-family: var(--font-mono);
      font-size: 0.78rem;
      text-transform: uppercase;
      letter-spacing: 0.14em;
      color: var(--text-muted);
      display: inline-flex;
      align-items: center;
      gap: 0.65rem;
    }}

    .brand-dot {{
      width: 7px;
      height: 7px;
      background-color: var(--primary);
      border-radius: 50%;
      display: inline-block;
    }}

    .stats-group {{
      display: flex;
      align-items: center;
      gap: 1.25rem;
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    .stat-pill {{
      background: var(--bg-surface);
      border: 1px solid var(--border-crisp);
      padding: 0.4rem 0.95rem;
      border-radius: var(--radius-pill);
      box-shadow: var(--shadow-sm);
    }}

    .stat-pill strong {{
      color: var(--text-main);
      font-weight: 700;
    }}

    .header-main {{
      display: grid;
      grid-template-columns: 1fr auto;
      align-items: flex-end;
      gap: 2.5rem;
    }}

    .title-group h1 {{
      font-family: var(--font-serif);
      font-size: clamp(2.5rem, 4.6vw, 4rem);
      font-weight: 700;
      line-height: 1.1;
      letter-spacing: -0.025em;
      color: var(--text-main);
      margin-bottom: 0.75rem;
    }}

    .title-group h1 span {{
      color: var(--primary);
      font-style: italic;
      font-weight: 400;
    }}

    .title-group p {{
      font-family: var(--font-serif);
      font-size: clamp(1.12rem, 1.8vw, 1.32rem);
      color: var(--text-muted);
      max-width: 820px;
      line-height: 1.55;
    }}

    .header-buttons {{
      display: flex;
      align-items: center;
      gap: 0.85rem;
      flex-wrap: wrap;
    }}

    /* Buttons */
    .btn {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      font-family: var(--font-sans);
      font-size: 0.9rem;
      font-weight: 600;
      padding: 0.75rem 1.35rem;
      border-radius: var(--radius-md);
      border: 1.5px solid transparent;
      cursor: pointer;
      text-decoration: none;
      transition: all 0.18s cubic-bezier(0.16, 1, 0.3, 1);
      white-space: nowrap;
    }}

    .btn-accent {{
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
      box-shadow: 0 2px 8px rgba(168, 50, 32, 0.2);
    }}

    .btn-accent:hover {{
      background: var(--primary-hover);
      border-color: var(--primary-hover);
      transform: translateY(-1px);
      box-shadow: 0 4px 14px rgba(168, 50, 32, 0.3);
    }}

    .btn-secondary {{
      background: var(--bg-surface);
      color: var(--text-main);
      border-color: var(--border-crisp);
      box-shadow: var(--shadow-sm);
    }}

    .btn-secondary:hover {{
      background: var(--bg-muted);
      border-color: #D3CDC2;
      transform: translateY(-1px);
    }}

    /* Filter & Search Bar */
    .filter-panel {{
      background: var(--bg-surface);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-lg);
      padding: 1.35rem 1.65rem;
      margin-bottom: 2.5rem;
      box-shadow: var(--shadow-sm);
    }}

    .search-row {{
      display: flex;
      gap: 1rem;
      align-items: center;
      margin-bottom: 1.35rem;
    }}

    .search-box {{
      position: relative;
      flex: 1;
    }}

    .search-input {{
      width: 100%;
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 0.8rem 1rem 0.8rem 2.75rem;
      font-family: var(--font-sans);
      font-size: 0.95rem;
      color: var(--text-main);
      outline: none;
      transition: all 0.18s ease;
    }}

    .search-input:focus {{
      border-color: var(--text-main);
      background: #FFFFFF;
      box-shadow: 0 0 0 3px rgba(20, 21, 24, 0.06);
    }}

    .search-icon-svg {{
      position: absolute;
      left: 0.95rem;
      top: 50%;
      transform: translateY(-50%);
      width: 18px;
      height: 18px;
      stroke: var(--text-muted);
      fill: none;
      pointer-events: none;
    }}

    .search-kbd {{
      position: absolute;
      right: 0.9rem;
      top: 50%;
      transform: translateY(-50%);
      font-family: var(--font-mono);
      font-size: 0.75rem;
      background: var(--bg-surface);
      border: 1px solid var(--border-crisp);
      padding: 0.15rem 0.45rem;
      border-radius: 4px;
      color: var(--text-muted);
      pointer-events: none;
    }}

    /* Category Filter Pills */
    .category-pills {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.55rem;
      padding-bottom: 1.2rem;
      border-bottom: 1px solid var(--border-subtle);
      margin-bottom: 1.2rem;
    }}

    .cat-btn {{
      background: var(--bg-base);
      border: 1px solid var(--border-crisp);
      border-radius: var(--radius-pill);
      padding: 0.48rem 0.95rem;
      font-family: var(--font-sans);
      font-size: 0.82rem;
      font-weight: 600;
      color: var(--text-muted);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.55rem;
      transition: all 0.16s ease;
    }}

    .cat-btn:hover {{
      color: var(--text-main);
      border-color: #CEC8BD;
      background: var(--bg-muted);
    }}

    .cat-btn.active {{
      background: var(--text-main);
      color: #FFFFFF;
      border-color: var(--text-main);
      box-shadow: 0 2px 6px rgba(20, 21, 24, 0.18);
    }}

    .cat-btn .count-badge {{
      font-family: var(--font-mono);
      font-size: 0.75rem;
      opacity: 0.75;
    }}

    .cat-indicator-dot {{
      width: 6px;
      height: 6px;
      border-radius: 50%;
      display: inline-block;
    }}

    /* Sub Filters */
    .sub-filter-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }}

    .status-group {{
      display: flex;
      gap: 0.4rem;
      flex-wrap: wrap;
    }}

    .status-btn {{
      background: transparent;
      border: 1px solid transparent;
      padding: 0.4rem 0.85rem;
      border-radius: var(--radius-sm);
      font-family: var(--font-sans);
      font-size: 0.82rem;
      font-weight: 600;
      color: var(--text-muted);
      cursor: pointer;
      transition: all 0.15s ease;
    }}

    .status-btn:hover {{
      color: var(--text-main);
      background: var(--bg-base);
    }}

    .status-btn.active {{
      background: var(--bg-muted);
      color: var(--text-main);
      border-color: var(--border-crisp);
    }}

    .results-text {{
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    /* Experiment Cards Grid */
    .experiments-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
      gap: 1.6rem;
    }}

    .card-item {{
      background: var(--bg-surface);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-lg);
      padding: 1.75rem 1.75rem 1.4rem;
      display: flex;
      flex-direction: column;
      cursor: pointer;
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: var(--shadow-sm);
    }}

    .card-item:hover {{
      transform: translateY(-3px);
      box-shadow: var(--shadow-md);
      border-color: #CBC4B5;
    }}

    .card-header-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.9rem;
    }}

    .card-num {{
      font-family: var(--font-mono);
      font-size: 1.05rem;
      font-weight: 700;
      color: var(--text-muted);
      letter-spacing: -0.02em;
    }}

    .card-cat-tag {{
      font-size: 0.72rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      padding: 0.28rem 0.65rem;
      border-radius: var(--radius-pill);
      display: inline-block;
    }}

    .card-title {{
      font-family: var(--font-serif);
      font-size: 1.48rem;
      font-weight: 700;
      line-height: 1.22;
      color: var(--text-main);
      margin-bottom: 0.75rem;
      letter-spacing: -0.015em;
    }}

    .card-excerpt {{
      font-family: var(--font-serif);
      font-size: 1.02rem;
      color: var(--text-body);
      line-height: 1.55;
      margin-bottom: 1.35rem;
      flex-grow: 1;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}

    .card-footer {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-top: 0.9rem;
      border-top: 1px solid var(--border-subtle);
      font-family: var(--font-mono);
      font-size: 0.78rem;
      color: var(--text-muted);
    }}

    .card-read-tag {{
      color: #286D38;
      font-weight: 700;
      margin-left: 0.5rem;
    }}

    .card-btn-action {{
      color: var(--text-main);
      font-weight: 700;
      font-family: var(--font-sans);
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      background: none;
      border: none;
      cursor: pointer;
      transition: color 0.15s ease;
    }}

    .card-item:hover .card-btn-action {{
      color: var(--primary);
    }}

    /* ==========================================================================
       GENUINE FULL-SCREEN IMMERSIVE READER VIEW
       ========================================================================== */
    .fullscreen-reader {{
      position: fixed;
      inset: 0;
      width: 100vw;
      height: 100vh;
      background: #FFFFFF;
      z-index: 9999;
      display: none;
      flex-direction: column;
      overflow: hidden;
    }}

    .fullscreen-reader.active {{
      display: flex;
    }}

    /* Reader Sticky Top Navigation Bar */
    .reader-top-bar {{
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(12px);
      border-bottom: 1.5px solid var(--border-crisp);
      padding: 0.85rem 3rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-shrink: 0;
      position: relative;
      z-index: 100;
    }}

    .reader-top-progress {{
      position: absolute;
      bottom: -2px;
      left: 0;
      height: 3px;
      background: var(--primary);
      width: 0%;
      transition: width 0.1s linear;
    }}

    .reader-left-actions {{
      display: flex;
      align-items: center;
      gap: 1.35rem;
    }}

    .reader-back-btn {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 0.55rem 1.15rem;
      font-family: var(--font-sans);
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--text-main);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      transition: all 0.15s ease;
    }}

    .reader-back-btn:hover {{
      background: var(--text-main);
      color: #FFFFFF;
      border-color: var(--text-main);
    }}

    .reader-position-badge {{
      font-family: var(--font-mono);
      font-size: 0.85rem;
      color: var(--text-muted);
    }}

    .reader-right-tools {{
      display: flex;
      align-items: center;
      gap: 0.65rem;
    }}

    /* Upgraded Bookmark / Simpan Button */
    .btn-bookmark-action {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 0.55rem 1.15rem;
      font-family: var(--font-sans);
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--text-main);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 0.55rem;
      transition: all 0.18s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    .btn-bookmark-action:hover {{
      background: #FFFFFF;
      border-color: var(--text-main);
      transform: translateY(-1px);
      box-shadow: var(--shadow-sm);
    }}

    .btn-bookmark-action svg {{
      width: 16px;
      height: 16px;
      fill: none;
      stroke: currentColor;
      stroke-width: 2.2;
      stroke-linecap: round;
      stroke-linejoin: round;
      transition: all 0.18s ease;
    }}

    .btn-bookmark-action.active {{
      background: #FAF4EE;
      border-color: var(--primary);
      color: var(--primary);
    }}

    .btn-bookmark-action.active svg {{
      fill: var(--primary);
      stroke: var(--primary);
    }}

    .tool-icon-btn {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 0.52rem 0.85rem;
      font-family: var(--font-sans);
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--text-main);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      transition: all 0.15s ease;
    }}

    .tool-icon-btn:hover {{
      background: var(--bg-muted);
      border-color: #D3CDC2;
    }}

    .nav-step-btn {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 0.52rem 0.85rem;
      font-family: var(--font-sans);
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--text-main);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      transition: all 0.15s ease;
    }}

    .nav-step-btn:hover {{
      background: var(--text-main);
      color: #FFFFFF;
      border-color: var(--text-main);
    }}

    .nav-step-btn.disabled {{
      opacity: 0.35;
      pointer-events: none;
    }}

    /* Reader Main Scroll Container */
    .reader-scroll-canvas {{
      flex: 1;
      overflow-y: auto;
      background: #FFFFFF;
    }}

    /* Expansive 2-Column Desktop Reader Layout */
    .reader-wide-layout {{
      max-width: 1440px;
      margin: 0 auto;
      padding: 3.5rem 3.5rem 7.5rem;
      display: grid;
      grid-template-columns: 370px 1fr;
      gap: 4.5rem;
      align-items: flex-start;
    }}

    /* Left Meta Sidebar (Sticky) */
    .reader-meta-sidebar {{
      position: sticky;
      top: 2rem;
      display: flex;
      flex-direction: column;
      gap: 1.85rem;
    }}

    .sidebar-header-badge {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .sidebar-num {{
      font-family: var(--font-mono);
      font-size: 1.15rem;
      font-weight: 700;
      color: var(--text-muted);
    }}

    .sidebar-title {{
      font-family: var(--font-serif);
      font-size: 2.25rem;
      font-weight: 700;
      line-height: 1.18;
      color: var(--text-main);
      letter-spacing: -0.02em;
    }}

    .sidebar-en-title {{
      font-family: var(--font-mono);
      font-size: 0.85rem;
      color: var(--text-muted);
      line-height: 1.45;
    }}

    .sidebar-info-card {{
      background: var(--bg-base);
      border: 1px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 1.35rem;
      display: flex;
      flex-direction: column;
      gap: 0.75rem;
      font-size: 0.86rem;
    }}

    .sidebar-info-row {{
      display: flex;
      justify-content: space-between;
      color: var(--text-muted);
    }}

    .sidebar-info-row strong {{
      color: var(--text-main);
      font-family: var(--font-mono);
    }}

    .sidebar-nav-toc {{
      display: flex;
      flex-direction: column;
      gap: 0.55rem;
    }}

    .toc-label {{
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--text-muted);
      margin-bottom: 0.25rem;
    }}

    .toc-link {{
      color: var(--text-muted);
      text-decoration: none;
      font-size: 0.88rem;
      font-weight: 600;
      padding: 0.35rem 0;
      transition: color 0.15s ease;
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
    }}

    .toc-link:hover {{
      color: var(--primary);
    }}

    /* Right Main Editorial Column */
    .reader-main-column {{
      min-width: 0;
      max-width: 920px;
    }}

    /* Skenario Box */
    .scenario-editorial-block {{
      background: var(--bg-accent-soft);
      border: 1.5px solid var(--bg-accent-border);
      border-left: 5px solid var(--primary);
      border-radius: var(--radius-md);
      padding: 2.5rem 2.85rem;
      margin-bottom: 2.85rem;
    }}

    .block-label {{
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--primary);
      margin-bottom: 1.1rem;
    }}

    .scenario-editorial-block p {{
      font-family: var(--font-serif);
      font-size: calc(var(--reader-size) * 1.05);
      line-height: 1.82;
      color: var(--text-main);
      margin-bottom: 1.25rem;
    }}

    .scenario-editorial-block p:last-child {{
      margin-bottom: 0;
    }}

    /* Source Citation */
    .citation-block {{
      background: var(--bg-base);
      border: 1px solid var(--border-crisp);
      padding: 1.1rem 1.45rem;
      border-radius: var(--radius-md);
      font-size: 0.92rem;
      color: var(--text-muted);
      margin-bottom: 2.85rem;
    }}

    .citation-block strong {{
      font-family: var(--font-mono);
      font-size: 0.8rem;
      text-transform: uppercase;
      color: var(--text-main);
      margin-right: 0.5rem;
    }}

    /* Commentary Essays */
    .commentary-wrap {{
      margin-bottom: 3.5rem;
    }}

    .section-headline {{
      font-family: var(--font-sans);
      font-size: 0.88rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-muted);
      margin-bottom: 1.85rem;
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .section-headline::after {{
      content: '';
      flex: 1;
      height: 1.5px;
      background: var(--border-crisp);
    }}

    .commentary-wrap p {{
      font-family: var(--font-serif);
      font-size: var(--reader-size);
      line-height: 1.92;
      color: var(--text-body);
      margin-bottom: 1.5rem;
    }}

    /* ==========================================================================
       SUPERIOR QUIZ SECTION (POLISHED 2x2 GRID, SLEEK BARS, FEEDBACK)
       ========================================================================== */
    .quiz-section-box {{
      background: #FAF9F6;
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-lg);
      padding: 2.75rem;
      margin: 3.5rem 0;
      box-shadow: var(--shadow-sm);
    }}

    .quiz-badge-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.9rem;
    }}

    .quiz-badge {{
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--primary);
    }}

    .quiz-instruction {{
      font-size: 0.82rem;
      color: var(--text-muted);
    }}

    .quiz-question-title {{
      font-family: var(--font-serif);
      font-size: 1.5rem;
      font-weight: 700;
      line-height: 1.35;
      color: var(--text-main);
      margin-bottom: 1.85rem;
    }}

    .quiz-options-list {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.15rem;
    }}

    .quiz-option-card {{
      background: #FFFFFF;
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 1.35rem 1.45rem;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      text-align: left;
      transition: all 0.18s cubic-bezier(0.16, 1, 0.3, 1);
      position: relative;
      min-height: 105px;
    }}

    .quiz-option-card:hover {{
      border-color: var(--text-main);
      transform: translateY(-2px);
      box-shadow: var(--shadow-md);
    }}

    .quiz-option-card.selected {{
      background: #FDF9F6;
      border-color: var(--primary);
      box-shadow: 0 0 0 1.5px var(--primary);
    }}

    .option-top-row {{
      display: flex;
      align-items: flex-start;
      gap: 0.9rem;
      margin-bottom: 0.65rem;
    }}

    .option-letter-badge {{
      width: 32px;
      height: 32px;
      border-radius: 6px;
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      font-family: var(--font-mono);
      font-size: 0.9rem;
      font-weight: 700;
      color: var(--text-main);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      transition: all 0.15s ease;
    }}

    .quiz-option-card.selected .option-letter-badge {{
      background: var(--primary);
      color: #FFFFFF;
      border-color: var(--primary);
    }}

    .option-text-content {{
      flex: 1;
      font-family: var(--font-sans);
      font-size: 0.96rem;
      font-weight: 600;
      color: var(--text-main);
      line-height: 1.48;
    }}

    /* Percentage & Progress Bar */
    .option-bar-wrap {{
      margin-top: 0.55rem;
      display: none;
    }}

    .quiz-option-card.selected .option-bar-wrap,
    .quiz-options-list.revealed .option-bar-wrap {{
      display: block;
    }}

    .option-bar-meta {{
      display: flex;
      justify-content: space-between;
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-weight: 700;
      color: var(--text-muted);
      margin-bottom: 0.35rem;
    }}

    .option-bar-track {{
      width: 100%;
      height: 4.5px;
      background: var(--border-subtle);
      border-radius: 2px;
      overflow: hidden;
    }}

    .option-bar-fill {{
      height: 100%;
      background: #7E808A;
      width: 0%;
      transition: width 0.5s ease;
    }}

    .quiz-option-card.selected .option-bar-fill {{
      background: var(--primary);
    }}

    /* Quiz Philosophical Analysis Feedback Box */
    .quiz-feedback-box {{
      margin-top: 1.85rem;
      padding: 1.6rem 1.85rem;
      background: #FFFFFF;
      border: 1.5px solid var(--border-crisp);
      border-left: 5px solid var(--primary);
      border-radius: var(--radius-md);
      box-shadow: var(--shadow-sm);
      display: none;
    }}

    .quiz-feedback-box.active {{
      display: block;
      animation: fadeIn 0.25s ease;
    }}

    @keyframes fadeIn {{
      from {{ opacity: 0; transform: translateY(4px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    .quiz-feedback-title {{
      font-family: var(--font-mono);
      font-size: 0.8rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--primary);
      margin-bottom: 0.45rem;
    }}

    .quiz-feedback-text {{
      font-size: 0.98rem;
      line-height: 1.68;
      color: var(--text-body);
      font-family: var(--font-sans);
    }}

    /* See Also / Connected Items */
    .see-also-box {{
      margin-top: 3.5rem;
      padding-top: 2rem;
      border-top: 1px solid var(--border-crisp);
    }}

    .related-links-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
      gap: 1rem;
      margin-top: 1.25rem;
    }}

    .related-link-card {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 1rem 1.25rem;
      text-decoration: none;
      color: var(--text-main);
      font-size: 0.92rem;
      font-weight: 600;
      transition: all 0.15s ease;
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }}

    .related-link-card:hover {{
      background: #FFFFFF;
      border-color: var(--primary);
      color: var(--primary);
      transform: translateY(-2px);
      box-shadow: var(--shadow-sm);
    }}

    /* Reader Bottom Footer Navigation */
    .reader-bottom-nav {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 4rem;
      padding-top: 2.5rem;
      border-top: 1.5px solid var(--border-crisp);
      gap: 1rem;
      flex-wrap: wrap;
    }}

    .nav-arrow-btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.6rem;
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      padding: 0.85rem 1.4rem;
      border-radius: var(--radius-md);
      font-family: var(--font-sans);
      font-size: 0.92rem;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
      text-decoration: none;
      transition: all 0.15s ease;
    }}

    .nav-arrow-btn:hover {{
      background: var(--text-main);
      color: #FFFFFF;
      border-color: var(--text-main);
    }}

    .nav-arrow-btn.disabled {{
      opacity: 0.35;
      pointer-events: none;
    }}

    /* ==========================================================================
       DYNAMIC ROULETTE / RANDOM EXPERIMENT PICKER OVERLAY MODAL
       ========================================================================== */
    .roulette-modal-overlay {{
      position: fixed;
      inset: 0;
      background: rgba(20, 21, 24, 0.6);
      backdrop-filter: blur(8px);
      z-index: 10000;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 1.5rem;
    }}

    .roulette-modal-overlay.active {{
      display: flex;
    }}

    .roulette-card {{
      background: #FFFFFF;
      border: 1.5px solid var(--border-crisp);
      border-radius: var(--radius-lg);
      max-width: 640px;
      width: 100%;
      padding: 2.5rem;
      box-shadow: var(--shadow-lg);
      text-align: center;
      position: relative;
    }}

    .roulette-top-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1.5rem;
    }}

    .roulette-header-badge {{
      font-family: var(--font-mono);
      font-size: 0.78rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      color: var(--primary);
    }}

    .roulette-close-btn {{
      background: transparent;
      border: none;
      font-size: 1.4rem;
      cursor: pointer;
      color: var(--text-muted);
      line-height: 1;
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
      transition: all 0.15s ease;
    }}

    .roulette-close-btn:hover {{
      color: var(--text-main);
      background: var(--bg-muted);
    }}

    /* Option: Skip already read articles checkbox */
    .roulette-filter-opt {{
      background: var(--bg-base);
      border: 1px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 0.75rem 1.15rem;
      margin-bottom: 1.75rem;
      display: inline-flex;
      align-items: center;
      gap: 0.65rem;
      font-size: 0.88rem;
      font-weight: 600;
      color: var(--text-main);
      cursor: pointer;
      user-select: none;
      transition: background 0.15s ease;
    }}

    .roulette-filter-opt:hover {{
      background: var(--bg-muted);
    }}

    .roulette-filter-opt input {{
      cursor: pointer;
      accent-color: var(--primary);
      width: 16px;
      height: 16px;
    }}

    /* Reel / Deceleration Display */
    .roulette-reel-box {{
      background: var(--bg-base);
      border: 2px solid var(--border-crisp);
      border-radius: var(--radius-md);
      padding: 2.25rem 1.75rem;
      min-height: 160px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      margin-bottom: 1.85rem;
      transition: all 0.2s ease;
    }}

    .roulette-reel-box.spinning {{
      border-color: var(--primary);
      background: #FDF9F6;
    }}

    .roulette-reel-box.settled {{
      border-color: var(--text-main);
      background: #FFFFFF;
      box-shadow: var(--shadow-md);
    }}

    .roulette-item-num {{
      font-family: var(--font-mono);
      font-size: 1rem;
      font-weight: 700;
      color: var(--primary);
      margin-bottom: 0.45rem;
    }}

    .roulette-item-title {{
      font-family: var(--font-serif);
      font-size: 1.85rem;
      font-weight: 700;
      color: var(--text-main);
      line-height: 1.25;
      max-width: 520px;
    }}

    .roulette-item-meta {{
      font-family: var(--font-mono);
      font-size: 0.82rem;
      color: var(--text-muted);
      margin-top: 0.65rem;
    }}

    .roulette-item-excerpt {{
      font-family: var(--font-serif);
      font-size: 1rem;
      color: var(--text-body);
      margin-top: 0.85rem;
      max-width: 500px;
      line-height: 1.55;
    }}

    /* Action Buttons Revealed After Settling */
    .roulette-actions-row {{
      display: flex;
      justify-content: center;
      gap: 1rem;
      flex-wrap: wrap;
      opacity: 0;
      pointer-events: none;
      transform: translateY(8px);
      transition: all 0.25s ease;
    }}

    .roulette-actions-row.revealed {{
      opacity: 1;
      pointer-events: auto;
      transform: translateY(0);
    }}

    /* Responsive adjustments */
    @media (max-width: 1080px) {{
      .reader-wide-layout {{
        grid-template-columns: 1fr;
        gap: 2.5rem;
        padding: 2.5rem 1.5rem 5rem;
      }}
      .reader-meta-sidebar {{
        position: static;
      }}
      .quiz-options-list {{
        grid-template-columns: 1fr;
      }}
    }}

    @media (max-width: 768px) {{
      .catalog-container {{
        padding: 1.5rem 1rem 3rem;
      }}
      .header-main {{
        grid-template-columns: 1fr;
      }}
      .experiments-grid {{
        grid-template-columns: 1fr;
      }}
      .reader-top-bar {{
        padding: 0.75rem 1rem;
      }}
      .reader-bottom-nav {{
        flex-direction: column;
        align-items: stretch;
      }}
      .nav-arrow-btn {{
        justify-content: center;
      }}
      .quiz-section-box {{
        padding: 1.5rem 1.25rem;
      }}
    }}
  </style>
</head>
<body>

  <!-- Hidden Embedded Datasets -->
  <script id="experiments-raw-data" type="application/json">
    {data_json_str}
  </script>
  <script id="categories-raw-data" type="application/json">
    {cat_config_str}
  </script>

  <!-- ==========================================================================
       CATALOG / ARCHIVE VIEW (MAIN PAGE)
       ========================================================================== -->
  <div class="catalog-container" id="catalog-view">
    <header class="site-header">
      <div class="header-top">
        <div class="brand-meta">
          <span class="brand-dot"></span>
          <span>Julian Baggini &bull; Edisi Bahasa Indonesia</span>
        </div>
        <div class="stats-group">
          <div class="stat-pill">
            <span>Koleksi:</span> <strong>100 Eksperimen</strong>
          </div>
          <div class="stat-pill">
            <span>Dibaca:</span> <strong id="progress-read-label">0 / 100 (0%)</strong>
          </div>
        </div>
      </div>

      <div class="header-main">
        <div class="title-group">
          <h1>Babi yang Ingin Dimakan <span>&bull;</span></h1>
          <p>100 Eksperimen Pikiran Filosofis yang Membedah Batas Nalar, Moralitas, Kesadaran, dan Hakikat Kenyataan.</p>
        </div>
        <div class="header-buttons">
          <button class="btn btn-accent" id="btn-random-pick">
            Eksperimen Acak
          </button>
          <a href="../thought_experiments_html/index.html" class="btn btn-secondary">
            English Edition
          </a>
        </div>
      </div>
    </header>

    <!-- Search & Filters -->
    <section class="filter-panel">
      <div class="search-row">
        <div class="search-box">
          <svg class="search-icon-svg" viewBox="0 0 24 24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="11" cy="11" r="8"></circle>
            <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
          </svg>
          <input type="text" id="search-input" class="search-input" placeholder="Cari judul, kata kunci filsafat, sumber teks (misal: Descartes, zombi, kereta, bejana)...">
          <span class="search-kbd">/</span>
        </div>
      </div>

      <!-- Categories Pills Bar -->
      <div class="category-pills" id="category-pills-bar">
        <!-- Dynamically injected categories -->
      </div>

      <!-- Sub Filter Controls -->
      <div class="sub-filter-bar">
        <div class="status-group">
          <button class="status-btn active" data-status="all">Semua (100)</button>
          <button class="status-btn" data-status="unread">Belum Dibaca</button>
          <button class="status-btn" data-status="read">Sudah Dibaca</button>
          <button class="status-btn" data-status="bookmarked">Tersimpan</button>
        </div>
        <div class="results-text" id="filter-results-text">Menampilkan 100 eksperimen</div>
      </div>
    </section>

    <!-- Grid Cards -->
    <main class="experiments-grid" id="experiments-grid-container">
      <!-- Dynamically populated cards -->
    </main>
  </div>

  <!-- ==========================================================================
       WIDE FULL-SCREEN IMMERSIVE READER VIEW
       ========================================================================== -->
  <div class="fullscreen-reader" id="fullscreen-reader">
    <!-- Sticky Top Navigation Bar -->
    <div class="reader-top-bar">
      <div class="reader-top-progress" id="reader-scroll-progress"></div>
      
      <div class="reader-left-actions">
        <button class="reader-back-btn" id="btn-back-to-catalog">
          &larr; Kembali ke Daftar
        </button>
        <span class="reader-position-badge" id="reader-position-badge">№ 001 / 100</span>
      </div>

      <div class="reader-right-tools">
        <!-- Text Size Controls -->
        <button class="tool-icon-btn" id="btn-font-down" title="Kecilkan Huruf">A-</button>
        <button class="tool-icon-btn" id="btn-font-up" title="Besarkan Huruf">A+</button>
        
        <!-- Upgraded Bookmark / Simpan Button -->
        <button class="btn-bookmark-action" id="btn-reader-bookmark" title="Simpan ke Daftar Bacaan">
          <svg viewBox="0 0 24 24"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>
          <span id="reader-bookmark-label">Simpan</span>
        </button>

        <!-- Navigation Steps -->
        <button class="nav-step-btn" id="btn-top-prev" title="Eksperimen Sebelumnya">&larr;</button>
        <button class="nav-step-btn" id="btn-top-next" title="Eksperimen Selanjutnya">&rarr;</button>
      </div>
    </div>

    <!-- Main Full Width Scroll Area -->
    <div class="reader-scroll-canvas" id="reader-scroll-canvas">
      <div class="reader-wide-layout">
        
        <!-- Left Meta Sidebar -->
        <aside class="reader-meta-sidebar">
          <div class="sidebar-header-badge">
            <span class="sidebar-num" id="sidebar-num-tag">№ 001</span>
            <span class="card-cat-tag" id="sidebar-cat-tag">Etika & Moralitas</span>
          </div>

          <h2 class="sidebar-title" id="sidebar-title-heading">Judul Eksperimen</h2>
          <div class="sidebar-en-title" id="sidebar-original-title">Original English Title</div>

          <div class="sidebar-info-card">
            <div class="sidebar-info-row">
              <span>Waktu Baca:</span>
              <strong id="sidebar-read-time">3 mnt</strong>
            </div>
            <div class="sidebar-info-row">
              <span>Jumlah Kata:</span>
              <strong id="sidebar-word-count">650 kata</strong>
            </div>
            <div class="sidebar-info-row">
              <span>Status Baca:</span>
              <strong id="sidebar-status-read">Belum Dibaca</strong>
            </div>
          </div>

          <div class="sidebar-nav-toc">
            <div class="toc-label">Daftar Isi Halaman</div>
            <a href="#section-scenario" class="toc-link" id="toc-link-scenario">&bull; Skenario Cerita</a>
            <a href="#section-commentary" class="toc-link" id="toc-link-commentary">&bull; Analisis Filosofis</a>
            <a href="#section-quiz" class="toc-link" id="toc-link-quiz">&bull; Kuis Pendirian (A B C D)</a>
            <a href="#section-related" class="toc-link" id="toc-link-related">&bull; Gagasan Terkait</a>
          </div>
        </aside>

        <!-- Right Main Editorial Column -->
        <main class="reader-main-column">
          
          <!-- Skenario Cerita Eksperimen -->
          <section class="scenario-editorial-block" id="section-scenario">
            <div class="block-label">Skenario Eksperimen Pikiran</div>
            <div id="article-scenario-content"></div>
          </section>

          <!-- Sumber Sitasi -->
          <div class="citation-block" id="article-citation-box">
            <div id="article-citation-content"></div>
          </div>

          <!-- Analisis Komentar Filosofis -->
          <section class="commentary-wrap" id="section-commentary">
            <div class="section-headline">Analisis & Refleksi Filosofis</div>
            <div id="article-commentary-content"></div>
          </section>

          <!-- Kuis & Dilema Refleksi Filosofis (Pilihan A, B, C, D) -->
          <section class="quiz-section-box" id="section-quiz">
            <div class="quiz-badge-row">
              <span class="quiz-badge">Uji Pendirian Filosofis</span>
              <span class="quiz-instruction">Pilih salah satu jawaban di bawah</span>
            </div>

            <div class="quiz-question-title" id="quiz-question-title">Pertanyaan dilema filosofis?</div>
            
            <div class="quiz-options-list" id="quiz-options-container">
              <!-- Dynamically populated options A, B, C, D -->
            </div>

            <div class="quiz-feedback-box" id="quiz-feedback-box">
              <div class="quiz-feedback-title">Implikasi Filosofis Pilihan Anda:</div>
              <p class="quiz-feedback-text" id="quiz-feedback-text"></p>
            </div>
          </section>

          <!-- Lihat Juga (Eksperimen Terkait) -->
          <section class="see-also-box" id="section-related">
            <div class="section-headline">Gagasan & Eksperimen Terkait</div>
            <div class="related-links-grid" id="article-related-grid"></div>
          </section>

          <!-- Reader Footer Nav -->
          <footer class="reader-bottom-nav">
            <button class="nav-arrow-btn" id="btn-bottom-prev">
              &larr; <span id="bottom-prev-title">Sebelumnya</span>
            </button>
            <button class="reader-back-btn" id="btn-bottom-back">
              Kembali ke Indeks
            </button>
            <button class="nav-arrow-btn" id="btn-bottom-next">
              <span id="bottom-next-title">Selanjutnya</span> &rarr;
            </button>
          </footer>

        </main>

      </div>
    </div>
  </div>

  <!-- ==========================================================================
       ANIMATED ROULETTE / RANDOM EXPERIMENT PICKER OVERLAY MODAL
       ========================================================================== -->
  <div class="roulette-modal-overlay" id="roulette-modal-overlay">
    <div class="roulette-card">
      <div class="roulette-top-row">
        <span class="roulette-header-badge">Pengacak Eksperimen Pikiran</span>
        <button class="roulette-close-btn" id="btn-close-roulette">&times;</button>
      </div>

      <!-- Checkbox: Skip already read articles -->
      <label class="roulette-filter-opt">
        <input type="checkbox" id="chk-skip-read" checked>
        <span>Lewati artikel yang sudah pernah dibaca</span>
      </label>

      <!-- Decelerating Reel Display -->
      <div class="roulette-reel-box" id="roulette-reel-box">
        <div class="roulette-item-num" id="roulette-num-label">№ ---</div>
        <div class="roulette-item-title" id="roulette-title-label">Mengacak eksperimen...</div>
        <div class="roulette-item-meta" id="roulette-meta-label"></div>
        <div class="roulette-item-excerpt" id="roulette-excerpt-label"></div>
      </div>

      <!-- Action Buttons Revealed After Settling -->
      <div class="roulette-actions-row" id="roulette-actions-row">
        <button class="btn btn-secondary" id="btn-spin-again">
          Acak Ulang
        </button>
        <button class="btn btn-accent" id="btn-open-selected-exp">
          Baca Artikel Ini &rarr;
        </button>
      </div>
    </div>
  </div>

  <!-- ==========================================================================
       CLIENT APPLICATION ENGINE
       ========================================================================== -->
  <script>
    (function() {{
      const rawData = JSON.parse(document.getElementById('experiments-raw-data').textContent);
      const catConfig = JSON.parse(document.getElementById('categories-raw-data').textContent);

      const state = {{
        experiments: rawData,
        categories: catConfig,
        activeCategory: 'all',
        activeStatus: 'all',
        searchQuery: '',
        currentExpNum: null,
        bookmarks: JSON.parse(localStorage.getItem('baggini_bookmarks') || '[]'),
        readList: JSON.parse(localStorage.getItem('baggini_read') || '[]'),
        quizAnswers: JSON.parse(localStorage.getItem('baggini_quiz_answers') || '{{}}'),
        fontSize: parseFloat(localStorage.getItem('baggini_font_size') || '1.22'),
        selectedRouletteExp: null,
        isSpinning: false
      }};

      // DOM Elements
      const catalogView = document.getElementById('catalog-view');
      const fullscreenReader = document.getElementById('fullscreen-reader');
      const gridContainer = document.getElementById('experiments-grid-container');
      const catPillsBar = document.getElementById('category-pills-bar');
      const searchInput = document.getElementById('search-input');
      const filterResultsText = document.getElementById('filter-results-text');
      const progressReadLabel = document.getElementById('progress-read-label');
      const readerScrollCanvas = document.getElementById('reader-scroll-canvas');
      const readerProgressBar = document.getElementById('reader-scroll-progress');

      // Roulette DOM Elements
      const rouletteOverlay = document.getElementById('roulette-modal-overlay');
      const chkSkipRead = document.getElementById('chk-skip-read');
      const reelBox = document.getElementById('roulette-reel-box');
      const reelNum = document.getElementById('roulette-num-label');
      const reelTitle = document.getElementById('roulette-title-label');
      const reelMeta = document.getElementById('roulette-meta-label');
      const reelExcerpt = document.getElementById('roulette-excerpt-label');
      const rouletteActionsRow = document.getElementById('roulette-actions-row');

      // 1. Initialize Category Filter Pills
      function initCategoryPills() {{
        catPillsBar.innerHTML = '';

        const allBtn = document.createElement('button');
        allBtn.className = `cat-btn ${{state.activeCategory === 'all' ? 'active' : ''}}`;
        allBtn.dataset.cat = 'all';
        allBtn.innerHTML = `<span>Semua Ranah</span> <span class="count-badge">${{state.experiments.length}}</span>`;
        allBtn.addEventListener('click', () => setCategory('all'));
        catPillsBar.appendChild(allBtn);

        for (const [catName, conf] of Object.entries(state.categories)) {{
          const count = state.experiments.filter(e => e.category === catName).length;
          const btn = document.createElement('button');
          btn.className = `cat-btn ${{state.activeCategory === catName ? 'active' : ''}}`;
          btn.dataset.cat = catName;
          btn.innerHTML = `
            <span class="cat-indicator-dot" style="background:${{conf.color}}"></span>
            <span>${{catName}}</span>
            <span class="count-badge">${{count}}</span>
          `;
          btn.addEventListener('click', () => setCategory(catName));
          catPillsBar.appendChild(btn);
        }}
      }}

      // 2. Render Cards Grid
      function renderGrid() {{
        const filtered = getFilteredExperiments();
        filterResultsText.textContent = `Menampilkan ${{filtered.length}} dari ${{state.experiments.length}} eksperimen`;

        gridContainer.innerHTML = '';

        if (filtered.length === 0) {{
          gridContainer.innerHTML = `
            <div style="grid-column: 1 / -1; text-align:center; padding: 4rem 1rem; background: var(--bg-surface); border: 1.5px dashed var(--border-crisp); border-radius: var(--radius-lg);">
              <h3 style="font-family: var(--font-serif); font-size: 1.4rem; color: var(--text-main); margin-bottom: 0.5rem;">Tidak ada eksperimen yang cocok</h3>
              <p style="color: var(--text-muted); font-size: 0.95rem;">Coba ganti kata kunci pencarian atau pilih kategori lain.</p>
            </div>
          `;
          return;
        }}

        filtered.forEach(exp => {{
          const isBookmarked = state.bookmarks.includes(exp.num);
          const isRead = state.readList.includes(exp.num);
          const catInfo = exp.category_info;

          const card = document.createElement('div');
          card.className = 'card-item';
          card.dataset.num = exp.num;

          card.innerHTML = `
            <div class="card-header-row">
              <span class="card-num">№ ${{exp.id}}</span>
              <span class="card-cat-tag" style="background:${{catInfo.bg_light}}; color:${{catInfo.color}}; border:1px solid ${{catInfo.border}};">
                ${{exp.category}}
              </span>
            </div>

            <h3 class="card-title">${{exp.title}}</h3>
            <p class="card-excerpt">"${{exp.excerpt}}"</p>

            <div class="card-footer">
              <div>
                <span>${{exp.reading_time}}</span>
                ${{isRead ? '<span class="card-read-tag">&bull; Sudah Dibaca</span>' : ''}}
              </div>
              <button class="card-btn-action">
                Baca Lengkap &rarr;
              </button>
            </div>
          `;

          card.addEventListener('click', () => {{
            openReader(exp.num);
          }});

          gridContainer.appendChild(card);
        }});

        updateProgressStats();
      }}

      // 3. Filter Logic
      function getFilteredExperiments() {{
        let list = state.experiments;

        if (state.activeCategory !== 'all') {{
          list = list.filter(e => e.category === state.activeCategory);
        }}

        if (state.activeStatus === 'read') {{
          list = list.filter(e => state.readList.includes(e.num));
        }} else if (state.activeStatus === 'unread') {{
          list = list.filter(e => !state.readList.includes(e.num));
        }} else if (state.activeStatus === 'bookmarked') {{
          list = list.filter(e => state.bookmarks.includes(e.num));
        }}

        if (state.searchQuery.trim()) {{
          const q = state.searchQuery.toLowerCase().trim();
          list = list.filter(e => {{
            const inTitle = e.title.toLowerCase().includes(q);
            const inEnTitle = e.en_title.toLowerCase().includes(q);
            const inId = e.id.includes(q);
            const inSource = e.source.toLowerCase().includes(q);
            const inScenario = e.scenario_paras.some(p => p.toLowerCase().includes(q));
            const inComm = e.commentary_paras.some(p => p.toLowerCase().includes(q));
            return inTitle || inEnTitle || inId || inSource || inScenario || inComm;
          }});
        }}

        return list;
      }}

      function setCategory(catName) {{
        state.activeCategory = catName;
        document.querySelectorAll('.cat-btn').forEach(b => {{
          b.classList.toggle('active', b.dataset.cat === catName);
        }});
        renderGrid();
      }}

      function setStatus(status) {{
        state.activeStatus = status;
        document.querySelectorAll('.status-btn').forEach(b => {{
          b.classList.toggle('active', b.dataset.status === status);
        }});
        renderGrid();
      }}

      function updateProgressStats() {{
        const count = state.readList.length;
        const total = state.experiments.length;
        const pct = Math.round((count / total) * 100);
        progressReadLabel.textContent = `${{count}} / ${{total}} (${{pct}}%)`;
      }}

      function toggleBookmark(num) {{
        const idx = state.bookmarks.indexOf(num);
        if (idx > -1) {{
          state.bookmarks.splice(idx, 1);
        }} else {{
          state.bookmarks.push(num);
        }}
        localStorage.setItem('baggini_bookmarks', JSON.stringify(state.bookmarks));
        renderGrid();
        updateReaderToolbar(num);
      }}

      // 4. Full Screen Reader Engine
      function openReader(num) {{
        const exp = state.experiments.find(e => e.num === num);
        if (!exp) return;

        state.currentExpNum = num;
        window.location.hash = exp.id;

        // Auto mark as read
        if (!state.readList.includes(num)) {{
          state.readList.push(num);
          localStorage.setItem('baggini_read', JSON.stringify(state.readList));
          updateProgressStats();
        }}

        // Position Badge
        document.getElementById('reader-position-badge').textContent = `№ ${{exp.id}} / ${{state.experiments.length}}`;

        // Sidebar Metadata
        document.getElementById('sidebar-num-tag').textContent = `№ ${{exp.id}}`;
        const catTag = document.getElementById('sidebar-cat-tag');
        catTag.textContent = exp.category;
        catTag.style.background = exp.category_info.bg_light;
        catTag.style.color = exp.category_info.color;
        catTag.style.border = `1px solid ${{exp.category_info.border}}`;

        // Titles
        document.getElementById('sidebar-title-heading').textContent = exp.title;
        document.getElementById('sidebar-original-title').textContent = `Judul Asli: "${{exp.en_title}}" &bull; Julian Baggini`;

        // Sidebar stats
        document.getElementById('sidebar-read-time').textContent = exp.reading_time;
        document.getElementById('sidebar-word-count').textContent = `${{exp.word_count}} kata`;
        document.getElementById('sidebar-status-read').textContent = state.readList.includes(num) ? 'Sudah Dibaca' : 'Belum Dibaca';

        // Scenario
        const scenarioContainer = document.getElementById('article-scenario-content');
        scenarioContainer.innerHTML = exp.scenario_paras.map(p => `<p>${{p}}</p>`).join('');

        // Citation Box
        const citationBox = document.getElementById('article-citation-box');
        const citationContent = document.getElementById('article-citation-content');
        if (exp.source) {{
          citationBox.style.display = 'block';
          citationContent.innerHTML = `<strong>Sumber Teks:</strong> ${{exp.source.replace(/^\\*+|\\*+$/g, '')}}`;
        }} else {{
          citationBox.style.display = 'none';
        }}

        // Commentary
        const commContainer = document.getElementById('article-commentary-content');
        commContainer.innerHTML = exp.commentary_paras.map(p => `<p>${{p}}</p>`).join('');

        // Render Upgraded 4-Option Quiz (A, B, C, D in 2x2 Grid)
        renderReaderQuiz(exp);

        // Related Links (Lihat Juga)
        const relatedGrid = document.getElementById('article-related-grid');
        relatedGrid.innerHTML = '';
        if (exp.see_also && exp.see_also.length > 0) {{
          exp.see_also.forEach(sa => {{
            const link = document.createElement('a');
            link.className = 'related-link-card';
            link.href = `#${{sa.id}}`;
            link.innerHTML = `<span>№ ${{sa.id}}</span> <span>${{sa.title}}</span>`;
            link.onclick = (e) => {{
              e.preventDefault();
              openReader(sa.num);
            }};
            relatedGrid.appendChild(link);
          }});
        }} else {{
          relatedGrid.innerHTML = '<span style="color:var(--text-muted);font-size:0.85rem;">Tidak ada rujukan silang langsung.</span>';
        }}

        // Prev & Next navigation bindings
        const prevExp = state.experiments.find(e => e.num === num - 1);
        const nextExp = state.experiments.find(e => e.num === num + 1);

        const topPrev = document.getElementById('btn-top-prev');
        const topNext = document.getElementById('btn-top-next');
        const botPrev = document.getElementById('btn-bottom-prev');
        const botNext = document.getElementById('btn-bottom-next');

        if (prevExp) {{
          topPrev.classList.remove('disabled');
          botPrev.classList.remove('disabled');
          document.getElementById('bottom-prev-title').textContent = `${{prevExp.id}}. ${{prevExp.title}}`;
          topPrev.onclick = botPrev.onclick = () => openReader(prevExp.num);
        }} else {{
          topPrev.classList.add('disabled');
          botPrev.classList.add('disabled');
          document.getElementById('bottom-prev-title').textContent = 'Awal Buku';
        }}

        if (nextExp) {{
          topNext.classList.remove('disabled');
          botNext.classList.remove('disabled');
          document.getElementById('bottom-next-title').textContent = `${{nextExp.id}}. ${{nextExp.title}}`;
          topNext.onclick = botNext.onclick = () => openReader(nextExp.num);
        }} else {{
          topNext.classList.add('disabled');
          botNext.classList.add('disabled');
          document.getElementById('bottom-next-title').textContent = 'Akhir Buku';
        }}

        // Setup smooth TOC jumping
        setupTocScroll();

        updateReaderToolbar(num);

        // Reset scroll position & progress
        readerScrollCanvas.scrollTop = 0;
        readerProgressBar.style.width = '0%';

        // Display Fullscreen View
        fullscreenReader.classList.add('active');
        document.body.style.overflow = 'hidden';
      }}

      function setupTocScroll() {{
        const links = [
          {{ id: 'toc-link-scenario', target: 'section-scenario' }},
          {{ id: 'toc-link-commentary', target: 'section-commentary' }},
          {{ id: 'toc-link-quiz', target: 'section-quiz' }},
          {{ id: 'toc-link-related', target: 'section-related' }}
        ];

        links.forEach(l => {{
          const el = document.getElementById(l.id);
          if (el) {{
            el.onclick = (e) => {{
              e.preventDefault();
              const targetEl = document.getElementById(l.target);
              if (targetEl) {{
                targetEl.scrollIntoView({{ behavior: 'smooth' }});
              }}
            }};
          }}
        }});
      }}

      function closeReader() {{
        fullscreenReader.classList.remove('active');
        document.body.style.overflow = '';
        state.currentExpNum = null;
        history.replaceState(null, null, ' ');
        renderGrid();
      }}

      function updateReaderToolbar(num) {{
        const isBm = state.bookmarks.includes(num);
        const bmBtn = document.getElementById('btn-reader-bookmark');
        const bmLabel = document.getElementById('reader-bookmark-label');
        bmBtn.classList.toggle('active', isBm);
        bmLabel.textContent = isBm ? 'Tersimpan' : 'Simpan';
      }}

      // 5. Render Upgraded 4-Option Quiz (A, B, C, D in 2x2 Grid with Progress Bars)
      function renderReaderQuiz(exp) {{
        const quizData = exp.quiz;
        const qTitle = document.getElementById('quiz-question-title');
        const optionsList = document.getElementById('quiz-options-container');
        const feedbackBox = document.getElementById('quiz-feedback-box');
        const feedbackText = document.getElementById('quiz-feedback-text');

        qTitle.textContent = quizData.question;
        optionsList.innerHTML = '';
        feedbackBox.classList.remove('active');

        const savedAnswer = state.quizAnswers[exp.num];
        const percentages = {{ 'A': 41, 'B': 28, 'C': 19, 'D': 12 }};

        const keys = ['A', 'B', 'C', 'D'];
        keys.forEach(key => {{
          if (!quizData.options[key]) return;

          const optCard = document.createElement('div');
          optCard.className = `quiz-option-card ${{savedAnswer === key ? 'selected' : ''}}`;
          optCard.dataset.opt = key;

          optCard.innerHTML = `
            <div class="option-top-row">
              <div class="option-letter-badge">${{key}}</div>
              <div class="option-text-content">${{quizData.options[key]}}</div>
            </div>
            <div class="option-bar-wrap">
              <div class="option-bar-meta">
                <span>Refleksi Pembaca</span>
                <span>${{percentages[key]}}%</span>
              </div>
              <div class="option-bar-track">
                <div class="option-bar-fill" style="width: ${{percentages[key]}}%;"></div>
              </div>
            </div>
          `;

          optCard.addEventListener('click', () => {{
            selectQuizOption(exp.num, key, quizData);
          }});

          optionsList.appendChild(optCard);
        }});

        if (savedAnswer && quizData.analysis && quizData.analysis[savedAnswer]) {{
          feedbackBox.classList.add('active');
          feedbackText.textContent = quizData.analysis[savedAnswer];
          optionsList.classList.add('revealed');
        }} else {{
          optionsList.classList.remove('revealed');
        }}
      }}

      function selectQuizOption(expNum, selectedKey, quizData) {{
        state.quizAnswers[expNum] = selectedKey;
        localStorage.setItem('baggini_quiz_answers', JSON.stringify(state.quizAnswers));

        const optionsList = document.getElementById('quiz-options-container');
        const feedbackBox = document.getElementById('quiz-feedback-box');
        const feedbackText = document.getElementById('quiz-feedback-text');

        document.querySelectorAll('.quiz-option-card').forEach(card => {{
          card.classList.toggle('selected', card.dataset.opt === selectedKey);
        }});

        optionsList.classList.add('revealed');

        if (quizData.analysis && quizData.analysis[selectedKey]) {{
          feedbackBox.classList.add('active');
          feedbackText.textContent = quizData.analysis[selectedKey];
        }}
      }}

      // 6. Decelerating Random Picker (Roulette Reel)
      function startRouletteSpin() {{
        if (state.isSpinning) return;
        state.isSpinning = true;

        rouletteOverlay.classList.add('active');
        rouletteActionsRow.classList.remove('revealed');
        reelBox.classList.remove('settled');
        reelBox.classList.add('spinning');
        
        reelMeta.textContent = '';
        reelExcerpt.textContent = '';

        const skipRead = chkSkipRead.checked;
        let pool = state.experiments;
        if (skipRead) {{
          const unread = pool.filter(e => !state.readList.includes(e.num));
          if (unread.length > 0) {{
            pool = unread;
          }}
        }}

        // Animation steps (increasing delays for realistic deceleration)
        const delays = [35, 35, 40, 45, 55, 70, 90, 115, 145, 185, 235, 300, 390, 500];
        let step = 0;
        let currentChoice = null;

        function tick() {{
          currentChoice = pool[Math.floor(Math.random() * pool.length)];
          reelNum.textContent = `№ ${{currentChoice.id}}`;
          reelTitle.textContent = currentChoice.title;

          if (step < delays.length) {{
            const currentDelay = delays[step];
            step++;
            setTimeout(tick, currentDelay);
          }} else {{
            // Settle on final pick
            state.selectedRouletteExp = currentChoice;
            state.isSpinning = false;
            
            reelBox.classList.remove('spinning');
            reelBox.classList.add('settled');

            reelNum.textContent = `№ ${{currentChoice.id}} &bull; ${{currentChoice.category.toUpperCase()}}`;
            reelTitle.textContent = currentChoice.title;
            reelMeta.textContent = `Estimasi Waktu: ${{currentChoice.reading_time}} &bull; ${{currentChoice.word_count}} kata`;
            reelExcerpt.textContent = `"${{currentChoice.excerpt}}"`;

            rouletteActionsRow.classList.add('revealed');
          }}
        }}

        tick();
      }}

      function closeRoulette() {{
        rouletteOverlay.classList.remove('active');
        state.isSpinning = false;
      }}

      // 7. Event Handlers Setup
      function setupEvents() {{
        searchInput.addEventListener('input', (e) => {{
          state.searchQuery = e.target.value;
          renderGrid();
        }});

        document.querySelectorAll('.status-btn').forEach(btn => {{
          btn.addEventListener('click', () => setStatus(btn.dataset.status));
        }});

        document.getElementById('btn-back-to-catalog').addEventListener('click', closeReader);
        document.getElementById('btn-bottom-back').addEventListener('click', closeReader);

        document.getElementById('btn-reader-bookmark').addEventListener('click', () => {{
          if (state.currentExpNum) toggleBookmark(state.currentExpNum);
        }});

        // Text Size Adjusters
        document.getElementById('btn-font-up').addEventListener('click', () => {{
          state.fontSize = Math.min(1.5, state.fontSize + 0.05);
          document.documentElement.style.setProperty('--reader-size', `${{state.fontSize}}rem`);
          localStorage.setItem('baggini_font_size', state.fontSize);
        }});

        document.getElementById('btn-font-down').addEventListener('click', () => {{
          state.fontSize = Math.max(1.0, state.fontSize - 0.05);
          document.documentElement.style.setProperty('--reader-size', `${{state.fontSize}}rem`);
          localStorage.setItem('baggini_font_size', state.fontSize);
        }});

        // Random Pick Buttons
        document.getElementById('btn-random-pick').addEventListener('click', startRouletteSpin);
        document.getElementById('btn-close-roulette').addEventListener('click', closeRoulette);
        document.getElementById('btn-spin-again').addEventListener('click', startRouletteSpin);
        
        document.getElementById('btn-open-selected-exp').addEventListener('click', () => {{
          if (state.selectedRouletteExp) {{
            closeRoulette();
            openReader(state.selectedRouletteExp.num);
          }}
        }});

        rouletteOverlay.addEventListener('click', (e) => {{
          if (e.target === rouletteOverlay && !state.isSpinning) {{
            closeRoulette();
          }}
        }});

        // Reader Scroll Progress
        readerScrollCanvas.addEventListener('scroll', () => {{
          const st = readerScrollCanvas.scrollTop;
          const sh = readerScrollCanvas.scrollHeight - readerScrollCanvas.clientHeight;
          const pct = sh > 0 ? (st / sh) * 100 : 0;
          readerProgressBar.style.width = `${{pct}}%`;
        }});

        // Keyboard Shortcuts
        window.addEventListener('keydown', (e) => {{
          if (e.key === '/' && document.activeElement !== searchInput && !fullscreenReader.classList.contains('active') && !rouletteOverlay.classList.contains('active')) {{
            e.preventDefault();
            searchInput.focus();
            return;
          }}

          if (rouletteOverlay.classList.contains('active')) {{
            if (e.key === 'Escape' && !state.isSpinning) {{
              closeRoulette();
            }}
            return;
          }}

          if (fullscreenReader.classList.contains('active')) {{
            if (e.key === 'Escape') {{
              closeReader();
            }} else if (e.key === 'ArrowLeft') {{
              const prev = state.experiments.find(x => x.num === state.currentExpNum - 1);
              if (prev) openReader(prev.num);
            }} else if (e.key === 'ArrowRight') {{
              const next = state.experiments.find(x => x.num === state.currentExpNum + 1);
              if (next) openReader(next.num);
            }} else if (e.key === 'b' || e.key === 'B') {{
              if (state.currentExpNum) toggleBookmark(state.currentExpNum);
            }}
          }}
        }});

        window.addEventListener('hashchange', checkUrlHash);
      }}

      function checkUrlHash() {{
        const hash = window.location.hash.replace('#', '').trim();
        if (hash) {{
          const found = state.experiments.find(e => e.id === hash || e.num === parseInt(hash));
          if (found) openReader(found.num);
        }}
      }}

      // Init App
      document.documentElement.style.setProperty('--reader-size', `${{state.fontSize}}rem`);
      initCategoryPills();
      renderGrid();
      setupEvents();
      checkUrlHash();

    }})();
  </script>
</body>
</html>
"""

    with open('thought_experiments_id_html/index.html', 'w', encoding='utf-8') as f:
        f.write(app_html)
    print("Generated thought_experiments_id_html/index.html successfully.")

    # ----------------------------------------------------
    # Generate 100 Standalone HTML pages with Superior 2-Column Layout
    # ----------------------------------------------------
    for exp in experiments:
        prev_exp = next((e for e in experiments if e['num'] == exp['num'] - 1), None)
        next_exp = next((e for e in experiments if e['num'] == exp['num'] + 1), None)
        cat_info = exp['category_info']
        
        prev_link_html = f'<a href="{prev_exp["slug"]}.html" class="nav-arrow-btn">&larr; {prev_exp["id"]}. {prev_exp["title"]}</a>' if prev_exp else '<span class="nav-arrow-btn disabled">&larr; Awal Buku</span>'
        next_link_html = f'<a href="{next_exp["slug"]}.html" class="nav-arrow-btn">{next_exp["id"]}. {next_exp["title"]} &rarr;</a>' if next_exp else '<a href="index.html" class="nav-arrow-btn">Daftar Isi &rarr;</a>'
        
        scenario_html = ''.join(f'<p>{p}</p>' for p in exp['scenario_paras'])
        commentary_html = ''.join(f'<p>{p}</p>' for p in exp['commentary_paras'])
        source_html = f'<div class="citation-block"><strong>Sumber Teks:</strong> {exp["source"].replace("*", "")}</div>' if exp['source'] else ''
        
        quiz_data = exp['quiz']
        quiz_options_html = ''.join(
            f'''<div class="quiz-option-card">
              <div class="option-top-row">
                <div class="option-letter-badge">{k}</div>
                <div class="option-text-content">{quiz_data["options"][k]}</div>
              </div>
            </div>''' for k in ['A', 'B', 'C', 'D'] if k in quiz_data['options']
        )
        
        connected_cards = ''.join(
            f'<a href="{sa["slug"]}.html" class="related-link-card"><span>№ {sa["id"]}</span> <span>{sa["title"]}</span></a>'
            for sa in exp['see_also']
        ) if exp['see_also'] else '<span style="color:#7E808A;font-size:0.85rem;">Tidak ada rujukan silang langsung.</span>'

        standalone_page = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{exp['id']}. {exp['title']} — Babi yang Ingin Dimakan</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg-base: #FAF9F6;
      --bg-surface: #FFFFFF;
      --bg-accent-soft: #FAF6F0;
      --bg-accent-border: #E8E1D5;
      --text-main: #141518;
      --text-body: #2B2D33;
      --text-muted: #62656F;
      --border-crisp: #E6E2D8;
      --primary: #A83220;
      --font-serif: 'Newsreader', Georgia, serif;
      --font-sans: 'Plus Jakarta Sans', sans-serif;
      --font-mono: 'Space Mono', monospace;
    }}
    body {{
      background: #FFFFFF;
      color: var(--text-main);
      font-family: var(--font-sans);
      margin: 0;
      padding: 0;
      line-height: 1.7;
    }}
    .top-nav-bar {{
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(12px);
      border-bottom: 1.5px solid var(--border-crisp);
      padding: 1rem 3.5rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .portal-link {{
      color: var(--text-main);
      text-decoration: none;
      font-weight: 700;
      font-size: 0.9rem;
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      padding: 0.55rem 1.15rem;
      border-radius: 8px;
      transition: all 0.15s ease;
    }}
    .portal-link:hover {{
      background: var(--text-main);
      color: #FFF;
    }}
    .cat-badge {{
      font-size: 0.75rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 0.28rem 0.7rem;
      border-radius: 999px;
      background: {cat_info['bg_light']};
      color: {cat_info['color']};
      border: 1px solid {cat_info['border']};
    }}
    .article-wrap {{
      max-width: 1440px;
      margin: 0 auto;
      padding: 3.5rem 3.5rem 6.5rem;
      display: grid;
      grid-template-columns: 370px 1fr;
      gap: 4.5rem;
      align-items: flex-start;
    }}
    .sidebar-meta {{
      position: sticky;
      top: 2rem;
    }}
    .main-text-column {{
      max-width: 920px;
    }}
    h1 {{
      font-family: var(--font-serif);
      font-size: 2.35rem;
      font-weight: 700;
      line-height: 1.18;
      margin-bottom: 0.45rem;
    }}
    .en-title {{
      font-family: var(--font-mono);
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-bottom: 2rem;
      line-height: 1.4;
    }}
    .scenario-block {{
      background: var(--bg-accent-soft);
      border: 1.5px solid var(--bg-accent-border);
      border-left: 5px solid var(--primary);
      border-radius: 8px;
      padding: 2.25rem 2.65rem;
      margin-bottom: 2.65rem;
    }}
    .scenario-block p {{
      font-family: var(--font-serif);
      font-size: 1.24rem;
      color: var(--text-main);
      line-height: 1.82;
      margin-bottom: 1.15rem;
    }}
    .scenario-block p:last-child {{ margin-bottom: 0; }}
    .citation-block {{
      background: var(--bg-base);
      border: 1px solid var(--border-crisp);
      padding: 1rem 1.45rem;
      border-radius: 8px;
      font-size: 0.92rem;
      color: var(--text-muted);
      margin-bottom: 2.85rem;
    }}
    .commentary-wrap p {{
      font-family: var(--font-serif);
      font-size: 1.22rem;
      line-height: 1.92;
      color: var(--text-body);
      margin-bottom: 1.5rem;
    }}
    .quiz-box {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: 12px;
      padding: 2.5rem;
      margin: 3.5rem 0;
    }}
    .quiz-question {{
      font-family: var(--font-serif);
      font-size: 1.45rem;
      font-weight: 700;
      margin-bottom: 1.65rem;
    }}
    .quiz-options-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 1.1rem;
    }}
    .quiz-option-card {{
      background: #FFFFFF;
      border: 1.5px solid var(--border-crisp);
      border-radius: 8px;
      padding: 1.15rem 1.35rem;
      display: flex;
      gap: 0.85rem;
      align-items: flex-start;
    }}
    .option-letter-badge {{
      width: 30px;
      height: 30px;
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: 5px;
      font-family: var(--font-mono);
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .related-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
      gap: 1rem;
      margin-top: 1.15rem;
    }}
    .related-link-card {{
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      border-radius: 8px;
      padding: 0.95rem 1.2rem;
      text-decoration: none;
      color: var(--text-main);
      font-size: 0.92rem;
      font-weight: 600;
      display: flex;
      gap: 0.65rem;
    }}
    .nav-arrow-btn {{
      display: inline-flex;
      align-items: center;
      gap: 0.55rem;
      background: var(--bg-base);
      border: 1.5px solid var(--border-crisp);
      padding: 0.8rem 1.35rem;
      border-radius: 8px;
      font-size: 0.92rem;
      font-weight: 600;
      color: var(--text-main);
      text-decoration: none;
      transition: all 0.15s ease;
    }}
    .nav-arrow-btn:hover {{
      background: var(--text-main);
      color: #FFF;
    }}
    .nav-footer {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 4rem;
      padding-top: 2rem;
      border-top: 1.5px solid var(--border-crisp);
    }}
    @media(max-width:1080px) {{
      .article-wrap {{ grid-template-columns: 1fr; padding: 2.5rem 1.5rem; }}
      .sidebar-meta {{ position: static; }}
      .quiz-options-grid {{ grid-template-columns: 1fr; }}
      .top-nav-bar {{ padding: 1rem 1.5rem; }}
    }}
  </style>
</head>
<body>
  <div class="top-nav-bar">
    <a href="index.html#{exp['id']}" class="portal-link">&larr; Kembali ke Portal Interaktif</a>
    <span class="cat-badge">{exp['category']}</span>
  </div>

  <div class="article-wrap">
    <aside class="sidebar-meta">
      <div style="font-family:var(--font-mono);font-size:1.1rem;font-weight:700;color:var(--text-muted);margin-bottom:0.5rem;">№ {exp['id']}</div>
      <h1>{exp['title']}</h1>
      <div class="en-title">Judul Asli: "{exp['en_title']}" &bull; Julian Baggini</div>

      <div style="background:var(--bg-base);border:1px solid var(--border-crisp);padding:1.35rem;border-radius:8px;font-size:0.88rem;display:flex;flex-direction:column;gap:0.65rem;">
        <div style="display:flex;justify-content:space-between;color:var(--text-muted);">
          <span>Waktu Baca:</span> <strong>{exp['reading_time']}</strong>
        </div>
        <div style="display:flex;justify-content:space-between;color:var(--text-muted);">
          <span>Jumlah Kata:</span> <strong>{exp['word_count']} kata</strong>
        </div>
      </div>
    </aside>

    <main class="main-text-column">
      <div class="scenario-block">
        <div style="font-family:var(--font-mono);font-size:0.78rem;font-weight:700;color:var(--primary);text-transform:uppercase;margin-bottom:0.95rem;">Skenario Eksperimen Pikiran</div>
        {scenario_html}
      </div>

      {source_html}

      <div class="commentary-wrap">
        <div style="font-family:var(--font-sans);font-size:0.88rem;font-weight:700;text-transform:uppercase;color:var(--text-muted);margin-bottom:1.5rem;border-bottom:1.5px solid var(--border-crisp);padding-bottom:0.5rem;">Analisis & Refleksi Filosofis</div>
        {commentary_html}
      </div>

      <div class="quiz-box">
        <div style="font-family:var(--font-mono);font-size:0.75rem;font-weight:700;text-transform:uppercase;color:var(--text-muted);margin-bottom:0.75rem;">Uji Pendirian Filosofis Anda</div>
        <div class="quiz-question">{quiz_data['question']}</div>
        <div class="quiz-options-grid">{quiz_options_html}</div>
      </div>

      <div style="margin-top:3.5rem;padding-top:2rem;border-top:1.5px solid var(--border-crisp);">
        <div style="font-family:var(--font-sans);font-size:0.88rem;font-weight:700;text-transform:uppercase;color:var(--text-muted);margin-bottom:1rem;">Gagasan Terkait</div>
        <div class="related-grid">{connected_cards}</div>
      </div>

      <div class="nav-footer">
        {prev_link_html}
        <a href="index.html" class="nav-arrow-btn">Daftar Isi Lengkap</a>
        {next_link_html}
      </div>
    </main>
  </div>
</body>
</html>
"""
        with open(f"thought_experiments_id_html/{exp['slug']}.html", 'w', encoding='utf-8') as f:
            f.write(standalone_page)

    print(f"Generated 100 standalone HTML pages in thought_experiments_id_html/")
    
    # ----------------------------------------------------
    # Update Root index.html
    # ----------------------------------------------------
    root_index = """<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Babi yang Ingin Dimakan — 100 Eksperimen Pikiran Julian Baggini</title>
  <meta http-equiv="refresh" content="0; url=thought_experiments_id_html/index.html">
  <script>
    window.location.href = "thought_experiments_id_html/index.html";
  </script>
  <style>
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: #FAF9F6;
      color: #141518;
      display: flex;
      align-items: center;
      justify-content: center;
      height: 100vh;
      margin: 0;
      text-align: center;
    }
    .card {
      background: #FFFFFF;
      padding: 2.75rem 3.25rem;
      border-radius: 14px;
      border: 1.5px solid #E6E2D8;
      box-shadow: 0 8px 24px rgba(0,0,0,0.06);
      max-width: 480px;
    }
    h2 { font-size: 1.6rem; margin-bottom: 0.5rem; font-family: 'Newsreader', Georgia, serif; }
    p { color: #62656F; margin-bottom: 1.75rem; line-height: 1.5; }
    a {
      display: inline-block;
      background: #A83220;
      color: #FFF;
      text-decoration: none;
      padding: 0.8rem 1.6rem;
      border-radius: 8px;
      font-weight: 600;
      transition: background 0.15s ease;
    }
    a:hover {
      background: #8D2717;
    }
  </style>
</head>
<body>
  <div class="card">
    <h2>Babi yang Ingin Dimakan</h2>
    <p>Membuka portal interaktif 100 eksperimen pikiran...</p>
    <a href="thought_experiments_id_html/index.html">Buka Sekarang &rarr;</a>
  </div>
</body>
</html>
"""
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(root_index)
    print("Updated root index.html successfully.")

if __name__ == '__main__':
    generate_interactive_site()
