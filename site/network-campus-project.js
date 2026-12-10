(function netScripts(){
'use strict';
const get=id=>document.getElementById(id);
const safe=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const h=(id,v)=>get(id).innerHTML=v;
const radio=(id,opts)=>`<select id="${id}">${opts.map((p,i)=>`<option value="${i}">${safe(p)}</option>`).join('')}</select>`;
const check=(id,t,ck)=>`<label><input type="checkbox" id="${id}" ${ck?'checked':''}>${safe(t)}</label>`;
const btn=(t,a)=>`<button type="button" data-do="${a}">${safe(t)}</button>`;
const chip=(t,st)=>`<span class="chip ${st}">${safe(t)}</span>`;
const flow=(arr,i)=>`<ol class="routes">${arr.map((x,j)=>`<li>${chip(x,j===i?'on':j<i?'past':'')}</li>`).join('')}</ol>`;
const field=(k,v)=>`<div class="metric"><b>${safe(k)}</b>${safe(v)}</div>`;
const flag=(t,good)=>`<strong class="${good?'result-good':'result-no'}">${safe(t)}</strong>`;
const line=(s)=>`<div class="readout" role="status">${s}</div>`;
const b=$id=>get($id);
function draw(id,update){get(id).addEventListener('change',update);update()}
const dbits=['主机甲','交换机','主机乙','接甲的线','接乙的线','配置同网地址'];let exist=[false,false,false,false,false,false];
h('lab-desk',`<div class="actions">${dbits.map((t,i)=>btn(t,'d'+i)).join('')}${btn('测试往返','ping')}${btn('清空桌面','reset')}</div><div id="desk-diagram"></div><div id="desk-msg" class="readout" role="status"></div>`);
function desk(msg){const marks=[exist[0],exist[3],exist[1],exist[4],exist[2]];h('desk-diagram',`<ol class="routes">${['主机甲','网线①','交换机','网线②','主机乙'].map((t,i)=>`<li>${chip((marks[i]?'● ':'○ ')+t,marks[i]?'past':'')}</li>`).join('')}</ol><span class="badge">${exist[5]?'地址：甲 .11 / 乙 .12（/24）':'地址待配'}</span>`);h('desk-msg',msg);get('lab-desk').querySelectorAll('button[data-do^="d"]').forEach((x,i)=>{x.setAttribute('aria-pressed',String(exist[i]));x.textContent=(exist[i]?'移除：':'添加：')+dbits[i]});}
desk('空桌面，没有主机、交换机或网线。');
get('lab-desk').onclick=e=>{const a=e.target.dataset.do;if(!a)return;if(a==='reset'){exist.fill(false);return desk('已经清空。先放两台主机与一台交换机，再接各自的线。')}if(a==='ping'){const deficits=dbits.filter((_,i)=>!exist[i]);return desk(deficits.length?flag('暂不通。',false)+'还缺：'+safe(deficits.join('、'))+'。':flag('两次均能往返（模型预期）。',true)+'请求：甲网卡 → 交换机口 1 入、口 2 出 → 乙网卡；应答沿反方向回来。')}const i=Number(a.slice(1));if(!exist[i]&&((i===3&&!(exist[0]&&exist[1]))||(i===4&&!(exist[1]&&exist[2]))||(i===5&&!(exist[0]&&exist[2]))))return desk('缺端点：连一根线要先有对应主机和交换机；给两端配地址要先有两台主机。');exist[i]=!exist[i];if(!exist[0]||!exist[1])exist[3]=false;if(!exist[1]||!exist[2])exist[4]=false;if(!exist[0]||!exist[2])exist[5]=false;desk(safe(dbits[i])+(exist[i]?'已就绪。':'已移除。')+'现在可以测试预测。')};
const switchSteps=[
['起点：两张表都空','（空）','（空）','甲知道乙的 IP，不知道乙的 MAC。暂时没有数据帧入交换机。'],
['甲：广播询问乙的 MAC','甲 → 本侧口','甲 → 上联口','甲的源 MAC 先后从两台交换机的不同端口进来；广播在允许的同一 VLAN 范围内送达乙。'],
['乙：单播回复甲','甲 → 本侧口；乙 → 上联口','甲 → 上联口；乙 → 本侧口','右侧先学乙的位置，左侧随后也学到乙。甲从 ARP 回答中学到乙 MAC。'],
['甲：发回声请求给乙','甲 → 本侧口；乙 → 上联口','甲 → 上联口；乙 → 本侧口','目标已知：左侧送上联，右侧送乙。载荷为 ICMP，去向由外层帧的目的 MAC 决定。'],
['乙：应答交还给甲','甲 → 本侧口；乙 → 上联口','甲 → 上联口；乙 → 本侧口','回复经过右、左两台交换机；两者只交换帧，不消耗 IP 的 TTL。']
];
let si=0;h('lab-switch',`<div>${flow(['甲','左交换机','右交换机','乙'],-1)}</div><div id="sw-output" role="status"></div><div class="actions">${btn('上一步','prev')}${btn('下一帧','next')}${btn('重演','reset')}</div>`);
function sh(){let s=switchSteps[si];h('sw-output',line(`<b>${si+1}/5 · ${s[0]}</b><p>${s[3]}</p>`)+`<div class="metrics">${field('左 · MAC 地址表',s[1])}${field('右 · MAC 地址表',s[2])}</div>`);get('lab-switch').querySelector('[data-do="next"]').disabled=si===4;get('lab-switch').querySelector('[data-do="prev"]').disabled=!si}sh();
get('lab-switch').onclick=e=>{let a=e.target.dataset.do;if(!a)return;si=a==='reset'?0:Math.max(0,Math.min(4,si+(a==='next'?1:-1)));sh()};
h('lab-vlan',`<div class="row">${check('vg','宿舍 VLAN 可以过右端上联',true)}${check('vo','办公 VLAN 可以过右端上联',true)}</div><div id="v-out" role="status"></div>`);draw('lab-vlan',()=>{let a=b('vg').checked,c=b('vo').checked;h('v-out',flow(['终端无标签','Access 判归属','Trunk 带标签','Access 去标签','同组终端'],2)+line(`宿舍：${flag(a?'可达':'不通',a)}　办公：${flag(c?'可达':'不通',c)}。${a&&c?'两组分别可通，但不会互收对方的广播。':a||c?'只有一组不通，另一组可通证明物理上联仍在。':'两个组都过不去；这里两类帧均被白名单排除，不代表物理断线。'}`))});
const routeSets=[
{labels:['甲','同组交换机','乙'],dst:'192.0.2.12',mx:['甲 → 乙','甲 → 乙','甲 → 乙'],tt:[64,64,64],note:['同一 /24，甲以乙的本地 MAC 为目的。','交换机查 MAC 地址表；只交换，不减少 TTL。','乙收到，源/宿 IP 和初始 TTL 均未变。']},
{labels:['甲','宿舍交换通路','网关转发','办公交换通路','乙'],dst:'198.51.100.12',mx:['甲 → 本侧网关','甲 → 本侧网关','对侧网关 → 乙','对侧网关 → 乙','对侧网关 → 乙'],tt:[64,64,63,63,63],note:['目的 IP 在外网段，帧发给甲所选下一跳的网卡。','此阶段即便经过多台交换机，TTL 仍保持。','路由器重新封装。这里显示出接口上的帧与递减后的 TTL。','退出目的 VLAN 的接入口时去标签，包仍发给乙。','乙以自己为目的 IP 接收。应答是另一份包，不能把请求的剩余 TTL 当成应答的初值。']}];
let ri=0;h('lab-route',`<label>目的地 ${radio('r-dest',['同部门主机','另一普通部门主机'])}</label><div id="r-out" role="status"></div><div class="actions">${btn('上一步','prev')}${btn('下一跳 / 下一段','next')}${btn('回到发送端','reset')}</div>`);b('r-dest').value='1';
function rout(){let a=routeSets[+b('r-dest').value];h('r-out',flow(a.labels,ri)+`<div class="metrics">${field('此处的源 / 目的 IP','192.0.2.11 → '+a.dst)}${field('帧的源 / 目的 MAC',a.mx[ri])}${field('IPv4 TTL',a.tt[ri])}</div>`+line(safe(a.note[ri])));get('lab-route').querySelector('[data-do="next"]').disabled=ri===a.labels.length-1;get('lab-route').querySelector('[data-do="prev"]').disabled=!ri}rout();
get('r-dest').onchange=()=>{ri=0;rout()};get('lab-route').onclick=e=>{let a=e.target.dataset.do;if(!a)return;ri=a==='reset'?0:Math.max(0,Math.min(routeSets[+b('r-dest').value].labels.length-1,ri+(a==='next'?1:-1)));rout()};
const zones=['宿舍','办公','图书馆','教学','人事','财务'],ops=['用户主机新连接','公共 Web 请求','公共 FTP 下载','公共服务器回复既有会话','公共服务器向用户新建连接'];
h('lab-policy',`<div class="row"><label>用户所在区 ${radio('p-src',zones)}</label><label>业务 ${radio('p-op',ops)}</label><label id="p-dlabel">对端用户所在区 ${radio('p-dst',zones)}</label></div><div id="p-out" role="status"></div>`);b('p-dst').value='5';
draw('lab-policy',()=>{let z=+b('p-src').value,d=+b('p-dst').value,o=+b('p-op').value;get('p-dlabel').hidden=o!==0;get('p-dlabel').style.display=o===0?'':'none';let ok=o!==4,why='',path=[];if(o===0){ok=z===d||z<4&&d<4;why=z===d?'同一用户区的两台不同主机直接二层互通，不经网关转发策略。':ok?'两端都是普通区。路由器选出接口，并按普通跨区策略允许新连接。':'用户区不同，且至少一端为敏感区。这项跨区新请求未获许可。';path=z===d?[zones[z],'本地交换',zones[d]+'另一台']: [zones[z],'网关策略',zones[d]]}else if(o===4||o===3){why=o===3?'这是假设已有合法会话的回包。允许返回并不授权服务器另起新会话。':'这里模拟服务器主动发起到用户的新会话。项目没有授予这个反向权限。';path=['公共服务器','网关策略',zones[z]]}else{why='所有六个用户区均可使用指定的公共'+(o===1?' Web。':' FTP 下载；控制和被动数据通道都须正常。')+'此项授权不等于服务器区中的所有端口都开放。';path=[zones[z],'网关策略',o===1?'公共 Web':'公共 FTP']}h('p-out',flow(path,1)+line(`${flag(ok?'预期：允许。':'预期：拒绝。',ok)} ${why}`))});
h('lab-services',`<div class="row">${check('ftp-c','控制连接可用',true)}${check('ftp-d','数据连接可用',true)}${check('ftp-h','收到的文件与样本一致',true)}</div><div id="ftp-out" role="status"></div>`);draw('lab-services',()=>{let c=b('ftp-c').checked,d=b('ftp-d').checked,g=b('ftp-h').checked;let n=!c?0:!d?1:!g?2:3;h('ftp-out',flow(['控制连接 / 登录','被动数据连接','接收并校验字节','下载通过'],n)+line([flag('控制阶段未过。',false)+'后面的列目录与下载没有开始。',flag('可登录，无法取得目录或文件。',false)+'控制通道正常不代表数据通道通。',flag('收到了文件，但验收不通过。',false)+'比对长度和摘要，避免把不完整或错误内容当成功。',flag('应用事务通过。',true)+'成功连接、取回数据，长度和摘要也都相符。'][n]))});
const stages=[['规划','读部门/服务规划和独立的预期矩阵。','不重叠的网段、合法的编号、互通方向。尚未建网。'],['建网','映射为主机、交换机、网线、VLAN/网关。','节点清单、接口/路由。拓扑存在不代表应用能用。'],['服务','再加载访问策略并启动应用。','服务监听与正常请求内容。只见进程不等于业务完整。'],['验收','比对有向通信结果、服务下载与正反对照。','区分预期拒绝和意外失败，并记录范围。'],['收尾','只停止本次实例，保存结果。','本次虚拟接口/桥已回收；仍能核对本轮证据。']];
h('lab-pipeline',`<label>运行阶段 ${radio('stages',stages.map(x=>x[0]))}</label><div id="st-out" role="status"></div>`);draw('lab-pipeline',()=>{let i=+b('stages').value,s=stages[i];h('st-out',flow(stages.map(x=>x[0]),i)+line('<b>'+s[1]+'</b><p>可以核对：'+s[2]+'</p>'))});
h('lab-scale',`<label>新增用户 ${radio('scale-n',['0 人','1 人','2 人 · 对应本项目','4 人','8 人'])}</label><div id="scale-out" role="status"></div>`);b('scale-n').value='2';draw('lab-scale',()=>{let n=[0,1,2,4,8][+b('scale-n').value],a=12+n,delta=a*(a-1)-132;h('scale-out',`<div class="metrics">${field('用户总数',a+' 人')}${field('全部有向主机对',a+' × '+(a-1)+' = '+(a*(a-1)))}${field('新增有向主机对',delta+' 对')}</div>`+line(`新增→原有 ${n*12} 对，原有→新增 ${n*12} 对，新用户彼此 ${n*(n-1)} 对。每对再分 ICMP、TCP：新增矩阵项 ${2*delta} 项。${n===2?'这对应项目的 100 项扩容矩阵；217/217 还包括其他检查。':'这是计算推演，不是另一次实验记录。'}`))});
h('lab-perf',`<div class="row"><label>比较内容 ${radio('perf-mode',['限速与接收吞吐','每方向附加时延与 RTT'])}</label><label>场景 ${radio('perf-sc',['10 Mbit/s','50 Mbit/s','100 Mbit/s'])}</label></div><div id="perf-out" role="status"></div>`);
const chart=(label,value,max,unit,col,digits)=>`<div class="chartrow"><span>${label}</span><span class="track"><span class="bar ${col}" style="display:block;width:${100*value/max}%"></span></span><strong>${value.toFixed(digits)} ${unit}</strong></div>`;
function perf(){let m=+b('perf-mode').value,i=+b('perf-sc').value;let l=[10,50,100][i],v=[9.550,47.832,95.564][i],d=[0,5,20][i],r=[.128,10.253,40.271][i];h('perf-out',m?chart('每方向附加',d,45,'ms','',0)+chart('往返测量',r,45,'ms','actual',3)+line(`图的横轴为 0–45 ms。此设置对去程、回程分别生效；近似关系：RTT ≈ 原有 RTT + 2 × ${d} ms。`):chart('配置上限',l,100,'Mbit/s','',0)+chart('有效吞吐',v,100,'Mbit/s','actual',3)+line('图的横轴为 0–100 Mbit/s。比较的是三轮平均的 TCP 接收吞吐与链路设置；不要把线路上所有比特都当成应用数据。'))}
b('perf-mode').onchange=()=>{let i=+b('perf-mode').value;get('perf-sc').innerHTML=(i?['0 ms','5 ms','20 ms']:['10 Mbit/s','50 Mbit/s','100 Mbit/s']).map((s,j)=>`<option value="${j}">${s}</option>`).join('');b('perf-sc').value='1';perf()};b('perf-sc').onchange=perf;b('perf-sc').value='1';perf();
})();