# -*- coding: utf-8 -*-
# v8：比價計算器改為「什麼都能比」：每個商品自選單位、自動換算、商品數量可增加
T = {t["slug"]: t for t in TOOLS}
T["unit-price"].update(
 short="不同單位、不同促銷，自動換算哪個划算",
 title="比價計算機｜公斤、台斤、公升、毫升自動換算，促銷第二件 6 折、買二送一哪個划算",
 desc="市場、超市、量販店、網購的價格放在一起比：每個商品自己選單位（公斤、台斤、公升、毫升、個、抽……），自動換算成同一個單位，連第二件 6 折、買二送一都算進去，一眼看出哪個最便宜。",
 body=r"""
<div id="upapp" data-custom>
<div id="items"></div>
<p style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="ghost" id="additem">＋ 再加一個商品</button><button type="button" class="plain" id="clritems">清空</button></p>
<p class="msg" id="umsg"></p>
<div class="result" id="out"><span class="sub">至少填兩個商品的價格和數量。</span></div>
</div>
""",
 script=r"""
const UNITS=[['g','公克','m',1],['kg','公斤','m',1000],['jin','台斤','m',600],['liang','兩','m',37.5],['ml','毫升','v',1],['l','公升','v',1000],
 ['pc','個','c',1],['piece','片','c',1],['sheet','抽','c',1],['pack','包','c',1],['roll','捲','c',1],['ball','顆','c',1]];
const UM=Object.fromEntries(UNITS.map(u=>[u[0],u]));const GN={m:'重量',v:'容量',c:'數量'};
const KEY='twtools:up';let items;
try{items=JSON.parse(localStorage.getItem(KEY)||'null')}catch(_){}
if(!Array.isArray(items)||items.length<2)items=[{n:'',p:'',q:'',u:'g',k:'none',v:''},{n:'',p:'',q:'',u:'g',k:'none',v:''}];
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(items))}catch(_){}};
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const L='ABCDEFGH',NM=['例如 市場的豬肉','例如 超市盒裝','例如 量販店大包裝','例如 網購','','','',''];
const VL={none:'—',second:'第二件打幾折',bxgy:'買幾送幾',off:'打幾折'},VP={none:'',second:'例如 6',bxgy:'例如 2+1',off:'例如 8、75'};
function draw(){$('items').innerHTML=items.map((x,i)=>`<div class="item" data-i="${i}"><div class="hd"><b>${L[i]}</b><input data-k="n" value="${esc(x.n)}" placeholder="${NM[i]||'商品名稱'}（選填）" maxlength="20" aria-label="商品 ${L[i]} 名稱">${items.length>2?`<button type="button" class="plain" data-del="${i}" aria-label="移除商品 ${L[i]}">移除</button>`:''}</div>
<div class="promo"><div><label>價格（元）</label><input data-k="p" inputmode="decimal" value="${esc(x.p)}" placeholder="例如 199"></div>
<div><label>數量</label><div class="qty"><input data-k="q" inputmode="decimal" value="${esc(x.q)}" placeholder="例如 500" style="min-width:0"><select data-k="u" aria-label="單位" style="width:auto;flex:none">${UNITS.map(u=>`<option value="${u[0]}"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}</select></div></div>
<div><label>有促銷嗎？</label><select data-k="k">${Object.entries({none:'沒有促銷',second:'第二件打折',bxgy:'買幾送幾',off:'全部打折'}).map(([k,v])=>`<option value="${k}"${x.k===k?' selected':''}>${v}</option>`).join('')}</select></div>
<div><label>${VL[x.k]}</label><input data-k="v" inputmode="decimal" value="${esc(x.v)}" placeholder="${VP[x.k]}"${x.k==='none'?' disabled':''}></div></div></div>`).join('');
 $('additem').style.display=items.length>=8?'none':''}
const rate=v=>{v=parseFloat(v);if(!(v>0))return null;return v<10?v/10:v<100?v/100:null};
function one(x,i){const p=parseFloat(x.p),q=parseFloat(x.q);if(!(p>0&&q>0))return null;const nm=x.n.trim()||'商品 '+L[i],u=UM[x.u];let cnt=1,cost=p,txt='單買 1 件';
 if(x.k==='second'){const r=rate(x.v);if(r===null)return {err:`${nm} 的折數看不懂`};cnt=2;cost=p+p*r;txt=`買 2 件（第二件 ${x.v} 折）`}
 else if(x.k==='bxgy'){const m=String(x.v).match(/^(\d+)\s*[+＋送]\s*(\d+)$/);if(!m)return {err:`${nm} 的促銷請用「2+1」的格式`};const b=+m[1],g=+m[2];cnt=b+g;cost=p*b;txt=`買 ${b} 送 ${g}`}
 else if(x.k==='off'){const r=rate(x.v);if(r===null)return {err:`${nm} 的折數看不懂`};cost=p*r;txt=`打 ${x.v} 折`}
 return {n:nm,g:u[2],unit:u,base:q*u[3]*cnt,cost,cnt,txt,qtxt:`${+q} ${u[1]}`}}
function calc(){save();const its=[];msg('');
 for(let i=0;i<items.length;i++){const r=one(items[i],i);if(r&&r.err){show(`<span class="err">${esc(r.err)}</span>`);return}if(r)its.push(r)}
 if(its.length<2){show('<span class="sub">至少填兩個商品的價格和數量。</span>');return}
 const gs=[...new Set(its.map(x=>x.g))];
 if(gs.length>1){show(`<span class="err">有的商品填的是${gs.map(g=>GN[g]).join('、有的是')}，沒辦法直接比較。請改成同一類單位，例如都用重量（公克、公斤、台斤）或都用容量（毫升、公升）。</span>`);return}
 const g=gs[0];let per,pl;
 if(g==='m'){if(its.some(x=>x.unit[0]==='jin'||x.unit[0]==='liang')){per=600;pl='每台斤'}else if(its.every(x=>x.unit[0]==='kg')){per=1000;pl='每公斤'}else{per=100;pl='每 100 公克'}}
 else if(g==='v'){if(its.every(x=>x.unit[0]==='l')){per=1000;pl='每公升'}else{per=100;pl='每 100 毫升'}}
 else{const us=[...new Set(its.map(x=>x.unit[1]))];per=1;pl='每'+(us.length===1?' 1 '+us[0]:' 1 件');if(us.length>1)msg('提醒：有的用「'+us.join('」、有的用「')+'」計算，請確認是同樣的東西在比。')}
 its.forEach(x=>x.up=x.cost/x.base*per);its.sort((a,b)=>a.up-b.up);const b=its[0],w=its[its.length-1];
 let h=`<div class="sub">最划算的是</div><div class="big">${esc(b.n)}</div><div class="sub">${b.txt}，${pl} ${fmt(b.up,2)} 元</div>`;
 h+=`<table><tr><th>商品</th><th>怎麼買</th><th>${pl}</th></tr>`+its.map(x=>`<tr${x===b?' style="background:#fff7ee"':''}><td><b>${esc(x.n)}</b><div class="sub">${x.qtxt}・${fmt(x.cost)} 元</div></td><td>${x.txt}</td><td><b>${fmt(x.up,2)} 元</b><div class="sub">${x===b?'最便宜':'貴 '+fmt((x.up/b.up-1)*100,1)+'%'}</div></td></tr>`).join('')+`</table>`;
 if(w!==b)h+=`<p>買同樣的量，「${esc(b.n)}」比「${esc(w.n)}」大約省 <b>${fmt((w.up-b.up)/per*w.base)} 元</b>。</p>`;
 const pr=its.filter(x=>x.cnt>1);if(pr.length)h+=`<p class="sub">⚠ 促銷要買到 ${pr.map(x=>`${esc(x.n)} ${x.cnt} 件`).join('、')} 才有這個單價，只買 1 件不算。用不完、會過期的東西，便宜也別多買。</p>`;
 show(h)}
function msg(t){$('umsg').textContent=t;$('umsg').className='msg note'}
$('items').addEventListener('input',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;items[+it.dataset.i][k]=e.target.value;calc()});
$('items').addEventListener('change',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;items[+it.dataset.i][k]=e.target.value;if(k==='k'){if(e.target.value==='none')items[+it.dataset.i].v='';draw()}calc()});
$('items').addEventListener('click',e=>{const d=e.target.dataset.del;if(d===undefined)return;items.splice(+d,1);draw();calc()});
$('additem').onclick=()=>{if(items.length>=8)return;const last=items[items.length-1];items.push({n:'',p:'',q:'',u:last?last.u:'g',k:'none',v:''});draw();calc();const ps=$('items').querySelectorAll('input[data-k="p"]');ps[ps.length-1].focus()};
let ca=false;$('clritems').onclick=function(){if(!ca){ca=true;this.textContent='再按一次確認清空';setTimeout(()=>{ca=false;this.textContent='清空'},3000);return}ca=false;this.textContent='清空';items=[{n:'',p:'',q:'',u:'g',k:'none',v:''},{n:'',p:'',q:'',u:'g',k:'none',v:''}];draw();calc()};
draw();calc();
""")
T["unit-price"]["article"] = r"""
<h2>什麼都能比</h2>
<ul><li><b>市場 vs 超市</b>：傳統市場常用「台斤」（1 台斤 = 600 公克），超市標「公克」，直接各自選單位就能比。</li>
<li><b>大瓶 vs 小瓶</b>：2 公升和 936 毫升會自動換算成每 100 毫升。</li>
<li><b>量販 vs 網購</b>：衛生紙用「抽」、尿布用「片」、雞蛋用「顆」，換算成每 1 個的價格。</li>
<li><b>促銷</b>：第二件 6 折、買二送一、全部打折都會算進去。</li></ul>
<h2>台灣常見促銷，換算成「真正打幾折」</h2>
<table><tr><th>促銷</th><th>等於打幾折</th></tr>
<tr><td>第二件 6 折</td><td>兩件平均 8 折</td></tr><tr><td>第二件半價</td><td>兩件平均 75 折</td></tr>
<tr><td>買一送一</td><td>平均 5 折</td></tr><tr><td>買二送一</td><td>平均約 67 折</td></tr><tr><td>買三送一</td><td>平均 75 折</td></tr></table>
<h2>比價小技巧</h2>
<ul><li><b>衛生紙</b>：看總抽數最準，一串 12 包、每包 100 抽就是 1,200 抽，也留意每抽大小和層數。</li>
<li><b>補充包</b>：洗衣精、洗髮精的補充包通常比瓶裝便宜，但要注意是不是濃縮配方。</li>
<li><b>大包裝</b>：量販包不一定比較便宜，促銷期間的小包裝有時更划算；用不完放到過期反而浪費。</li></ul>
<h2>常用換算</h2>
<table><tr><th>單位</th><th>等於</th></tr><tr><td>1 台斤</td><td>600 公克（16 兩）</td></tr><tr><td>1 兩</td><td>37.5 公克</td></tr><tr><td>1 公斤</td><td>1,000 公克（約 1.67 台斤）</td></tr><tr><td>1 公升</td><td>1,000 毫升</td></tr></table>
"""
BADGE.pop("unit-price", None)
BADGE["unit-price"] = "新版"
