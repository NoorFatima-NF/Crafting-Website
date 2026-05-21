import re
import json
import html

with open('homepage.html', 'r', encoding='utf-8') as f:
    text = f.read()


def find_section(start_marker, end_marker, content):
    start = content.find(start_marker)
    if start == -1:
        return ''
    end = content.find(end_marker, start)
    return content[start:end] if end == -1 else content[start:end]


def parse_categories(content):
    items = []
    blocks = re.split(r'<div class="info-box-wrapper">', content)[1:]
    for block in blocks:
        href = re.search(r'onclick="([^"]+)"', block)
        img = re.search(r'data-src="(https?://[^"]+)"', block)
        title = re.search(r'<h3>([^<]+)</h3>', block)
        if title:
            items.append({
                'title': title.group(1).strip(),
                'url': html.unescape(href.group(1)) if href else None,
                'image': img.group(1).strip() if img else None,
            })
    return items


def parse_items(content, item_type):
    items = []
    if item_type == 'best_selling':
        blocks = re.split(r'<div class="info-box-wrapper "', content)[1:]
    else:
        blocks = re.split(r'<div class="cursor-pointer col-sm-4 col-md-3 col-lg-2 pc-latest-prod-sec latest-proudcts-hover"', content)[1:]

    for block in blocks:
        href = re.search(r'onclick="([^"]+)"', block)
        img = re.search(r'data-src="(https?://[^"]+)"', block)
        title = re.search(r'<h3[^>]*>([^<]+)</h3>', block)
        vendor = re.search(r'<p class="pc-best-selling-cat">([^<]+)</p>', block) if item_type == 'best_selling' else re.search(r'<p class="pc-latest-prod-cat">([^<]+)</p>', block)
        price = re.search(r'<p class="pc-(?:best-selling|latest-prod)-price">(.*?)</p>', block, re.S)
        price_text = None
        if price:
            price_text = re.sub(r'<[^>]+>', '', price.group(1)).strip()
            price_text = re.sub(r'\s+', ' ', price_text)
        if title:
            items.append({
                'title': title.group(1).strip(),
                'url': html.unescape(href.group(1)) if href else None,
                'image': img.group(1).strip() if img else None,
                'vendor': vendor.group(1).strip() if vendor else None,
                'price': price_text,
            })
    return items

# Categories section
category_section = find_section('Shop by Category', 'Best Selling Items', text)
if not category_section:
    category_section = find_section('pc-shop-by-category', 'Best Selling Items', text)
categories = parse_categories(category_section)

# Best selling section
best_section = find_section('Best Selling Items', 'Featured Sellers', text)
if not best_section:
    best_section = find_section('Best Selling Items', 'Latest Products', text)
if not best_section:
    best_section = find_section('pc-best-selling-products owl-carousel', '</div></div></div></div>', text)
best_selling = parse_items(best_section, 'best_selling')

# Latest products
latest_section = find_section('Latest Products', 'Featured Sellers', text)
latest_products = parse_items(latest_section, 'latest')

output = {
    'categories': [c for c in categories if c['title']],
    'best_selling': [item for item in best_selling if item['title']],
    'latest_products': [item for item in latest_products if item['title']],
}

with open('extracted-homepage-data.json', 'w', encoding='utf-8') as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print('categories', len(output['categories']))
print('best_selling', len(output['best_selling']))
print('latest_products', len(output['latest_products']))

