#!/usr/bin/env python3
"""Build separately the concise answer sheet and teaching guide (no remote assets or scripts)."""
from pathlib import Path
import html,math,re,subprocess
base=Path(__file__).resolve().parents[1]; website=base/'site'
raw=(base/'docs/em-hw4/source.md').read_text(); blocks=re.split(r'^## ',raw,flags=re.M); E=html.escape
def render(md):
 # Keep the visible (a)–(d) labels even when a displayed formula interrupts a list.
 md=re.sub(r'(?m)^\(([a-d])\) ',lambda m:'\n('+m[1]+') ',md)
 p=subprocess.run(['pandoc','-f','markdown+tex_math_dollars-fancy_lists','-t','html5','--wrap=none','--mathml'],input=md,capture_output=True,text=True,check=True)
 if p.stderr or 'class="math inline">\\' in p.stdout: raise ValueError(p.stderr or p.stdout)
 return (p.stdout.replace('<mo accent="true">¯</mo>','<mo stretchy="true" accent="true">¯</mo>').replace('<mo accent="true">‾</mo>','<mo stretchy="true" accent="true">¯</mo>').replace('<mo accent="true">̂</mo>','<mo accent="true" stretchy="false">ˆ</mo>'))
intro=render(blocks[0].split('\n',1)[1])
assignpages={'6.1-1':25,'6.1-2':25,'6.1-4':25,'6.2-1':42,'6.2-3':49,'6.2-4':49,'6.3-1':61,'6.3-2':61,'6.4-2':73,'6.4-3':73}
qs=[]
for row in blocks[1:]:
 hdr,info,*_ = row.splitlines()
 code,title=hdr.split('｜'); pg,ppts,desc=map(str.strip,info.lstrip('@').split('|'))
 ca,tu=row.split('### 写在作业上\n',1)[1].split('### 为什么这样算\n')
 qs.append((code,title,pg,list(dict.fromkeys([*map(int,ppts.split(',')),assignpages[code]])),desc,render(ca.strip()),render(tu.strip())))
def gid(c): return 'q'+''.join(x for x in c if x.isdigit())
def lnk(path,lab): return '<a href="'+path+'">'+E(lab)+'</a>'
def figs(q):
 if q=='6.1-2':
  X=lambda z: 63+(z+3.4)*112;Y=lambda v:187-v*89
  points=' '.join(f'{X(-3.4+i*3.4/240):.1f},{Y(math.sqrt(1.25-math.cos(math.pi*(-3.4+i*3.4/240)))):.1f}' for i in range(241))
  grid=''.join(f'<line x1="48" x2="465" y1="{Y(a)}" y2="{Y(a)}" stroke="#bcd1ce" stroke-dasharray="4 6"/><text x="43" y="{Y(a)+5}" text-anchor="end">{a:.1f}</text>' for a in [.5,1,1.5])
  ticks=''.join(f'<text x="{X(a)}" y="208" text-anchor="middle">{a}</text>' for a in [-3,-2,-1,0])
  g='<svg viewBox="0 0 505 228" role="img" aria-label="纵轴是电场振幅。两波峰在负三米、负一米；界面在零米处是波谷。"><text x="49" y="20">|E| / (V/m)</text>'+grid+'<path d="M48 31V187H478" fill="none" stroke="#29484a"/><polyline points="'+points+'" fill="none" stroke="#007568" stroke-width="3.5"/>'+ticks+'<text x="453" y="222">z / m</text></svg>'
  return '<figure>'+g+'<figcaption>按教材题图6-1的数据重绘。看峰谷差定反射强弱，看界面是峰还是谷定符号。</figcaption></figure>'
 if q=='6.4-3':
  g='<svg viewBox="0 0 535 242" role="img" aria-label="电磁波从左端面进入介质棒，到顶部侧壁全反射；侧壁法线与棒轴垂直。"><rect x="100" y="42" width="415" height="148" rx="3" fill="#edf6f3" stroke="#496960" stroke-width="2"/><path d="M37 198 L100 137 L263 42 L452 151" fill="none" stroke="#a75420" stroke-width="3"/><path d="m159 103 11-2-7 9 m181-28 6 10-13 0" fill="#a75420"/><path d="M55 137h142 M263 16v112" fill="none" stroke="#5b7370" stroke-dasharray="5 5"/><g fill="#223f40"><text x="19" y="119">空气</text><text x="400" y="178">介质棒</text><text x="48" y="161">θ₀</text><text x="145" y="130">θ₂</text><text x="227" y="87">θ₁</text><text x="273" y="28">侧壁法线</text><text x="54" y="218">端面</text><text x="274" y="214">θ₁ ＋ θ₂ ＝ 90°</text></g></svg>'
  return '<figure>'+g+'<figcaption>按题图6-5的角度关系重绘：左端面量 θ₀、θ₂，上侧壁量 θ₁。</figcaption></figure>'
 return ''
def build(tutor):
 path='em-hw4.html' if tutor else 'em-hw4-answers.html';other='em-hw4-answers.html' if tutor else 'em-hw4.html';kind='逐题辅导' if tutor else '可抄答案'
 nav='<nav class="question-nav" aria-label="题目快捷跳转">'+''.join(lnk('#'+gid(c),c) for c,*_ in qs)+'</nav>'
 cards=[]
 for c,title,pg,ps,desc,a,t in qs:
  id=gid(c); refs=' · '.join(lnk('ppt6.html#p%02d'%i,('布置见 ' if i==assignpages[c] else '')+f'P{i}') for i in ps)
  body=(figs(c)+'<div class="card-note"><p class="kicker">先理解这一步</p>'+t+'</div><h3>按课件计算</h3>'+a) if tutor else '<h3 class="sr">手抄主解</h3>'+a
  cards.append('<article id="'+id+'"><header><span class="badge">'+c+'</span><h2>'+E(title)+'</h2></header><div class="prompt"><b>题意</b>　'+E(desc)+'</div>'+body+'<footer><span>纸书 '+pg+' 页 · 第六章原课件：'+refs+'</span>'+lnk(other+'#'+id,'本题可抄版 ↗' if tutor else '没看懂？看本题逐步讲解 ↗')+'</footer></article>')
 header='读图、定方向，再算场量和功率。' if tutor else '直接抄主解；想弄清为什么，再打开同题辅导。'
 htmlout='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>电磁场第四次作业 · '+kind+'</title><link rel="stylesheet" href="em-hw4.css"></head><body><main><header class="hero"><div class="kicker">电磁场与波 · 第六章</div><h1>平面波的反射与折射</h1><p>第四次作业 / '+kind+' / 十题</p><p>'+header+'</p><div class="bar">'+lnk(other,'查看可抄答案' if tutor else '打开逐题辅导')+lnk('ppt.html#homework','本科作业归档')+lnk('ppt6.html#p01','第六章原课件')+'<button type="button" onclick="window.print()">打印本页</button></div></header>'+nav+'<details class="legend"><summary>课件约定、作业范围与来源</summary>'+intro+'<p>图为讲解重绘，原题数字以教材为准。本批与第五章作业分开；本页是学习资料，不代表已在教学平台提交。</p></details>'+''.join(cards)+'</main></body></html>'
 (website/path).write_text(htmlout)
for k in (False,True):build(k)
print('Built '+str(len(qs))+' independently linked questions in two modes.')
