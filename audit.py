# -*- coding: utf-8 -*-
"""Check the published document graph and basic accessibility contracts."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
from content import PAGES,chapter
from catalog import SOURCES
ROOT=Path(__file__).parent
class Page(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[];self.h1=0;self.lang=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='html':self.lang=a.get('lang')
        for key in ('href','src'):
            if key in a:self.links.append(a[key])
pages={}
for path in ROOT.glob('*.html'):
    doc=Page();doc.feed(path.read_text(encoding='utf-8'));pages[path.name]=doc
    assert doc.h1==1,(path,'H1 count',doc.h1)
    assert len(doc.ids)==len(set(doc.ids)),(path,'duplicate IDs')
    assert doc.lang==('zh-CN' if '.zh.' in path.name else 'en'),(path,'language')
    assert '\ufffd' not in path.read_text(),(path,'replacement characters')
for name,doc in pages.items():
    for link in doc.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        target=unquote(u.path) or name
        path=ROOT/target
        assert path.is_file(),(name,'missing target',link)
        if u.fragment and path.suffix=='.html':assert unquote(u.fragment) in pages[path.name].ids,(name,'missing anchor',link)
for lang in ('en','zh'):
    for page in PAGES:
        name=page+('.zh' if lang=='zh' else '')+'.html'
        assert name in pages,('missing bilingual page',name)
        for row in chapter(page,lang):
            for ref in row[4]:assert ref in SOURCES,(page,'unknown source',ref)
assert len(pages)==len(PAGES)*2
for lang in ('en','zh'):
    suffix='.zh' if lang=='zh' else ''
    text=(ROOT/f'labs{suffix}.html').read_text()
    assert all(f'data-action="{a}"' in text for a in ('chain','allowance','amm'))
print(f'PASS: {len(pages)} bilingual pages; local targets/anchors, unique IDs, H1, language and exercise wiring')

import zipfile
with zipfile.ZipFile(ROOT/'examples.zip') as z:
    for name in z.namelist():
        assert "node_modules" not in name and ".env" not in name
        relative=name.split('/',1)[1]
        assert z.read(name)==(ROOT/'examples'/relative).read_bytes(),('zip content mismatch',name)
    assert len(z.namelist())==10
print('PASS: downloadable project matches source and excludes dependency folders')

# The personal project is introduced without implying a live token or bridge.
from pq_coin_project import REPO as PQ_REPO, REVIEW_COMMIT
for lang in ('en','zh'):
    suffix='.zh' if lang=='zh' else ''
    home=(ROOT/f'index{suffix}.html').read_text()
    practice=(ROOT/f'practice{suffix}.html').read_text()
    crypto=(ROOT/f'cryptography{suffix}.html').read_text()
    assert 'id="pq-coin"' in home and 'id="pq-coin"' in practice
    assert f'practice{suffix}.html#pq-coin' in home and f'practice{suffix}.html#pq-coin' in crypto
    assert PQ_REPO in home and PQ_REPO in practice
    assert all(x in practice for x in ['ML-DSA-44','SHA-256','1,000,000','PqcCheckpoint','TimedHashlockEscrow',REVIEW_COMMIT])
    assert all('/Users/' not in s and '/var/folders/' not in s for s in (home,practice,crypto))
    for page in ('tools','sources'):assert PQ_REPO in (ROOT/f'{page}{suffix}.html').read_text()
print('PASS: bilingual pq-coin entry, project details, crypto/resource links and pinned source attribution')
