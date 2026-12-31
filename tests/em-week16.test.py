#!/usr/bin/env python3
"""Offline, no private materials. Recheck final static views, anchors and appendix."""
from pathlib import Path
from html.parser import HTMLParser
from math import pi,sqrt,isclose
import json,re,sys
root=Path(__file__).resolve().parents[1]
site=root/'site'
class H(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.refs=[];self.uses=[];self.img=[];self.math=0
    def handle_starttag(self,t,a):
        d=dict(a)
        if 'id' in d:self.ids.append(d['id'])
        if t=='a':self.refs.append(d.get('href',''))
        if t=='use':self.uses.append(d.get('xlink:href') or d.get('href'))
        if t=='img':self.img.append(d['src'])
        if d.get('role')=='math':self.math+=1
q=['q642','q643','q723']
for mode in ['answers','homework']:
    fp=site/('em-week16-'+mode+'.html'); s=fp.read_text();p=H();p.feed(s)
    assert 'data-mml-node="merror"' not in s and 'W16TEX' not in s
    assert len(p.ids)==len(set(p.ids)) and all(k in p.ids for k in q)
    assert p.math>=50 and p.uses and all(h and h[1:] in p.ids for h in p.uses)
    assert all((site/im).exists() and (site/im).stat().st_size>1000 for im in p.img) and len(p.img)==4
    other='answers' if mode=='homework' else 'homework'
    for k in q:
        assert 'em-week16-'+other+'.html#'+k in p.refs
        assert k+('-steps' if mode=='homework' else '-answer') in p.ids
    for slide in ['ppt6.html#p56','ppt6.html#p65','ppt6.html#p71','ppt7.html#p21','ppt7.html#p23']:assert slide in p.refs
    assert all(x in s for x in ['20.23','71.565','157.9','16000','0.2666' if mode=='answers' else '0.26657'])
    assert '闭卷' not in s
assert isclose(((9*sqrt(3)-sqrt(35))/(9*sqrt(3)+sqrt(35)))**2,0.202304843,abs_tol=1e-8)
assert isclose((120*pi)*(1e-3/sqrt(2)),0.2665729763,abs_tol=1e-9)
assert isclose((4*pi/3)*120*pi*(1e4)**2*1e-6,16000*pi*pi)
assignments=json.loads((site/'study-catalog.json').read_text())['assignments']
assert any(a['url']=='em-week16-answers.html' for a in assignments)
print('PASS: two static week-16 views, all three questions, review/answer links, photos, formula glyphs and key values.')
