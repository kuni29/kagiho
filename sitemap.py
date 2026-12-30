#!/usr/bin/env python3
# サイトの地図を作り直す。使い方: python3 sitemap.py（ページを足した時、直した時）。日付は各ページの最後のコミットの日。未コミットなら今日
import subprocess, pathlib, datetime
R = pathlib.Path(__file__).parent; B = 'https://kagiho.noctapps.com/'
def day(p):
    if subprocess.run(['git', 'status', '--porcelain', p], cwd=R, capture_output=True, text=True).stdout.strip(): return str(datetime.date.today())
    return subprocess.run(['git', 'log', '-1', '--format=%cs', '--', p], cwd=R, capture_output=True, text=True).stdout.strip()
ps = sorted(p.relative_to(R).as_posix() for p in R.glob('**/index.html'))
rows = ''.join(f"  <url><loc>{B}{p[:-10]}</loc><lastmod>{day(p)}</lastmod></url>\n" for p in ps)
(R / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + '</urlset>\n')
print(rows)
