# -*- coding: utf-8 -*-
# v3：全站新外觀＋兩個招牌工具（被資遣了怎麼辦、旅遊分帳）

# ---------------------------------------------------------------- 新外觀
CSS = r"""
:root{--bg:#f4f6f3;--card:#fff;--ink:#17201b;--muted:#5b675f;--line:#dfe5df;--accent:#0f7a5a;--accent-2:#0b5e45;--accent-soft:#e3f2ea;--warm:#ff8a3d;--warm-soft:#fff1e6;--warn:#a65300;--danger:#b42318}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;line-height:1.7;font-size:16px;overflow-x:clip}
a{color:var(--accent)}
.wrap{max-width:820px;margin:0 auto;padding:0 16px}
header.top{background:var(--accent);color:#fff;position:sticky;top:0;z-index:10;box-shadow:0 2px 10px rgba(0,0,0,.08)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 16px}
.brand{display:flex;align-items:center;gap:8px;font-weight:800;font-size:18px;text-decoration:none;color:#fff;letter-spacing:.5px}
.brand .mark{width:30px;height:30px;border-radius:9px;background:#fff;color:var(--accent);display:grid;place-items:center;font-size:17px;font-weight:900}
.brand em{font-style:normal;color:#c9f2dd}
.nw2 td:nth-child(2),.nw2 th:nth-child(2),.nw2 td:first-child{white-space:nowrap}
.top nav a{color:#e5f7ee;text-decoration:none;font-size:15px;padding:8px 4px}
main{padding:20px 0 48px}
h1{font-size:28px;line-height:1.3;margin:0 0 8px;letter-spacing:.3px}
h2{font-size:20px;margin:32px 0 10px}
h3{font-size:17px;margin:20px 0 4px}
.lead{color:var(--muted);margin:0 0 18px}
.crumb{font-size:14px;color:var(--muted);margin-bottom:6px}.crumb a{color:var(--muted)}
.pagehead{display:flex;gap:14px;align-items:flex-start;margin-bottom:6px}
.pagehead .ico{flex:none;width:52px;height:52px;border-radius:16px;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center}
.pagehead .ico svg{width:28px;height:28px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 1px 2px rgba(16,40,30,.04),0 8px 24px rgba(16,40,30,.05)}
.card h3:first-child{margin-top:0}
.step{display:flex;align-items:center;gap:8px;font-weight:700;font-size:16px;margin:18px 0 10px}
.step:first-child{margin-top:0}
.step b{width:26px;height:26px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;font-size:14px;flex:none}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(160px,100%),1fr));gap:12px;margin-bottom:12px}
label{display:block;font-size:14px;color:var(--muted);margin-bottom:4px;font-weight:500}
input,select{width:100%;padding:12px;font-size:17px;border:1.5px solid var(--line);border-radius:12px;background:#fbfcfb;color:var(--ink);font-family:inherit}
input:focus,select:focus{outline:none;border-color:var(--accent);background:#fff;box-shadow:0 0 0 3px var(--accent-soft)}
.check{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--ink);cursor:pointer}
.check input{width:20px;height:20px;accent-color:var(--accent)}
button{background:var(--accent);color:#fff;border:0;border-radius:12px;padding:12px 18px;font-size:16px;font-weight:700;cursor:pointer;font-family:inherit;min-height:44px}
button:hover{background:var(--accent-2)}
button.ghost{background:var(--accent-soft);color:var(--accent)}
button.plain{background:transparent;color:var(--muted);padding:6px 10px;min-height:36px;font-weight:500}
.hint{display:block;font-size:13px;color:var(--muted);margin-top:4px;line-height:1.5}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.chips button{background:#fff;color:var(--ink);border:1.5px solid var(--line);font-weight:500;padding:8px 14px;border-radius:999px;font-size:15px;min-height:40px}
.chips button:hover,.chips button.on{border-color:var(--accent);color:var(--accent);background:var(--accent-soft)}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
.tabs button{background:var(--accent-soft);color:var(--accent)}
.tabs button.on{background:var(--accent);color:#fff}
.result{margin-top:16px;background:linear-gradient(180deg,var(--accent-soft),#f1f9f4);border-radius:16px;padding:18px;min-height:24px}
.result .big{font-size:30px;font-weight:800;color:var(--accent-2);line-height:1.25}
.result .sub{color:var(--muted);font-size:14px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:10px;margin:12px 0}
.kpi{background:#fff;border-radius:14px;padding:12px 14px;border:1px solid var(--line)}
.kpi small{display:block;color:var(--muted);font-size:13px}
.kpi b{display:block;font-size:22px;line-height:1.3;color:var(--ink)}
.kpi.hot{border-color:var(--warm);background:var(--warm-soft)}
.note{font-size:14px;color:var(--warn)}
.err{font-size:14px;color:var(--danger)}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:8px}
th,td{border-bottom:1px solid var(--line);padding:9px 6px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:600}
.timeline{list-style:none;padding:0;margin:8px 0 0;position:relative}
.timeline li{position:relative;padding:0 0 16px 30px}
.timeline li::before{content:"";position:absolute;left:8px;top:8px;bottom:-8px;width:2px;background:var(--line)}
.timeline li:last-child::before{display:none}
.timeline li::after{content:"";position:absolute;left:2px;top:6px;width:14px;height:14px;border-radius:50%;background:#fff;border:3px solid var(--accent)}
.timeline .when{font-size:13px;font-weight:700;color:var(--accent)}
.timeline .what{font-weight:700}
.timeline .how{font-size:14px;color:var(--muted)}
.todo{display:flex;gap:8px;align-items:flex-start}
.todo input{width:20px;height:20px;margin-top:3px;flex:none;accent-color:var(--accent)}
.ad-slot{margin:24px 0;min-height:90px;border:1px dashed var(--line);border-radius:12px;display:flex;align-items:center;justify-content:center;color:#b8bfb9;font-size:12px}
.group h2{display:flex;align-items:center;gap:8px;margin:26px 0 12px;font-size:18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(170px,46%),1fr));gap:12px}
.tile{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s,border-color .15s}
.tile:hover{border-color:var(--accent);transform:translateY(-2px);box-shadow:0 8px 20px rgba(16,40,30,.08)}
.tile .ico{width:42px;height:42px;border-radius:12px;background:var(--accent-soft);color:var(--accent);display:grid;place-items:center}
.tile .ico svg{width:24px;height:24px}
.tile b{font-size:16px;line-height:1.35}
.tile small{color:var(--muted);font-size:13px;line-height:1.5}
.tile .badge{align-self:flex-start;font-size:12px;font-weight:700;color:var(--warm);background:var(--warm-soft);border-radius:999px;padding:1px 8px}
.hero{background:var(--accent);color:#fff;border-radius:22px;padding:24px 22px;margin-bottom:8px;position:relative;overflow:hidden}
.hero h1{color:#fff;font-size:28px}
.hero p{color:#dff5ea;margin:0;max-width:560px}
.hero::after{content:"";position:absolute;right:-40px;bottom:-60px;width:200px;height:200px;border-radius:50%;background:rgba(255,255,255,.08)}
.related{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}
.related a{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:7px 14px;text-decoration:none;font-size:14px}
.share{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.share a,.share button{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:44px;padding:10px 16px;border-radius:12px;font-size:15px;font-weight:700;text-decoration:none;border:0;cursor:pointer;font-family:inherit}
.share .line{background:#06c755;color:#fff}
.share .copy{background:var(--accent-soft);color:var(--accent)}
.autonote{font-size:13px;color:var(--muted);margin:12px 0 0}
.pill{display:inline-flex;align-items:center;gap:6px;background:var(--accent-soft);color:var(--accent-2);border-radius:999px;padding:6px 8px 6px 12px;font-size:15px;font-weight:600}
.pill button{background:transparent;color:var(--accent-2);padding:0 4px;min-height:0;font-size:18px;line-height:1}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 4px}
.exp{display:flex;justify-content:space-between;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line)}
.exp .t{font-weight:600}.exp .m{font-size:13px;color:var(--muted)}
.exp .amt{font-weight:800;white-space:nowrap}
.transfer{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin-top:8px;font-size:16px}
.transfer .arrow{color:var(--warm);font-weight:800}
.transfer .amt{margin-left:auto;font-weight:800;font-size:18px;color:var(--accent-2)}
details{background:#fafcfa;border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:10px 0}
details summary{cursor:pointer;font-weight:600;color:var(--accent)}
footer{border-top:1px solid var(--line);padding:22px 0 40px;color:var(--muted);font-size:13px;background:#fff}
footer a{color:var(--muted);margin-right:12px}
@media (max-width:480px){h1,.hero h1{font-size:24px}.result .big{font-size:25px}.card{padding:16px}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

def _svg(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
ICONS = {
 "leave-2027": _svg('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/><path d="M8 15l2 2 4-4"/>'),
 "annual-leave": _svg('<path d="M12 3v2"/><path d="M5 12a7 7 0 0 1 14 0z"/><path d="M12 12v8"/><path d="M4 21h16"/>'),
 "overtime": _svg('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2"/><path d="M9 2h6"/>'),
 "severance": _svg('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>'),
 "mortgage": _svg('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
 "split": _svg('<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M15 14.5c2.8 0 5 2.2 5 5"/>'),
 "gas": _svg('<path d="M4 20V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v15"/><path d="M3 20h12"/><path d="M14 9h2a2 2 0 0 1 2 2v5a1.5 1.5 0 0 0 3 0V8l-3-3"/><path d="M7 8h4"/>'),
 "unit-price": _svg('<path d="M20.6 13.4l-7.2 7.2a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.5"/>'),
}
BADGE = {"severance": "新版", "split": "新版"}

# ---------------------------------------------------------------- 被資遣了怎麼辦
tool("severance", "被資遣了怎麼辦", "資遣費、失業給付、待辦清單",
 "被資遣怎麼辦｜資遣費、預告工資、失業給付一次算＋離職待辦清單（2027 新制）",
 "輸入薪水和日期，一次算出資遣費、預告工資和失業給付能領多少，並依你的日期排出「被資遣後該做的事」待辦清單，照著做就不會漏掉該拿的錢。",
 r"""
<div class="step"><b>1</b>薪水</div>
<div class="row">
 <div><label for="avg">平均月薪（元）</label><input id="avg" inputmode="decimal" placeholder="例如 42000"><small class="hint">薪水每月差不多就直接填月薪；有加班費、固定津貼的話，用最近 6 個月薪水總和 ÷ 6</small></div>
 <div><label for="ins">就保月投保薪資（元）</label><input id="ins" inputmode="decimal" placeholder="不知道可先空著" data-opt><small class="hint">看薪資單上現在的就保投保金額；不知道就空著，會用月薪幫你估</small></div>
</div>
<div class="step"><b>2</b>日期</div>
<div class="row">
 <div><label for="s">到職日</label><input id="s" type="date"><small class="hint">2005/7/1 前到職的人，這裡填 2005/7/1，舊制年資在下面另外填</small></div>
 <div><label for="nd">公司通知你的日期</label><input id="nd" type="date"></div>
 <div><label for="e">最後上班日</label><input id="e" type="date"></div>
</div>
<div class="step"><b>3</b>你的狀況</div>
<div class="row">
 <div><label for="age">離職時年齡</label><input id="age" inputmode="numeric" placeholder="例如 38"></div>
 <div><label for="dep">扶養沒有工作收入的家人</label><select id="dep"><option value="0">沒有</option><option value="1">1 人</option><option value="2">2 人以上</option></select><small class="hint">配偶、父母、未成年子女或身障子女</small></div>
</div>
<p><label class="check"><input type="checkbox" id="hasold"> 我在 2005/7/1 之前就在這家公司（有保留舊制年資）</label></p>
<div class="row" id="oldbox" style="display:none">
 <div><label for="oy">舊制年資：年</label><input id="oy" inputmode="numeric" value="0"></div>
 <div><label for="om">月</label><input id="om" inputmode="numeric" value="0"></div>
 <div><label for="od">日</label><input id="od" inputmode="numeric" value="0"></div>
</div>
<div class="result" id="out"><span class="sub">填完上面三個步驟，下面會出現你能拿多少錢和待辦清單。</span></div>
""",
 r"""
$('hasold').onchange=()=>{$('oldbox').style.display=$('hasold').checked?'grid':'none'};
const WDN='日一二三四五六';
const fd=d=>`${d.getFullYear()}/${d.getMonth()+1}/${d.getDate()}（${WDN[d.getDay()]}）`;
const addD=(d,n)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+n);
function ymd(a,b){let y=b.getFullYear()-a.getFullYear(),m=b.getMonth()-a.getMonth(),d=b.getDate()-a.getDate();
 if(d<0){m--;d+=new Date(b.getFullYear(),b.getMonth(),0).getDate()}if(m<0){y--;m+=12}return [y,m,d]}
function noticeDays(y,m){const mo=y*12+m;if(mo<3)return 0;if(mo<12)return 10;if(y<3)return 20;return 30}
// 就業保險投保薪資：看離職那個月往前 6 個月的平均。2027 年起改用就保自己的分級表，上限 45,800 → 50,600
const IG26=[29500,30300,31800,33300,34800,36300,38200,40100,42000,43900,45800],IG27=[30900,31800,33300,34800,36300,38200,40100,42000,43900,45800,48200,50600];
function insAvg(w,guess,s,e){const L=[];for(let i=0;i<6;i++){const d=new Date(e.getFullYear(),e.getMonth()-i,1);if(i&&d<new Date(s.getFullYear(),s.getMonth(),1))break;const G=d.getFullYear()>=2027?IG27:IG26,cap=G[G.length-1];
  L.push(!guess||w<G[0]?Math.min(w,cap):G.find(x=>x>=w)||cap)}
 const C=[];L.forEach(x=>{const c=C.find(c=>c[0]===x);if(c)c[1]++;else C.push([x,1])});return{v:Math.round(L.reduce((a,b)=>a+b,0)/L.length),now:L[0],cap:e.getFullYear()>=2027?50600:45800,C:C.reverse(),n:L.length}}
function calc(){const avg=num('avg'),s=parseDate($('s').value),nd=parseDate($('nd').value),e=parseDate($('e').value),age=num('age'),dep=+$('dep').value;
 if(!avg||!s||!nd||!e||age===null){show('<span class="sub">填完上面三個步驟，下面會出現你能拿多少錢和待辦清單。</span>');return}
 if(e<=s){show('<span class="err">最後上班日要晚於到職日</span>');return}
 if(nd>e){show('<span class="err">通知日期不能晚於最後上班日</span>');return}
 const [y,m,d]=ymd(s,e);
 // 資遣費
 let base=0.5*(y+(m+d/30)/12),capped=false;if(base>6){base=6;capped=true}
 let sev=avg*base,oldBase=0;
 if($('hasold').checked){const oy=Math.floor(num('oy')||0),om=Math.floor(num('om')||0),od=Math.floor(num('od')||0);oldBase=oy+(om+(od>0?1:0))/12;sev+=avg*oldBase}
 // 預告工資
 const need=noticeDays(y,m),got=diffDays(nd,e),short=Math.max(0,need-got),noticePay=avg/30*short;
 // 失業給付
 const insIn=num('ins'),insGuess=!insIn,IA=insAvg(insIn||avg,insGuess,s,e),ins=IA.v,over=insIn>IA.cap;
 const rate=0.6+0.1*Math.min(dep,2),months=age>=45?9:6,ui=Math.round(ins*rate),uiTotal=ui*months;
 const newLaw=e>=new Date(2027,0,1);
 const eligibleYear=(y*12+m)>=12;
 const total=sev+noticePay;
 let h=`<div class="sub">公司應該給你的錢</div><div class="big">${fmt(total)} 元</div>
 <div class="kpis"><div class="kpi"><small>資遣費</small><b>${fmt(sev)} 元</b></div>
 <div class="kpi ${short?'hot':''}"><small>預告工資</small><b>${fmt(noticePay)} 元</b></div>
 <div class="kpi"><small>失業給付（政府發）</small><b>每月 ${fmt(ui)} 元</b></div>
 <div class="kpi"><small>失業給付最多可領</small><b>${months} 個月，共 ${fmt(uiTotal)} 元</b></div></div>`;
 if(over)h+=`<p class="note">⚠ 你填的投保薪資 ${fmt(insIn)} 元，超過就保上限，已經改用 ${fmt(IA.cap)} 元計算。</p>`;
 if(IA.C.length>1)h+=`<p class="note">💡 失業給付看的是離職前 6 個月的平均。就保上限 2027 年 1 月才提高，你有 ${IA.C[0][1]} 個月還是用舊的金額，所以用平均 ${fmt(ins)} 元來算。</p>`;
 h+=`<details><summary>看計算細節</summary><table class="sevd">
 <tr><td>新制年資</td><td>${y} 年 ${m} 個月 ${d} 天</td></tr>
 <tr><td>資遣費基數</td><td>新制 ${base.toFixed(4)} 個月${capped?'（已達上限 6 個月）':''}${oldBase?`＋舊制 ${oldBase.toFixed(4)} 個月`:''}</td></tr>
 <tr><td>法定預告期間</td><td>${need?need+' 天':'年資未滿 3 個月，不用預告'}</td></tr>
 <tr><td>公司實際提前通知</td><td>${got} 天${short?`，<b>少了 ${short} 天</b>，要補發這幾天的工資`:'，有符合規定'}</td></tr>
 ${IA.C.length>1?`<tr><td>前 ${IA.n} 個月平均投保薪資</td><td>${IA.C.map(c=>fmt(c[0])+' 元 '+c[1]+' 個月').join('、')}，平均 ${fmt(ins)} 元</td></tr>`:''}
 <tr><td>失業給付算法</td><td>${IA.C.length>1?'平均':''}月投保薪資 ${fmt(ins)} 元${insGuess?'（用月薪估算）':''} × ${Math.round(rate*100)}%${dep?`（含扶養加給 ${Math.min(dep,2)*10}%）`:''}</td></tr>
 </table></details>`;
 if(!eligibleYear)h+=`<p class="note">⚠ 失業給付要在離職前 3 年內，就業保險年資合計滿 1 年。你在這家公司未滿 1 年，如果之前的工作也有就保年資，可以合併計算。</p>`;
 // 待辦清單
 const pay30=addD(e,30);
 const items=[
  [fd(nd),'收到資遣通知','請公司用書面寫清楚：資遣原因、最後上班日、資遣費金額。從這天起到最後上班日，每週可以請最多 2 天「有薪謀職假」去面試。'],
  ['最後上班日前',`向公司要兩份文件`,'①「非自願離職證明書」（申請失業給付一定要）②「服務證明書」。也確認特休沒休完的天數要折現、最後一個月薪水怎麼算。'],
  [fd(e),'最後上班日','公司會幫你退勞保、就保、健保。記下退保日期。'],
  [fd(pay30),'資遣費最晚入帳日','新制資遣費要在離職後 30 天內發。超過還沒拿到，打勞動部 1955 專線或找勞工局。'],
  ['離職後盡快（最晚 2 年內）','申請失業給付','帶身分證、存摺封面、非自願離職證明，到住家附近的就業服務站辦「求職登記」，或在「台灣就業通」網站線上申請。'],
  ['求職登記後 7 天','開始領失業給付',`7 天內沒有推介到工作，就開始按月領。${newLaw?'':'（2026 年底以前就去登記的人，是 14 天。）'}之後每個月要回去做一次「失業再認定」，才會繼續發。`],
  ['離職後 1 個月內','處理健保','健保不能斷保。可以先依附在配偶或父母名下當眷屬，或到戶籍所在的區公所投保。領失業給付期間，本人和隨同加保眷屬自付的健保費由政府全額補助，不用另外申請。'],
 ];
 h+=`<h3 style="margin-top:18px">你的待辦清單</h3><ul class="timeline">`+items.map((it,i)=>`<li><div class="when">${it[0]}</div><label class="todo"><input type="checkbox" class="td" data-i="${i}"><span><span class="what">${it[1]}</span><br><span class="how">${it[2]}</span></span></label></li>`).join('')+`</ul>`;
 h+=`<p class="sub">公司不給離職證明或對資遣原因有爭議，可以向勞工局申請協處。試算僅供參考，實際金額以雇主核算、勞保局核定為準。</p>`;
 show(h);
 try{const done=JSON.parse(localStorage.getItem('twtools:sev-todo')||'[]');document.querySelectorAll('.td').forEach(c=>{c.checked=done.includes(+c.dataset.i);c.onchange=()=>{const v=[...document.querySelectorAll('.td')].filter(x=>x.checked).map(x=>+x.dataset.i);try{localStorage.setItem('twtools:sev-todo',JSON.stringify(v))}catch(_){}}})}catch(_){}
}
""",
 r"""
<h2>被資遣可以拿到哪些錢？</h2>
<p>被資遣時，錢有兩個來源：<b>公司給的</b>（資遣費、預告工資、特休折現）和<b>政府給的</b>（失業給付，從就業保險發）。很多人只知道資遣費，漏領了後面幾項。</p>
<table class="nw2"><tr><th>項目</th><th>誰給</th><th>怎麼算</th></tr>
<tr><td>資遣費</td><td>公司</td><td>新制每滿 1 年給 0.5 個月平均工資，最多 6 個月；舊制每滿 1 年給 1 個月</td></tr>
<tr><td>預告工資</td><td>公司</td><td>年資 3 個月～1 年要提前 10 天通知、1～3 年 20 天、3 年以上 30 天；不夠的天數要補發工資</td></tr>
<tr><td>特休折現</td><td>公司</td><td>沒休完的特休要換成工資</td></tr>
<tr><td>失業給付</td><td>政府</td><td>月投保薪資的 60%，扶養家人每人加 10%（最多加 20%）；最長 6 個月，45 歲以上最長 9 個月</td></tr>
<tr><td>健保費補助</td><td>政府</td><td>領失業給付期間，本人和隨同加保眷屬自付的健保費全額補助</td></tr></table>
<h2>2027 年失業給付新制</h2>
<p>《就業保險法》修正案已在 2026 年 11 月三讀，2027 年 1 月 1 日起上路。和被資遣的人最有關的四點：</p>
<ul><li><b>等待期縮短</b>：辦理求職登記後，原本要等 14 天沒有推介工作才開始給付，新制縮短為 7 天。看的是你去登記的日期，不是離職日。</li>
<li><b>投保薪資上限提高</b>：就保投保薪資和勞保脫鉤，上限從 45,800 元提高到 50,600 元（勞動部 2026/12/30 公告），失業給付每月最多從 27,480 元變成 30,360 元。勞保的上限還是 45,800 元。失業給付是看離職前 6 個月的平均投保薪資，所以 2027 年 1～5 月離職的人，平均還不到 50,600 元，6 月起離職才領得到最高金額。</li>
<li><b>提早就業獎助津貼提高</b>：提前找到工作，可領回還沒領的失業給付，比例從 50% 提高為 60%。</li>
<li><b>65 歲以上也能加保</b>：就業保險取消 65 歲的年齡上限。已經領勞保老年給付的人不行。</li></ul>
<h2>常見問題</h2>
<h3>公司叫我「自願離職」，可以嗎？</h3><p>如果是公司要你走，就不該寫自願離職。寫成自願離職會拿不到資遣費，也不能請領失業給付。不要隨便簽名，先向勞工局或 1955 專線諮詢。</p>
<h3>領失業給付期間可以打工嗎？</h3><p>可以，但每月收入要申報。打工收入加上失業給付超過最低工資的部分，會從失業給付扣除。</p>
<h3>提前找到工作，失業給付就沒了嗎？</h3><p>還沒領完就找到工作、並且穩定就業 3 個月以上，可以申請「提早就業獎助津貼」，領回一部分還沒領的失業給付。</p>
<p class="sub">資料依據：勞動基準法第 16、17、38 條，勞工退休金條例第 12 條，就業保險法第 5、9-1、11、16、18、19-1、25 條，就業保險投保薪資分級表（2027/1/1 施行），勞動部及勞保局公開資訊。</p>
""")

# ---------------------------------------------------------------- 旅遊分帳
tool("split", "旅遊分帳", "誰付了什麼都記下，自動算誰該轉給誰",
 "旅遊分帳｜多人出遊、聚餐記帳分帳，自動算出誰該轉帳給誰（免下載 App）",
 "出去玩每個人輪流付錢，最後算不清楚？把每筆花費記下來，自動算出最少的轉帳方式，一鍵複製結算結果貼到 LINE 群組。免下載、免註冊。",
 r"""
<div id="splitapp" data-custom>
<div class="step"><b>1</b>有哪些人</div>
<div style="display:flex;gap:8px"><input id="nm" placeholder="輸入名字，例如 阿智" maxlength="12"><button type="button" id="addm" style="flex:none">加入</button></div>
<div class="pills" id="members"></div>
<div class="step"><b>2</b>記一筆花費</div>
<div class="row">
 <div><label for="it">項目</label><input id="it" placeholder="例如 晚餐、住宿" maxlength="20"></div>
 <div><label for="am">金額（元）</label><input id="am" inputmode="decimal" placeholder="例如 2400"></div>
 <div><label for="pb">誰先付的</label><select id="pb"></select></div>
</div>
<label>分給誰</label>
<div class="chips" id="sharers"></div>
<details id="gasbox"><summary>開車？幫你算油錢</summary>
 <div class="row" style="margin-top:10px">
  <div><label for="gkm">總里程（公里）</label><input id="gkm" inputmode="decimal" placeholder="例如 300"></div>
  <div><label for="geff">油耗（公里/公升）</label><input id="geff" inputmode="decimal" placeholder="例如 12"></div>
  <div><label for="gpr">油價（元/公升）</label><input id="gpr" inputmode="decimal" placeholder="看加油站牌價"></div>
 </div>
 <button type="button" class="ghost" id="gasfill">算好填進金額</button> <span class="sub" id="gasmsg"></span>
</details>
<button type="button" id="adde">記下這筆</button> <span class="err" id="emsg"></span>
<div class="step"><b>3</b>結算</div>
<div id="list"></div>
<div class="result" id="out"><span class="sub">先加入至少 2 個人，再記下花費。</span></div>
<p style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><button type="button" class="ghost" id="copytxt">複製結算結果（貼到 LINE）</button><button type="button" class="plain" id="clr">清空重來</button></p>
</div>
""",
 r"""
const KEY='twtools:trip';
let S={members:[],exp:[]};
try{const v=JSON.parse(localStorage.getItem(KEY)||'null');if(v&&Array.isArray(v.members))S=v}catch(_){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(_){}};
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let sel=new Set();
function drawMembers(){
 $('members').innerHTML=S.members.map((m,i)=>`<span class="pill">${esc(m)}<button type="button" aria-label="移除 ${esc(m)}" data-rm="${i}">×</button></span>`).join('')||'<span class="sub">還沒有人，先加入成員</span>';
 const pv=$('pb').value;$('pb').innerHTML=S.members.map((m,i)=>`<option value="${i}">${esc(m)}</option>`).join('');if(pv!==''&&+pv<S.members.length)$('pb').value=pv;
 if(!sel.size)S.members.forEach((_,i)=>sel.add(i));
 $('sharers').innerHTML=S.members.length?`<button type="button" data-all="1">全部人</button>`+S.members.map((m,i)=>`<button type="button" class="${sel.has(i)?'on':''}" data-sh="${i}">${esc(m)}</button>`).join(''):'';
}
function settle(){const n=S.members.length,paid=Array(n).fill(0),owe=Array(n).fill(0);
 S.exp.forEach(x=>{paid[x.by]+=x.amt;const k=x.to.length;x.to.forEach(i=>owe[i]+=x.amt/k)});
 const net=paid.map((p,i)=>p-owe[i]);const cr=[],db=[];
 net.forEach((v,i)=>{if(v>0.5)cr.push([i,v]);else if(v<-0.5)db.push([i,-v])});
 cr.sort((a,b)=>b[1]-a[1]);db.sort((a,b)=>b[1]-a[1]);const tr=[];let a=0,b=0;
 while(a<db.length&&b<cr.length){const x=Math.min(db[a][1],cr[b][1]);tr.push([db[a][0],cr[b][0],Math.round(x)]);db[a][1]-=x;cr[b][1]-=x;if(db[a][1]<0.5)a++;if(cr[b][1]<0.5)b++}
 return {paid,owe,net,tr:tr.filter(t=>t[2]>0)}}
function draw(){drawMembers();
 const total=S.exp.reduce((s,x)=>s+x.amt,0);
 $('list').innerHTML=S.exp.length?S.exp.map((x,i)=>`<div class="exp"><div><div class="t">${esc(x.item||'花費')}</div><div class="m">${esc(S.members[x.by]||'?')} 先付・分給 ${x.to.length===S.members.length?'全部人':x.to.map(j=>esc(S.members[j])).join('、')}</div></div><div style="display:flex;align-items:center;gap:4px"><span class="amt">${fmt(x.amt)} 元</span><button type="button" class="plain" data-de="${i}" aria-label="刪除">刪除</button></div></div>`).join(''):'';
 if(S.members.length<2||!S.exp.length){show('<span class="sub">先加入至少 2 個人，再記下花費。</span>');save();return}
 const r=settle();
 let h=`<div class="sub">這次總共花了</div><div class="big">${fmt(total)} 元</div>`;
 h+=r.tr.length?`<h3 style="margin:14px 0 4px">要這樣轉帳就結清了</h3>`+r.tr.map(t=>`<div class="transfer"><b>${esc(S.members[t[0]])}</b><span class="arrow">→ 轉給 →</span><b>${esc(S.members[t[1]])}</b><span class="amt">${fmt(t[2])} 元</span></div>`).join(''):'<p><b>大家剛好打平，不用轉帳 🎉</b></p>';
 h+=`<details><summary>每個人的明細</summary><table><tr><th>成員</th><th>先付了</th><th>應分攤</th><th>差額</th></tr>`+S.members.map((m,i)=>`<tr><td>${esc(m)}</td><td>${fmt(r.paid[i])}</td><td>${fmt(r.owe[i])}</td><td>${r.net[i]>=0?'+':''}${fmt(r.net[i])}</td></tr>`).join('')+`</table></details>`;
 show(h);save()}
function addMember(){const v=$('nm').value.trim();if(!v)return;if(S.members.includes(v)){$('nm').select();return}
 S.members.push(v);sel.add(S.members.length-1);$('nm').value='';$('nm').focus();draw()}
$('addm').onclick=addMember;$('nm').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();addMember()}});
$('members').onclick=e=>{const i=e.target.dataset.rm;if(i===undefined)return;i|=0;
 if(S.exp.some(x=>x.by===i||x.to.includes(i))){$('emsg').textContent=`「${S.members[i]}」已經有記帳紀錄，要先刪掉相關花費才能移除`;return}
 S.members.splice(i,1);S.exp.forEach(x=>{if(x.by>i)x.by--;x.to=x.to.map(j=>j>i?j-1:j)});sel=new Set();$('emsg').textContent='';draw()};
$('sharers').onclick=e=>{const b=e.target;if(b.dataset.all){sel=new Set(S.members.map((_,i)=>i))}else if(b.dataset.sh!==undefined){const i=+b.dataset.sh;sel.has(i)?sel.delete(i):sel.add(i)}else return;drawMembers()};
$('adde').onclick=()=>{const amt=num('am');$('emsg').textContent='';
 if(S.members.length<2){$('emsg').textContent='先加入至少 2 個人';return}
 if(!amt||amt<=0){$('emsg').textContent='請輸入金額';return}
 if(!sel.size){$('emsg').textContent='至少選一個人分攤';return}
 S.exp.push({item:$('it').value.trim(),amt:Math.round(amt),by:+$('pb').value,to:[...sel].sort((a,b)=>a-b)});
 $('it').value='';$('am').value='';draw()};
$('list').onclick=e=>{const i=e.target.dataset.de;if(i===undefined)return;S.exp.splice(+i,1);draw()};
$('gasfill').onclick=()=>{const km=num('gkm'),ef=num('geff'),pr=num('gpr');if(!km||!ef||!pr){$('gasmsg').textContent='三格都要填';return}
 const v=Math.round(km/ef*pr);$('am').value=v;$('it').value='油錢';$('gasmsg').textContent=`約 ${fmt(v)} 元，已填好，按「記下這筆」`};
$('copytxt').onclick=function(){if(S.members.length<2||!S.exp.length)return;const r=settle(),total=S.exp.reduce((s,x)=>s+x.amt,0);
 let t=`【分帳結算】總共 ${fmt(total)} 元\n`;t+=r.tr.length?r.tr.map(x=>`${S.members[x[0]]} → ${S.members[x[1]]}：${fmt(x[2])} 元`).join('\n'):'大家打平，不用轉帳';
 t+=`\n\n明細：\n`+S.exp.map(x=>`・${x.item||'花費'} ${fmt(x.amt)} 元（${S.members[x.by]} 付）`).join('\n')+`\n\n用「台灣生活小工具」算的：${location.href.split('#')[0]}`;
 const b=this,done=()=>{b.textContent='已複製，去 LINE 貼上 ✓';setTimeout(()=>b.textContent='複製結算結果（貼到 LINE）',2500)};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,()=>prompt('複製以下文字：',t));else prompt('複製以下文字：',t)};
let clrArm=false;$('clr').onclick=function(){if(!clrArm){clrArm=true;this.textContent='再按一次確認清空';setTimeout(()=>{clrArm=false;this.textContent='清空重來'},3000);return}
 S={members:[],exp:[]};sel=new Set();clrArm=false;this.textContent='清空重來';draw()};
draw();
""",
 r"""
<h2>怎麼用最快？</h2>
<ol><li><b>先加人</b>：把一起出去的朋友名字都加進來。</li>
<li><b>每付一筆就記一筆</b>：誰付的、多少錢、分給誰。有人沒吃的那餐，就把他從「分給誰」取消。</li>
<li><b>最後看結算</b>：系統會算出最少的轉帳次數，按「複製結算結果」貼到 LINE 群組就好。</li></ol>
<p>資料會存在你的手機裡，旅途中關掉網頁再打開，記錄都還在。</p>
<h2>為什麼轉帳次數會變少？</h2>
<p>假設 A 欠 B 500、B 又欠 C 500，其實只要 A 直接轉 500 給 C 就結清了。本工具會自動幫你把這種來回抵銷掉，大家少轉幾次帳。</p>
<h2>常見問題</h2>
<h3>有人只吃一部分怎麼辦？</h3><p>把那筆拆成兩筆記：共同的部分分給全部人，他另外點的部分只分給他自己。</p>
<h3>開車的人要不要分油錢？</h3><p>看大家約定。展開「開車？幫你算油錢」，填里程、油耗、油價就會自動算好，記成一筆分給乘客即可；想讓駕駛免付，就把駕駛從「分給誰」取消。</p>
<h3>需要下載 App 嗎？</h3><p>不用。手機瀏覽器打開就能用，也可以加到手機主畫面，下次一鍵打開。</p>
""")

# 用新版取代舊版（保留排序）
_new = {t["slug"]: t for t in TOOLS[-2:]}
TOOLS[:] = [t for t in TOOLS[:-2]]
TOOLS[:] = [_new.get(t["slug"], t) for t in TOOLS]
