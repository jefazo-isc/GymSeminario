import json, subprocess, zipfile, xml.etree.ElementTree as ET
from pathlib import Path

NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
out_dir = Path('/home/yahir/3SEMINARIO/tesina/06_entrega_final/fuentes')
out_dir.mkdir(parents=True, exist_ok=True)

# 1. Extraer tablas de Tesina_gimnasio_revisada.docx (Cap III RNF, arquitectura, y Cap IV/V)
with zipfile.ZipFile('/home/yahir/3SEMINARIO/tesina/01_niveles_1_y_2/Tesina_gimnasio_revisada.docx') as z:
    root = ET.fromstring(z.read('word/document.xml'))
    body = root.find('w:body', NS)
    dump = []
    idx = 0
    for el in body:
        tag = el.tag.split('}')[-1]
        if tag == 'p':
            txt = ''.join(t.text or '' for t in el.findall('.//w:t', NS)).strip()
            if txt and idx >= 210:
                dump.append(f"P{idx}: {txt}")
            idx += 1
        elif tag == 'tbl' and idx >= 210:
            rows = [' | '.join(' '.join(''.join(t.text or '' for t in tc.findall('.//w:t', NS)).split()) for tc in tr.findall('.//w:tc', NS)) for tr in el.findall('.//w:tr', NS)]
            dump.append("TBL:\n  " + "\n  ".join(rows))
(out_dir / 'revisada_cap3_4_facts.txt').write_text('\n'.join(dump), encoding='utf-8')

# 2. Extraer estadisticas reales de Git para metricas DORA/Scrum en Cap V
git_count = subprocess.check_output(['git', '-C', '/home/yahir/3SEMINARIO', 'rev-list', '--count', 'HEAD'], text=True).strip()
git_first = subprocess.check_output(['git', '-C', '/home/yahir/3SEMINARIO', 'log', '--reverse', '--format=%ad|%h|%s', '--date=short'], text=True).splitlines()[:5]
git_last = subprocess.check_output(['git', '-C', '/home/yahir/3SEMINARIO', 'log', '-n', '15', '--format=%ad|%h|%an|%s', '--date=short'], text=True).splitlines()
git_authors = subprocess.check_output(['git', '-C', '/home/yahir/3SEMINARIO', 'shortlog', '-sn', 'HEAD'], text=True).splitlines()

# 3. Extraer metricas reales actuales de SQLite (tablas, indices, vistas, FKs, conteo semillas)
db_stats = subprocess.check_output([
    'node', '-e',
    "import db from '/home/yahir/3SEMINARIO/server/services/db.js'; "
    "const objs = db.prepare(\"SELECT type, name FROM sqlite_master WHERE name NOT LIKE 'sqlite_%' ORDER BY type, name\").all(); "
    "const products = db.prepare('SELECT COUNT(*) as c FROM products').get().c; "
    "const plans = db.prepare('SELECT id, nombre, precio, periodo FROM membership_plans').all(); "
    "const benefits = db.prepare('SELECT COUNT(*) as c FROM membership_plan_benefits').get().c; "
    "const mgs = db.prepare('SELECT id, nombre, zona_corporal, coach_id FROM muscle_groups').all(); "
    "console.log(JSON.stringify({objs, products, plans, benefits, mgs}, null, 2));"
], cwd='/home/yahir/3SEMINARIO', text=True)

summary = {
    'git_total_commits': git_count,
    'git_first_5': git_first,
    'git_last_15': git_last,
    'git_authors': git_authors,
    'db_stats': json.loads(db_stats),
}
(out_dir / 'repo_and_db_facts.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding='utf-8')
print('Hechos extraidos OK:', len(dump), 'lineas revisada;', git_count, 'commits totales.')
