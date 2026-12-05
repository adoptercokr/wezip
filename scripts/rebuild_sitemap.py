# -*- coding: utf-8 -*-
import os
import re
import datetime

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base_url = 'https://wezip.co.kr'
today = datetime.datetime.now().strftime('%Y-%m-%d')

html_files = sorted([f for f in os.listdir(base_dir) if f.endswith('.html')])

urls = []
for f in html_files:
    p = os.path.join(base_dir, f)
    raw = open(p, encoding='utf-8', errors='ignore').read()
    if 'noindex' in raw.lower() or f == '404.html':
        continue

    slug = f[:-5]
    m_pub = re.search(r'"dateModified"\s*:\s*"([^"]+)"', raw) or re.search(r'"datePublished"\s*:\s*"([^"]+)"', raw)
    lastmod = m_pub.group(1) if m_pub else today

    if f == 'index.html':
        loc = f'{base_url}/'
        priority = '1.0'
        freq = 'daily'
    elif slug in (
        'blog', 'gov-finder', 'salary', 'hourly-wage',
        'unemployment', 'severance', 'annual-leave',
        'real-transfer-tax', 'real-loan', 'hug-guarantee', 'real-estate',
        'gov-rent', 'gov-parent', 'gov-subsidy',
        'gov-median', 'loan-dsr', 'savings',
        'youth-leap', 'dutch-pay'
    ):
        loc = f'{base_url}/{slug}'
        priority = '0.9'
        freq = 'weekly'
    elif f.startswith('blog-'):
        loc = f'{base_url}/{slug}'
        priority = '0.8'
        freq = 'monthly'
    else:
        loc = f'{base_url}/{slug}'
        priority = '0.5'
        freq = 'monthly'

    urls.append((loc, lastmod, freq, priority))

xml_lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
]
for loc, lastmod, freq, priority in urls:
    xml_lines.append('  <url>')
    xml_lines.append(f'    <loc>{loc}</loc>')
    xml_lines.append(f'    <lastmod>{lastmod}</lastmod>')
    xml_lines.append(f'    <changefreq>{freq}</changefreq>')
    xml_lines.append(f'    <priority>{priority}</priority>')
    xml_lines.append('  </url>')
xml_lines.append('</urlset>')

with open(os.path.join(base_dir, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(xml_lines) + '\n')

print(f'Successfully generated {len(urls)} clean URLs in sitemap.xml!')
