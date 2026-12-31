#!/usr/bin/env node
'use strict';
// Render once, with mathjax-full 3.2.2 and marked installed as for week 10–11.
// Static SVG uses a page-local glyph cache; no external math service at read time.
const fs=require('node:fs'), path=require('node:path'),{marked}=require('marked');
const {mathjax}=require('mathjax-full/js/mathjax.js'),{TeX}=require('mathjax-full/js/input/tex.js'),{SVG}=require('mathjax-full/js/output/svg.js'),{liteAdaptor}=require('mathjax-full/js/adaptors/liteAdaptor.js'),{RegisterHTMLHandler}=require('mathjax-full/js/handlers/html.js');
for(const [dir,name] of [['base','Base'],['ams','Ams'],['newcommand','Newcommand']]) require('mathjax-full/js/input/tex/'+dir+'/'+name+'Configuration.js');
const {definitions}=require('./em-textbook-notation.cjs');
const root=path.resolve(__dirname,'..'),adaptor=liteAdaptor(); RegisterHTMLHandler(adaptor);
const escape=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
const qs=[
 {id:'q642',n:'6.4-2',t:'斜入射：场、反射功率与布儒斯特角',pg:'教材印刷 P196（PDF P213）',src:'教材 P187–190，式（6.3-19）～（6.3-25）、例 6.3-2、式（6.4-3）',slides:[[6,52,'折射定律'],[6,56,'平行极化的场方向'],[6,57,'平行极化系数'],[6,60,'法向功率'],[6,63,'布儒斯特角']]},
 {id:'q643',n:'6.4-3',t:'介质棒：怎样让任意入射角都能导波？',pg:'教材印刷 P196–197（PDF P213–214）',src:'教材 P190 与 P193–194，临界角、光纤接收角及式（6.4-17）',slides:[[6,52,'折射定律'],[6,65,'临界角'],[6,66,'全反射条件'],[6,71,'光纤接收角例题']]},
 {id:'q723',n:'7.2-3',t:'电基本振子：从一个方向的场求总辐射功率',pg:'教材印刷 P218（PDF P235）',src:'教材 P203、P205–206，式（7.2-9）、（7.2-11）、（7.2-13）与例 7.2-1',slides:[[7,15,'电流元远区场'],[7,20,'半功率方向'],[7,21,'球面积分'],[7,23,'偏离最大方向的场量例题'],[7,24,'辐射功率例题']]}
];
const file={copy:'em-week16-answers.html',steps:'em-week16-homework.html'};
for(const mode of ['copy','steps']){
 const copy=mode==='copy',other=copy?'steps':'copy';
 const svg=new SVG({fontCache:'global'}),input=new TeX({packages:['base','ams','newcommand'],formatError(_j,e){throw e;}});
 const doc=mathjax.document('',{InputJax:input,OutputJax:svg});
 const functionCache=new Map();
 function render(md){
   const formulas=[];md=md.replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g,(_,block,inline)=>{let i=formulas.length;formulas.push([block??inline,block!==undefined]);return 'W16TEX'+i+'END'});
   let html=marked.parse(md.trim(),{gfm:true,breaks:false});
   formulas.forEach(([exp,display],i)=>{
    let src=exp.trim(); const key=String(display)+src;
    let math=functionCache.get(key);
    if(!math){
     const out=adaptor.outerHTML(doc.convert(definitions+src,{display}));
     if(out.includes('data-mml-node="merror"')||/<text\b/.test(out))throw Error('Bad formula '+src);
     const tag=display?'div':'span';
     math='<'+tag+' class="math '+(display?'block':'inline')+'" role="math" aria-label="'+escape(src)+'"'+(display?' tabindex="0"':'')+'>'+out.replace(/<svg /,'<svg aria-hidden="true" ')+'</'+tag+'>';
     functionCache.set(key,math)
    }
    const p='W16TEX'+i+'END';html=display?html.replace('<p>'+p+'</p>',math).replace(p,math):html.replace(p,math);
   });return html;
 }
 let cards='';
 for(const q of qs){
  const raw=fs.readFileSync(path.join(root,'docs/em-week16/'+q.id+'.md'),'utf8');let a=raw.match(/^:::stem\s*([\s\S]*?)\n:::copy\s*([\s\S]*?)\n:::steps\s*([\s\S]*)$/);if(!a)throw Error('sections '+q.id);
  const label=copy?'看这题每一步怎么算':'打开这题可抄版';
  let figure='<figure class="scan"><a href="em-week16-assets/'+q.id+'.webp"><img alt="教材 '+q.n+' 原题截图，可点开原尺寸。完整题干已在上方排印。" src="em-week16-assets/'+q.id+'.webp"></a><figcaption>教材 '+q.n+' 原题局部 · 点图放大</figcaption></figure>';
  if(q.id==='q643')figure+='<figure class="diagram"><a href="em-week16-assets/fig65.webp"><img src="em-week16-assets/fig65.webp" alt="教材题图6-5：射线从左端面进入棒内，在上、下侧壁折返。空气中为θ₀，内部对端面水平法线为θ₂，对侧壁竖直法线为θ₁。"></a><figcaption>教材题图 6-5 · 看清两条相互垂直的法线</figcaption></figure>';
  cards+='<article id="'+q.id+'"><div class="meta">'+q.pg+'</div><h2>'+q.n+'　'+q.t+'</h2><a class="other" href="'+file[other]+'#'+q.id+'">'+label+' →</a><section class="stem"><h3>题目</h3>'+render(a[1])+figure+'</section><section class="work" id="'+q.id+'-'+(copy?'answer':'steps')+'"><h3 class="section-label">'+(copy?'可直接手写':'逐步推导')+'</h3>'+render(a[copy?2:3])+'</section><aside class="sources"><strong>对照课本与课件</strong><p>'+q.src+'。</p><div>'+q.slides.map(([ch,p,t])=>'<a href="ppt'+ch+'.html#p'+String(p).padStart(2,'0')+'">第'+ch+'章 P'+p+' · '+t+' ↗</a>').join('')+'</div></aside><a class="up" href="#top">回题号目录 ↑</a></article>';
 }
 const dict=adaptor.outerHTML(svg.pageElements(doc)).replace('style="display: none;"','style="position:absolute;width:0;height:0;overflow:hidden"').replace('style="display: none"','style="position:absolute;width:0;height:0;overflow:hidden"');
 const title='第16周 · 电磁场三题'+(copy?'可抄答案':'逐步解析');
 const nav='<nav class="local" aria-label="本次作业"><a href="ppt.html#homework">电磁场作业目录</a><a href="'+file.copy+'"'+(copy?' aria-current="page"':'')+'>可抄版</a><a href="'+file.steps+'"'+(!copy?' aria-current="page"':'')+'>逐步解析</a></nav>';
 let main='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><link rel="stylesheet" href="em-week16.css?v=1"></head><body>'+dict+'<main id="top">'+nav+'<header><p class="kicker">电磁场与波 · 第 16 周</p><h1>'+title+'</h1><p>'+(copy?'先核对原题，再抄解答。每道题都能单独跳到完整推导。':'按课本先定方向和角度，再代公式。每个反射负号、临界不等号、场幅和功率的关系都对应到具体一步。')+'</p><div class="toc">'+qs.map(q=>'<a href="#'+q.id+'"><b>'+q.n+'</b><span>'+q.t+'</span></a>').join('')+'</div></header>'+cards+'<footer>依据钟顺时《电磁场与波》第 2 版及本课第 6、7 章讲义；本批次与以往作业分别保留。</footer></main></body></html>\n';
 fs.writeFileSync(path.join(root,'site',file[mode]),main);
 console.log(file[mode],functionCache.size+' distinct equations',Buffer.byteLength(main)+' bytes');
}
