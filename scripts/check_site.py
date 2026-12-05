"""Check local static-site structure and links without hosting or network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = set()
        self.text = []
        self.h1s = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'h1':
            self.h1s += 1
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                self.links.append(attrs[key])
        if tag in ('script', 'iframe', 'form'):
            raise ValueError('Unexpected active/remote-capable content')
    def handle_data(self, data):
        self.text.append(data)

def main():
    pages = {}
    for path in (ROOT / 'website').glob('*.html'):
        page = Page()
        page.feed(path.read_text(encoding='utf-8-sig'))
        if page.h1s != 1 or 'SATIRE' not in ''.join(page.text):
            raise ValueError(f'Missing title or satire notice: {path.name}')
        pages[path.resolve()] = page
    for path, page in pages.items():
        for link in page.links:
            parsed = urlsplit(link)
            if parsed.scheme:
                if parsed.scheme != 'https':
                    raise ValueError(f'Unexpected link scheme: {link}')
                continue
            target = (path.parent / parsed.path).resolve() if parsed.path else path
            if not target.is_relative_to(ROOT) or not target.is_file():
                raise ValueError(f'Broken local link: {path.name}: {link}')
            if parsed.fragment and target in pages and parsed.fragment not in pages[target].ids:
                raise ValueError(f'Broken fragment: {link}')
    print(f'Static site checks passed: {len(pages)} pages; local links, headings, satire notices. No browser visual QA performed.')

if __name__ == '__main__':
    main()
