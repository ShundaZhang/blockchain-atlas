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
 for anchor in ('state','chain-merkle','merkle-proof','onchain-flow','tamper-resistance','fabric-datahash','layers','l1-l2','tradeoffs'):assert anchor in p.ids
 assert p.figures==7
 for required in ('CVE-2023-46132','2.2.14','2.5.5','640',FABRIC_COMMIT,'stateRoot'):
  assert required in text,required
 svg=text[text.index('<svg class="foundation-tree"'):text.index('</svg>',text.index('<svg class="foundation-tree"'))+6]
 ET.fromstring(svg)
 scaling=(ROOT/f'scaling{suffix}.html').read_text()
 assert 'href="#l1-l2"' in scaling and 'id="l1-l2"' in scaling
 assert f'scaling{suffix}.html#l1-l2' in text
 assert 'Validium' in scaling and 'Sidechain' in scaling and 'Lightning' in scaling
 for forbidden in ('/Users/','/var/folders/','chatgpt-conversation://'):assert forbidden not in text+scaling
print('PASS: EN/中文 anchors, seven foundations figures, SVG integrity, L1/L2 links and scope labels')
