#!/usr/bin/env node
// Rebuild with the same, pinned @mathjax/src@4.1.0; normal Pages build is offline.
'use strict';
const fs=require('fs'),path=require('path'),z=require('zlib'),crypto=require('crypto');
const root=path.resolve(__dirname,'..'), dst=path.join(root,'source-parts/em-ch2-notation'), page=path.join(root,'site/em-ch2-homework.html'), notation=require('./em-textbook-notation.cjs');
const H=s=>crypto.createHash('sha256').update(s).digest('hex');
const ent=s=>s.replace(/&quot;/g,'"').replace(/&#(?:39|x27);/gi,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&amp;/g,'&');
const esc=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
const pat=/(<(span|div)\b[^<>]*\bclass="hw-math hw-math-(inline|block|display)"[^<>]*>)\s*(<mjx-container\b[\s\S]*?<\/mjx-container>)\s*(<\/\2>)/g;
const get=(open)=>ent(open.match(/\bdata-tex="([^"]*)"/)[1]), eligible=x=>/\\(?:mathbf|boldsymbol|hat)\b/.test(x)&&!/\\emunit\b/.test(x), key=(n,display)=>H((display?'D':'I')+n), rev=H(notation.companionDefinitions+notation.companionTex.toString());
const pfile=i=>'render.'+('00'+(i+1)).slice(-3)+'.b64';
async function pack(){
 const {mathjax}=require('@mathjax/src/js/mathjax.js'),{TeX}=require('@mathjax/src/js/input/tex.js'),{SVG}=require('@mathjax/src/js/output/svg.js'),{liteAdaptor}=require('@mathjax/src/js/adaptors/liteAdaptor.js'),{RegisterHTMLHandler}=require('@mathjax/src/js/handlers/html.js');
 require('@mathjax/src/js/util/asyncLoad/node.js');for(const p of ['base/Base','ams/Ams','newcommand/Newcommand','boldsymbol/Boldsymbol'])require('@mathjax/src/js/input/tex/'+p+'Configuration.js');
 const adaptor=liteAdaptor();RegisterHTMLHandler(adaptor);const tex=new TeX({packages:['base','ams','newcommand','boldsymbol'],formatError(_j,e){throw e;}});
 const {MathJaxNewcmFont}=require('@mathjax/mathjax-newcm-font/js/svg.js'); const svg=new SVG({fontCache:'none',fontData:MathJaxNewcmFont,dynamicPrefix:path.dirname(require.resolve('@mathjax/mathjax-newcm-font/js/svg/dynamic/script.js'))}), doc=mathjax.document('',{InputJax:tex,OutputJax:svg}),items={};let n=0;
 for(const m of fs.readFileSync(page,'utf8').matchAll(pat)){let old=get(m[1]);if(!eligible(old))continue;let norm=notation.companionTex(old),display=m[3]!=='inline',id=key(norm,display);n++;if(items[id])continue;
 let out=adaptor.outerHTML(await doc.convertPromise(notation.companionDefinitions+norm,{display})).replace('<svg ','<svg aria-hidden="true" ').replace(/ data-latex="[^"]*"/g,'');
 if(/data-mml-node="merror"|data-c="5C"|<text\b.*?fill="red"/.test(out))throw Error('Invalid expression '+old);
 if((out.match(/<path\b[^>]*data-c="222F"/g)||[]).length!==(norm.match(/\\oiint(?![A-Za-z])/g)||[]).length)throw Error('Closed surface integral mismatch: '+old);
 items[id]=out;
 }
 if(n<100)throw Error('Original chapter-two sources needed to rebuild cache');fs.mkdirSync(dst,{recursive:true});let data=z.deflateSync(Buffer.from(JSON.stringify(items)),{level:9}),parts=[];
 for(let off=0;off<data.length;off+=49152){let b=data.subarray(off,off+49152),f=pfile(parts.length);fs.writeFileSync(path.join(dst,f),b.toString('base64')+'\n');parts.push(H(b));}fs.writeFileSync(path.join(dst,'manifest.json'),JSON.stringify({revision:rev,sha:H(data),parts,uses:n})+'\n');console.log(n+' uses / '+Object.keys(items).length+' distinct chapter-two equations packed');
}
function apply(){const r=JSON.parse(fs.readFileSync(path.join(dst,'manifest.json')));if(r.revision!==rev||r.parts.length>100)throw Error('Needs cache rebuild'); const data=Buffer.concat(r.parts.map((h,i)=>{let b=Buffer.from(fs.readFileSync(path.join(dst,pfile(i)),'utf8'),'base64');if(H(b)!==h||b.length>49152)throw Error('Bad cache part '+i);return b;}));if(H(data)!==r.sha)throw Error('Bad complete cache');let items=JSON.parse(z.inflateSync(data,{maxOutputLength:30e6})),n=0,s=fs.readFileSync(page,'utf8');if(s.includes('data-em-official-accents="1"'))return;
 s=s.replace(pat,(all,op,tag,style,body,close)=>{let old=get(op);if(!eligible(old))return all;let norm=notation.companionTex(old),v=items[key(norm,style!=='inline')];if(!v)throw Error('Source changed: '+old);n++;return op.replace(/(aria-label|data-tex)="[^"]*"/g,(_,a)=>a+'="'+esc(norm)+'"')+v+close;});
 if(n!==r.uses)throw Error('Partial legacy chapter coverage: '+n+'/'+r.uses);fs.writeFileSync(page,s.replace('<body','<body data-em-official-accents="1"'));console.log('Legacy chapter-two rendered '+n+' formulas');
}
(process.argv.includes('--render')?pack():Promise.resolve().then(apply)).catch(e=>{console.error(e);process.exitCode=1;});
