"""Build the digital video/audio course page (source references, no authored answers)."""
import json, re, html
from pathlib import Path
from urllib.parse import quote
H=lambda s:html.escape(str(s),quote=True)
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'site'
D=json.loads((SITE/'digital-av-assets/manifest.json').read_text())
chapters=D['chapters']; qs=D['questions']
def rd(c,p=1):return f'digital-av-reader.html?ch={c:02d}&amp;p={p}'
def pdf(c):return f'digital-av-assets/ch{c:02d}.pdf'
def rl(c,p,label=None):return f'<a class="src" href="{rd(c,p)}">{H(label or f"原页 P{p}")}<span aria-hidden="true"> ↗</span></a>'
def head(title,reader=False):
 return '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#12464b"><title>'+H(title)+' · 课程伴学</title><link rel="stylesheet" href="digital-av.css"></head><body class="'+('reader-body' if reader else 'av-course')+'"><a class="skip" href="#main">跳到正文</a>'
def close(s):return s+'</body></html>\n'
parts=[head(D['title']),'''<main id="main" class="shell"><header class="hero"><div class="hero-copy"><p class="eyebrow">COURSE 01　/　DIGITAL VIDEO &amp; AUDIO</p><h1>数字视音频<br>技术与应用<span>A</span></h1><p class="lead">从一帧画面和一段声音出发，沿着采集、压缩、复用和播放读完这门课。找作业，直接从题目回到老师出题的那一页。</p><div class="actions"><a class="primary" href="#learning">按章看课件</a><a class="secondary" href="?view=homework#questions">找课后题</a></div></div><aside class="lesson-map" aria-label="课程主线"><small>COURSE MAP</small><b>采集与感知</b><i>↓</i><b>表示与压缩</b><i>↓</i><b>复用与传输</b><i>↓</i><b>系统与应用</b></aside></header>
<nav class="av-nav" aria-label="本科资料"><a href="#learning">八章课件</a><a href="#questions">问题索引</a><a href="#projects">项目要求</a><a href="#exam">考试信息</a></nav>
<section id="learning"><div class="sec-head"><div><p class="eyebrow">01　/　LECTURES</p><h2>课件书架</h2></div><span>8 份 · 共 444 页</span></div><p class="subtitle">打开整章可以连续翻页，也可以展开小节，直接跳到这一节。页数指 PDF 中的实际页序，不一定等于幻灯片角上的数字。</p><div class="shelf">''']
for i,(name,n,sections,*other) in enumerate(chapters,1):
 sec=''.join(f'<li>{rl(i,start,title)}<span>P{start}–{end}</span></li>' for start,end,title in sections)
 note=f'<small>{H(other[0])}</small>' if other else ''
 parts.append(f'<article class="chapter" id="ch{i:02}"><div class="ch-no">CHAPTER {i:02}<span>{n} 页</span></div><h3>{H(name)}</h3><div class="ch-actions"><a class="read" href="{rd(i)}">打开课件 →</a><a href="{pdf(i)}" download>下载 PDF</a></div><details><summary>小节目录</summary><ol>{sec}</ol>{note}</details></article>')
parts.append('''</div></section><!-- study-homework:start --><!-- study-homework:end -->
<section id="questions"><div class="sec-head"><div><p class="eyebrow">02　/　QUESTION INDEX</p><h2>从题目找原页</h2></div></div><p class="subtitle">课件明确布置的课后作业有 <strong>43 题</strong>；第 3 章另有 <strong>5 道章末练习</strong>。讲授提问、图示、例题和随堂判断另列，不计入作业。部分讲授条目依据原页小标题整理，不是新增题。本次只整理题面，不另写答案；老师在原页给出的示例保留原貌。</p>
<form class="filters" id="filters" hidden><label>搜题面或概念<input id="kw" type="search" autocomplete="off" placeholder="如：ESCR、色度、Lyra"></label><label>章节<select id="ch"><option value="">全部章节</option>''')
parts.extend(f'<option value="{i}">{i:02} · {H(c[0])}</option>' for i,c in enumerate(chapters,1))
parts.append('''</select></label><label>资料类型<select id="ty"><option value="">全部类型</option><option value="homework">课后作业＋章末练习</option>''')
types=['课后作业','章末练习','课堂练习','随堂判断','讲授提问','演示与读图','课内例题']
parts.extend(f'<option value="{t}">{t}</option>' for t in types)
parts.append('''</select></label><button type="reset">重置</button></form><p class="results" id="results" aria-live="polite"></p><div class="q-list">''')
for c in range(1,9):
 lst=qs[str(c)];assign=sum(it['t']=='课后作业' for it in lst);end=sum(it['t']=='章末练习' for it in lst)
 s=(f'课后 {assign} 题' if assign else '无单列课后作业') + (f' · 章末练习 {end} 道' if end else '')
 parts.append(f'<details class="q-group" data-ch="{c}" id="questions-{c:02}"'+(' open' if c==1 else '')+f'><summary><span><small>CH {c:02}</small>　{H(chapters[c-1][0])}</span><span class="group-count">{s}</span></summary><ul>')
 for ix,it in enumerate(lst,1):
  t,p,q=it['t'],it['p'],it['q']
  style=' homework' if t in ['课后作业','章末练习'] else ''
  parts.append(f'<li class="question" data-t="{H(t)}" id="q{c:02}-{ix:02}"><div><span class="chip{style}">{H(t)}</span><p>{H(q)}</p></div>{rl(c,p)}</li>')
 parts.append('</ul></details>')
parts.append('''</div></section><section id="projects"><div class="sec-head"><div><p class="eyebrow">03　/　PROJECTS</p><h2>课程项目</h2></div></div><details class="project-box"><summary>展开 6 项任务与原始要求</summary><p>按课程项目要求表原顺序记录，不附实现方案。</p><ol>''')
for i,(n,r) in enumerate(D['projects'],1):parts.append(f'<li><small>项目 {i:02}</small><h3>{H(n)}</h3><p>{H(r)}</p></li>')
parts.append('''</ol></details></section><section id="exam"><div class="sec-head"><div><p class="eyebrow">04　/　ASSESSMENT</p><h2>考试与考核</h2></div></div><div class="exam"><article><span class="chip homework">老师已说明</span><h3>100 分钟 · 简答题、分析题</h3><p>内容涉及课程知识与课程项目。项目具体问什么并未确定；“对技术的认识或看法”是复习方向，不是已公布的题目。</p></article><article><span class="chip">绪论 · 教学安排</span><h3>平时 15 分 · 项目 25 分 · 考试 60 分</h3><p>项目与实验 4 学时，5–6 人一组；项目内部的成果检查和项目报告各占 50%。课件用“随堂考 2 学时”描述教学安排，实际考试按老师说明的 100 分钟。</p>'''+rl(1,3)+'</article></div></section>')
parts.append('''<section id="reference" class="reference"><h2>资料说明</h2><p>资料来自本课程提供的八份 PDF。公开学习版沿用原课件页序；为避免公开个人联系方式，第 1 份第 1 页替换为说明页，后续页码不变。每条问题均链接到本课件，不按印刷页脚编号跳转。</p><p>下一阶段另行整理答案：六位分别通读相关章节、各自完成整套题，再对同一份汇总稿逐题互查。本页不是答案册。</p></section><footer><a href="courses.html">← 全部科目</a><a href="#main">回到顶部 ↑</a></footer></main><script defer src="digital-av.js"></script>''')
(SITE/'digital-av.html').write_text(close(''.join(parts)))
reader=head('课件逐页阅读',True)+'''<main id="main" class="reader"><header class="reader-head"><a href="digital-av.html#learning">← 课程书架</a><p class="eyebrow">LECTURE READER</p><h1 id="rtitle">课件逐页阅读</h1></header><div class="r-tools"><label>章节 <select id="r-ch">'''
reader+=''.join(f'<option value="{i}">{i:02} · {H(c[0])}</option>' for i,c in enumerate(chapters,1))
reader+='''</select></label><div class="paging"><button id="prev" aria-label="上一页">上一页</button><label for="rp">PDF 页</label><input type="number" min="1" id="rp" inputmode="numeric"><span id="rmax"></span><button id="go" aria-label="跳到输入的页">前往</button><button id="next" aria-label="下一页">下一页</button></div><a id="open-pdf" href="digital-av-assets/ch01.pdf">单独打开 PDF</a></div><span class="r-status" id="status" role="status">正在准备阅读器…</span><div id="frame" class="slide-frame"><canvas id="canvas" aria-label="原课件页面"></canvas></div><div class="r-foot"><a id="questions-link" href="digital-av.html#questions">本章问题索引</a><a id="dl" href="digital-av-assets/ch01.pdf" download>下载本章 PDF</a></div><noscript>此阅读器需要 JavaScript；请返回课程书架，点击各章“下载 PDF”。</noscript></main><script src="digital-av-reader.js" defer></script>'''
(SITE/'digital-av-reader.html').write_text(close(reader))
