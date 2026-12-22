# -*- coding: utf-8 -*-
# v9：比價計算器加入「生活情境」快速鍵（不限制單位）＋「每天用多少」算每天／每月花費
CSS += r"""
.scenes{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.scenes button{background:#fff;color:var(--ink);border:1.5px solid var(--line);border-radius:14px;padding:8px 12px;font-size:14px;font-weight:600;min-height:44px;white-space:nowrap}
.scenes button.on,.scenes button:hover{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-2)}
.tip{background:var(--warm-soft);border-radius:12px;padding:10px 12px;font-size:14px;margin:0 0 12px;color:#7a3f00}
"""
T = {t["slug"]: t for t in TOOLS}
T["unit-price"].update(
 short="買菜、保養品、保健食品，哪個划算",
 title="比價計算機｜買菜、保養品、保健食品、尿布哪個划算，算出每天每月花多少（台斤、公升自動換算）",
 desc="市場、超市、藥妝店、量販店、網購的價格放在一起比：選個生活情境快速開始，或自己選單位（台斤、公克、毫升、片、顆……）。連第二件 6 折、買二送一都算進去，還能算出每天、每個月要花多少錢。",
 body=r"""
<div id="upapp" data-custom>
<div class="step"><b>1</b>要比什麼？</div><p class="sub" style="margin:-4px 0 10px">選一個生活情境快速開始，也可以略過直接填</p>
<div class="scenes" id="scenes"></div>
<div class="tip" id="tip" style="display:none"></div>
<div class="step"><b>2</b>填上商品</div>
<div id="items"></div>
<p style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="ghost" id="additem">＋ 再加一個商品</button><button type="button" class="plain" id="clritems">清空</button></p>
<div class="step"><b>3</b>每天用多少？</div><p class="sub" style="margin:-4px 0 10px">選填，填了會算出每天、每個月要花多少</p>
<div class="row"><div><label for="daily">每天大約用</label><div class="qty"><input id="daily" inputmode="decimal" placeholder="例如 2"><span class="u" id="dailyu">公克</span></div><small class="hint" id="dailyhint">不是每天用的話，可以填平均值，例如一週用 1 次就填 0.14</small></div></div>
<p class="msg" id="umsg"></p>
<div class="result" id="out"><span class="sub">至少填兩個商品的價格和數量。</span></div>
</div>
""",
 script=r"""
const UNITS=[['g','公克','m',1],['kg','公斤','m',1000],['jin','台斤','m',600],['liang','兩','m',37.5],['ml','毫升','v',1],['l','公升','v',1000],
 ['pc','個','c',1],['piece','片','c',1],['sheet','抽','c',1],['pack','包','c',1],['ball','顆','c',1],['roll','捲','c',1],['stick','支','c',1],['bottle','瓶','c',1],['time','次','c',1]];
const UM=Object.fromEntries(UNITS.map(u=>[u[0],u]));const GN={m:'重量',v:'容量',c:'數量'};
const SC=[
 {id:'veg',e:'🥬',n:'買菜、水果',u:'jin',ex:['市場 高麗菜','超市 包裝','網購 產地直送'],tip:'傳統市場常用「台斤」（1 台斤 = 600 公克），超市多標「公克」，每個商品各選各的單位就好。'},
 {id:'meat',e:'🥩',n:'肉品、海鮮',u:'jin',ex:['市場 豬五花','超市 盒裝','量販 大包裝'],tip:'量販大包裝便宜，但記得分裝冷凍；也可以比「去骨」和「帶骨」，帶骨的實際可吃的量比較少。'},
 {id:'milk',e:'🥛',n:'鮮奶、飲料',u:'ml',ex:['超商 鮮奶 936ml','超市 2 公升','量販 箱購'],tip:'936 毫升和 1 公升看起來差不多，換算成每 100 毫升才看得出差別。箱購記得看有效期限。'},
 {id:'tissue',e:'🧻',n:'衛生紙',u:'sheet',ex:['全聯 抽取式','好市多 大串','網購 箱購'],tip:'填一整串的「總抽數」最準：每包抽數 × 包數。也留意每抽大小和層數。'},
 {id:'wash',e:'🧴',n:'洗衣精、沐浴乳',u:'ml',ex:['瓶裝','補充包','網購 組合'],tip:'補充包通常比瓶裝便宜；濃縮洗衣精用量比較少，可以在「每天用多少」填實際用量比較。',d:30,du:'一次洗衣大約 30～40 毫升'},
 {id:'skin',e:'💄',n:'保養品、化妝品',u:'ml',ex:['專櫃 正貨 30ml','藥妝 50ml','免稅店 組合'],tip:'乳霜、粉底類可以改選「公克」。旅行組、小樣、買正貨送贈品都能換算；在「每天用多少」填用量，算出每天、每個月花多少。',d:1,du:'精華液一次大約 0.5～1 毫升'},
 {id:'mask',e:'😷',n:'面膜',u:'piece',ex:['藥妝 單片','一盒 10 片','網購 大包'],tip:'買一盒送幾片、第二盒 6 折，用「促銷」選項就能算進去。',d:0.3,du:'一週敷 2 次大約 0.3 片'},
 {id:'supp',e:'💊',n:'保健食品',u:'ball',ex:['藥局 60 顆','網購 120 顆','好市多 大罐'],tip:'比的是「每天吃的份量要花多少錢」。在「每天用多少」填每天吃幾顆，就算得出每天、每個月的花費；也記得看每顆的有效成分含量。',d:2,du:'依產品標示的每日建議量'},
 {id:'diaper',e:'👶',n:'尿布、濕紙巾',u:'piece',ex:['藥妝 一包','量販 箱購','網購 團購'],tip:'尿布用「片」比最準，不同尺寸的片數不一樣；填每天用幾片，算出每個月的尿布開銷。',d:8,du:'新生兒一天大約 8～10 片'},
 {id:'egg',e:'🥚',n:'雞蛋',u:'ball',ex:['超市 10 顆','市場 一斤','量販 30 顆'],tip:'市場常用「台斤」賣、超市用「顆」賣，兩種單位不能直接比。可以問老闆一台斤大概幾顆，再統一用「顆」來比。'},
 {id:'rice',e:'🍚',n:'米、麵',u:'kg',ex:['超市 2 公斤','量販 5 公斤','產地 10 公斤'],tip:'米開封後要密封保存，家裡吃得少不一定要買最大包。'},
 {id:'pet',e:'🐾',n:'寵物飼料、貓砂',u:'kg',ex:['寵物店 1.5kg','量販 7kg','網購 大包'],tip:'在「每天用多少」填每天餵的公克數（記得改成公克），就能比出每月飼料費。大包飼料開封後容易受潮。',d:60,du:'依包裝建議餵食量'},
 {id:'coffee',e:'☕',n:'咖啡、茶包',u:'pack',ex:['超商 濾掛','超市 盒裝','網購 大包'],tip:'咖啡豆可以改選「公克」，一杯大約用 10～15 公克；膠囊、濾掛、茶包用「包」或「顆」。',d:1,du:'每天喝幾杯'},
 {id:'snack',e:'🍜',n:'泡麵、零食',u:'pack',ex:['超商 單包','超市 5 包裝','量販 箱購'],tip:'同一款也比比看超商、超市和量販的「每包」價格，常常差到 3 成。'},
 {id:'daily',e:'🔋',n:'電池、日用品',u:'pc',ex:['超商 2 顆','量販 20 顆','網購'],tip:'牙刷、刮鬍刀片、電池都能比，單位可以改成「支」「顆」「片」。'},
];
const KEY='twtools:up2';let S;
try{S=JSON.parse(localStorage.getItem(KEY)||'null')}catch(_){}
const blank=u=>({n:'',p:'',q:'',u:u||'g',k:'none',v:''});
if(!S||!Array.isArray(S.items)||S.items.length<2)S={sc:null,daily:'',items:[blank(),blank()]};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(_){}};
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const L='ABCDEFGH';
const VL={none:'—',second:'第二件打幾折',bxgy:'買幾送幾',off:'打幾折'},VP={none:'',second:'例如 6',bxgy:'例如 2+1',off:'例如 8、75'};
const scene=()=>SC.find(x=>x.id===S.sc);
function drawScenes(){$('scenes').innerHTML=SC.map(s=>`<button type="button" data-s="${s.id}" class="${S.sc===s.id?'on':''}">${s.e} ${s.n}</button>`).join('');
 const s=scene();$('tip').style.display=s?'':'none';if(s)$('tip').textContent='💡 '+s.tip}
function drawItems(){const s=scene();$('items').innerHTML=S.items.map((x,i)=>`<div class="item" data-i="${i}"><div class="hd"><b>${L[i]}</b><input data-k="n" value="${esc(x.n)}" placeholder="${s&&s.ex[i]?'例如 '+s.ex[i]:'商品名稱'}（選填）" maxlength="20" aria-label="商品 ${L[i]} 名稱">${S.items.length>2?`<button type="button" class="plain" data-del="${i}" aria-label="移除商品 ${L[i]}">移除</button>`:''}</div>
<div class="promo"><div><label>價格（元）</label><input data-k="p" inputmode="decimal" value="${esc(x.p)}" placeholder="例如 199"></div>
<div><label>數量</label><div class="qty"><input data-k="q" inputmode="decimal" value="${esc(x.q)}" placeholder="例如 500" style="min-width:0"><select data-k="u" aria-label="單位" style="width:auto;flex:none">${UNITS.map(u=>`<option value="${u[0]}"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}</select></div></div>
<div><label>有促銷嗎？</label><select data-k="k">${Object.entries({none:'沒有促銷',second:'第二件打折',bxgy:'買幾送幾',off:'全部打折'}).map(([k,v])=>`<option value="${k}"${x.k===k?' selected':''}>${v}</option>`).join('')}</select></div>
<div><label>${VL[x.k]}</label><input data-k="v" inputmode="decimal" value="${esc(x.v)}" placeholder="${VP[x.k]}"${x.k==='none'?' disabled':''}></div></div></div>`).join('');
 $('additem').style.display=S.items.length>=8?'none':''}
function dailyUnit(){const u=UM[S.items[0].u];const g=u[2];return g==='m'?['g','公克',1]:g==='v'?['ml','毫升',1]:[u[0],u[1],1]}
function drawDaily(){const s=scene(),du=dailyUnit();$('dailyu').textContent=du[1];$('daily').value=S.daily;
 $('dailyhint').textContent=s&&s.du?`參考：${s.du}。不是每天用的話填平均值，例如一週用 1 次就填 0.14`:'不是每天用的話，可以填平均值，例如一週用 1 次就填 0.14'}
function draw(){drawScenes();drawItems();drawDaily()}
const rate=v=>{v=parseFloat(v);if(!(v>0))return null;return v<10?v/10:v<100?v/100:null};
function one(x,i){const p=parseFloat(x.p),q=parseFloat(x.q);if(!(p>0&&q>0))return null;const nm=x.n.trim()||'商品 '+L[i],u=UM[x.u];let cnt=1,cost=p,txt='單買 1 件';
 if(x.k==='second'){const r=rate(x.v);if(r===null)return {err:`${nm} 的折數看不懂`};cnt=2;cost=p+p*r;txt=`買 2 件（第二件 ${x.v} 折）`}
 else if(x.k==='bxgy'){const m=String(x.v).match(/^(\d+)\s*[+＋送]\s*(\d+)$/);if(!m)return {err:`${nm} 的促銷請用「2+1」的格式`};const b=+m[1],g=+m[2];cnt=b+g;cost=p*b;txt=`買 ${b} 送 ${g}`}
 else if(x.k==='off'){const r=rate(x.v);if(r===null)return {err:`${nm} 的折數看不懂`};cost=p*r;txt=`打 ${x.v} 折`}
 return {n:nm,g:u[2],unit:u,base:q*u[3]*cnt,cost,cnt,txt,qtxt:`${+q} ${u[1]}`}}
function msg(t){$('umsg').textContent=t||'';$('umsg').className='msg note'}
function calc(){save();const its=[];msg('');
 for(let i=0;i<S.items.length;i++){const r=one(S.items[i],i);if(r&&r.err){show(`<span class="err">${esc(r.err)}</span>`);return}if(r)its.push(r)}
 if(its.length<2){show('<span class="sub">至少填兩個商品的價格和數量。</span>');return}
 const gs=[...new Set(its.map(x=>x.g))];
 if(gs.length>1){show(`<span class="err">有的商品填的是${gs.map(g=>GN[g]).join('、有的是')}，沒辦法直接比較。請改成同一類單位，例如都用重量（公克、公斤、台斤）或都用容量（毫升、公升）。</span>`);return}
 const g=gs[0];let per,pl;
 const small=its.every(x=>x.base/x.cnt<=200);
 if(g==='m'){if(its.some(x=>x.unit[0]==='jin'||x.unit[0]==='liang')){per=600;pl='每台斤'}else if(its.every(x=>x.unit[0]==='kg')){per=1000;pl='每公斤'}else if(small){per=1;pl='每 1 公克'}else{per=100;pl='每 100 公克'}}
 else if(g==='v'){if(its.every(x=>x.unit[0]==='l')){per=1000;pl='每公升'}else if(small){per=1;pl='每 1 毫升'}else{per=100;pl='每 100 毫升'}}
 else{const us=[...new Set(its.map(x=>x.unit[1]))];per=1;pl='每'+(us.length===1?' 1 '+us[0]:' 1 件');if(us.length>1)msg('提醒：有的用「'+us.join('」、有的用「')+'」計算，請確認是同樣的東西在比。')}
 its.forEach(x=>{x.up=x.cost/x.base*per;x.ub=x.cost/x.base});its.sort((a,b)=>a.up-b.up);const b=its[0],w=its[its.length-1];
 const dly=parseFloat(S.daily),hasD=dly>0;
 let h=`<div class="sub">最划算的是</div><div class="big">${esc(b.n)}</div><div class="sub">${b.txt}，${pl} ${fmt(b.up,2)} 元</div>`;
 if(hasD)h+=`<div class="kpis"><div class="kpi hot"><small>用「${esc(b.n)}」每天</small><b>${fmt(b.ub*dly,1)} 元</b></div><div class="kpi"><small>每個月</small><b>${fmt(b.ub*dly*30)} 元</b></div><div class="kpi"><small>一年</small><b>${fmt(b.ub*dly*365)} 元</b></div></div>`;
 h+=`<table><tr><th>商品</th><th>怎麼買</th><th>${pl}</th>${hasD?'<th>每月花費</th>':''}</tr>`+its.map(x=>`<tr${x===b?' style="background:#fff7ee"':''}><td><b>${esc(x.n)}</b><div class="sub">${x.qtxt}・${fmt(x.cost)} 元</div></td><td>${x.txt}</td><td><b>${fmt(x.up,2)} 元</b><div class="sub">${x===b?'最便宜':'貴 '+fmt((x.up/b.up-1)*100,1)+'%'}</div></td>${hasD?`<td>${fmt(x.ub*dly*30)} 元</td>`:''}</tr>`).join('')+`</table>`;
 if(w!==b)h+=hasD?`<p>選「${esc(b.n)}」比「${esc(w.n)}」<b>每個月省 ${fmt((w.ub-b.ub)*dly*30)} 元，一年省 ${fmt((w.ub-b.ub)*dly*365)} 元</b>。</p>`:`<p>買同樣的量，「${esc(b.n)}」比「${esc(w.n)}」大約省 <b>${fmt((w.up-b.up)/per*w.base)} 元</b>。</p>`;
 if(hasD){const daysLast=b.base/dly;h+=`<p class="sub">「${esc(b.n)}」買一次${b.cnt>1?'（'+b.cnt+' 件）':''}大約可以用 ${fmt(daysLast)} 天。</p>`}
 const pr=its.filter(x=>x.cnt>1);if(pr.length)h+=`<p class="sub">⚠ 促銷要買到 ${pr.map(x=>`${esc(x.n)} ${x.cnt} 件`).join('、')} 才有這個單價，只買 1 件不算。用不完、會過期的東西，便宜也別多買。</p>`;
 show(h)}
$('scenes').onclick=e=>{const bt=e.target.closest('button');if(!bt)return;const s=SC.find(x=>x.id===bt.dataset.s);if(!s)return;
 const empty=S.items.every(x=>!x.p&&!x.q);S.sc=s.id;S.items.forEach(x=>{if(empty||!x.q)x.u=s.u});if(empty&&s.d!==undefined)S.daily='';draw();calc()};
$('items').addEventListener('input',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;S.items[+it.dataset.i][k]=e.target.value;calc()});
$('items').addEventListener('change',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;S.items[+it.dataset.i][k]=e.target.value;if(k==='k'){if(e.target.value==='none')S.items[+it.dataset.i].v='';drawItems()}if(k==='u'&&+it.dataset.i===0)drawDaily();calc()});
$('items').addEventListener('click',e=>{const d=e.target.dataset.del;if(d===undefined)return;S.items.splice(+d,1);draw();calc()});
$('daily').addEventListener('input',e=>{S.daily=e.target.value;calc()});
$('additem').onclick=()=>{if(S.items.length>=8)return;const last=S.items[S.items.length-1];S.items.push(blank(last?last.u:'g'));drawItems();calc();const ps=$('items').querySelectorAll('input[data-k="p"]');ps[ps.length-1].focus()};
let ca=false;$('clritems').onclick=function(){if(!ca){ca=true;this.textContent='再按一次確認清空';setTimeout(()=>{ca=false;this.textContent='清空'},3000);return}ca=false;this.textContent='清空';const u=scene()?scene().u:'g';S.items=[blank(u),blank(u)];S.daily='';draw();calc()};
draw();calc();
""")
T["unit-price"]["article"] = r"""
<h2>生活中什麼都能比</h2>
<ul><li><b>買菜、肉品</b>：市場用台斤、超市用公克，各選各的單位，自動換算成每台斤。</li>
<li><b>保養品、化妝品</b>：專櫃 30 毫升和藥妝店 50 毫升、旅行組和正貨，換算成每 100 毫升；填每天用量，算出每月保養花多少。</li>
<li><b>保健食品</b>：60 顆和 120 顆裝，比的是「每天吃的份量」要花多少錢。</li>
<li><b>尿布、寵物飼料</b>：填每天用量，直接算出每個月的開銷，一年下來差很多。</li>
<li><b>促銷</b>：第二件 6 折、買二送一、全部打折都會算進去。</li></ul>
<h2>台灣常見促銷，換算成「真正打幾折」</h2>
<table><tr><th>促銷</th><th>等於打幾折</th></tr>
<tr><td>第二件 6 折</td><td>兩件平均 8 折</td></tr><tr><td>第二件半價</td><td>兩件平均 75 折</td></tr>
<tr><td>買一送一</td><td>平均 5 折</td></tr><tr><td>買二送一</td><td>平均約 67 折</td></tr><tr><td>買三送一</td><td>平均 75 折</td></tr></table>
<h2>常用換算</h2>
<table><tr><th>單位</th><th>等於</th></tr><tr><td>1 台斤</td><td>600 公克（16 兩）</td></tr><tr><td>1 兩</td><td>37.5 公克</td></tr><tr><td>1 公斤</td><td>1,000 公克（約 1.67 台斤）</td></tr><tr><td>1 公升</td><td>1,000 毫升</td></tr></table>
<h2>常見問題</h2>
<h3>大容量一定比較便宜嗎？</h3><p>不一定。促銷期間的小包裝有時更便宜；保養品、食品開封後也有使用期限，用不完就是浪費。用「每天用多少」算一下多久用得完，再決定要不要買大包。</p>
<h3>保健食品要怎麼比？</h3><p>先看每顆的有效成分含量是不是一樣，再比「每天吃的份量」要花多少錢。成分含量不同的話，價格便宜不代表比較划算。</p>
"""
