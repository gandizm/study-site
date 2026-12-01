#!/usr/bin/env python3
"""Quick regression for the six verified 6.10 problems (stdlib only)."""
from pathlib import Path
from fractions import Fraction as F
from math import cos, pi, erfc, sqrt, sin
from xml.etree import ElementTree as ET
from html.parser import HTMLParser
import json, re
root=Path(__file__).resolve().parents[1]
site=root/'site'
items=json.loads((root/'docs/communications-lessons/homework-ch6.json').read_text())['problems']
ns=[1,7,10,15,17,18]; assert [x['n'] for x in items]==ns
class Scan(HTMLParser):
    def __init__(self,s): super().__init__();self.tags=[];self.feed(s)
    def handle_starttag(self,n,a): self.tags.append((n,dict(a)))
def checkpage(name,short):
    s=(site/name).read_text();r=Scan(s)
    ids=[a['id'] for _,a in r.tags if 'id' in a]
    assert len(ids)==len(set(ids))
    targets=[('q'+str(n)) for n in ns]
    assert [a.get('id') for t,a in r.tags if t=='article']==targets
    assert any(t=='math' for t,a in r.tags),'needs native formulas'
    other='communications-ch6-homework.html' if short else 'communications-ch6-answers.html'
    refs=[a.get('href') for t,a in r.tags if t=='a']
    for anchor in targets: assert other+'#'+anchor in refs and '#'+anchor in refs
    assert not any(h.lower().startswith(('https:','http:','//')) for h in refs if h)
    images=[a for t,a in r.tags if t=='img']; assert len(images)==(2 if short else 7)
    for a in images:
        assert a['alt'] and (site/a['src']).exists()
        svg=ET.parse(site/a['src']).getroot()
        assert svg.tag.split('}')[-1]=='svg' and 'viewBox'in svg.attrib
        assert '<script' not in (site/a['src']).read_text().lower()
    assert '码元' in s and '6.7.1' in s
    assert ('平移叠加' if short else '切开、平移、叠加') in s
    if short:
        assert '3.01573' in s and 'Q^{-1}' not in s
    else:
        assert sum(t=='summary' and not a for t,a in r.tags)>=6
        assert 'eyes-input.svg' in s and '标准正态表' in s
    assert 'referenceserver' not in s and 'drive.google.com' not in s
checkpage('communications-ch6-homework.html',False);checkpage('communications-ch6-answers.html',True)
# Q1. Reversibility of differential coding; groups preserve the total duration.
bits='110010001110';state=0;coded=[]
for bit in bits: state^=int(bit);coded.append(state)
assert ''.join(map(str,coded))=='100011110100'
assert [(1 if bits[i]=='1' else -1)*(2*int(bits[i+1:i+3],2)+1) for i in range(0,12,3)]==[5,-5,-3,5]
# Q7,10: Nyquist samples and tails; single-sided cutoffs measured in Hz.
sinc=lambda x: sin(pi*x)/(pi*x) if x else 1.
assert abs(sinc(.5)**2-4/pi**2)<1e-14 and abs(sinc(1))<1e-14
for n in [1,2,3]:
    assert max(abs(sinc(2*n)**2),abs(sinc(2*n)),abs(sinc(n)**2))<1e-13
def tri(f,width): return max(0,1-abs(f)/width)
for w in [F(0),F(1,4),F(2,5)]:
    assert sum(tri(w+i,2) for i in range(-3,4))==2
    assert sum(tri(w+i,1) for i in range(-3,4))==1
assert sum(tri(F(1,2)+2*i,1) for i in range(-3,4))==F(1,2)
# Q15. Tail vs inverse target and Q17 geometry for both sweep windows.
Q=lambda z: erfc(z/sqrt(2))/2
assert abs(Q(2.5)-.0062096653)<1e-9 and Q(1.70/.4)>1e-5>Q(1.706/.4)
g=lambda x:(1-cos(2*pi*x))/2
assert abs(g(0))<1e-12 and abs(g(.25)-.5)<1e-12 and g(.5)==1 and g(1)==0
assert set(['10','11','00','01'])==set('10110001'[i:i+2] for i in range(0,8,2))
# Q18. A direct causal convolution, then align the peak one sample later.
x=dict(zip(range(-2,3),[F(1,8),F(1,3),F(1),F(1,4),F(1,16)]))
def causal(k):return -F(1,3)*x.get(k,0)+x.get(k-1,0)-F(1,4)*x.get(k-2,0)
v={k:causal(k+1) for k in range(-3,4)}
assert list(v.values())==[F(-1,24),F(1,72),F(-1,32),F(5,6),F(-1,48),F(0),F(-1,64)]
d=lambda w:sum(abs(n) for i,n in w.items() if i!=0)/abs(w[0])
assert d(x)==F(37,48) and d(v)==F(71,480)
print('PASS: six source-verified questions, paths, HTML figures/MathML and independent numerical checks.')

