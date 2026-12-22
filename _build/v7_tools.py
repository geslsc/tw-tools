# -*- coding: utf-8 -*-
# v7：比價計算器生活化改版＋新增 4 個生活工具（電費、分期利率、存錢目標、紅包）
CSS += r"""
.qty{display:flex;align-items:center;gap:6px}.qty input{flex:1}.qty .u{flex:none;font-size:14px;color:var(--muted);min-width:3em}
.scen{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.scen button{background:#fff;color:var(--ink);border:1.5px solid var(--line);border-radius:14px;padding:8px 12px;font-size:15px;font-weight:600;min-height:44px}
.scen button.on,.scen button:hover{border-color:var(--accent);background:var(--accent-soft);color:var(--accent-2)}
.item{background:#fafcfa;border:1px solid var(--line);border-radius:14px;padding:12px;margin-bottom:10px}
.item .hd{display:flex;align-items:center;gap:8px;margin-bottom:8px}.item .hd b{flex:none;width:26px;height:26px;border-radius:8px;background:var(--accent);color:#fff;display:grid;place-items:center;font-size:14px}
.item .hd input{font-weight:600}
.envs{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.env{background:#c8102e;color:#ffd970;border-radius:10px;padding:10px 14px;font-weight:800;font-size:20px;min-width:96px;text-align:center;box-shadow:inset 0 0 0 2px #e8b04a}
.env small{display:block;font-size:12px;font-weight:600;color:#ffe9a8}
.env.white{background:#fff;color:#333;box-shadow:inset 0 0 0 2px #bbb}.env.white small{color:#666}
"""
ICONS.update({
 "electricity": _svg('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
 "installment": _svg('<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/><path d="M6 15h4"/>'),
 "savings": _svg('<path d="M19 9c0-3-3-5-7-5S5 6 5 9c0 1.5.6 2.7 1.6 3.7L6 17h3l1-2h4l1 2h3l-.6-4.3C18.4 11.7 19 10.5 19 9z"/><path d="M12 4V2"/><circle cx="15" cy="8.5" r=".5"/>'),
 "red-envelope": _svg('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M5 8l7 4 7-4"/><circle cx="12" cy="12" r="1.5"/>'),
})
BADGE.update({"electricity":"新","installment":"新","savings":"新","red-envelope":"新","unit-price":"新版"})
T = {t["slug"]: t for t in TOOLS}

# ================================================================ 比價計算器（生活化）
T["unit-price"].update(
 short="衛生紙、鮮奶、洗衣精，哪個最划算",
 title="比價計算機｜衛生紙、鮮奶、洗衣精怎麼買最划算（第二件 6 折、買二送一都能算）",
 desc="全聯、家樂福、好市多、藥妝店的商品和促銷太多看不懂？選好要比的東西，填上價格和容量，自動換算成「每 100 毫升」「每抽」這種真正的單價，連第二件 6 折、買二送一都幫你算進去。",
 body=r"""
<div class="step"><b>1</b>要比什麼？</div>
<div class="scen" id="scen">
 <button type="button" data-u="ml" data-n="鮮奶、飲料">🥛 鮮奶飲料</button>
 <button type="button" data-u="sheet" data-n="衛生紙">🧻 衛生紙</button>
 <button type="button" data-u="ml" data-n="洗衣精、洗髮精">🧴 洗衣精／洗髮精</button>
 <button type="button" data-u="g" data-n="米、零食、肉">🍚 米／零食／肉</button>
 <button type="button" data-u="pc" data-n="尿布、雞蛋、電池">🥚 尿布／雞蛋／電池</button>
</div>
<div class="row"><div><label for="unit">比較單位</label><select id="unit">
 <option value="ml">毫升（mL）</option><option value="l">公升（L）</option><option value="g">公克（g）</option><option value="kg">公斤（kg）</option>
 <option value="sheet">抽／張（衛生紙）</option><option value="pc">個／片／顆／包</option></select>
 <small class="hint" id="unithint"></small></div></div>
<div class="step"><b>2</b>填上商品資料</div>
<div id="items"></div>
<div class="result" id="out"><span class="sub">至少填兩個商品的價格和容量。</span></div>
""",
 script=r"""
const U={ml:{n:'毫升',per:100,pl:'每 100 毫升',base:1,ph:'例如 936'},l:{n:'公升',per:1,pl:'每 1 公升',base:1,ph:'例如 2'},
 g:{n:'公克',per:100,pl:'每 100 公克',base:1,ph:'例如 500'},kg:{n:'公斤',per:1,pl:'每 1 公斤',base:1,ph:'例如 3'},
 sheet:{n:'抽',per:100,pl:'每 100 抽',base:1,ph:'例如 1200'},pc:{n:'個',per:1,pl:'每 1 個',base:1,ph:'例如 30'}};
const L='ABC',NM=['例如 全聯 鮮奶','例如 家樂福 量販包','例如 好市多 大容量'];
$('items').innerHTML=[0,1,2].map(i=>`<div class="item"><div class="hd"><b>${L[i]}</b><input id="n${i}" placeholder="${NM[i]}${i===2?'（選填）':''}" maxlength="20" aria-label="商品 ${L[i]} 名稱" data-opt></div>
<div class="promo"><div><label for="p${i}">單件售價（元）</label><input id="p${i}" inputmode="decimal" placeholder="例如 89"${i===2?' data-opt':''}></div>
<div><label for="q${i}" class="ql">每件容量</label><div class="qty"><input id="q${i}" inputmode="decimal"${i===2?' data-opt':''}><span class="u"></span></div></div>
<div><label for="k${i}">有促銷嗎？</label><select id="k${i}"><option value="none">沒有促銷</option><option value="second">第二件打折</option><option value="bxgy">買幾送幾</option><option value="off">全部打折</option></select></div>
<div><label for="v${i}" id="lv${i}">—</label><input id="v${i}" inputmode="decimal" data-opt></div></div></div>`).join('');
function setUnit(){const u=U[$('unit').value];
 document.querySelectorAll('.qty .u').forEach(e=>e.textContent=u.n);
 document.querySelectorAll('.ql').forEach(e=>e.textContent=$('unit').value==='sheet'?'每件總抽數':'每件容量（'+u.n+'）');
 for(let i=0;i<3;i++)$('q'+i).placeholder=u.ph;
 $('unithint').textContent=`會換算成「${u.pl}」多少錢來比較`+($('unit').value==='sheet'?'。衛生紙請填一整串的總抽數（每包抽數 × 包數）':'');
 document.querySelectorAll('#scen button').forEach(b=>b.classList.toggle('on',b.dataset.u===$('unit').value))}
$('unit').addEventListener('change',()=>{setUnit();calc()});
$('scen').onclick=e=>{const b=e.target.closest('button');if(!b)return;$('unit').value=b.dataset.u;$('unit').dispatchEvent(new Event('change'))};
function lab(i){const k=$('k'+i).value,lb=$('lv'+i),v=$('v'+i);v.disabled=k==='none';
 lb.textContent={none:'—',second:'第二件打幾折（例如 6）',bxgy:'買幾送幾（例如 2+1）',off:'打幾折（例如 8、75）'}[k];v.placeholder={none:'',second:'6',bxgy:'2+1',off:'8'}[k]}
const rate=v=>{v=parseFloat(v);if(!(v>0))return null;return v<10?v/10:v<100?v/100:null};
for(let i=0;i<3;i++){$('k'+i).addEventListener('change',()=>lab(i));lab(i)}
function item(i){const p=num('p'+i),q=num('q'+i);if(!(p>0&&q>0))return null;const nm=$('n'+i).value.trim()||'商品 '+L[i];const k=$('k'+i).value,v=$('v'+i).value.trim();let cnt=1,cost=p,txt='單買 1 件';
 if(k==='second'){const r=rate(v);if(r===null)return {err:`${nm} 的折數看不懂`};cnt=2;cost=p+p*r;txt=`買 2 件（第二件 ${v} 折）`}
 else if(k==='bxgy'){const m=v.match(/^(\d+)\s*[+＋送]\s*(\d+)$/);if(!m)return {err:`${nm} 請用「2+1」的格式`};const b=+m[1],g=+m[2];cnt=b+g;cost=p*b;txt=`買 ${b} 送 ${g}（${cnt} 件付 ${b} 件的錢）`}
 else if(k==='off'){const r=rate(v);if(r===null)return {err:`${nm} 的折數看不懂`};cost=p*r;txt=`打 ${v} 折`}
 return {n:nm,u:cost/(q*cnt),cost,cnt,txt}}
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function calc(){const u=U[$('unit').value];const its=[];
 for(let i=0;i<3;i++){const x=item(i);if(x&&x.err){show(`<span class="err">${esc(x.err)}</span>`);return}if(x)its.push(x)}
 if(its.length<2){show('<span class="sub">至少填兩個商品的價格和容量。</span>');return}
 its.sort((a,b)=>a.u-b.u);const b=its[0],w=its[its.length-1];
 let h=`<div class="sub">最划算的是</div><div class="big">${esc(b.n)}</div><div class="sub">${b.txt}，${u.pl} ${fmt(b.u*u.per,2)} 元</div>`;
 h+=`<div class="kpis">`+its.map(x=>`<div class="kpi ${x===b?'hot':''}"><small>${esc(x.n)}</small><b>${fmt(x.u*u.per,2)} 元</b><small>${u.pl}・${x===b?'最便宜':'貴 '+fmt((x.u/b.u-1)*100,1)+'%'}</small></div>`).join('')+`</div>`;
 if(w!==b){const same=w.cost/w.u;h+=`<p>同樣的量，買「${esc(b.n)}」比「${esc(w.n)}」大約省 <b>${fmt((w.u-b.u)*same)} 元</b>。</p>`}
 const pr=its.filter(x=>x.cnt>1);if(pr.length)h+=`<p class="sub">⚠ 促銷要買到 ${pr.map(x=>`${esc(x.n)} ${x.cnt} 件`).join('、')} 才有這個單價，只買 1 件不算。用不完、會過期的東西，便宜也別多買。</p>`;
 show(h)}
setUnit();
""")
T["unit-price"]["article"] = r"""
<h2>比價小技巧</h2>
<ul><li><b>衛生紙</b>：看「總抽數」最準。一串 12 包、每包 100 抽，就是 1,200 抽。另外留意每抽的大小和層數。</li>
<li><b>鮮奶、飲料</b>：936 毫升和 1 公升（1,000 毫升）看起來差不多，換算成每 100 毫升才看得出差別。</li>
<li><b>洗衣精、洗髮精</b>：補充包通常比瓶裝便宜很多，但要看清楚是不是濃縮配方，用量會不一樣。</li>
<li><b>大包裝</b>：量販包不一定比較便宜，促銷期間的小包裝有時反而更划算。</li></ul>
""" + T["unit-price"]["article"]

# ================================================================ 電費試算
tool("electricity", "電費試算", "電費單怎麼算、冷氣每月多少錢",
 "電費試算｜電費單度數算電費、冷氣除濕機每月電費多少（台電累進電價，夏月非夏月）",
 "輸入電費單上的用電度數，依台電住宅累進電價算出電費；或選冷氣、除濕機、電暖器等電器，算出每天開幾小時、一個月要多花多少電費。",
 r"""
<div class="tabs" id="emode"><button type="button" data-m="bill" class="on">算電費單</button><button type="button" data-m="app">電器每月花多少</button></div>
<div class="row"><div><label for="season">期間</label><select id="season"><option value="n">非夏月（10 月～隔年 5 月）</option><option value="s">夏月（6～9 月）</option></select></div></div>
<div id="billbox">
 <div class="row">
  <div><label for="kwh">用電度數</label><input id="kwh" inputmode="decimal" placeholder="電費單上的「計費度數」"></div>
  <div><label for="months">這張帳單是幾個月</label><select id="months"><option value="2">2 個月（大部分家庭）</option><option value="1">1 個月</option></select></div>
 </div>
</div>
<div id="appbox" style="display:none">
 <div class="chips" id="apps">
  <button type="button" data-w="900" data-h="8">❄️ 冷氣</button><button type="button" data-w="250" data-h="8">💧 除濕機</button><button type="button" data-w="1200" data-h="4">🔥 電暖器</button>
  <button type="button" data-w="1200" data-h="0.3">💨 吹風機</button><button type="button" data-w="120" data-h="5">📺 電視</button><button type="button" data-w="200" data-h="6">💻 電腦</button>
 </div>
 <div class="row">
  <div><label for="watt">耗電功率（瓦）</label><input id="watt" inputmode="decimal" placeholder="看電器銘牌，例如 900"><small class="hint">快速按鈕是常見的大約數字，實際以電器上標示為準；冷氣是變頻運轉時的平均值</small></div>
  <div><label for="hrs">每天開幾小時</label><input id="hrs" inputmode="decimal" placeholder="例如 8"></div>
  <div><label for="days">一個月用幾天</label><input id="days" inputmode="numeric" value="30"></div>
  <div><label for="base">家裡每個月大概用多少度</label><select id="base"><option value="100">120 度以下（小套房）</option><option value="250" selected>121～330 度（一般小家庭）</option><option value="400">331～500 度</option><option value="600">501～700 度</option><option value="850">701 度以上</option></select><small class="hint">用越多電，多出來的每一度越貴</small></div>
 </div>
</div>
<div class="result" id="out"><span class="sub">填好就會自動計算。</span></div>
""",
 r"""
const TIERS=[[120,1.78,1.78],[330,2.26,2.55],[500,3.13,3.80],[700,4.24,5.14],[1000,5.27,6.44],[Infinity,7.03,8.86]];
let em='bill';
function bill(k,m,s){let rest=k,prev=0,total=0,rows=[];for(const [cap,n,su] of TIERS){const top=cap*m;const q=Math.max(0,Math.min(rest,top-prev));if(q>0){const r=s?su:n;rows.push([prev,Math.min(top,prev+q),q,r]);total+=q*r;rest-=q}prev=top;if(rest<=0)break}return {total,rows}}
function marg(k,s){for(const [cap,n,su] of TIERS)if(k<=cap)return s?su:n;return s?8.86:7.03}
document.querySelectorAll('#emode button').forEach(b=>b.onclick=()=>{em=b.dataset.m;document.querySelectorAll('#emode button').forEach(x=>x.classList.toggle('on',x===b));$('billbox').style.display=em==='bill'?'':'none';$('appbox').style.display=em==='app'?'':'none';calc()});
$('apps').onclick=e=>{const b=e.target.closest('button');if(!b)return;$('watt').value=b.dataset.w;$('hrs').value=b.dataset.h;document.querySelectorAll('#apps button').forEach(x=>x.classList.toggle('on',x===b));calc()};
['watt','hrs','days','kwh'].forEach(id=>$(id).addEventListener('input',calc));['season','months','base'].forEach(id=>$(id).addEventListener('change',calc));
function calc(){const s=$('season').value==='s';
 if(em==='bill'){const k=num('kwh'),m=+$('months').value;if(!k||k<=0){show('<span class="sub">填電費單上的用電度數。</span>');return}
  const r=bill(k,m,s);let h=`<div class="sub">${m===2?'這兩個月':'這個月'}電費約</div><div class="big">${fmt(r.total)} 元</div><div class="sub">平均每度 ${fmt(r.total/k,2)} 元</div><table><tr><th>級距</th><th>度數</th><th>每度</th><th>金額</th></tr>`;
  r.rows.forEach(x=>h+=`<tr><td>${fmt(x[0])}～${x[1]===Infinity?'':fmt(x[1])} 度</td><td>${fmt(x[2],0)}</td><td>${x[3]}</td><td>${fmt(x[2]*x[3])} 元</td></tr>`);
  h+=`</table><p class="sub">${m===2?'兩個月一期的帳單，每個級距的度數也是 2 倍。':''}依台電住宅「非時間電價」（累進電價）估算，不含公共電費等其他費用；帳單跨越夏月和非夏月時，台電會按天數分段計算，實際以帳單為準。</p>`;show(h);return}
 const w=num('watt'),hr=num('hrs'),d=num('days')||30;if(!w||!hr){show('<span class="sub">選一個電器，或填功率和每天使用時數。</span>');return}
 const kwhm=w*hr*d/1000,r=marg(+$('base').value+kwhm/2,s),cost=kwhm*r;
 show(`<div class="sub">這台電器每個月大約多花</div><div class="big">${fmt(cost)} 元</div>
 <div class="kpis"><div class="kpi"><small>每月用電</small><b>${fmt(kwhm,1)} 度</b></div><div class="kpi"><small>每天</small><b>${fmt(cost/d,1)} 元</b></div><div class="kpi"><small>這一級每度電價</small><b>${r} 元</b></div></div>
 <p class="sub">計算方式：功率（瓦）× 每天小時 × 天數 ÷ 1000 = 度數，再乘上你家用電級距的每度電價。冷氣開到 26～28 度、搭配電風扇，通常能明顯省電。</p>`)}
calc();
""",
 r"""
<h2>台電住宅電價怎麼算？</h2>
<p>一般住家多數採用「累進電價」：每個月用的電分成 6 段，用越多，後面那幾段的每度電價越貴。夏月（6～9 月）的電價比較高，120 度以下則不分季節都一樣。</p>
<table><tr><th>每月用電</th><th>非夏月（元/度）</th><th>夏月（元/度）</th></tr>
<tr><td>120 度以下</td><td>1.78</td><td>1.78</td></tr><tr><td>121～330 度</td><td>2.26</td><td>2.55</td></tr>
<tr><td>331～500 度</td><td>3.13</td><td>3.80</td></tr><tr><td>501～700 度</td><td>4.24</td><td>5.14</td></tr>
<tr><td>701～1000 度</td><td>5.27</td><td>6.44</td></tr><tr><td>1001 度以上</td><td>7.03</td><td>8.86</td></tr></table>
<p>台電大多兩個月抄表一次，帳單上的級距就要乘以 2，例如兩個月的帳單，前 240 度是 1.78 元。</p>
<h2>常見問題</h2>
<h3>冷氣一個月電費多少？</h3><p>以變頻冷氣平均約 900 瓦、每天開 8 小時、一個月 30 天來算，大約是 216 度。一般小家庭在夏月多出來的這段電價大約 2.55～3.80 元，所以大約多 550～820 元。實際依冷氣大小、設定溫度和房間隔熱而不同。</p>
<h3>為什麼我的電費比別人貴很多？</h3><p>因為是累進制，用電量一大，多出來的度數會落到更貴的級距。同樣多用 100 度，月用 600 度的家庭會比月用 200 度的家庭多付將近一倍。</p>
<p class="sub">電價依據：台電現行住宅電價表（2025 年 10 月 1 日起實施，2026 年凍漲）。電價調整時本站會更新。</p>
""")

# ================================================================ 分期付款真實利率
tool("installment", "分期付款真實利率", "0 利率、手續費，到底划不划算",
 "分期付款利率計算｜信用卡分期手續費、0 利率分期換算真實年利率",
 "信用卡分期說「每期只要 X 元」、「0 利率但現金價比較便宜」，實際上等於多少年利率？輸入價格、期數和每期金額，幫你換算成真實年利率，跟信貸、定存比一比。",
 r"""
<div class="row">
 <div><label for="cash">一次付清的價格（元）</label><input id="cash" inputmode="decimal" placeholder="例如 30000"><small class="hint">有現金價、刷卡一次付清的折扣，就填折扣後的價格</small></div>
 <div><label for="n">分幾期</label><select id="n"><option>3</option><option selected>6</option><option>12</option><option>18</option><option>24</option><option>30</option><option>36</option></select></div>
</div>
<div class="tabs" id="imode"><button type="button" data-m="pay" class="on">我知道每期金額</button><button type="button" data-m="fee">我知道手續費</button></div>
<div class="row" id="paybox"><div><label for="pay">每期要付（元）</label><input id="pay" inputmode="decimal" placeholder="例如 5200"></div></div>
<div class="row" id="feebox" style="display:none">
 <div><label for="price">分期的商品總價（元）</label><input id="price" inputmode="decimal" placeholder="分期時的標價"></div>
 <div><label for="fee">手續費（元，沒有填 0）</label><input id="fee" inputmode="decimal" value="0"></div>
</div>
<div class="result" id="out"><span class="sub">填好就會自動計算。</span></div>
""",
 r"""
let im='pay';
document.querySelectorAll('#imode button').forEach(b=>b.onclick=()=>{im=b.dataset.m;document.querySelectorAll('#imode button').forEach(x=>x.classList.toggle('on',x===b));$('paybox').style.display=im==='pay'?'':'none';$('feebox').style.display=im==='fee'?'':'none';calc()});
['cash','pay','price','fee'].forEach(id=>$(id).addEventListener('input',calc));$('n').addEventListener('change',calc);
function irr(P,A,n){// 解 P = A*(1-(1+r)^-n)/r
 if(A*n<=P+1e-9)return 0;let lo=0,hi=1;for(let i=0;i<100;i++){const r=(lo+hi)/2;const pv=A*(1-Math.pow(1+r,-n))/r;if(pv>P)lo=r;else hi=r}return (lo+hi)/2}
function calc(){const P=num('cash'),n=+$('n').value;let A;
 if(im==='pay')A=num('pay');else{const pr=num('price'),fee=num('fee')||0;A=pr?(pr+fee)/n:null}
 if(!P||!A){show('<span class="sub">填好就會自動計算。</span>');return}
 const total=A*n,extra=total-P,r=irr(P,A,n),apr=r*12*100,ear=(Math.pow(1+r,12)-1)*100;
 let h;if(extra<=0.5){h=`<div class="big">真的是 0 利率 ✓</div><div class="sub">分期總共付 ${fmt(total)} 元，沒有比一次付清貴，分期可以讓手上的現金多留一陣子。</div>`}
 else{const col=apr<3?'var(--accent)':apr<8?'var(--warm)':'var(--danger)';
  h=`<div class="sub">這個分期等於借錢的年利率</div><div class="big" style="color:${col}">${fmt(apr,2)}%</div>
  <div class="kpis"><div class="kpi"><small>分期總共付</small><b>${fmt(total)} 元</b></div><div class="kpi hot"><small>比一次付清多付</small><b>${fmt(extra)} 元</b></div><div class="kpi"><small>每期</small><b>${fmt(A)} 元</b></div></div>
  <p>${apr<3?'利率不高，如果一次付清會讓你手頭太緊，分期可以考慮。':apr<8?'已經接近一般信用貸款的利率，手上有錢的話，一次付清比較划算。':'利率偏高，比很多信用貸款還貴，建議一次付清，或重新考慮要不要現在買。'}</p>
  <p class="sub">年利率以每月複利換算（名目年利率），實質年利率約 ${fmt(ear,2)}%。</p>`}
 show(h)}
calc();
""",
 r"""
<h2>「0 利率」不一定真的 0 利率</h2>
<p>常見的兩種情況：</p>
<ul><li><b>收手續費</b>：例如每期多收一點，或一開始收一筆手續費。看起來金額不大，換算成年利率可能比信用貸款還高。</li>
<li><b>現金價比較便宜</b>：店家說分期 0 利率，但一次付清有折扣。這個折扣就是你分期的成本。例如現金價 28,500 元、分 6 期總價 30,000 元，等於多付 1,500 元，換算年利率大約 18%。</li></ul>
<h2>怎麼判斷要不要分期？</h2>
<ol><li>先問清楚「一次付清的價格」是多少。</li><li>用本工具算出真實年利率。</li><li>比你的定存利率低很多，又能讓你保留現金，才值得分期；比信貸還高，就一次付清。</li></ol>
<p class="sub">計算採用分期每期金額相同、每月付款一次的方式，結果僅供參考。</p>
""")

# ================================================================ 存錢目標
tool("savings", "存錢目標計算", "每月存多少、多久能存到",
 "存錢計算機｜存到目標金額每月要存多少、要存多久（含利息）",
 "想存頭期款、旅費、緊急預備金？輸入目標金額，算出每個月要存多少錢；或輸入每月能存多少，算出要多久才存得到，也可以把定存或投資的利息算進去。",
 r"""
<div class="tabs" id="smode"><button type="button" data-m="monthly" class="on">每月要存多少</button><button type="button" data-m="time">要存多久</button></div>
<div class="chips" id="goals"><button type="button" data-g="100000">✈️ 出國旅費 10 萬</button><button type="button" data-g="300000">🛟 緊急預備金 30 萬</button><button type="button" data-g="500000">💍 婚禮 50 萬</button><button type="button" data-g="2000000">🏠 頭期款 200 萬</button></div>
<div class="row">
 <div><label for="goal">目標金額（元）</label><input id="goal" inputmode="decimal" placeholder="例如 300000"></div>
 <div><label for="have">現在已經有（元）</label><input id="have" inputmode="decimal" value="0"></div>
 <div id="yrbox"><label for="yrs">幾年內存到</label><input id="yrs" inputmode="decimal" value="3"></div>
 <div id="mobox" style="display:none"><label for="mon">每月能存（元）</label><input id="mon" inputmode="decimal" placeholder="例如 10000"></div>
 <div><label for="rate">年報酬率（%）</label><input id="rate" inputmode="decimal" value="1.5"><small class="hint">放銀行定存填 1～2；不算利息填 0</small></div>
</div>
<div class="result" id="out"><span class="sub">填好就會自動計算。</span></div>
""",
 r"""
let sm='monthly';
document.querySelectorAll('#smode button').forEach(b=>b.onclick=()=>{sm=b.dataset.m;document.querySelectorAll('#smode button').forEach(x=>x.classList.toggle('on',x===b));$('yrbox').style.display=sm==='monthly'?'':'none';$('mobox').style.display=sm==='time'?'':'none';calc()});
$('goals').onclick=e=>{const b=e.target.closest('button');if(!b)return;$('goal').value=b.dataset.g;calc()};
['goal','have','yrs','mon','rate'].forEach(id=>$(id).addEventListener('input',calc));
function calc(){const G=num('goal'),H=num('have')||0,R=(num('rate')||0)/100/12;
 if(!G||G<=0){show('<span class="sub">填好就會自動計算。</span>');return}
 if(H>=G){show('<div class="big">已經達標了 🎉</div>');return}
 if(sm==='monthly'){const y=num('yrs');if(!y||y<=0){show('<span class="sub">填要幾年內存到。</span>');return}const n=Math.round(y*12);
  const fvH=H*Math.pow(1+R,n),need=G-fvH,m=R===0?need/n:need*R/(Math.pow(1+R,n)-1);const paid=m*n,interest=G-H-paid;
  show(`<div class="sub">每個月要存</div><div class="big">${fmt(Math.ceil(m))} 元</div><div class="kpis"><div class="kpi"><small>每天大約</small><b>${fmt(m/30)} 元</b></div><div class="kpi"><small>自己存進去</small><b>${fmt(paid)} 元</b></div><div class="kpi"><small>利息幫你賺</small><b>${fmt(Math.max(0,interest))} 元</b></div></div><p class="sub">${y} 年（${n} 個月）後存到 ${fmt(G)} 元。建議發薪日當天就自動轉帳到另一個帳戶，比月底剩多少存多少容易成功。</p>`)}
 else{const m=num('mon');if(!m||m<=0){show('<span class="sub">填每月能存多少。</span>');return}
  let B=H,n=0;while(B<G&&n<1200){B=B*(1+R)+m;n++}
  if(n>=1200){show('<span class="err">以這個存法要超過 100 年，試著提高每月金額。</span>');return}
  const d=new Date();d.setMonth(d.getMonth()+n);
  show(`<div class="sub">大約需要</div><div class="big">${Math.floor(n/12)} 年 ${n%12} 個月</div><div class="sub">預計 ${d.getFullYear()} 年 ${d.getMonth()+1} 月存到 ${fmt(G)} 元</div><p class="sub">如果每月多存 ${fmt(Math.round(m*0.2))} 元（多 20%），可以提早 ${(()=>{let b=H,k=0;while(b<G&&k<1200){b=b*(1+R)+m*1.2;k++}return n-k})()} 個月達成。</p>`)}}
calc();
""",
 r"""
<h2>存錢的常見目標</h2>
<ul><li><b>緊急預備金</b>：一般建議準備 3～6 個月的生活費，萬一失業或生病時不用借錢。</li>
<li><b>頭期款</b>：通常是房價的 2～3 成，再加上裝潢、稅費和搬家費用。</li>
<li><b>旅費、婚禮</b>：先抓總預算，再用本工具算每月要存多少，比較不會刷卡分期。</li></ul>
<h2>常見問題</h2>
<h3>年報酬率要填多少？</h3><p>放在銀行活存或定存，可以填 1～2%。如果是投資，報酬會有起伏，不保證每年都有，保守估算比較安全。不想算利息就填 0。</p>
<h3>為什麼每月要存的錢比「目標 ÷ 月數」少一點？</h3><p>因為利息會幫你累積一部分，存越久、利率越高，差距越明顯。</p>
""")

# ================================================================ 紅包要包多少
tool("red-envelope", "紅包要包多少", "喜宴、滿月、白包，自動避開忌諱數字",
 "結婚紅包包多少｜喜宴紅包、滿月、入厝、白包金額建議，自動避開忌諱數字",
 "收到喜帖不知道包多少？依場合、你們的關係和喜宴的餐費，給你幾個常見又吉利的金額，自動避開含 4 的數字；白包也會照習俗用單數。",
 r"""
<div class="row">
 <div><label for="occ">什麼場合</label><select id="occ">
  <option value="wed">結婚喜宴（有出席）</option><option value="wedno">結婚（人不到、只包禮金）</option><option value="baby">滿月、彌月</option><option value="house">新居入厝</option><option value="funeral">喪事白包</option></select></div>
 <div><label for="rel">你們的關係</label><select id="rel">
  <option value="1">點頭之交、同事</option><option value="2" selected>朋友、合作夥伴</option><option value="3">好朋友、同學</option><option value="4">很好的朋友、親戚</option><option value="5">至親、死黨</option></select></div>
</div>
<div class="row" id="wedbox">
 <div><label for="meal">喜宴一桌大約多少（元，選填）</label><input id="meal" inputmode="decimal" placeholder="例如 18000" data-opt><small class="hint">不知道可以空著；一般喜宴一桌一萬多到兩萬多不等</small></div>
 <div><label for="ppl">你們幾個人出席</label><select id="ppl"><option value="1">1 人</option><option value="2">2 人</option><option value="3">3 人</option><option value="4">4 人</option></select></div>
</div>
<div class="result" id="out"></div>
""",
 r"""
const HAPPY=[600,800,1000,1200,1600,1800,2000,2200,2600,2800,3200,3600,6000,6600,8000,8800,10000,12000,16000,20000];
const SAD=[500,700,900,1100,1300,1500,1700,1900,2100,2300,2500,3100,3300,3500,5100,6100];
const BASE={wed:[1200,1600,2200,3600,6600],wedno:[600,800,1200,1600,2600],baby:[600,800,1200,1600,2000],house:[600,800,1200,1600,2200],funeral:[500,700,1100,1500,2100]};
function near(list,x){let lo=list.filter(v=>v>=x);return lo.length?lo[0]:list[list.length-1]}
function upto(list,x,k){const i=list.indexOf(near(list,x));return list.slice(i,i+k)}
function calc(){const o=$('occ').value,r=+$('rel').value,isW=o==='wed';$('wedbox').style.display=isW?'grid':'none';
 const L=o==='funeral'?SAD:HAPPY;let base=BASE[o][r-1],note='';
 if(isW){const meal=num('meal'),p=+$('ppl').value;base=base*(p===1?1:p===2?1.6:p===3?2.2:2.8);
  if(meal&&meal>0){const per=meal/10*p;if(per>base){base=per;note=`你們 ${p} 人的餐費大約 ${fmt(per)} 元，至少要包到這個數字，新人才不會虧。`}else note=`你們 ${p} 人的餐費大約 ${fmt(per)} 元，建議金額已經超過餐費。`}}
 const opts=upto(L,base,3);
 let h=`<div class="sub">建議包</div><div class="envs">`+opts.map((v,i)=>`<div class="env${o==='funeral'?' white':''}">${fmt(v)}<small>${i===0?'剛好':i===1?'大方':'很有心意'}</small></div>`).join('')+`</div>`;
 if(note)h+=`<p>${note}</p>`;
 h+=o==='funeral'?`<p class="sub">白包習俗上用<b>單數</b>（例如 1,100、2,100），避開雙數，表示不希望壞事成雙。紙鈔不用特別挑新鈔。</p>`:`<p class="sub">喜事習俗上用<b>雙數</b>，避開含「4」的數字（例如 1,400、2,400）。可以的話用新鈔。</p>`;
 h+=`<p class="sub">金額是常見的參考，各地習俗和交情不同，量力而為最重要；對方之前包給你的金額，也可以當作參考。</p>`;show(h)}
['occ','rel','ppl'].forEach(id=>$(id).addEventListener('change',calc));$('meal').addEventListener('input',calc);calc();
""",
 r"""
<h2>包紅包的常見習俗</h2>
<ul><li><b>喜事用雙數</b>：結婚、滿月、入厝等喜事，習慣包雙數，取「好事成雙」的意思。</li>
<li><b>避開 4</b>：「4」和「死」同音，像 1,400、2,400、4,000 這類金額一般會避開。</li>
<li><b>白包用單數</b>：喪事習慣包單數，例如 1,100、2,100，表示不希望壞事再來。</li>
<li><b>喜宴至少包到餐費</b>：有出席喜宴的話，紅包最好不低於你們吃掉的餐費（一桌價格 ÷ 10 × 出席人數）。</li></ul>
<h2>常見問題</h2>
<h3>人沒到要包多少？</h3><p>沒有出席不佔用餐費，一般可以比出席時少一些，心意到就好。</p>
<h3>夫妻兩人出席要包兩倍嗎？</h3><p>不一定要整整兩倍，但要考慮兩個人的餐費。本工具會依出席人數自動調整。</p>
""")
