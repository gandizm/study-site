"""Build the digital video/audio course page (unified source/answer index and completed chapter answers)."""
import json, re, html
from pathlib import Path
from urllib.parse import quote
H=lambda s:html.escape(str(s),quote=True)
ROOT=Path(__file__).resolve().parents[1]; SITE=ROOT/'site'
D=json.loads((SITE/'digital-av-assets/manifest.json').read_text())
chapters=D['chapters']; qs=D['questions']
answer_files={}
for ch in range(1,9):
 file=SITE/f'digital-av-assets/answers-{ch:02}.json'
 if file.exists():
  A=json.loads(file.read_text())
  assert [it['id'] for it in A]==[f'q{ch:02}-{n:02}' for n in range(1,len(qs[str(ch)])+1)]
  answer_files[ch]=A
nready=len(answer_files)
assert list(answer_files)==list(range(1,nready+1)), 'Chapters must be completed in order'
status_label=(f'第 1–{nready} 章答案已完成' if nready>1 else '第 1 章 · 绪论答案已完成')
status_note=f'目前已复审 {sum(len(x) for x in answer_files.values())} 条题目/课堂资料。'+('其他章节将逐章继续。' if nready<8 else '全部八章均已完成。')
status_link=('打开第 '+str(nready)+' 章答案')
def rd(c,p=1):return f'digital-av-reader.html?ch={c:02d}&amp;p={p}'
def pdf(c):return f'digital-av-assets/ch{c:02d}.pdf'
def rl(c,p,label=None):return f'<a class="src" href="{rd(c,p)}">{H(label or f"原页 P{p}")}<span aria-hidden="true"> ↗</span></a>'
def head(title,reader=False):
 return '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#12464b"><title>'+H(title)+' · 课程伴学</title><link rel="stylesheet" href="digital-av.css"></head><body class="'+('reader-body' if reader else 'av-course')+'"><a class="skip" href="#main">跳到正文</a>'
def close(s):return s+'</body></html>\n'
def prose(s):
 return ''.join('<p>'+H(p)+'</p>' for p in re.split(r'(?=[①②③④⑤⑥⑦⑧⑨])',s) if p.strip())
parts=[head(D['title']),'''<main id="main" class="shell"><header class="hero"><div class="hero-copy"><p class="eyebrow">COURSE 01　/　DIGITAL VIDEO &amp; AUDIO</p><h1>数字视音频<br>技术与应用<span>A</span></h1><p class="lead">从一帧画面和一段声音出发，沿着采集、压缩、复用和播放读完这门课。找作业，直接从题目回到老师出题的那一页。</p><div class="actions"><a class="primary" href="digital-av-index.html">统一课件与问题索引</a><a class="secondary" href="digital-av-index.html?view=homework">找课后题</a></div></div><aside class="lesson-map" aria-label="课程主线"><small>COURSE MAP</small><b>采集与感知</b><i>↓</i><b>表示与压缩</b><i>↓</i><b>复用与传输</b><i>↓</i><b>系统与应用</b></aside></header>
<nav class="av-nav" aria-label="本科资料"><a href="#learning">八章课件</a><a href="#questions">问题索引</a><a href="#projects">项目要求</a><a href="#exam">考试信息</a></nav>
<section id="learning"><div class="sec-head"><div><p class="eyebrow">01　/　LECTURES</p><h2>课件书架</h2></div><span>8 份 · 共 444 页</span></div><p class="subtitle">打开整章可以连续翻页；全部小节与题目统一在一套索引中，不再重复维护两份目录。页数指 PDF 中的实际页序，不一定等于幻灯片角上的数字。</p><div class="shelf">''']
for i,(name,n,sections,*other) in enumerate(chapters,1):
 sec=''.join(f'<li>{rl(i,start,title)}<span>P{start}–{end}</span></li>' for start,end,title in sections)
 note=f'<small>{H(other[0])}</small>' if other else ''
 parts.append(f'<article class="chapter" id="ch{i:02}"><div class="ch-no">CHAPTER {i:02}<span>{n} 页</span></div><h3>{H(name)}</h3><div class="ch-actions"><a class="read" href="{rd(i)}">打开课件 →</a><a href="{pdf(i)}" download>下载 PDF</a></div><p class="ix-note"><a href="digital-av-index.html?ch={i}#questions-{i:02}">本章统一目录、题目及答案 →</a></p>{note}</article>')
parts.append(f'''</div></section><!-- study-homework:start --><!-- study-homework:end -->
<section id="questions"><div class="sec-head"><div><p class="eyebrow">02　/　MASTER INDEX</p><h2>统一课件与问题索引</h2></div></div><p class="subtitle">43 道课后作业＋5 道章末练习，讲授提问、例题、读图和随堂判断另列；全部资料的章节、小节、题目和原PDF页码收在同一份可折叠索引。查纸质答案，请按索引中的“答页”翻 59 页《PPT 问答全编》。</p><div class="hub-index-banner"><div><strong>{H(status_label)}</strong><p>{H(status_note)}</p></div><a href="digital-av-answers-{nready:02}.html">{H(status_link)}</a></div><div class="actions" style="margin-top:12px"><a class="primary" href="digital-av-index.html">查看统一索引</a><a class="secondary" href="digital-av-index.html?view=homework">仅作业和章末练习</a></div></section><section id="projects"><div class="sec-head"><div><p class="eyebrow">03　/　PROJECTS</p><h2>课程项目</h2></div></div><details class="project-box"><summary>展开 6 项任务与原始要求</summary><p>按课程项目要求表原顺序记录，不附实现方案。</p><ol>''')
for i,(n,r) in enumerate(D['projects'],1):parts.append(f'<li><small>项目 {i:02}</small><h3>{H(n)}</h3><p>{H(r)}</p></li>')
parts.append('''</ol></details></section><section id="exam"><div class="sec-head"><div><p class="eyebrow">04　/　ASSESSMENT</p><h2>考试与考核</h2></div></div><div class="exam"><article><span class="chip homework">老师已说明</span><h3>100 分钟 · 简答题、分析题</h3><p>内容涉及课程知识与课程项目。项目具体问什么并未确定；“对技术的认识或看法”是复习方向，不是已公布的题目。</p></article><article><span class="chip">绪论 · 教学安排</span><h3>平时 15 分 · 项目 25 分 · 考试 60 分</h3><p>项目与实验 4 学时，5–6 人一组；项目内部的成果检查和项目报告各占 50%。课件用“随堂考 2 学时”描述教学安排，实际考试按老师说明的 100 分钟。</p>'''+rl(1,3)+'</article></div></section>')
parts.append(f'''<section id="reference" class="reference"><h2>资料说明</h2><p>资料来自本课程提供的八份 PDF。公开学习版沿用原课件页序；为避免公开个人联系方式，第 1 份第 1 页替换为说明页，后续页码不变。每条问题均链接到本课件，不按印刷页脚编号跳转。</p><p>答题按章节依次完成：每章独立全套作答并复审，不跨章提前整理。{H(status_note)}</p></section><footer><a href="courses.html">← 全部科目</a><a href="#main">回到顶部 ↑</a></footer></main><script defer src="digital-av.js"></script>''')
(SITE/'digital-av.html').write_text(close(''.join(parts)))
reader=head('课件逐页阅读',True)+'''<main id="main" class="reader"><header class="reader-head"><a href="digital-av.html#learning">← 课程书架</a><p class="eyebrow">LECTURE READER</p><h1 id="rtitle">课件逐页阅读</h1></header><div class="r-tools"><label>章节 <select id="r-ch">'''
reader+=''.join(f'<option value="{i}">{i:02} · {H(c[0])}</option>' for i,c in enumerate(chapters,1))
reader+='''</select></label><div class="paging"><button id="prev" aria-label="上一页">上一页</button><label for="rp">PDF 页</label><input type="number" min="1" id="rp" inputmode="numeric"><span id="rmax"></span><button id="go" aria-label="跳到输入的页">前往</button><button id="next" aria-label="下一页">下一页</button></div><a id="open-pdf" href="digital-av-assets/ch01.pdf">单独打开 PDF</a></div><span class="r-status" id="status" role="status">正在准备阅读器…</span><div id="frame" class="slide-frame"><canvas id="canvas" aria-label="原课件页面"></canvas></div><div class="r-foot"><a id="questions-link" href="digital-av-index.html">本章问题索引</a><a id="dl" href="digital-av-assets/ch01.pdf" download>下载本章 PDF</a></div><noscript>此阅读器需要 JavaScript；请返回课程书架，点击各章“下载 PDF”。</noscript></main><script src="digital-av-reader.js" defer></script>'''
(SITE/'digital-av-reader.html').write_text(close(reader))


# Unified source/answer index. Source IDs are stable across chapters and future editions.
CTX=json.loads((SITE/'digital-av-assets/question-context.json').read_text())
PAPER=json.loads((ROOT/'scripts/digital-av-qa-pages.json').read_text())
# Anchor these physical pages to the fixed 59-page PPT Q&A book, not browser print pagination.
expected_paper_ids={f'q{ch:02}-{i:02}' for ch in range(1,9) for i in range(1,len(qs[str(ch)])+1)}
assert PAPER['pages'].keys()==expected_paper_ids, 'Check answer-book page mapping when question IDs change'
assert all(isinstance(p,int) and 2<=p<=PAPER['page_count'] for p in PAPER['pages'].values()), 'Invalid physical answer-book page'
title='统一课件与问题索引'
idx=[head(title),'''<main class="shell ix" id="main"><header class="ix-head"><p class="eyebrow">DIGITAL VIDEO &amp; AUDIO · MASTER INDEX</p><h1>统一课件与问题索引</h1><p>每个小节只出现一次。章节和小节先给出原课件位置，问题收在各自小节下。方括号 <b>[ ]</b> 为补充的上下文/速查标题，不是老师原题的新增文字。</p><div class="ix-kpis"><span><b>8</b> 章</span><span><b>444</b> PDF 页</span><span><b>43+5</b> 作业与章末练习</span><span><b>131</b> 索引条目</span></div><p class="ix-note">P 是各章原课件的 PDF 页码；“答页”是 59 页《第 1 至 8 章 PPT 问答全编》（131 条）中该题答案的起始页，不是预测题册页码。课堂引导标题、读图与演示不计入作业；题文沿用上一版整理，方括号中仅为补充索引线索。</p><div class="ix-toolbar"><a href="digital-av.html">← 课程主页</a><a href="digital-av.html#projects">课程项目要求</a><button type="button" id="print-index">打印紧凑目录</button><button type="button" id="print-detail">打印完整题目索引</button></div></header>
<section class="ix-filters" id="filters" hidden><form id="ix-form" class="filters"><label>搜题目或技术名<input id="kw" type="search" autocomplete="off" placeholder="色度、码率、0x000234567..."></label><label>章<select id="ch"><option value="">全部章</option>''']
idx.extend(f'<option value="{i}">{i:02} · {H(c[0])}</option>' for i,c in enumerate(chapters,1))
idx.append('''</select></label><label>题目类型<select id="ty"><option value="">全部课件及题目</option><option value="homework">课后作业与章末练习</option><option value="ready">已完成答案</option>''')
types=['课后作业','章末练习','课堂练习','随堂判断','讲授提问','演示与读图','课内例题']
idx.extend(f'<option value="{t}">{H(t)}</option>' for t in types)
idx.append('''</select></label><button type="reset">重置</button></form><div class="ix-toolbar"><button id="show-sub" type="button">展开全部小节</button><button id="show-questions" type="button">展开全部题目</button><button id="fold-all" type="button">收起</button><p class="results" id="results" aria-live="polite"></p></div></section><p class="print-legend">方括号：补充的速查标题。P：原课件页。答页：59 页《PPT 问答全编》的答案起始页，不是本次网页打印的页码。作业含章末练习。</p><div class="ix-chapters">''')
codes={'课后作业':'作业','章末练习':'章末','课堂练习':'课堂','随堂判断':'判断','讲授提问':'导问','演示与读图':'读图','课内例题':'例题'}
for ch,(name,n,sections,*other) in enumerate(chapters,1):
 rows=qs[str(ch)];h=sum(x['t']=='课后作业' for x in rows);e=sum(x['t']=='章末练习' for x in rows);ready=ch in answer_files
 ans=f'<a class="answer-link" href="digital-av-answers-{ch:02}.html">本章答案</a>' if ready else '<span class="pending">答案未开始</span>'
 idx.append(f'<section class="ix-chapter" data-ch="{ch}" id="questions-{ch:02}"><details class="ix-ch-details"'+(' open' if ch==1 else '')+f'><summary><div><small>CH {ch:02}</small><h2>{H(name)}</h2><span>{n} 页 · {len(rows)} 条 · 作业 {h}'+(f'+{e} 章末练习' if e else '')+f'</span></div><span class="ch-state {("ready" if ready else "")}">{("答案已完成" if ready else "答案未开始")}</span></summary><div class="ix-ch-links"><a href="{rd(ch)}">从本章首页读课件</a><a href="{pdf(ch)}" download>下载PDF</a>{ans}</div><div class="ix-sections">')
 for s,(start,end,sname) in enumerate(sections,1):
  rr=[(i,it) for i,it in enumerate(rows,1) if start<=it['p']<=end]
  idx.append(f'<section class="ix-section" id="section-{ch:02}-{s:02}" data-section="{H(sname)}"><header><h3>{H(sname)}</h3><a class="source-page" href="{rd(ch,start)}">P{start}–{end} ↗</a></header>')
  if rr:
   idx.append(f'<details class="ix-qdetails" data-count="{len(rr)}"><summary>{len(rr)} 条问题/读图 · 展开</summary><ol>')
   for i,it in rr:
    qid=f'q{ch:02}-{i:02}';context=CTX[str(ch)][i-1];qt=it['q']
    # The directly copied first lecture headings are the short text appearing on P19.
    if ch in answer_files:qt=answer_files[ch][i-1]['question'];context=answer_files[ch][i-1]['context']
    source=it['p'];kind=it['t'];tag=codes[kind];answer=(f'<a class="answer-link" href="digital-av-answers-{ch:02}.html#{qid}">答案 ↗</a>' if ready else '<span class="pending">待整理</span>')
    idx.append(f'<li id="{qid}" class="ix-question" data-t="{H(kind)}" data-ready="{str(ready).lower()}"><div class="ix-qnum"><b>{ch:02}-{i:02}</b><span class="kind {("hw" if kind in ("课后作业","章末练习") else "")}" title="{H(kind)}">{tag}</span></div><div class="ix-qtext"><span class="context">[{H(context)}]</span><span class="original">{H(qt)}</span></div><div class="ix-qlinks"><a class="source-page" href="{rd(ch,source)}">P{source} ↗</a>{answer}<span class="paper-page">答页 <b>{PAPER["pages"][qid]}</b></span></div></li>')
   idx.append('</ol></details>')
  else:idx.append('<p class="ix-empty">无单独编目问题 · 直接读课件</p>')
  idx.append('</section>')
 idx.append('</div>'+ (f'<p class="ix-note">{H(other[0])}</p>' if other else '')+'</details></section>')
idx.append('''</div><p class="ix-foot">课件PDF中的题面、图表与原页注释是核对依据。点击“答案”可打开同题号的网页解析；查纸质答案请按“答页”翻《PPT 问答全编》。全编第 1 页是单页速查目录。</p></main><script defer src="digital-av-index.js"></script>''')
(SITE/'digital-av-index.html').write_text(close(''.join(idx)))
for ch,A in answer_files.items():
 # Answer questions are always aligned with the master question IDs and source pages.
 name=chapters[ch-1][0]
 from collections import Counter
 kinds=Counter(x['type'] for x in A)
 kinds_label='、'.join(f'{count} 条{kind}' for kind,count in kinds.items())
 hw_ord=0
 ans=[head(name+' · 课件问题答案'),f'<main class="shell answer-shell" id="main"><header class="ans-head"><p class="eyebrow">CHAPTER {ch:02} · ANSWER BOOK</p><h1>第{ch}章　{H(name)}</h1><p>本章原课件 {chapters[ch-1][1]} 页。按每道题的原题语境、考试答法、理解与容易误解之处分层；先记考试答案，再回原课件细看。方括号是索引补充。</p><div class="ix-toolbar"><a href="digital-av-index.html?ch={ch}">← 本章统一索引</a><a href="{rd(ch)}">翻阅课件</a><button type="button" id="print-answers">打印考试答案</button><button type="button" id="print-analysis">打印含理解解释</button></div><p class="ans-summary">本章已完成：{len(A)} 条资料 · {H(kinds_label)}。打印时默认只保留原题、考试答案与来源页；分析版可另选。查纸质答案，请按统一索引中的“答页”翻 59 页《PPT 问答全编》。</p></header>']
 for i,item in enumerate(A,1):
  it=qs[str(ch)][i-1];ctx=item['context'];qid=item['id']
  orig=item['question'];sour=it['p'];kind=item['type'];badge=(' homework' if kind in ('课后作业','章末练习') else ''); hw_ord+=int(kind=='课后作业')
  ans.append(f'<article id="{qid}" class="ans-item"><header><div class="ans-label"><span class="chip{badge}">{H(kind)}</span><span>题号 {ch:02}-{i:02}</span>{(f"<span>作业汇总编号 {hw_ord}</span>" if kind=="课后作业" else "")}</div><h2><span class="context">[{H(ctx)}]</span> {H(orig)}</h2><a class="source-page" href="{rd(ch,sour)}">原题 PDF P{sour} ↗</a><a class="ix-back" href="digital-av-index.html?ch={ch}#{qid}">回到索引</a></header><section class="exam-answer"><h3>考试可直接答</h3>{prose(item["short"])}')
  if item.get('code'):
   z=item['code'];ans.append(f'<div class="answer-code-title">{H(z.get("title","代码示例"))}</div><pre class="answer-code"><code>{H(z["body"])}</code></pre>')
  if item.get('figure'):
   z=item['figure'];assert (SITE/z['src']).is_file()
   ans.append(f'<figure class="answer-figure{(" question-crop" if z["src"].endswith(".webp") else "")}"><a href="{H(z["src"])}" aria-label="查看完整图示"><img loading="lazy" src="{H(z["src"])}" alt="{H(z["alt"])}"></a><figcaption>{H(z["caption"])} <a href="{H(z["src"])}">放大图示 ↗</a></figcaption></figure>')
  if item.get('flow'):ans.append('<div class="ans-flow">'+''.join(f'<span>{H(t)}</span>'+(' <b aria-hidden="true">→</b> ' if j<len(item['flow'])-1 else '') for j,t in enumerate(item['flow']))+'</div><p class="flow-note">按需接入：存储与检索；处理与分析。</p>')
  ans.append('</section><details class="ans-deep"><summary>理解与分析　<span>含易错点及课件证据</span></summary>')
  for title,body in item['explanation']:ans.append(f'<section class="deep-block"><h3>{H(title)}</h3><p>{H(body)}</p></section>')
  related=''.join(' · '+rl(x['ch'],x['p'],x['label']) for x in item.get('related_sources',[]))
  supplement=''
  for z in item.get('external_sources',[]):
   assert z['url'].startswith('https://')
   supplement+=f'<li><a href="{H(z["url"])}" target="_blank" rel="noopener noreferrer">{H(z["label"])}</a>{(" · "+H(z["note"])) if z.get("note") else ""}</li>'
  supp=('<div class="ans-supplement"><strong>标准补证（不属于课件原文）：</strong><ul>'+supplement+'</ul></div>') if supplement else ''
  ans.append(f'<aside class="ans-caveat"><strong>答题注意</strong><p>{H(item["caveat"])}</p></aside></details><p class="ans-evidence">课件依据：'+ ' · '.join(rl(ch,p,f'P{p}') for p in item['source'])+related+'</p>'+supp+'</article>')

 ans.append('</main><script defer src="digital-av-answer.js"></script>')
 (SITE/f'digital-av-answers-{ch:02}.html').write_text(close(''.join(ans)))

