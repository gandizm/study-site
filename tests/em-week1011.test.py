"""Static mathematical publication, exact boundary checks and phasor conventions."""
from pathlib import Path
from html.parser import HTMLParser
from math import pi,sin,cos,sinh,cosh,log,isclose,sqrt
import cmath,re,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parents[1]; S=R/'site'
IDS=['q372','q373','q514','q521','q532','q534']
class Page(HTMLParser):
 def __init__(self,t):super().__init__();self.ids=[];self.math=[];self.svg=0;self.text=[];self.details=[];self.feed(t)
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'id' in a:self.ids.append(a['id'])
  if 'data-tex' in a:self.math.append(a)
  if t=='svg':self.svg+=1
  if t=='details':self.details.append(a)
 def handle_data(self,t):self.text.append(t)
for f in ['em-week1011-homework.html','em-week1011-answers.html']:
 t=(S/f).read_text();p=Page(t)
 assert all(q in p.ids and q+'-answer' in p.ids for q in IDS)
 assert len(p.ids)==len(set(p.ids)),f
 assert p.svg>=len(p.math)>0
 learning=f.endswith('homework.html')
 articles=dict(re.findall(r'<article class="em-section" id="(q\d+)">(.*?)</article>',t,re.S))
 assert list(articles)==IDS
 for q,section in articles.items():
  assert section.count('data-tex=')>=3, (f,q,'missing equations')
  has_foundation='class="em-foundations"' in section
  has_answer='class="em-answer"' in section
  if learning and q in ('q372','q373'):
   assert not has_foundation and not has_answer
   assert '<summary>方法' not in section and f'em-week1011-answers.html#{q}' in section
  elif learning:
   assert has_foundation and not has_answer, (f,q,'learning and copy not separated')
   assert section.count('<summary>方法一')==1 and section.count('<summary>方法二')==1, (f,q,'missing two methods')
   assert f'em-week1011-answers.html#{q}' in section
   assert 'data-tex=' in section.split('class="em-foundations"',1)[1].split('</section>',1)[0]
  else:
   assert has_answer and not has_foundation and '<details' not in section, (f,q,'teaching in copy view')
   assert f'em-week1011-homework.html#{q}' in section
 assert all(a['role']=='math' and a['aria-label']==a['data-tex'] for a in p.math)
 assert not any(w in t for w in ['EMMATHPLACEHOLDER','data-mml-node="merror"','/tmp/','/workspace/','localhost','chatgpt.com/api/library','drive.google.com'])
 assert not any(re.search(r'^\s*#{1,6} |\*\*',v) for v in p.text)
 assert not any(re.search(r'\\(?:mathbf|boldsymbol|vec)\b',a['data-tex']) for a in p.math)
 assert '9787302389484' in t and '有效值' in t and '最大值' in t
 assert not re.search(r'<(?:p|li|h[1-6])[^>]*>[^<]*\\[\[(]',t)
 if f.endswith('homework.html'):
  assert len(p.details)>=8
  assert all('open' not in d for d in p.details if 'study-subject-menu' not in d.get('class',''))
for q in IDS:assert (R/f'docs/em-week1011/{q}.md').exists()
for q in ['q372','q373']:ET.parse(S/f'assets/em-week1011/{q}-boundary.svg')
assert not list((S/'assets/em-week1011').glob('*.png')),'Do not publish textbook scans'
# Triangular boundary Fourier coefficients, including its half-height peak.
b=1.7;u=2.4
for n in range(1,12):
 N=8000;h=b/N
 integ=sum((u*y/b if y<=b/2 else u*(1-y/b))*sin(n*pi*y/b)*h for y in ((i+.5)*h for i in range(N)))
 assert abs(2*integ/b-4*u*sin(n*pi/2)/(n*n*pi*pi))<2e-8
for y in [0,b/8,b/3,b/2,3*b/4,b]:
 v=sum(4*u*sin(n*pi/2)*sin(n*pi*y/b)/(n*n*pi*pi) for n in range(1,2000,2))
 expected=u*min(y/b,1-y/b)
 assert abs(v-expected)<0.00025
# Mixed boundary: exact solution and outward-from-conductor surface-charge sign.
a=.8;b=1.3;u=4;k=3*pi/(2*b)
def phi(x,y):return u*sinh(k*x)*sin(k*y)/sinh(k*a)
for x in [.01,.3,.7]:
 assert abs(phi(x,0))<1e-13
 assert abs(u*k*sinh(k*x)*cos(k*b)/sinh(k*a))<1e-13
 h=1e-4;y=.4
 lap=(phi(x+h,y)+phi(x-h,y)+phi(x,y+h)+phi(x,y-h)-4*phi(x,y))/h**2
 assert abs(lap)<2e-6
 assert -k*u*sinh(k*x)/sinh(k*a)<0
for y in [.01,.2,.7,1.2]:assert isclose(phi(a,y),u*sin(k*y),abs_tol=1e-12)
# Four phasor conversions, tested at non-special angles.
for t in [.17,.6,1.5,3.2]:
 z=.43;E=2.;H=1.3;theta=.62
 assert isclose((-1j*E*cmath.exp(-1j*z)*cmath.exp(1j*t)).real,E*sin(t-z),abs_tol=1e-12)
 assert isclose((E*(3*sqrt(3)/2+.5j)*cmath.exp(1j*t)).real,E*sin(t)+3*E*cos(t+pi/6),abs_tol=1e-12)
 assert isclose((1j*cmath.exp(1j*(t-z))).real,-sin(t-z),abs_tol=1e-12)
 assert isclose((-1j*H*cmath.exp(1j*(t-z*sin(theta)))).real,H*sin(t-z*sin(theta)),abs_tol=1e-12)
# Direct time averages: peak factors are 1/2, RMS factors are 1.
N=4000
assert isclose(sum(sin(2*pi*i/N-.7)**2 for i in range(N))/N,.5,abs_tol=1e-12)
assert isclose(sum(2*cos(2*pi*i/N+pi/6)**2 for i in range(N))/N,1,abs_tol=1e-12)
U=2*cmath.exp(.8j);I=3*cmath.exp(-.4j);target=U*I.conjugate()/2
assert isclose(target.real,3*cos(1.2),abs_tol=1e-12)
a=.3;b=1.7;h=(b-a)/20000
flux=sum(U*I.conjugate()/(2*log(b/a)*(a+(i+.5)*h))*h for i in range(20000))
assert abs(flux-target)<1e-8
js=(S/'em-week1011.js').read_text()
assert not any(x in js for x in ['localStorage','sessionStorage','indexedDB','fetch(','XMLHttpRequest','window.open'])
assert (S/'em-week1011-answers.txt').read_text().count('【')==6
print('PASS: six sourced solutions, accessible static SVGs, original diagrams, both boundary-value checks, four phasor conversions, peak/RMS and complex-power checks, no scans or progress writes.')

# The two separation-of-variables problems must stand alone in both supported views.
for mode in ('homework','answers'):
 page=(S/f'em-week1011-{mode}.html').read_text()
 sections=dict(re.findall(r'<article class="em-section" id="(q\d+)">(.*?)</article>',page,re.S))
 for q in ('q372','q373'):
  body=sections[q]
  assert body.index('class="em-body em-question-stem"')<body.index(f'assets/em-week1011/{q}-boundary.svg')
  first=f'id="{q}-steps"' if mode=='homework' else 'class="em-answer"'
  assert body.index(f'assets/em-week1011/{q}-boundary.svg') < body.index(first)
  for title in ('(a) B.C.', '(b) Eq.', '(c) 解式', '(d) 定常数'):assert body.count(title)==1
  assert [body.index(title) for title in ('(a) B.C.', '(b) Eq.', '(c) 解式', '(d) 定常数')]==sorted(body.index(title) for title in ('(a) B.C.', '(b) Eq.', '(c) 解式', '(d) 定常数'))
  assert all('由 BC('+i+')' in body for i in 'abcd')
  assert '3.28' in sections['q372'] and '3-5' in sections['q373']
  for formula in ([r'K_n',r'I_1',r'I_2',r'B_nD_n',r'sin(kh)'] if q=='q372' else [r'Y^\prime(b)',r'F_2',r'E_x',r'E_y',r'\rho_s']):assert formula in body
  if q=='q372':
   # The printed textbook uses the ready-made Fourier sine coefficient before the piecewise integration.
   assert r'K_n=\frac{2}{b}\int_0^b' in body
   assert body.index(r'K_n=\frac{2}{b}\int_0^b') < body.index(r'I_1')
   assert r'B_nD_n=\frac{K_n}{\operatorname{sh}(k_na)}' in body
   assert '第95页例3.7-2' in body and 'J_{nm}' not in body
   if mode=='homework':
    assert '第96页例3.7-3' in body and r'A_nD_n=\frac{K_n}{e^{-k_na}-e^{k_na}}' in body
  if mode=='homework':
   steps={'q372':('separate','project','integrate','recover'),'q373':('separate','constants','match','field','charge')}[q]
   assert all(f'id="{q}-{step}"' in body for step in steps)
  else:
   assert f'em-week1011-homework.html#{q}-steps' in body
