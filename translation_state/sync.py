import os, json, re, glob, datetime

def sync():
    manifest_path = 'translation_state/manifest.json'
    log_path = 'translation_state/progress_log.md'
    
    if not os.path.exists(manifest_path):
        print('Manifest not found!')
        return
        
    with open(manifest_path, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
        
    items = manifest['items']
    completed_count = 0
    
    for it in items:
        tgt = it['target_file']
        if os.path.exists(tgt) and os.path.getsize(tgt) > 200:
            it['status'] = 'completed'
            completed_count += 1
            if not it.get('updated_at'):
                it['updated_at'] = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            try:
                with open(tgt, 'r', encoding='utf-8') as tf:
                    first_line = tf.readline().strip()
                    m = re.match(r'#\s*\d+\.\s*(.+)', first_line)
                    if m:
                        it['id_title'] = m.group(1).strip()
            except Exception:
                pass
        else:
            it['status'] = 'pending'
            
    manifest['completed_count'] = completed_count
    
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
        
    pct = (completed_count / len(items)) * 100 if items else 0
    now_str = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    total_items = manifest['total_items']
    remaining = total_items - completed_count
    
    lines = [
        '# Log Progress Translasi Eksperimen Pikiran Julian Baggini',
        '',
        '**Status Terkini:**',
        f'- Total Eksperimen: {total_items}',
        f'- Selesai: {completed_count} ({pct:.1f}%)',
        f'- Tersisa: {remaining}',
        f'- Terakhir Diperbarui: {now_str}',
        '',
        '## Konvensi & Aturan Sistem',
        '- Target Folder: `thought_experiments_id/`',
        '- Manifest: `translation_state/manifest.json`',
        '- Glosarium: `translation_state/glossary.json`',
        '- Thread Concurrency Max: 3 Subagents',
        '',
        '## Daftar Eksperimen Terkini:'
    ]
    
    for it in items:
        st = '✅' if it['status'] == 'completed' else '⏳'
        title_id = it.get('id_title') or '(belum diterjemahkan)'
        item_id = it['id']
        en_title = it['en_title']
        lines.append(f'- {st} `[{item_id}]` {en_title} -> **{title_id}**')

    with open(log_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
        
    print(f'Sync completed: {completed_count}/{len(items)} items completed ({pct:.1f}%).')

if __name__ == '__main__':
    sync()
