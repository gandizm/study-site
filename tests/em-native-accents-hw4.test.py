"""Run against the assembled, navigation-ready public site, not the private PDFs."""
from pathlib import Path
from html import unescape
import re
root=Path(__file__).resolve().parents[1]; site=root/'site'
v=(root/'scripts/em-textbook-notation.cjs').read_text()
assert r'\def\emvec#1{\overline{#1}}' in v and r'\def\emunit#1{\hat{#1}}' in v and r'\mkern' not in v
assert r'\newcommand{\emvec}[1]{\overline{#1}}' in (site/'em-color-formulas/em-highlights.tex').read_text()
for name in ('em-week1213-homework','em-ch5-practice','em-highlight-formulas','em-hw4','em-hw4-answers'):
 s=(site/(name+'.html')).read_text()
 assert 'data-em-canonical-math="native-mathjax-4.1.0-newcm-1"' in s and 'em-printed-math.css' in s,name
 expected=sum('<mover' in m for m in re.findall(r'<math\b[\s\S]*?</math>',s))
 assert s.count('<span aria-hidden="true" class="em-drawn"><mjx-container')==expected and expected>20,name
 assert 'data-mml-node="merror"' not in s and 'data-c="2015"' in s,name
 assert 'stretchy="true" accent="true">¯</mo>' in s and 'stretchy="false">ˆ</mo>' in s,name
 assert 'style="font-size:.81em"' not in s and 'border-top:.065em' not in s and '<merror' not in s,name
for name in ('em-notes','em-ch2-homework'):
 s=(site/(name+'.html')).read_text()
 assert (('class="em-companion-defs"' in s) if name=='em-notes' else ('data-em-official-accents="1"' in s)),name
 for tag in re.findall(r'<(?:svg|span|div)\b[^>]*(?:aria-label|data-tex)="[^"]*"[^>]*>',s):
  if 'class="formula' in tag or 'class="hw-math' in tag: assert not re.search(r'\\(?:mathbf|boldsymbol)\b',unescape(tag)),tag[:140]
for name in ('em-hw4','em-hw4-answers'):
 s=(site/(name+'.html')).read_text()
 assert len(re.findall(r'<article id="q[0-9]+">',s))==10 and len(re.findall(r'<math\b',s))>80
 for dst in re.findall(r'href="ppt6.html#(p\d+)"',s): assert ('id="'+dst+'"') in (site/'ppt6.html').read_text()
 assert 'drive.google' not in s and 'sediment' not in s and '<img src="data:' not in s
print('Verified independent notebook/ch2/MathML routes, no manual inset, both ten-question pages and all Chapter 6 source anchors.')
