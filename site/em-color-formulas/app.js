(()=>{'use strict';
const $=s=>document.querySelector(s), sections=[...document.querySelectorAll('.chapter')], cards=[...document.querySelectorAll('.card')], byId=new Map(cards.map(e=>[e.id,e]));
const filter=$('#filters'),chapter=$('#chapter'),color=$('#color'),search=$('#search'),mode=$('#mode'),count=$('#count'),empty=$('#empty');if(!filter||!mode)return;
let test=false,shown=new Set();const url=new URL(location.href),norm=s=>(s||'').trim().toLowerCase().replace(/\s+/g,'');
// Only scale within a readable range. Beyond that, use the formula's own scroller.
const formulaRows=[...document.querySelectorAll('.eq')].map(row=>({row,math:row.querySelector('math'),hint:row.nextElementSibling}));
let pendingFit=0,formulaRegionWidth=-1;
function scheduleFit(){if(!pendingFit)pendingFit=requestAnimationFrame(fitEquations);}
function fitEquations(){
 pendingFit=0;
 const visible=formulaRows.filter(x=>x.math&&x.row.clientWidth>0);
 for(const {row} of visible)row.style.removeProperty('--eq-font-size');
 const sizes=visible.map(({row,math})=>{
  const shell=getComputedStyle(row),excess=Number.parseFloat(shell.paddingLeft)+Number.parseFloat(shell.paddingRight);
  const width=row.clientWidth-excess, natural=math.getBoundingClientRect().width;
  const preferred=Number.parseFloat(getComputedStyle(math).fontSize);
  const candidate=Math.floor(100*(width-1.2)*preferred/natural)/100;
  return natural>width+0.25&&candidate>=Math.min(preferred,Math.max(15.1,preferred*0.83))?candidate:0;
 });
 visible.forEach(({row},i)=>{if(sizes[i])row.style.setProperty('--eq-font-size',sizes[i]+'px');});
 const overflow=visible.map(({row})=>row.scrollWidth>row.clientWidth+1);
 visible.forEach(({row,hint},i)=>{
  const needsScroll=overflow[i];
  if(!needsScroll||row.dataset.scrollable!=='true')row.scrollLeft=0;
  row.dataset.scrollable=String(needsScroll);
  row.tabIndex=needsScroll?0:-1;
  row.setAttribute('aria-label',needsScroll?'公式，向右滑动查看剩余部分':'公式');
  if(hint?.classList.contains('eq-hint'))hint.hidden=!needsScroll;
 });
}
window.addEventListener('resize',scheduleFit);
if(document.fonts?.ready)document.fonts.ready.then(scheduleFit);
if('ResizeObserver' in window)new ResizeObserver(([entry])=>{
 const width=entry?.contentRect.width;
 if(width!==formulaRegionWidth){formulaRegionWidth=width;scheduleFit();}
}).observe(document.querySelector('main'));
function choose(el,v){if([...el.options].some(o=>o.value===v))el.value=v;}
function applyLocation(){const u=new URL(location.href);choose(chapter,u.searchParams.get('c')||'');choose(color,u.searchParams.get('color')||'');search.value=u.searchParams.get('q')||'';test=u.searchParams.get('mode')==='recall';shown.clear();let target='';try{target=decodeURIComponent(u.hash.slice(1))}catch(e){}const a=byId.get(target);if(a){if(chapter.value&&chapter.value!==a.dataset.ch)chapter.value='';if(color.value&&color.value!==a.dataset.color)color.value='';if(search.value&&!norm(a.textContent).includes(norm(search.value)))search.value='';if(test)shown.add(a.id);}draw();if(a){for(const row of a.querySelectorAll('.eq'))row.scrollLeft=0;requestAnimationFrame(()=>a.scrollIntoView({block:'start',inline:'nearest'}));}}
function sync(){const u=new URL(location.href);u.search='';u.hash='';for(const [key,val] of [['c',chapter.value],['color',color.value],['mode',test?'recall':''],['q',search.value.trim()]])if(val)u.searchParams.set(key,val);history.replaceState(null,'',u);draw();}
function state(a){const peek=a.querySelector('.peek'),ans=a.querySelector('.answer'),on=shown.has(a.id);peek.hidden=!test;peek.setAttribute('aria-expanded',String(!test||on));peek.textContent=on?'收起答案':'显示答案';ans.hidden=test&&!on;}
function draw(){let n=0;mode.setAttribute('aria-pressed',String(test));mode.textContent=test?'退出自测':'遮住答案自测';for(const a of cards){const show=(!chapter.value||chapter.value===a.dataset.ch)&&(!color.value||color.value===a.dataset.color)&&(!norm(search.value)||a.dataset.terms.includes(norm(search.value)));a.hidden=!show;if(show)n++;state(a);}for(const s of sections)s.hidden=![...s.querySelectorAll('.card')].some(a=>!a.hidden);count.textContent='当前显示 '+n+' 条'+(test?' · 先凭标题默写，再核对公式与适用条件。':' · 打开原页可核对老师标记的位置。');empty.hidden=n>0;scheduleFit();}
for(const el of [chapter,color])el.addEventListener('change',()=>{shown.clear();sync()});search.addEventListener('input',sync);mode.addEventListener('click',()=>{test=!test;shown.clear();sync()});$('#reset').addEventListener('click',()=>{chapter.value='';color.value='';search.value='';shown.clear();sync()});document.addEventListener('click',e=>{if(!e.target.matches('.peek'))return;const a=e.target.closest('.card');shown.has(a.id)?shown.delete(a.id):shown.add(a.id);state(a);scheduleFit();});window.addEventListener('popstate',applyLocation);window.addEventListener('hashchange',applyLocation);filter.hidden=false;applyLocation();})();
