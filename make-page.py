import re, sys
from markdown_it import MarkdownIt
src = open(sys.argv[1], encoding='utf-8').read()
md = MarkdownIt('commonmark').enable('table')
body = md.render(src)
def slug(t):
    t = re.sub('<.*?>', '', t).lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')
body = re.sub(r'<h([23])>(.*?)</h\1>', lambda m: f'<h{m[1]} id="{slug(m[2])}">{m[2]}</h{m[1]}>', body)
title = 'Reborn Retreat — Acquisition Strategy'
body = re.sub(r'<h1[^>]*>.*?</h1>', '', body, count=1)
toc = ''.join(f'<a href="#{i}">{re.sub("<.*?>","",t)}</a>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body))
body = body.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title>{title}</title>
<style>
:root{{--bg:#F4F1EC;--ink:#1F2A33;--accent:#C8553D;--card:#FFFFFF;--muted:#5B6670;color-scheme:light}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 -apple-system,'Helvetica Neue',Arial,sans-serif;overflow-wrap:anywhere}}
header{{background:var(--ink);color:#fff;padding:44px 16px 28px}}
.wrap{{max-width:960px;margin:0 auto}}
header h1{{font-family:Georgia,serif;font-size:36px;margin:0 0 8px}}
header p{{margin:0;color:#D5DDE3}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}}
nav a{{color:#fff;text-decoration:none;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:6px 14px;font-size:14px}}
nav a:hover{{background:rgba(255,255,255,.12)}}
main{{padding:8px 16px 72px}}
h2{{font-family:Georgia,serif;font-size:28px;line-height:1.25;margin:52px 0 16px;padding-top:14px;border-top:3px solid var(--accent)}}
h3{{font-size:20px;margin:32px 0 10px}}
a{{color:var(--accent)}}
.tbl{{overflow-x:auto;margin:16px 0;background:var(--card);border-radius:12px;box-shadow:0 4px 18px rgba(31,42,51,.08)}}
table{{border-collapse:collapse;width:100%;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:10px 14px;border-bottom:1px solid #E6E1DA}}
th{{background:#EDE8E1;font-weight:600}}
tr:last-child td{{border-bottom:0}}
code{{background:#E9E4DC;border-radius:4px;padding:1px 5px;font-size:.9em}}
li>p{{margin:4px 0}}
li{{margin:4px 0}}
hr{{border:0;border-top:1px solid #DDD6CC;margin:36px 0}}
blockquote{{margin:16px 0;padding:12px 18px;background:var(--card);border-left:4px solid var(--accent);border-radius:8px}}
</style></head><body>
<header><div class="wrap"><h1>{title}</h1>
<p>Aron Anderson · Reborn Retreat · AweSM Sales &amp; Marketing · December 2026</p>
<nav>{toc}</nav></div></header>
<main><div class="wrap">{body}</div></main></body></html>'''
open('index.html', 'w', encoding='utf-8').write(page)
