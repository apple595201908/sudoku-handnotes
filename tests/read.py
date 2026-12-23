import re
from pathlib import Path
from lxml import html

ROOT = Path(__file__).resolve().parents[1]
s = (ROOT / 'index.html').read_text(encoding='utf-8')
pages = [None] + html.fromstring(s).xpath('//section')

def texts(p):
    return [t.text_content() for t in pages[p].xpath('.//text')]
