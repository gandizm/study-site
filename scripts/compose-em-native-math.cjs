#!/usr/bin/env node
// Preserve semantic MathML, but draw the affected accents with the official
// MathJax v4 TeX engine. Native browser MathML may substitute a half-width glyph.
'use strict';
const fs=require('fs'),path=require('path'),z=require('zlib'),crypto=require('crypto');
const base=path.resolve(__dirname,'..'),dst=path.join(base,'source-parts/em-native-math');
const pages=['em-ch5-practice','em-week1213-homework','em-highlight-formulas','em-hw4-answers','em-hw4'];
const H=x=>crypto.createHash('sha256').update(x).digest('hex');
const pat=/<math\b[\s\S]*?<\/math>/g, ent=x=>x.replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&#(?:39|x27);/gi,"'").replace(/&amp;/g,'&');
const getSource=m=>{const a=m.match(/<annotation\b[^>]*encoding="application\/x-tex"[^>]*>([\s\S]*?)<\/annotation>/);if(!a)throw Error('No TeX source for an accented formula');return ent(a[1]);};
const display=m=>/^<math\b[^>]*display="block"/.test(m),key=m=>H((display(m)?'D':'I')+getSource(m));
const fname=i=>'math.'+String(i+1).padStart(3,'0')+'.b64';
const revision='native-mathjax-4.1.0-newcm-1'; const sitePath=n=>path.join(base,'site',n+'.html');
async function render(){
 const {mathjax}=require('@mathjax/src/js/mathjax.js'),{TeX}=require('@mathjax/src/js/input/tex.js'),{SVG}=require('@mathjax/src/js/output/svg.js'),{liteAdaptor}=require('@mathjax/src/js/adaptors/liteAdaptor.js'),{RegisterHTMLHandler}=require('@mathjax/src/js/handlers/html.js');
 require('@mathjax/src/js/util/asyncLoad/node.js');for(const p of ['base/Base','ams/Ams','newcommand/Newcommand','boldsymbol/Boldsymbol'])require('@mathjax/src/js/input/tex/'+p+'Configuration.js');
 const adaptor=liteAdaptor();RegisterHTMLHandler(adaptor);const tex=new TeX({packages:['base','ams','newcommand','boldsymbol'],formatError(_j,e){throw e;}});
 const {MathJaxNewcmFont}=require('@mathjax/mathjax-newcm-font/js/svg.js'), output=new SVG({fontCache:'none',fontData:MathJaxNewcmFont,dynamicPrefix:path.dirname(require.resolve('@mathjax/mathjax-newcm-font/js/svg/dynamic/script.js')),displayOverflow:'overflow',linebreaks:{inline:false}}), doc=mathjax.document('',{InputJax:tex,OutputJax:output});
 let items={},counts={};for(const page of pages){let ms=[...fs.readFileSync(sitePath(page),'utf8').matchAll(pat)].map(e=>e[0]).filter(m=>/<mover\b/.test(m));counts[page]=ms.length;if(!ms.length)throw Error('Empty accent census '+page);
 for(const m of ms){const k=key(m);if(items[k])continue;const src=getSource(m);let op;try{op=adaptor.outerHTML(await doc.convertPromise(src,{display:display(m)})).replace(/ data-latex="[^"]*"/g,'');}catch(e){throw Error(page+': '+src+' '+e);}
 if(/data-mml-node="merror"|data-c="5C"/.test(op))throw Error('Invalid: '+src);items[k]=op;}}
 fs.mkdirSync(dst,{recursive:true});const b=z.deflateSync(Buffer.from(JSON.stringify(items)),{level:9}),parts=[];for(let i=0;i<b.length;i+=49152){let p=b.subarray(i,i+49152);fs.writeFileSync(path.join(dst,fname(parts.length)),p.toString('base64')+'\n');parts.push(H(p));}
 fs.writeFileSync(path.join(dst,'manifest.json'),JSON.stringify({revision,sha:H(b),parts,counts,distinct:Object.keys(items).length})+'\n');console.log('Packed',counts,'unique',Object.keys(items).length,'bytes',b.length);
}
function apply(){let r=JSON.parse(fs.readFileSync(path.join(dst,'manifest.json'),'utf8'));if(r.revision!==revision||r.parts.length>100)throw Error('Unexpected native math revision');
 const b=Buffer.concat(r.parts.map((v,i)=>{const p=Buffer.from(fs.readFileSync(path.join(dst,fname(i)),'utf8'),'base64');if(H(p)!==v||p.length>49152)throw Error('Invalid native math part');return p;}));if(H(b)!==r.sha)throw Error('Invalid math cache');
 const items=JSON.parse(z.inflateSync(b,{maxOutputLength:60e6}));for(const page of pages){let s=fs.readFileSync(sitePath(page),'utf8'),n=0;if(s.includes('data-em-canonical-math="'+revision+'"'))continue;
 s=s.replace(pat,m=>{if(!/<mover\b/.test(m))return m;let v=items[key(m)];if(!v)throw Error('Outdated cache '+getSource(m));n++;return '<span class="em-canonical'+(display(m)?' em-canonical-display':'')+'"><span class="em-semantic">'+m+'</span><span aria-hidden="true" class="em-drawn">'+v+'</span></span>';});
 if(n!==r.counts[page])throw Error('Missing accents in '+page+' '+n);s=s.replace('<body','<body data-em-canonical-math="'+revision+'"').replace('</head>','<link href="em-printed-math.css?v=1" rel="stylesheet">\n</head>');fs.writeFileSync(sitePath(page),s);console.log(page+' '+n+' official accented equations');}}
(process.argv.includes('--render')?render():Promise.resolve().then(apply)).catch(e=>{console.error(e);process.exitCode=1;});
