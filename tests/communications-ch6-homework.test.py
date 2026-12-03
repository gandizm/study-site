#!/usr/bin/env python3
"""Quick regression for the six verified 6.10 problems (stdlib only)."""
from pathlib import Path
from fractions import Fraction as F
from math import cos, pi, erfc, sqrt, sin
from xml.etree import ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit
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
        asset=site/urlsplit(a['src']).path
        assert a['alt'] and asset.exists()
        svg=ET.parse(asset).getroot()
        assert svg.tag.split('}')[-1]=='svg' and 'viewBox'in svg.attrib
        assert '<script' not in asset.read_text().lower()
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
# Decode the delivered drawing, not just a second iteration of the same encoder.
svgroot=ET.parse(site/'communications-ch6-assets'/'line-codes.svg').getroot()
def geometry(name):
    path=svgroot.find(".//*[@id='%s']"%name).attrib['d']
    pts=[];moves=re.findall(r'([MHV])([^MHV]+)',path)
    assert ''.join(cmd+args for cmd,args in moves)==path and moves[0][0]=='M'
    for cmd,param in moves:
        if cmd=='M':x,y=map(float,param.split(','))
        elif cmd=='H':x=float(param)
        else:y=float(param)
        pts.append((x,y))
    return pts
def read_mid(pts,x):
    return next(y for (l,y),(r,yy) in zip(pts,pts[1:]) if y==yy and l<x<r)
pts=geometry('differential')
x0,step=94,25
assert pts[0][0]==x0-step and pts[-1][0]==x0+12*step
mid=[read_mid(pts,x0+(i+.5)*step) for i in range(12)]
prev=[pts[0][1],*mid[:-1]]
arr=''.join('1' if u!=v else '0' for u,v in zip(prev,mid))
assert arr==bits and min(mid)<max(mid)==pts[0][1]
assert [i+1 for i,(u,v) in enumerate(zip(prev,mid)) if u!=v]==[1,2,5,9,10,11]
assert ''.join('高' if y==min(mid) else '低' for y in mid)=='高低低低高高高高低高低低'
# The physical waveform must have an edge at t=0 from the preceding low reference.
assert pts[:3]==[(69,486),(94,486),(94,455)]
spec=items[0]['waveform']; tab=spec['amplitudesE']
assert spec['bits']==bits and tab==[-1,-3,-5,-7,1,3,5,7]
assert all(tab.index(v)==n for n,v in enumerate(tab))
groups=[bits[i:i+3] for i in range(0,12,3)]
pts=geometry('eight-level')
assert [(l,r) for (l,y),(r,k) in zip(pts,pts[1:]) if y==k]==[(94,169),(169,244),(244,319),(319,394)]
assert [(648-read_mid(pts,x0+(i+.5)*3*step))/8 for i in range(4)]==[5,-5,-3,5]
assert [format(tab.index(int((648-read_mid(pts,x0+(i+.5)*3*step))/8)),'03b') for i in range(4)]==groups
assert [2*int(g,2)-7 for g in groups]==[5,-3,-5,5] # explicitly separate alternative codebook
for page in ['communications-ch6-homework.html','communications-ch6-answers.html']:
    source=(site/page).read_text()
    assert 'line-codes.svg?v='+items[0]['figureRevision'] in source and '高低低低' in source
target_controls=''.join(str(int(bit)^int(('0'+bits)[i])) for i,bit in enumerate(bits))
assert target_controls=='101011001001'
assert '1010 1100 1001' in (site/'communications-ch6-homework.html').read_text()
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

