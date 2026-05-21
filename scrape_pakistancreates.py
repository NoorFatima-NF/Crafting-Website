import json
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin, urlparse

URL = 'https://pakistancreates.com/'

class SimpleHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.data = {
            'url': URL,
            'title': None,
            'headings': [],
            'links': [],
            'images': [],
            'paragraphs': [],
        }
        self.current_tag = None
        self.current_attrs = {}
        self.current_text = []

    def handle_starttag(self, tag, attrs):
        self.current_tag = tag
        self.current_attrs = dict(attrs)
        if tag == 'a':
            href = self.current_attrs.get('href')
            if href:
                self.data['links'].append({
                    'href': urljoin(URL, href),
                    'text': '',
                })
        elif tag == 'img':
            src = self.current_attrs.get('src')
            if src:
                self.data['images'].append({
                    'src': urljoin(URL, src),
                    'alt': self.current_attrs.get('alt', ''),
                })

    def handle_endtag(self, tag):
        if tag in {'h1', 'h2', 'h3', 'h4'}:
            text = ''.join(self.current_text).strip()
            if text:
                self.data['headings'].append({'tag': tag, 'text': text})
        elif tag == 'title':
            self.data['title'] = ''.join(self.current_text).strip()
        elif tag == 'p':
            text = ''.join(self.current_text).strip()
            if text:
                self.data['paragraphs'].append(text)
        elif tag == 'a' and self.data['links']:
            text = ''.join(self.current_text).strip()
            if text:
                self.data['links'][-1]['text'] = text
        self.current_text = []
        self.current_tag = None
        self.current_attrs = {}

    def handle_data(self, data):
        if self.current_tag in {'title', 'h1', 'h2', 'h3', 'h4', 'p', 'a'}:
            self.current_text.append(data)

    def error(self, message):
        pass


def fetch_page(url):
    req = Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    })
    with urlopen(req, timeout=30) as response:
        return response.read().decode('utf-8', errors='replace')


def normalize_links(data):
    seen = set()
    normalized = []
    for item in data['links']:
        href = item['href']
        parsed = urlparse(href)
        if parsed.scheme in {'http', 'https'} and parsed.netloc.endswith('pakistancreates.com'):
            final = href.split('#')[0]
            if final not in seen:
                seen.add(final)
                normalized.append(item)
    data['links'] = normalized


def main():
    html = fetch_page(URL)
    with open('homepage.html', 'w', encoding='utf-8') as raw_file:
        raw_file.write(html)

    parser = SimpleHTMLParser()
    parser.feed(html)
    normalize_links(parser.data)

    with open('scraped-data.json', 'w', encoding='utf-8') as json_file:
        json.dump(parser.data, json_file, indent=2, ensure_ascii=False)

    print('Saved homepage.html and scraped-data.json')


if __name__ == '__main__':
    main()
