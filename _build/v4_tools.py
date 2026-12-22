# -*- coding: utf-8 -*-
# v4：各工具加入實用情境
CSS += r"""
.otrow{display:flex;flex-wrap:wrap;align-items:center;gap:8px;background:#fafcfa;border:1px solid var(--line);border-radius:12px;padding:10px;margin-bottom:8px}
.otrow select{flex:1 1 100%}.otrow input{width:76px;flex:none}.otrow span{font-size:14px;color:var(--muted)}
.days{display:flex;flex-wrap:wrap;gap:3px;margin:6px 0 4px}
.days i{font-style:normal;width:30px;height:34px;border-radius:7px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:11px;line-height:1.1;background:var(--accent-soft);color:var(--accent-2)}
.days i b{font-size:13px}.days i.lv{background:var(--warm);color:#fff}
.plan{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin-top:10px}
.plan .ph{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:baseline}
.plan .ph b{font-size:18px}
.plan .acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.plan .acts a,.plan .acts button{font-size:14px;min-height:38px;padding:7px 12px;border-radius:10px;background:var(--accent-soft);color:var(--accent);text-decoration:none;font-weight:700;border:0;display:inline-flex;align-items:center}
.legend{font-size:13px;color:var(--muted);display:flex;gap:14px;flex-wrap:wrap}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:4px}
.bars{margin-top:8px}.bar{display:grid;grid-template-columns:96px 1fr;gap:8px;align-items:center;font-size:13px;margin:4px 0}
.bar>span{white-space:nowrap}.bar .track{display:flex;height:18px;border-radius:6px;overflow:hidden;background:var(--line)}
.bar .p{background:var(--accent)}.bar .i{background:var(--warm)}
.meter{height:12px;border-radius:999px;background:var(--line);overflow:hidden;margin:6px 0}.meter span{display:block;height:100%}
.sec{border-top:1px dashed var(--line);margin-top:18px;padding-top:14px}
.promo{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.ptable td{padding:6px 4px}.ptable input,.ptable select{padding:9px;font-size:16px}
"""

T = {t["slug"]: t for t in TOOLS}

# ================================================================ 加班費：整月紀錄＋薪資單檢查
T["overtime"].update(
 short="整月加班一次算，檢查公司有沒有少給",
 title="加班費試算｜整月加班費一次算，檢查薪資單有沒有少給（勞基法第 24 條）",
 desc="把這個月的加班一筆一筆填進來（平日、休息日、國定假日都可以），一次算出應領的加班費；再填薪資單上實際領到的金額，馬上知道公司有沒有少給、少多少，以及該怎麼處理。",
 body=r"""
<div id="otapp" data-custom>
<div class="tabs" id="paytype"><button type="button" data-t="m">月薪制</button><button type="button" data-t="h">時薪制</button></div>
<div class="row"><div><label for="pay" id="lpay">月薪（元）</label><input id="pay" inputmode="decimal" placeholder="例如 36000"><small class="hint" id="payhint">固定每月領的津貼、全勤獎金也要加進去</small></div></div>
<div class="step"><b>1</b>這個月的加班紀錄</div>
<div id="rows"></div>
<small class="hint">平日填「下班後多做幾小時」；休息日、國定假日填「當天總共做幾小時」。同樣的加班有好幾次，就填在「次」，例如平日加班 2 小時做了 8 次。</small>
<p><button type="button" class="ghost" id="addrow">＋ 再加一種加班</button></p>
<div class="step"><b>2</b>檢查薪資單（選填）</div>
<div class="row"><div><label for="paid">薪資單上公司實際給的加班費（元）</label><input id="paid" inputmode="decimal" placeholder="填了幫你檢查有沒有少給"></div></div>
<div class="result" id="out"></div>
</div>
""",
 script=r"""
const TYPES={w:'平日',r:'休息日（通常週六）',h:'國定假日／特休日',x:'例假日（通常週日）'};
let pt='m',rows=[{t:'w',h:'',n:1}];const KEY='twtools:ot';
try{const v=JSON.parse(localStorage.getItem(KEY)||'null');if(v){pt=v.pt==='h'?'h':'m';if(Array.isArray(v.rows)&&v.rows.length)rows=v.rows;$('pay').value=v.pay||'';$('paid').value=v.paid||''}}catch(_){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify({pt,rows,pay:$('pay').value,paid:$('paid').value}))}catch(_){}};
function seg(h,a,b){return Math.max(0,Math.min(h,b)-a)}
function one(t,h){const p=[];let w='';
 if(t==='w'){if(h>4)w='平日加班一天最多 4 小時（正常工時加加班不得超過 12 小時）。';p.push([seg(h,0,2),4/3],[seg(h,2,4),5/3])}
 else if(t==='r'){if(h>12)w='休息日出勤一天不得超過 12 小時。';p.push([seg(h,0,2),4/3],[seg(h,2,8),5/3],[seg(h,8,12),8/3])}
 else if(t==='h'){if(h>12)w='一天工作不得超過 12 小時。';p.push([8,1],[seg(h,8,10),4/3],[seg(h,10,12),5/3])}
 else{w='例假日原則上不得要求出勤，只有天災、事變或突發事件才可以，事後必須補假。';p.push([8,1])}
 return [p.reduce((s,x)=>s+x[0]*x[1],0),w]}
function drawTabs(){document.querySelectorAll('#paytype button').forEach(x=>x.classList.toggle('on',x.dataset.t===pt));$('lpay').textContent=pt==='m'?'月薪（元）':'時薪（元）';$('pay').placeholder=pt==='m'?'例如 36000':'例如 196';$('payhint').textContent=pt==='m'?'固定每月領的津貼、全勤獎金也要加進去':'填你的時薪'}
function drawRows(){$('rows').innerHTML=rows.map((r,i)=>`<div class="otrow"><select data-i="${i}" data-k="t" aria-label="加班的日子">${Object.entries(TYPES).map(([k,v])=>`<option value="${k}"${r.t===k?' selected':''}>${v}</option>`).join('')}</select><input data-i="${i}" data-k="h" inputmode="decimal" placeholder="時數" value="${r.h}" aria-label="時數"><span>小時 ×</span><input data-i="${i}" data-k="n" inputmode="numeric" value="${r.n}" aria-label="次數"><span>次</span>${rows.length>1?`<button type="button" class="plain" data-del="${i}">刪除</button>`:''}</div>`).join('')}
function calc(){save();const pay=num('pay');
 if(!pay||pay<=0){show('<span class="sub">先填'+(pt==='m'?'月薪':'時薪')+'，再填加班紀錄。</span>');return}
 const hw=pt==='m'?pay/30/8:pay;let total=0,ws=new Set(),tb='',hrs=0,any=false;
 rows.forEach(r=>{const h=parseFloat(r.h),n=Math.max(0,Math.floor(parseFloat(r.n)||0));if(!(h>0)||!n)return;any=true;
  const [mult,w]=one(r.t,h);if(w)ws.add(w);const amt=hw*mult*n;total+=amt;if(r.t==='w'||r.t==='r')hrs+=h*n;
  tb+=`<tr><td>${TYPES[r.t].replace(/（.*）/,'')}</td><td>${+h.toFixed(2)} 小時 × ${n} 次</td><td>${fmt(amt)} 元</td></tr>`});
 if(!any){show('<span class="sub">填入加班時數就會自動計算。</span>');return}
 if(hrs>46)ws.add(`你這個月平日加休息日共加班 ${+hrs.toFixed(1)} 小時。一般規定每月加班上限是 46 小時（經工會或勞資會議同意，才能 3 個月合計不超過 138 小時）。`);
 let h=`<div class="sub">這個月應領加班費</div><div class="big">${fmt(total)} 元</div><div class="sub">平日每小時工資 ${fmt(hw,1)} 元${pt==='m'?'（月薪 ÷ 30 ÷ 8）':''}</div><table>${tb}</table>`;
 const paid=num('paid');
 if(paid!==null){const diff=total-paid;
  if(diff>1)h+=`<div class="kpis"><div class="kpi hot"><small>公司可能少給</small><b>${fmt(diff)} 元</b></div></div>
  <h3>少給了怎麼辦？</h3><ol><li><b>先確認算法</b>：問人資是怎麼算的，有沒有把加班換成補休、或是月薪裡已經約定包含加班費。</li><li><b>保留證據</b>：打卡紀錄、排班表、薪資單、主管要求加班的訊息都截圖存好。</li><li><b>申訴</b>：談不攏可以打勞動部 <b>1955</b> 專線諮詢，或向工作地的勞工局申訴、申請勞資爭議調解。加班費的請求權時效是 5 年。</li></ol>`;
  else h+=`<div class="kpis"><div class="kpi"><small>檢查結果</small><b>有給足 ✓</b></div></div>`}
 [...ws].forEach(w=>h+=`<p class="note">⚠ ${w}</p>`);
 h+='<p class="sub">這是另外加發在原本薪資之外的金額。試算僅供參考。</p>';show(h)}
document.querySelectorAll('#paytype button').forEach(b=>b.onclick=()=>{if(pt===b.dataset.t)return;pt=b.dataset.t;$('pay').value='';drawTabs();$('pay').focus();calc()});
$('rows').addEventListener('input',e=>{const i=e.target.dataset.i,k=e.target.dataset.k;if(i===undefined)return;rows[+i][k]=e.target.value;calc()});
$('rows').addEventListener('change',e=>{const i=e.target.dataset.i,k=e.target.dataset.k;if(i===undefined)return;rows[+i][k]=e.target.value;calc()});
$('rows').addEventListener('click',e=>{const i=e.target.dataset.del;if(i===undefined)return;rows.splice(+i,1);drawRows();calc()});
$('addrow').onclick=()=>{rows.push({t:'r',h:'',n:1});drawRows();calc();const ins=$('rows').querySelectorAll('input[data-k="h"]');ins[ins.length-1].focus()};
$('pay').addEventListener('input',calc);$('paid').addEventListener('input',calc);
drawTabs();drawRows();calc();
""")
T["overtime"]["article"] = r"""
<h2>怎麼用：一次算整個月</h2>
<ol><li>選月薪制或時薪制，填薪水。</li><li>把這個月的加班分類填進來，例如「平日 2 小時 × 8 次」「休息日 8 小時 × 2 次」。</li><li>填薪資單上實際領到的加班費，馬上知道有沒有少給。</li></ol>
""" + T["overtime"]["article"]

# ================================================================ 特休：剩餘天數、折現、排假
T["annual-leave"].update(
 short="還剩幾天、離職折現多少、怎麼排",
 title="特休天數試算｜依勞基法算特休、今年還剩幾天、沒休完折現多少",
 desc="輸入到職日，依勞基法第 38 條算出你有幾天特休；再填今年已經休了幾天，告訴你還剩幾天、沒休完可以換多少錢，並一鍵幫你用剩下的假排出最長連假。",
 body=r"""
<div class="row">
 <div><label for="start">到職日</label><input id="start" type="date"></div>
 <div><label for="calcd">計算日</label><input id="calcd" type="date"></div>
</div>
<div class="row">
 <div><label for="used">這個年度已經休了幾天</label><input id="used" inputmode="decimal" value="0"></div>
 <div><label for="pay">月薪（元，選填）</label><input id="pay" inputmode="decimal" placeholder="填了算沒休完能換多少錢" data-opt></div>
</div>
<div class="result" id="out"><span class="sub">填到職日後會自動計算。</span></div>
""",
 script=r"""
$('calcd').value=todayStr();
function monthsBetween(a,b){let m=(b.getFullYear()-a.getFullYear())*12+(b.getMonth()-a.getMonth());if(b.getDate()<a.getDate())m--;return m}
function daysFor(m){if(m<6)return 0;if(m<12)return 3;const y=Math.floor(m/12);if(y<2)return 7;if(y<3)return 10;if(y<5)return 14;if(y<10)return 15;return Math.min(30,15+(y-9))}
function addMonths(d,m){return new Date(d.getFullYear(),d.getMonth()+m,d.getDate())}
function nextStep(m){for(const s of [6,12,24,36,60,120]){if(m<s)return s}const y=Math.floor(m/12);return y>=24?null:(y+1)*12}
function ymd(d){return d.getFullYear()+'/'+(d.getMonth()+1)+'/'+d.getDate()+'（民國 '+(d.getFullYear()-1911)+' 年）'}
function calc(){const s=parseDate($('start').value),c=parseDate($('calcd').value);
 if(!s||!c){show('<span class="sub">填到職日後會自動計算。</span>');return}
 if(c<s){show('<span class="err">計算日要晚於到職日</span>');return}
 const m=monthsBetween(s,c),d=daysFor(m),y=Math.floor(m/12),mm=m%12,used=Math.max(0,num('used')||0),left=Math.max(0,d-used),pay=num('pay');
 let h=`<div class="sub">年資 ${y} 年 ${mm} 個月</div><div class="big">這個年度特休 ${d} 天</div>
 <div class="kpis"><div class="kpi"><small>已休</small><b>${+used.toFixed(1)} 天</b></div><div class="kpi ${left?'hot':''}"><small>還剩</small><b>${+left.toFixed(1)} 天</b></div>${pay?`<div class="kpi"><small>沒休完可換</small><b>${fmt(pay/30*left)} 元</b></div>`:''}</div>`;
 const ns=nextStep(m);if(ns!==null){const nd=addMonths(s,ns);h+=`<p class="sub">下一次：${ymd(nd)} 年資滿 ${ns<12?ns+' 個月':ns/12+' 年'}，特休變為 ${daysFor(ns)} 天</p>`}else h+=`<p class="sub">已達法定上限 30 天</p>`;
 if(left>=1)h+=`<p><a href="leave-2027.html?k=${Math.min(8,Math.floor(left))}" style="font-weight:700">用剩下的 ${Math.min(8,Math.floor(left))} 天，幫我排 2027 最長連假 →</a></p>`;
 h+=`<p class="sub">年度終結或離職時沒休完的特休，雇主要換成工資發給你（日薪 = 月薪 ÷ 30）；雙方協商也可以遞延到下一年度。以週年制計算，公司若採曆年制，請以公司規定為準。</p>`;show(h)}
""")

# ================================================================ 2027 請假攻略：日曆條、加到 Google 日曆
_lv = T["leave-2027"]
_lv["body"] = _lv["body"].replace('<div class="result" id="out"></div>', '<div class="legend"><span><i style="background:var(--accent-soft)"></i>本來就放假</span><span><i style="background:var(--warm)"></i>要請假的日子</span></div>\n<div class="result" id="out"></div>')
_lv["script"] = _lv["script"].replace(
 "function calc(){const k=+$('k').value,mon=+$('mon').value;const ps=plans(k,mon);",
 r"""const ymd8=d=>d.getFullYear()+String(d.getMonth()+1).padStart(2,'0')+String(d.getDate()).padStart(2,'0');
function strip(p){let h='';for(let d=new Date(p.a);d<=p.b;d=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)){const lv=p.leave.some(x=>+x===+d);h+=`<i class="${lv?'lv':''}"><b>${d.getDate()}</b>${WD[d.getDay()]}</i>`}return `<div class="days">${h}</div>`}
function gcal(p){const end=new Date(p.b.getFullYear(),p.b.getMonth(),p.b.getDate()+1);const t=`連假 ${p.len} 天（請 ${p.used} 天）`;const det='要請假的日子：'+p.leave.map(f).join('、');
 return 'https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent(t)+'&dates='+ymd8(p.a)+'/'+ymd8(end)+'&details='+encodeURIComponent(det+'\n（台灣生活小工具 2027 請假攻略）')}
let PS=[];
function ics(i){const p=PS[i];if(!p)return;const end=new Date(p.b.getFullYear(),p.b.getMonth(),p.b.getDate()+1);
 const s=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//twtools//leave//ZH','BEGIN:VEVENT','UID:'+ymd8(p.a)+'-'+p.used+'@twtools','DTSTAMP:'+ymd8(new Date())+'T000000Z','DTSTART;VALUE=DATE:'+ymd8(p.a),'DTEND;VALUE=DATE:'+ymd8(end),'SUMMARY:連假 '+p.len+' 天（請 '+p.used+' 天）','DESCRIPTION:要請假的日子：'+p.leave.map(f).join('、'),'END:VEVENT','END:VCALENDAR'].join('\r\n');
 try{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:'text/calendar'}));a.download='連假-'+ymd8(p.a)+'.ics';document.body.appendChild(a);a.click();a.remove()}catch(_){}}
try{const q=new URLSearchParams(location.search).get('k');if(q&&+q>=1&&+q<=8)$('k').value=String(Math.floor(+q))}catch(_){}
function calc(){const k=+$('k').value,mon=+$('mon').value;const ps=plans(k,mon);PS=ps;""")
_lv["script"] = _lv["script"].replace(
 r"""let h=`<div class="big">請 ${ps[0].used} 天，最多連休 ${ps[0].len} 天</div><table><tr><th>連休</th><th>期間</th><th>要請假的日子</th></tr>`;
 ps.forEach(p=>{h+=`<tr><td><b>${p.len} 天</b><div class="sub">請 ${p.used} 休 ${p.len}${p.names.length?'・'+p.names.join('、'):''}</div></td><td>${f(p.a)}～${f(p.b)}</td><td>${p.leave.map(f).join('<br>')}</td></tr>`});
 show(h+'</table><p class="sub">依政府行政機關辦公日曆表，民間企業請以公司行事曆為準。</p>')}""",
 r"""let h=`<div class="big">請 ${ps[0].used} 天，最多連休 ${ps[0].len} 天</div>`;
 ps.forEach((p,i)=>{h+=`<div class="plan"><div class="ph"><b>連休 ${p.len} 天</b><span class="sub">請 ${p.used} 休 ${p.len}${p.names.length?'・'+p.names.join('、'):''}</span></div><div class="sub">${f(p.a)}～${f(p.b)}</div>${strip(p)}<div class="sub">要請假：${p.leave.map(f).join('、')}</div><div class="acts"><a href="${gcal(p)}" target="_blank" rel="noopener">加到 Google 日曆</a><button type="button" data-ics="${i}">下載到手機行事曆（.ics）</button></div></div>`});
 show(h+'<p class="sub">依政府行政機關辦公日曆表，民間企業請以公司行事曆為準。</p>')}
$('out').addEventListener('click',e=>{const i=e.target.dataset.ics;if(i!==undefined)ics(+i)});""")
assert "data-ics" in _lv["script"] and "function strip" in _lv["script"], "leave patch failed"
_lv["short"] = "排出最長連假，一鍵加到日曆"

# ================================================================ 房貸：走勢、提前還款、負擔比
T["mortgage"].update(
 short="月付、利息走勢、提前還款省多少",
 title="房貸試算｜月付金、本金利息走勢、提前還款能省多少、收入負擔比",
 desc="輸入貸款金額、利率與年期，算出每月房貸和總利息；再看每 5 年本金利息的變化、提前還一筆錢能省多少利息，以及以你的收入來說負擔重不重。",
 body=r"""
<div class="step"><b>1</b>貸款條件</div>
<div class="row">
 <div><label for="amt">貸款金額（萬元）</label><input id="amt" inputmode="decimal" placeholder="例如 1000"><small class="hint">單位是「萬」，貸 1,200 萬就填 1200</small></div>
 <div><label for="rate">年利率（%）</label><input id="rate" inputmode="decimal" placeholder="例如 2.2"></div>
 <div><label for="yrs">貸款年期（年）</label><input id="yrs" inputmode="numeric" value="30"></div>
 <div><label for="grace">寬限期（年）</label><input id="grace" inputmode="numeric" value="0"><small class="hint">沒有寬限期填 0</small></div>
</div>
<div class="chips"><button type="button" data-set="yrs=20">20 年</button><button type="button" data-set="yrs=30">30 年</button><button type="button" data-set="yrs=40">40 年</button><button type="button" data-set="grace=0">無寬限期</button><button type="button" data-set="grace=3">寬限 3 年</button><button type="button" data-set="grace=5">寬限 5 年</button></div>
<div class="step"><b>2</b>負擔得起嗎？（選填）</div>
<div class="row"><div><label for="inc">家庭每月收入（元）</label><input id="inc" inputmode="decimal" placeholder="例如 90000" data-opt></div></div>
<div class="step"><b>3</b>想提前還款？（選填）</div>
<div class="row">
 <div><label for="pyr">第幾年後還</label><input id="pyr" inputmode="numeric" placeholder="例如 5" data-opt></div>
 <div><label for="pamt">一次還多少（萬元）</label><input id="pamt" inputmode="decimal" placeholder="例如 100" data-opt></div>
 <div><label for="pmode">還完之後</label><select id="pmode"><option value="term">年期不變，月付變少</option><option value="pay">月付不變，提早還完</option></select></div>
</div>
<div class="result" id="out"><span class="sub">填貸款金額和利率就會自動計算。</span></div>
""",
 script=r"""
function pmt(P,r,n){return n<=0?0:(r===0?P/n:P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1))}
function sched(P,r,N,G,pre){// 每月 [本金,利息]
 let B=P,rows=[],pay=pmt(P,r,N-G),newPay=null,endM=N;
 for(let m=1;m<=N;m++){const it=B*r;const pr=m<=G?0:Math.min(B,pay-it);B-=pr;rows.push([pr,it]);
  if(pre&&m===pre.m){const before=B;B=Math.max(0,B-pre.x);rows[rows.length-1][0]+=before-B;if(pre.mode==='term'&&B>0.5){pay=pmt(B,r,N-m)}newPay=pay}
  if(m>G&&B<=0.5){endM=m;break}}
 return {rows,interest:rows.reduce((s,x)=>s+x[1],0),pay:pmt(P,r,N-G),newPay,endM}}
function calc(){const amt=num('amt'),rate=num('rate'),yrs=Math.floor(num('yrs')||0),g=Math.floor(num('grace')||0);
 if(!amt||rate===null||rate<0||yrs<1){show('<span class="sub">填貸款金額和利率就會自動計算。</span>');return}
 if(g<0||g>=yrs){show('<span class="err">寬限期要小於貸款年期</span>');return}
 const P=amt*10000,r=rate/100/12,N=yrs*12,G=g*12;const base=sched(P,r,N,G,null);const io=P*r;
 let h='';
 if(g>0)h+=`<div class="sub">寬限期 ${g} 年內每月只繳利息</div><div class="big">${fmt(io)} 元/月</div><div class="sub" style="margin-top:6px">寬限期後每月本息</div><div class="big">${fmt(base.pay)} 元/月</div>`;
 else h+=`<div class="sub">每月要繳</div><div class="big">${fmt(base.pay)} 元</div>`;
 h+=`<div class="kpis"><div class="kpi"><small>貸款本金</small><b>${fmt(P)} 元</b></div><div class="kpi"><small>總利息</small><b>${fmt(base.interest)} 元</b></div><div class="kpi"><small>總共要還</small><b>${fmt(P+base.interest)} 元</b></div></div>`;
 // 每 5 年本金/利息
 const grp=[];for(let i=0;i<base.rows.length;i+=60){const sl=base.rows.slice(i,i+60);grp.push([i/12+1,Math.min((i+60)/12,yrs),sl.reduce((s,x)=>s+x[0],0),sl.reduce((s,x)=>s+x[1],0)])}
 const mx=Math.max(...grp.map(x=>x[2]+x[3]));
 h+=`<h3>每 5 年繳的錢，本金和利息各多少</h3><div class="legend"><span><i style="background:var(--accent)"></i>本金</span><span><i style="background:var(--warm)"></i>利息</span></div><div class="bars">`+grp.map(x=>`<div class="bar"><span>第 ${x[0]}～${x[1]} 年</span><div class="track" style="width:${((x[2]+x[3])/mx*100).toFixed(1)}%" title="本金 ${fmt(x[2])}、利息 ${fmt(x[3])}"><span class="p" style="width:${(x[2]/(x[2]+x[3])*100).toFixed(1)}%"></span><span class="i" style="flex:1"></span></div></div>`).join('')+`</div><p class="sub">前期繳的錢大多是利息，越後期本金比例越高，所以提前還款越早越省。</p>`;
 // 負擔比
 const inc=num('inc');if(inc){const ratio=Math.max(base.pay,io)/inc*100;const col=ratio<=30?'var(--accent)':ratio<=40?'var(--warm)':'var(--danger)';
  h+=`<div class="sec"><h3 style="margin-top:0">負擔比：月付占收入 ${ratio.toFixed(1)}%</h3><div class="meter"><span style="width:${Math.min(100,ratio)}%;background:${col}"></span></div><p class="sub">${ratio<=30?'在常見建議的 1/3 以內，負擔相對安全。':ratio<=40?'超過收入 1/3，日常開銷和緊急預備金要多留意。':'超過收入 4 成，壓力很大，建議提高頭期款、延長年期或降低總價。'}</p></div>`}
 // 提前還款
 const py=Math.floor(num('pyr')||0),pa=num('pamt');
 if(py&&pa){const m=py*12;
  if(m<=G)h+=`<p class="note">提前還款的年份要在寬限期之後（第 ${g+1} 年以後）。</p>`;
  else if(m>=N)h+=`<p class="note">提前還款的年份要在貸款年期之內。</p>`;
  else{const pre=sched(P,r,N,G,{m,x:pa*10000,mode:$('pmode').value});const save=base.interest-pre.interest;
   h+=`<div class="sec"><h3 style="margin-top:0">第 ${py} 年後提前還 ${fmt(pa)} 萬</h3><div class="kpis"><div class="kpi hot"><small>省下利息</small><b>${fmt(save)} 元</b></div>`+
   ($('pmode').value==='term'?`<div class="kpi"><small>之後每月改繳</small><b>${fmt(pre.newPay||0)} 元</b></div>`:`<div class="kpi"><small>提早還完</small><b>${Math.floor((N-pre.endM)/12)} 年 ${(N-pre.endM)%12} 個月</b></div>`)+`</div><p class="sub">提前還款前，記得先問銀行有沒有違約金（綁約期），通常綁 1～3 年。</p></div>`}}
 h+=`<p class="sub">以「本息平均攤還」、固定利率試算，實際金額以銀行核定為準。</p>`;show(h)}
""")

# ================================================================ 比價：促銷
T["unit-price"].update(
 short="第二件 6 折、買二送一，哪個划算",
 title="比價計算機｜第二件 6 折、買二送一、大包裝，哪個最划算",
 desc="全聯、家樂福、藥妝店的促銷太多看不懂？輸入價格、容量和促銷方式（第二件幾折、買幾送幾、打幾折），自動換算真正的單價，告訴你哪個最划算、要買幾件才算到優惠。",
 body=r"""
<div class="row"><div><label for="unit">比較單位</label><select id="unit"><option value="g">克 / 毫升（以每 100 計）</option><option value="pc">個 / 包 / 片 / 抽（以每 1 計）</option></select></div></div>
<div id="items"></div>
<div class="result" id="out"><span class="sub">至少填兩個商品的價格和容量。</span></div>
""",
 script=r"""
const N=3,L='ABC';
$('items').innerHTML=[0,1,2].map(i=>`<div class="otrow" style="display:block"><b>商品 ${L[i]}${i===2?'（選填）':''}</b>
<div class="promo" style="margin-top:6px"><div><label for="p${i}">單件售價（元）</label><input id="p${i}" inputmode="decimal"${i===2?' data-opt':''}></div><div><label for="q${i}">每件容量／數量</label><input id="q${i}" inputmode="decimal"${i===2?' data-opt':''}></div>
<div><label for="k${i}">促銷</label><select id="k${i}"><option value="none">沒有促銷</option><option value="second">第二件打折</option><option value="bxgy">買幾送幾</option><option value="off">全部打折</option></select></div>
<div><label for="v${i}" id="lv${i}">—</label><input id="v${i}" inputmode="decimal" data-opt placeholder=""></div></div></div>`).join('');
function lab(i){const k=$('k'+i).value,lb=$('lv'+i),v=$('v'+i);v.disabled=k==='none';
 lb.textContent={none:'—',second:'第二件打幾折（例如 6）',bxgy:'買幾送幾（例如 2+1）',off:'打幾折（例如 8、75）'}[k];v.placeholder={none:'',second:'6',bxgy:'2+1',off:'8'}[k]}
const rate=v=>{v=parseFloat(v);if(!(v>0))return null;return v<10?v/10:v<100?v/100:null};
for(let i=0;i<N;i++){$('k'+i).addEventListener('change',()=>{lab(i)});lab(i)}
function item(i){const p=num('p'+i),q=num('q'+i);if(!(p>0&&q>0))return null;const k=$('k'+i).value,v=$('v'+i).value.trim();let cnt=1,cost=p,txt='單買 1 件';
 if(k==='second'){const r=rate(v);if(r===null)return {err:`商品 ${L[i]} 的折數看不懂`};cnt=2;cost=p+p*r;txt=`買 2 件（第二件 ${v} 折）`}
 else if(k==='bxgy'){const m=v.match(/^(\d+)\s*[+＋送]\s*(\d+)$/);if(!m)return {err:`商品 ${L[i]} 請用「2+1」的格式`};const b=+m[1],g=+m[2];cnt=b+g;cost=p*b;txt=`買 ${b} 送 ${g}（${cnt} 件付 ${b} 件的錢）`}
 else if(k==='off'){const r=rate(v);if(r===null)return {err:`商品 ${L[i]} 的折數看不懂`};cost=p*r;txt=`打 ${v} 折`}
 return {n:L[i],u:cost/(q*cnt),cost,cnt,txt,single:p/q}}
function calc(){const per=$('unit').value==='g'?100:1,un=$('unit').value==='g'?'每 100 克／毫升':'每個';const its=[];
 for(let i=0;i<N;i++){const x=item(i);if(x&&x.err){show(`<span class="err">${x.err}</span>`);return}if(x)its.push(x)}
 if(its.length<2){show('<span class="sub">至少填兩個商品的價格和容量。</span>');return}
 its.sort((a,b)=>a.u-b.u);const b=its[0];
 let h=`<div class="big">商品 ${b.n} 最划算</div><div class="sub">${b.txt}，${un} ${fmt(b.u*per,2)} 元</div><table><tr><th>商品</th><th>怎麼買</th><th>${un}</th><th></th></tr>`;
 its.forEach(x=>h+=`<tr><td>${x.n}</td><td>${x.txt}<div class="sub">要付 ${fmt(x.cost)} 元</div></td><td>${fmt(x.u*per,2)} 元</td><td>${x===b?'<b>最便宜</b>':'貴 '+fmt((x.u/b.u-1)*100,1)+'%'}</td></tr>`);
 h+='</table>';const pr=its.filter(x=>x.cnt>1);if(pr.length)h+=`<p class="sub">⚠ 促銷要買到 ${pr.map(x=>`商品 ${x.n} ${x.cnt} 件`).join('、')} 才有這個單價，只買 1 件不算。用不完、會過期的東西，便宜也別多買。</p>`;
 show(h)}
""")
T["unit-price"]["article"] = r"""
<h2>台灣常見促銷，換算成「真正打幾折」</h2>
<table><tr><th>促銷</th><th>等於打幾折</th></tr>
<tr><td>第二件 6 折</td><td>兩件平均 8 折</td></tr><tr><td>第二件半價</td><td>兩件平均 75 折</td></tr>
<tr><td>買一送一</td><td>平均 5 折</td></tr><tr><td>買二送一</td><td>平均約 67 折</td></tr><tr><td>買三送一</td><td>平均 75 折</td></tr></table>
""" + T["unit-price"]["article"]

# ================================================================ 油錢：直接填加油金額
T["gas"].update(
 short="填加油金額或里程，每人分多少",
 title="油錢分攤計算｜填加油金額或里程，算出開車出遊每人分多少",
 desc="開車出遊的油錢、過路費、停車費怎麼分？有加油收據就直接填金額，沒有就用里程估算，自動算出每人要付多少。一群人輪流付錢的話，可以改用旅遊分帳。",
 body=r"""
<div class="tabs" id="gmode"><button type="button" data-m="sum" class="on">我有加油金額</button><button type="button" data-m="km">用里程估算</button></div>
<div class="row" id="sumbox"><div><label for="fuel">加油總金額（元）</label><input id="fuel" inputmode="decimal" placeholder="例如 1200"><small class="hint">這趟所有加油收據加起來</small></div></div>
<div class="row" id="kmbox" style="display:none">
 <div><label for="km">總里程（公里）</label><input id="km" inputmode="decimal" placeholder="例如 300"></div>
 <div><label for="eff">油耗（公里/公升）</label><input id="eff" inputmode="decimal" placeholder="例如 12"><small class="hint">一般轎車約 10～16，不知道就填 12</small></div>
 <div><label for="price">油價（元/公升）</label><input id="price" inputmode="decimal" placeholder="看加油站牌價"></div>
</div>
<div class="row">
 <div><label for="toll">過路費（元）</label><input id="toll" inputmode="decimal" value="0"></div>
 <div><label for="park">停車費（元）</label><input id="park" inputmode="decimal" value="0"></div>
 <div><label for="ppl">分攤人數</label><input id="ppl" inputmode="numeric" value="4"></div>
</div>
<p><label class="check"><input type="checkbox" id="drv"> 駕駛不用付（辛苦費）</label></p>
<div class="result" id="out"><span class="sub">填好就會自動計算。</span></div>
<p class="sub">一群人輪流付錢、還有住宿和餐費要分？用 <a href="split.html">旅遊分帳</a> 一次結清。</p>
""",
 script=r"""
let gm='sum';try{gm=localStorage.getItem('twtools:gasmode')==='km'?'km':'sum'}catch(_){}
function setMode(m){gm=m;try{localStorage.setItem('twtools:gasmode',m)}catch(_){}document.querySelectorAll('#gmode button').forEach(b=>b.classList.toggle('on',b.dataset.m===m));$('sumbox').style.display=m==='sum'?'grid':'none';$('kmbox').style.display=m==='km'?'grid':'none';calc()}
document.querySelectorAll('#gmode button').forEach(b=>b.onclick=()=>setMode(b.dataset.m));
function calc(){let fuel=null,extra='';
 if(gm==='sum'){fuel=num('fuel')}else{const km=num('km'),eff=num('eff'),pr=num('price');if(km&&eff&&pr){fuel=km/eff*pr;extra=`約 ${fmt(km/eff,1)} 公升`}}
 const toll=num('toll')||0,park=num('park')||0,ppl=Math.floor(num('ppl')||0),payers=ppl-($('drv').checked?1:0);
 if(fuel===null||ppl<1){show('<span class="sub">填好就會自動計算。</span>');return}
 if(payers<1){show('<span class="err">扣掉駕駛後沒有人可以分攤</span>');return}
 const total=fuel+toll+park;
 show(`<div class="sub">${$('drv').checked?`除了駕駛，${payers} 人`:`${ppl} 人`}平分</div><div class="big">每人 ${fmt(Math.ceil(total/payers))} 元</div>
 <table><tr><td>油錢</td><td>${fmt(fuel)} 元${extra?`（${extra}）`:''}</td></tr><tr><td>過路費＋停車費</td><td>${fmt(toll+park)} 元</td></tr><tr><th>總花費</th><th>${fmt(total)} 元</th></tr></table>`)}
setMode(gm);
""")

# ================================================================ 旅遊分帳：常用項目＋直接填加油金額
_sp = T["split"]
_sp["body"] = _sp["body"].replace(
 '<label>分給誰</label>',
 '<div class="chips" id="quick"><button type="button" data-q="油錢">⛽ 油錢</button><button type="button" data-q="過路費">過路費</button><button type="button" data-q="停車費">停車費</button><button type="button" data-q="住宿">住宿</button><button type="button" data-q="餐費">餐費</button><button type="button" data-q="門票">門票</button></div>\n<label>分給誰</label>')
_sp["body"] = _sp["body"].replace(
 '<details id="gasbox"><summary>開車？幫你算油錢</summary>',
 '<details id="gasbox"><summary>沒有加油收據？用里程估算油錢</summary><p class="sub" style="margin:8px 0 0">有加油收據的話，直接按上面的「⛽ 油錢」，填加油總金額就好。</p>')
_sp["script"] = _sp["script"].replace("draw();\n", "$('quick').onclick=e=>{const q=e.target.dataset.q;if(!q)return;$('it').value=q;$('am').focus()};\ndraw();\n", 1)
assert "data-q" in _sp["body"] and "$('quick')" in _sp["script"], "split patch failed"
_sp["article"] = _sp["article"].replace("<h3>開車的人要不要分油錢？</h3><p>看大家約定。展開「開車？幫你算油錢」，填里程、油耗、油價就會自動算好，記成一筆分給乘客即可；想讓駕駛免付，就把駕駛從「分給誰」取消。</p>",
 "<h3>油錢怎麼記？</h3><p>有加油收據最簡單：按「⛽ 油錢」，填這趟加油的總金額，記成一筆分給大家。沒有收據的話，展開「用里程估算油錢」，填里程、油耗、油價就會算好。想讓駕駛免付，就把駕駛從「分給誰」取消。</p>")
