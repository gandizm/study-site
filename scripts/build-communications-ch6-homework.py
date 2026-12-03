#!/usr/bin/env python3
"""Build Chapter 6 short answers and learning guide. Requires pandoc; no CDN/JS for reading.
Run this script after editing docs/communications-lessons/homework-ch6.json.
Local assets in site/communications-ch6-assets are original, not scans.
"""
import json, re, subprocess
from html import escape
from communications_ch6_waveforms import render_line_codes
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/'site'
DATA=ROOT/'docs'/'communications-lessons'/'homework-ch6.json'
items=json.loads(DATA.read_text(encoding='utf-8'))['problems']
(SITE/'communications-ch6-assets'/'line-codes.svg').write_text(render_line_codes(items[0]['waveform']),encoding='utf-8')
assert [q['n'] for q in items]==[1,7,10,15,17,18]
study='communications-ch6-homework.html'
paper='communications-ch6-answers.html'
txt='communications-ch6-answers.txt'
def attr(s):return escape(str(s),quote=True)
def basic(s):return escape(s).replace('T_B','T<sub>B</sub>')
def md(s):
    v=subprocess.run(['pandoc','-f','markdown+tex_math_dollars-auto_identifiers','-t','html5','--mathml','--wrap=none'],
                     input=s,text=True,capture_output=True,check=True)
    if v.stderr.strip():raise ValueError(v.stderr)
    out=v.stdout
    out=re.sub(r'<p>\s*(<math\b[^>]*display="block".*?</math>)([.。，、;；]?)\s*</p>',r'<div class="eqscroll">\1\2</div>',out,flags=re.S)
    return out.replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>')
def fig(q):
    name=q['fig'];url='communications-ch6-assets/'+name+'.svg'
    assert (SITE/url).exists(),url
    if q.get('figureRevision'):url+='?v='+q['figureRevision']
    return f'<figure class="fig6 {attr(name)}"><a href="{url}" aria-label="打开原尺寸图：{attr(q["title"])}"><img src="{url}" alt="{attr(q["alt"])}" loading="lazy" decoding="async"></a><figcaption>{basic(q["caption"])} <a class="hide-print" href="{url}">查看大图</a></figcaption></figure>'
def qcard(q,short):
    n=q['n']; anchor=f'q{n}'; other=(study if short else paper)+'#'+anchor
    basics='communications-course-redraw.html#'+q['unit']
    if short:
        body=md(q['short'])+(fig(q) if q['paperFigure'] else '')
    else:
        extra=q.get('extraFigure')
        body=(fig(dict(extra,title=q['title'])) if extra else '')+fig(q)+md(q['lesson'])+f'<div class="check6"><strong>自测</strong>　{basic(q["check"])}<details><summary>看答案和理由</summary><p>{basic(q["reveal"])}</p></details></div>'
    label='这道题怎么想' if short else '看本题简洁手写版'
    return (f'<article class="qcard" id="{anchor}" aria-labelledby="{anchor}-title">'
            f'<span class="qtag">6.10.{n} · {attr(q["tag"])}</span><h2 id="{anchor}-title">{basic(q["title"])}</h2>'
            f'<div class="given6"><b>题意</b>　{basic(q["given"])}</div>'
            f'{body}<p class="source6">{basic(q["src"])}</p><div class="qslinks">'
            f'<a href="{other}">{label}</a><a href="{basics}">回看：{basic(q["unitTitle"])}</a><a href="#contents">回题号</a></div></article>')
def page(short):
    mode='简洁手写版' if short else '逐题学习辅导'
    intro=('本页只放作业本需要的步骤和图。第 1、17 题的图可以点开看大图；想弄懂哪一步，点题末的“这道题怎么想”。'
           if short else '把这一章想成一件事：让接收机在该采样的那一刻，分得清发来的是 0 还是 1。先画码型（1），再查邻码会不会串进来（7、10）；有了噪声，算错判概率、看眼图（15、17）；最后用均衡器减轻串扰（18）。')
    choose=lambda name,tag,active:f'<a href="{name}"'+(' aria-current="page"' if active else '')+'>'+tag+'</a>'
    nav=f'<nav class="modenav" aria-label="作业视图">{choose(paper,"简洁手写版",short)}{choose(study,"逐题学习辅导",not short)}<a href="communications-course-redraw.html#ch6-00">整章辅导</a></nav>'
    jump='<nav class="jumpnav" id="contents" aria-label="跳至题号">'+''.join(f'<a href="#q{q["n"]}">6.10.{q["n"]}</a>' for q in items)+'</nav>'
    more=('<div class="tools6"><button type="button" onclick="window.print()">打印手写版</button>'
          f'<a href="{txt}?v={items[0]["figureRevision"]}">纯文字答案</a></div>') if short else ''
    foot='<footer>题号与图号按赵恒凯《现代通信原理》（第2版）§6.10。题意据教材整理，图与推导重新绘制。第六章课件第115页列出前五题，另按本次指定范围加入第18题。</footer>'
    return (f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<meta name="description" content="通信原理第六章六道数字基带传输题：码型、无码间干扰、误码率、眼图和三抽头均衡。"><title>通原第六章 · {mode}</title>'
            '<link rel="stylesheet" href="communications-ch6.css?v=6101-r2"></head><body>'
            f'<a class="skip6" href="#first">跳到作业</a><main id="first" class="ch6 {"paper6" if short else "teach6"}">'
            '<p class="crumb"><a href="courses.html">学习首页</a> / <a href="communications.html">通信原理</a> / 第六章作业</p>'
            f'<header class="hero6"><span class="kicker6">通信原理 · 数字基带传输</span><h1>第六章作业 · {mode}</h1><p class="lead6">{intro}</p>'
            f'{nav}{more}</header>{jump}'+''.join(qcard(q,short) for q in items)+foot+'</main></body></html>\n')
for flag,path in [(True,paper),(False,study)]:(SITE/path).write_text(page(flag),encoding='utf-8')
(SITE/txt).write_text('通信原理 · 第六章数字基带传输 · 简洁手写版\n\n'+'\n\n'.join(x['plain'] for x in items)+'\n',encoding='utf-8')

