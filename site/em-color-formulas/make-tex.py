#!/usr/bin/env python3
"""Build only static HTML and an editable Unicode LaTeX SOURCE. Never invokes a TeX engine or creates a PDF.
Usage: python make-tex.py [input.json] [site-root]. Requires pandoc. Single data source for both deliverables.
"""
import sys,re,json,subprocess,html,unicodedata,urllib.parse
from pathlib import Path
from collections import Counter
from html import escape as E
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parent
D=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'data.json'
DEST=Path(sys.argv[2]) if len(sys.argv)>2 else ROOT.parent
W=DEST/'em-color-formulas'
data=json.loads(D.read_text())
if not data.get('chapters') or not data.get('formulas'): raise SystemExit('No verified highlights: will not generate an empty reader.')
chs={str(c['id']):c for c in data['chapters']}
def rid(v):
 s=str(v)
 if not re.fullmatch(r'[A-Za-z0-9._-]+',s): raise ValueError('invalid id '+s)
 return s
def chname(c):
 i=str(c['id']); t=str(c.get('title',''))
 return t if t.startswith(('第','绪论')) else ('绪论' if i in ('0','ch0','intro') else f'第 {i.removeprefix("ch")} 章')+(' · '+t if t else '')
def list_(v):
 return [str(z).strip() for z in (v if isinstance(v,list) else [v]) if z is not None and str(z).strip()]
def plain(v):
 if isinstance(v,dict): return '；'.join(f'{k}：{w}' for k,w in v.items())
 return '；'.join(list_(v)).replace('eʲʷᵗ', 'exp(jωt)')
palette={
 'green':('绿底','#148259','#91d7a4'),'yellow':('黄底','#a66b00','#ffe083'),'orange':('橙底','#b45d0e','#ffc58f'),'blue':('蓝底','#3d68a3','#9ac6fb'),'cyan':('青底','#087c84','#8ddddd'),'purple':('紫底','#8260a3','#d5bcea'),'pink':('粉底','#a25f7d','#fac0d4'),'red':('红底','#b24747','#efa6a0'),'gray':('灰底','#697577','#cdd5d4'),'other':('其他彩底','#71736b','#c9cdbe')}
def col(v):
 v=str(v or 'other').strip().lower()
 for k,(label,_,__) in palette.items():
  if k==v or label[0] in v:return k
 return 'other'
def href(src):
 u=urllib.parse.urlsplit(str(src or ''))
 if not src or u.scheme not in ('','https') or (u.netloc and u.scheme!='https') or any(x in str(src) for x in ('\\','\n','\r','"','<','>')):raise ValueError('unsafe or missing URL: '+str(src))
 return str(src)
def src(f):
 if f.get('sourceUrl'):return href(f['sourceUrl']),f.get('sourceKind','page') not in ('deck','chapter')
 i=str(f['chapter']).removeprefix('ch');p=f['page']
 if i in ['intro','绪论']:i='0'
 if i.isdigit() and int(i) in (0,1,2,3,5,6,7): return f'ppt{i}.html#p{p:02d}',True
 return href(chs[str(f['chapter'])]['deckUrl']),False
def safe_tex(s):
 s=str(s).strip()
 if '$$' in s or re.search(r'\\(?:write|read|input|include|openin|openout|catcode|directlua|href|url|special|newcommand|def|verb)\b',s):
  raise ValueError('unsupported formula command '+s)
 return s
def eqs(f):
 er=f.get('erratum') or {}
 return [safe_tex(s) for s in list_(er.get('correctedTex') or f.get('tex'))]
def originals(f):
 return [safe_tex(s) for s in list_((f.get('erratum') or {}).get('originalTex'))]
def errwhy(f):return plain((f.get('erratum') or {}).get('why') or '')
forms=sorted(data['formulas'],key=lambda f:(list(chs).index(str(f['chapter'])),int(f['page'])))
ids=set(); maths=[]
for f in forms:
 cid=str(f['chapter']); p=f.get('page');id_=rid(f['id'])
 if cid not in chs or not isinstance(p,int) or p<1 or p>int(chs[cid].get('pages') or p) or id_ in ids or not eqs(f):raise ValueError('Invalid formula id/page/empty '+id_)
 ids.add(id_);src(f)
 for s in eqs(f)+originals(f):
  if s not in maths:maths.append(s)
# Preserve the source slides' distinction: d with a single-letter accent, or a rule above both letters.
# An independently drawn rule (not a fixed-width macron) is required for the latter.
_diff_tex={'emdiff':lambda x:r'\mathrm{d}\bar{'+x+'}', 
           'emidiff':lambda x:r'd\bar{'+x+'}',
           'emgdiff':lambda x:r'\overline{d'+x+'}'}
def mconv(s):
 s=s.replace(r'{\rm Cu}',r'{\mathrm{Cu}}')
 return re.sub(r'\\(emdiff|emidiff|emgdiff)\s*\{([sl])\}',
               lambda m:' '+_diff_tex[m[1]](m[2])+' ',
               s.replace(r'\emvec',r'\bar').replace(r'\emunit',r'\hat'))
_group_acc = re.compile(r'<mover><mrow>(<mi>d</mi><mi>[sl]</mi>)</mrow><mo accent="true">¯</mo></mover>')
_hat_acc = re.compile(r'<mover>(<mi>[^<]+</mi>)<mo accent="true">̂</mo></mover>')
def reliable_accents(tex, el):
 # A combining circumflex as a separate <mo> can have zero painted width (even on current Chromium).
 # U+02C6 is a spacing circumflex, and an accent-specific <mover> keeps it over the base.
 el, hats=_hat_acc.subn(r'<mover accent="true" data-em-mark="hat">\1<mo stretchy="false" style="font-size:.81em">ˆ</mo></mover>',el)
 # Likewise a detached combining dot can appear offset or disappear with different math fonts.
 el, dots=re.subn('<mo accent="true">̇</mo>', '<mo stretchy="false">˙</mo>', el)
 el, groups=_group_acc.subn(r'<mrow data-em-mark="group-bar" style="border-top:.065em solid currentColor;padding-top:.08em">\1</mrow>',el)
 if hats!=tex.count(r'\emunit{') or groups!=tex.count(r'\emgdiff{') or dots!=len(re.findall(r'\\dot(?![A-Za-z])',tex)):
  raise ValueError('MathML accent geometry disagrees with the source: '+tex)
 return el
inp='\n\n'.join('$$'+mconv(s)+'$$' for s in maths)
p=subprocess.run(['pandoc','-f','markdown','-t','html5','--mathml','--wrap=none'],input=inp,capture_output=True,text=True,check=True)
els=re.findall(r'<p>(.*?)</p>',p.stdout,re.S)
if len(els)!=len(maths):raise SystemExit(f'Expected {len(maths)} math blocks; rendered {len(els)}')
M={}
for tex,el in zip(maths,els):
 if not el.strip().startswith('<math'):raise SystemExit('Unsupported formula: '+tex+'\n'+el+'\n'+p.stderr[:2000])
 el=reliable_accents(tex,el)
 ET.fromstring(el)
 M[tex]=el
def mt(s):return '<div class="eq" tabindex="0" role="region" aria-label="公式，较长时可左右滑动">'+M[s]+'</div>'
def rev(c):
 v=c.get('reviewed',c.get('reviewedPages',0))
 if isinstance(v,list):return len(set(v))
 if v is True:return int(c.get('pages') or 0)
 return int(v or 0)
def coverage_html():
 blocks=[]; missing=[]
 for cid,c in chs.items():
  name=chname(c); ps=int(c.get('pages') or 0); n=rev(c);cnt=sum(str(f['chapter'])==cid for f in forms)
  if ps<=0: msg='缺原课件，无法核对';missing.append(cid)
  elif n==ps:msg=f'{n}/{ps} 页已核 · '+(f'{cnt} 条' if cnt else '未见彩底公式')
  elif n:msg=f'{n}/{ps} 页已核 · 已录 {cnt} 条'
  else:msg=f'共 {ps} 页 · 核对状态待确认'
  blocks.append('<li><strong>'+E(name)+'</strong><br>'+E(msg)+'</li>')
 if not any(str(k).removeprefix('ch')=='4' for k in chs):
  blocks.append('<li><strong>第 4 章</strong><br>未获得原课件，无法核对</li>')
 return ''.join(blocks)
def counts():
 return sum(rev(c) for c in chs.values()),sum(int(c.get('pages') or 0) for c in chs.values())
head='''<!doctype html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="电磁场课件彩底公式按章节、底色整理，支持逐条默写、核对条件与回到老师的投影片。"><title>彩底公式背诵册 · 电磁场与电磁波</title><link rel="stylesheet" href="em-color-formulas/style.css"><script defer src="em-color-formulas/app.js"></script></head><body><a class="skip" href="#deck">跳到公式</a><header class="top"><nav class="inner nav" aria-label="返回课程目录"><a class="brand" href="ppt.html">电磁场与电磁波</a><a class="back" href="courses.html">学习首页</a></nav></header>'''
green=sum(col(f.get('color'))=='green' for f in forms); rr,tt=counts()
out=[head,'<main class="inner" id="deck"><section class="hero"><p class="kicker">课件标注 · 公式背诵</p><h1>彩底公式背诵册</h1><p class="lede">按老师的原页顺序复习。先看题名写出公式，再核对正负号、方向和成立条件。每条都能回原页对照。</p><p class="stats"><span><b>'+str(len(forms))+'</b> 条公式卡</span><span><b>'+str(green)+'</b> 条绿底</span><span><b>'+str(rr)+' / '+str(tt)+'</b> 页已核</span></p><div class="sourcebox"><a href="em-color-formulas/em-highlights.tex" download>下载 LaTeX 打印源稿（.tex）</a><small>仅供审稿，尚未生成 PDF。</small></div></section>']
out+=['<details class="coverage"><summary>章节覆盖与收录范围</summary><ul>'+coverage_html()+'</ul><p>同页成组的标记按一张卡整理；不同页重复出现的公式保留原页入口。颜色指公式所在区域的底色，不以字体颜色替代。纯标题、作业题号和没有公式的插图不计入。</p></details>']
def option(v,t):return '<option value="'+E(v,quote=True)+'">'+E(t)+'</option>'
colors=Counter(col(f.get('color')) for f in forms)
out+=['<div class="filters" id="filters" hidden><label class="field">章节<select id="chapter">'+option('','全部章节')+''.join(option(k,chname(c)) for k,c in chs.items() if any(str(f['chapter'])==k for f in forms))+'</select></label><label class="field">原底色<select id="color">'+option('','全部底色')+''.join(option(c,v[0]+'（'+str(colors[c])+'）') for c,v in palette.items() if colors[c])+'</select></label><label class="field search">找公式<input id="search" type="search" placeholder="如：散度、坡印廷" autocomplete="off"></label><button id="mode" class="mode" type="button" aria-pressed="false">遮住答案自测</button></div><p class="hint" role="status" id="count"></p><noscript><p>当前显示全部公式。即使未启用脚本，也可查看公式并打开原页。</p></noscript><div id="empty" class="empty" hidden><p>没有符合条件的条目。</p><button class="link" type="button" id="reset">清除筛选</button></div>']
for cid,c in chs.items():
 rows=[f for f in forms if str(f['chapter'])==cid]
 if not rows: continue
 out+=['<section class="chapter"><h2>'+E(chname(c))+'<small>'+str(len(rows))+' 条</small></h2>']
 for f in rows:
  i=rid(f['id']); title=str(f['title']);pt=str(f['page']); color=col(f.get('color'));label,mark,sw=palette[color]; u,deep=src(f);rawf=str(f.get('colorHex') or '')
  if re.fullmatch(r'#[a-fA-F0-9]{6}',rawf):sw=rawf
  details=[('适用／易错',plain(f.get('condition'))),('符号',plain(f.get('symbols'))),('提示',plain(f.get('note')))]
  terms=re.sub(r'\s','',(title+' '+chname(c)+' '+pt+' '+' '.join(v for k,v in details)+' '+' '.join(eqs(f))).lower())
  out+=['<article class="card" id="'+i+'" data-ch="'+E(cid)+'" data-color="'+color+'" data-terms="'+E(terms,quote=True)+'" style="--mark:'+mark+';--sw:'+sw+'"><div class="meta"><span class="pill"><i class="dot" aria-hidden="true"></i>'+label+'</span><span>课件第 '+pt+' 页</span></div><h3>'+E(title)+'</h3><button hidden class="peek" aria-expanded="false" aria-controls="ans-'+i+'" type="button">显示答案</button><div class="answer" id="ans-'+i+'">']
  if originals(f):out+=['<p class="hint"><strong>背诵采用（已校正）</strong></p>']
  out+=['<div class="math-panel">'+''.join(mt(s) for s in eqs(f))+'</div>']
  out+=['<dl class="notes">'+''.join('<dt>'+E(k)+'</dt><dd>'+E(v)+'</dd>' for k,v in details if v)+'</dl>']
  if originals(f):out+=['<details class="err"><summary>原课件写法与校正理由</summary>'+''.join(mt(s) for s in originals(f))+'<p>'+E(errwhy(f))+'</p></details>']
  out+=['</div><div class="cta"><a target="_blank" rel="noopener" href="'+E(u,quote=True)+'">'+('看原 PPT · 第 '+pt+' 页 ↗' if deep else '打开原 PPT（请翻到第 '+pt+' 页）↗')+'</a></div></article>']
 out+=['</section>']
out+=['<footer class="footer"><a href="ppt.html">返回电磁场课程目录</a> · 网页与 LaTeX 源稿使用同一份核对清单。</footer></main></body></html>']
# Traditional source: preserve the course’s already-approved vector accent, as defined in scripts/em-textbook-notation.cjs.
T=['''% !TeX program = xelatex
% 仅生成此可编辑源文件；打印 PDF 待本人审定后另行制作。
''',r'''\documentclass[UTF8,11pt,a4paper,fontset=fandol]{ctexart}
\usepackage[margin=17mm]{geometry}
\usepackage{amsmath,amssymb,graphicx,xcolor,hyperref,needspace}
\hypersetup{hidelinks,unicode=true}
\setlength{\parindent}{0pt}\setlength{\parskip}{1.8pt}
\setlength{\abovedisplayskip}{3pt}\setlength{\belowdisplayskip}{3pt}
\newcommand{\emvec}[1]{\mathord{\mkern1.15mu\overline{\mkern-1.15mu#1\mkern-.2mu}\mkern.2mu}}
\newcommand{\emunit}[1]{\hat{#1}}
\newcommand{\emdiff}[1]{\mathrm{d}\emvec{#1}} % 直体 d，横只覆盖符号
\newcommand{\emidiff}[1]{d\emvec{#1}} % 斜体 d，横只覆盖符号
\newcommand{\emgdiff}[1]{\overline{d#1}} % 原页横线覆盖整个斜体微元
\newsavebox{\EqBox}
\newcommand{\EqFit}[1]{\par\begingroup\sbox{\EqBox}{$\displaystyle #1$}\noindent\ifdim\wd\EqBox>\dimexpr\linewidth-2pt\relax\resizebox{\dimexpr\linewidth-2pt\relax}{!}{\usebox{\EqBox}}\else\usebox{\EqBox}\fi\par\endgroup}
\begin{document}
\begin{center}{\LARGE\bfseries 电磁场与电磁波：彩底公式背诵册}\\[2pt]{\small 按课件原页整理 · 审阅稿}\end{center}
''']
def tx(s):
 table={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
 basic={'Φ':r'\Phi','Ω':r'\Omega','α':r'\alpha','β':r'\beta','ε':r'\varepsilon','ζ':r'\zeta','η':r'\eta','θ':r'\theta','λ':r'\lambda','μ':r'\mu','π':r'\pi','ρ':r'\rho','σ':r'\sigma','τ':r'\tau','φ':r'\varphi','ψ':r'\psi','∂':r'\partial','∇':r'\nabla','−':'-','≈':r'\approx','≠':r'\ne','≤':r'\le','≪':r'\ll','≫':r'\gg','⊥':r'\perp','×':r'\times','±':r'\pm','′':r'{}^{\prime}','°':r'{}^{\circ}','ŷ':r'\emunit{y}','ẑ':r'\emunit{z}'}
 sup={'²':'2','³':'3','⁷':'7','ᵗ':'t','ᵐ':'m','ⁿ':'n','ʲ':'j','ʷ':'w'}
 sub={'₀':'0','₁':'1','₂':'2','ₓ':'x','ᵢ':'i','ᵣ':'r','ᵧ':'y','ₗ':'l'}
 text=str(s); parts=[]; i=0
 while i<len(text):
  if text.startswith('exp(jωt)',i):
   parts.append(r'\ensuremath{e^{j\omega t}}');i+=8;continue
  c=text[i]
  if i+1<len(text) and text[i+1]=='\u0302':
   q=r'\emunit{'+basic.get(c,c)+'}';i+=2
  elif c in basic or c in sup or c in sub:
   q=basic.get(c,'');i+=1
   if c in sup or c in sub:
    script=sup if c in sup else sub
    z=script[c]
    while i<len(text) and text[i] in script:z+=script[text[i]];i+=1
    q+=('{}^{' if c in sup else '{}_{')+z+'}'
  else: parts.append(table.get(c,c));i+=1;continue
  parts.append(r'\ensuremath{'+q+'}')
 return ''.join(parts)
def surl(u):
 v=urllib.parse.urljoin('https://gandizm.github.io/study-site/',u)
 return v.replace('%',r'\%').replace('#',r'\#').replace('&',r'\&').replace('_',r'\_')
T.append(tx(f'本稿收录 {len(forms)} 张公式卡，其中 {green} 张为绿底。已核对 {rr}/{tt} 张现有课件原页。')+r'\par')
if not any(str(k).removeprefix('ch')=='4' and chs[k].get('pages') for k in chs):T.append('第 4 章未获原课件，不能据此判断有无标注。'+r'\par')
T.append(r'每条保留底色名、原页号和原页链接；表格及并列式可合并为一张。带横线的是矢量、带尖帽的是单位矢量。每页的适用条件是学习提示，不代表课件的逐字转录。\par')
for cid,c in chs.items():
 rows=[f for f in forms if str(f['chapter'])==cid]
 if not rows: continue
 T.append(r'\section*{'+tx(chname(c))+'}')
 for f in rows:
  u,deep=src(f); badge=palette[col(f.get('color'))][0]; page=str(f['page'])
  T.append(r'\Needspace{4\baselineskip}\medskip\noindent\textbf{'+tx(f['title'])+r'}\quad{\small '+tx(badge)+r' · \href{'+surl(u)+'}{'+tx('原 PPT 第 '+page+' 页' if deep else '原课件（翻至第 '+page+' 页）')+r'}}\par')
  if originals(f):T.append(r'{\small\bfseries 背诵采用（已校正）：}\par')
  for s in eqs(f):T.append(r'\EqFit{'+s+'}')
  for k in ('condition','symbols','note'):
   if plain(f.get(k)):T.append(r'{\small '+tx({'condition':'适用／易错：','symbols':'符号：','note':'提示：'}[k]+plain(f[k]))+r'}\par')
  if originals(f):
   T.append(r'{\small\bfseries 原课件写法（仅供核对）：}\par')
   for s in originals(f):T.append(r'\EqFit{'+s+'}')
   T.append(r'{\small '+tx('校正理由：'+errwhy(f))+r'}\par')
T.append(r'\end{document}')
W.mkdir(parents=True,exist_ok=True)
(DEST/'em-highlight-formulas.html').write_text('\n'.join(out),encoding='utf-8')
(W/'em-highlights.tex').write_text('\n'.join(T)+'\n',encoding='utf-8')
print(f'{len(forms)} cards; {green} green; {len(M)} distinct rendered expressions; pages {rr}/{tt}; wrote HTML + .tex only.')

