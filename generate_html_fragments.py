import json
import html

with open('extracted-homepage-data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

cats = data['categories'][:8]
print('INDEX categories:')
for c in cats:
    url = c['url'].replace('window.location.href="', '').rstrip('"')
    print('<article class="category-card">')
    print(f'  <a href="{html.escape(url)}">')
    print(f'    <img src="{c["image"]}" alt="{html.escape(c["title"])}" />')
    print(f'    <h3>{html.escape(c["title"])}</h3>')
    print('  </a>')
    print('</article>')
print('\nINDEX best selling:')
for item in data['best_selling'][:6]:
    url = item['url'].replace('window.location.href="', '').rstrip('"')
    print('<article class="product-card">')
    print(f'  <a href="{html.escape(url)}">')
    print(f'    <img src="{item["image"]}" alt="{html.escape(html.unescape(item["title"]))}" />')
    print(f'    <h3>{html.escape(html.unescape(item["title"]))}</h3>')
    print(f'    <p class="price">{html.escape(html.unescape(item["price"]))}</p>')
    print(f'    <p class="vendor">{html.escape(item["vendor"] or "")}</p>')
    print('  </a>')
    print('</article>')
print('\nSHOP categories:')
for c in cats[:6]:
    url = c['url'].replace('window.location.href="', '').rstrip('"')
    print('<article class="category-card">')
    print(f'  <a href="{html.escape(url)}">')
    print(f'    <img src="{c["image"]}" alt="{html.escape(c["title"])}" />')
    print(f'    <h3>{html.escape(c["title"])}</h3>')
    print('  </a>')
    print('</article>')
print('\nSHOP best selling:')
for item in data['best_selling'][:8]:
    url = item['url'].replace('window.location.href="', '').rstrip('"')
    print('<article class="product-card">')
    print(f'  <a href="{html.escape(url)}">')
    print(f'    <img src="{item["image"]}" alt="{html.escape(html.unescape(item["title"]))}" />')
    print(f'    <h3>{html.escape(html.unescape(item["title"]))}</h3>')
    print(f'    <p class="price">{html.escape(html.unescape(item["price"]))}</p>')
    print(f'    <p class="vendor">{html.escape(item["vendor"] or "")}</p>')
    print('  </a>')
    print('</article>')
print('\nSHOP all products:')
for item in data['latest_products'][:12]:
    url = item['url'].replace('window.location.href="', '').rstrip('"')
    title = html.unescape(item['title'])
    print('<article class="product-card">')
    print(f'  <a href="{html.escape(url)}">')
    print(f'    <img src="{item["image"]}" alt="{html.escape(title)}" />')
    print(f'    <h3>{html.escape(title)}</h3>')
    print(f'    <p class="price">{html.escape(html.unescape(item["price"]))}</p>')
    print(f'    <p class="vendor">{html.escape(item["vendor"] or "")}</p>')
    print('  </a>')
    print('</article>')
