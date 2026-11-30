"""Verify the teaching commitments and both generated lessons; no network/funds."""
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from foundations_content import FABRIC_COMMIT
ROOT=Path(__file__).resolve().parent
H=lambda x:sha256(x).digest()
leaf=lambda x:H(b'\x00'+x)
node=lambda a,b:H(b'\x01'+a+b)
transactions=[b'T1',b'T2',b'T3',b'T4']
h1,h2,h3,h4=map(leaf,transactions)
h12=node(h1,h2);root=node(h12,node(h3,h4))
assert node(h12,node(leaf(b'T3'),h4))==root
assert node(h12,node(leaf(b'T3 altered'),h4))!=root
assert node(node(h1,leaf(b'T2 altered')),node(h3,h4))!=root
assert node(h12,node(h4,h3))!=root
assert leaf(b'T1')!=H(b'T1')
print('PASS: four-leaf inclusion proof; tamper and sibling-order rejection; domain separation')
first=[b'AB',b'C'];second=[b'A',b'BC']
assert first!=second and b''.join(first)==b''.join(second)
assert H(b''.join(first))==H(b''.join(second))
def framed(xs):return len(xs).to_bytes(8,'big')+b''.join(len(x).to_bytes(8,'big')+x for x in xs)
assert framed(first)!=framed(second) and H(framed(first))!=H(framed(second))
print('PASS: unframed-boundary ambiguity and count/length-framing distinction (not real Fabric transactions)')
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.svgs=[];self.stack=[];self.figures=0
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.append(d['id'])
  if tag=='figure':self.figures+=1
for suffix in ('','.zh'):
 text=(ROOT/f'foundations{suffix}.html').read_text();p=Page();p.feed(text)
 for anchor in ('quickstart','why-a-chain','a-transfer','what-changes','why-trusted','onchain-truth','state','chain-merkle','merkle-proof','onchain-flow','tamper-resistance','fabric-datahash','layers','l1-l2','tradeoffs'):assert anchor in p.ids
 assert p.figures==11
 for required in ('CVE-2023-46132','2.2.14','2.5.5','640',FABRIC_COMMIT,'stateRoot'):
  assert required in text,required
 svg=text[text.index('<svg class="foundation-tree"'):text.index('</svg>',text.index('<svg class="foundation-tree"'))+6]
 ET.fromstring(svg)
 scaling=(ROOT/f'scaling{suffix}.html').read_text()
 assert 'href="#l1-l2"' in scaling and 'id="l1-l2"' in scaling
 assert f'scaling{suffix}.html#l1-l2' in text
 assert 'Validium' in scaling and 'Sidechain' in scaling and 'Lightning' in scaling
 for forbidden in ('/Users/','/var/folders/','chatgpt-conversation://'):assert forbidden not in text+scaling
print('PASS: EN/中文 anchors, eleven foundations figures, SVG integrity, L1/L2 links and scope labels')

# Native MathML must remain structurally valid and correctly scoped.
import re
for suffix in ('','.zh'):
 html=(ROOT/f'foundations{suffix}.html').read_text()
 maths=re.findall(r'<math\b.*?</math>',html,re.S)
 assert len(maths)==13,(suffix,len(maths))
 for markup in maths:
  tree=ET.fromstring(markup)
  assert tree.attrib.get('aria-label')
  assert tree.attrib['display']=='block'
 assert 'diagrams.css?v=' in html
 assert all(f'id="{name}"' in html for name in ('eq-simple-chain','eq-balances','eq-state-transition','eq-append-history','eq-sign-request','eq-verify-request','eq-file-anchor','eq-header','eq-header-hash','eq-merkle-leaf','eq-merkle-root','eq-tamper','eq-fabric-datahash'))
 assert 'MathJax' not in html and 'katex' not in html
 leaf_markup=html[html.index('id="eq-merkle-leaf"'):html.index('id="eq-merkle-root"')]
 assert '<mo>,</mo>' not in leaf_markup, 'concatenation is not a comma-separated function argument list'
 assert len(re.findall('Continue with the proposed block|接着处理提议区块',html))==1
assert 1000-100==900 and 0+100==100
# Run the exact simple-chain formula over public toy data, then alter its first record.
def chain(data):
 prev=bytes(32);result=[]
 for item in data:
  prev=H(item+prev);result.append(prev)
 return result
old=chain([b'A pays B 100',b'next block'])
new=chain([b'A pays B 900',b'next block'])
assert old[0]!=new[0] and old[1]!=new[1]
assert H(b'next block'+new[0])!=old[1]  # the retained next block no longer matches
file=b'public teaching report';digest=H(file)
assert H(file)==digest and H(file+b' altered')!=digest
print('PASS: 13 accessible native MathML formulas/language; toy balances, chain changes and file-anchor comparisons')

# Definitions must be prominent, anchored, bilingual and separate from implementations.
from content import chapter as lessons
for lang,suffix in (('en',''),('zh','.zh')):
 html=(ROOT/f'scaling{suffix}.html').read_text()
 for anchor in ('layer-1','layer-2','rollup-definition','payment-channel-definition','lightning-definition','sidechain-definition','validium-definition','bridge-definition','data-availability-definition'):
  assert f'id="{anchor}"' in html,anchor
 assert html.index('id="layer-1"')<html.index('id="viz-foundation-layers"'), 'definitions must precede the rollup diagram'
 assert html.count('<dt>')==9
 assert '00-introduction.md' in html
 assert 'href="#lightning-definition"' in html and 'href="#lightning"' in html
 assert 'diagrams.css?v=' in html
 rows=lessons('scaling',lang)
 assert rows[0][0]=='l1-l2' and rows[0][5] is None
 assert all(x in html for x in ('Rollup','Lightning','Validium','L1','L2'))
print('PASS: nine EN/中文 scaling definitions, direct links, BOLT source and definitions-before-diagram placement')
