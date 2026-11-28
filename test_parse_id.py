import os, json, re, glob

def test_parse():
    files = sorted(glob.glob('thought_experiments_id/[0-9][0-9][0-9]-*.md'))
    print(f"Found {len(files)} files.")
    
    parsed = []
    for fpath in files:
        with open(fpath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        lines = [line.strip() for line in content.split('\n')]
        
        # Title
        first_line = lines[0] if lines else ''
        m = re.match(r'#\s*(\d+)\.\s*(.+)', first_line)
        num_str = m.group(1) if m else '000'
        num = int(num_str) if num_str.isdigit() else 0
        title = m.group(2).strip() if m else ''
        
        # Base filename slug
        slug = os.path.splitext(os.path.basename(fpath))[0]
        
        # Split by dividers '---'
        parts = re.split(r'\n\s*---\s*\n', content)
        
        # parts[0]: header & nav
        # parts[1]: story & source & commentary OR story/commentary
        # parts[2]: see also OR commentary
        # Let's inspect parts
        
        # Let's find Source line: > **Sumber:** ...
        source_match = re.search(r'>\s*\*\*Sumber:\*\*\s*(.+)', content)
        source = source_match.group(1).strip() if source_match else ''
        
        # Find See Also section
        see_also_match = re.search(r'###\s*Lihat Juga\s*\n([\s\S]*?)(?:\n---|\Z)', content)
        see_also = []
        if see_also_match:
            sa_block = see_also_match.group(1)
            for sa_m in re.finditer(r'-\s*\[(\d+)\.\s*([^\]]+)\]\(([^)]+)\)', sa_block):
                sa_num = sa_m.group(1)
                sa_title = sa_m.group(2).strip()
                sa_target = sa_m.group(3).strip()
                see_also.append({
                    'id': sa_num,
                    'title': sa_title,
                    'target': sa_target
                })
                
        parsed.append({
            'num': num,
            'id': f"{num:03d}",
            'title': title,
            'slug': slug,
            'source': source,
            'see_also_count': len(see_also)
        })
        
    print(f"Parsed {len(parsed)} items successfully. Sample item 5: {parsed[4]}")
    print(f"Sample item 88: {parsed[87]}")
    print(f"Sample item 100: {parsed[99]}")

if __name__ == '__main__':
    test_parse()
