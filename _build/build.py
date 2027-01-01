# -*- coding: utf-8 -*-
"""台灣生活小工具站 產生器：python3 build.py <輸出資料夾>"""
import sys, os, json, datetime, urllib.parse

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
SITE_NAME = "台灣生活小工具"
SITE_URL = "https://geslsc.github.io/tw-tools"  # 網域確定後改這裡
TODAY = datetime.date.today().isoformat()

CSS = r"""
:root{--bg:#f7f6f2;--card:#fff;--ink:#1f2328;--muted:#5d6670;--line:#e4e1d8;--accent:#1f7a5c;--accent-soft:#e6f2ec;--warn:#9a5b00}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;line-height:1.7;font-size:16px}
a{color:var(--accent)}
header.top{background:var(--card);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;padding:12px 16px}
.brand{font-weight:700;font-size:18px;text-decoration:none;color:var(--ink)}
.brand span{color:var(--accent)}
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
main{padding:24px 0 48px}
h1{font-size:26px;line-height:1.35;margin:0 0 8px}
h2{font-size:20px;margin:32px 0 8px}
h3{font-size:17px;margin:20px 0 4px}
.lead{color:var(--muted);margin:0 0 20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:12px}
label{display:block;font-size:14px;color:var(--muted);margin-bottom:4px}
input,select{width:100%;padding:11px 12px;font-size:17px;border:1px solid var(--line);border-radius:10px;background:#fff;color:var(--ink);font-family:inherit}
input:focus,select:focus{outline:2px solid var(--accent);border-color:transparent}
.check{display:flex;align-items:center;gap:8px;font-size:15px;color:var(--ink)}
.check input{width:auto}
button{background:var(--accent);color:#fff;border:0;border-radius:10px;padding:12px 18px;font-size:16px;font-weight:600;cursor:pointer;font-family:inherit}
button.ghost{background:var(--accent-soft);color:var(--accent)}
.result{margin-top:16px;background:var(--accent-soft);border-radius:12px;padding:16px;min-height:24px}
.result .big{font-size:28px;font-weight:700;color:var(--accent);line-height:1.3}
.result .sub{color:var(--muted);font-size:14px}
.note{font-size:14px;color:var(--warn)}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:8px}
th,td{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left}
th{color:var(--muted);font-weight:600}
.ad-slot{margin:24px 0;min-height:90px;border:1px dashed var(--line);border-radius:10px;display:flex;align-items:center;justify-content:center;color:#b5b0a3;font-size:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.tile{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;text-decoration:none;color:var(--ink)}
.tile:hover{border-color:var(--accent)}
.tile b{display:block;font-size:17px;margin-bottom:4px}
.tile small{color:var(--muted)}
.related{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}
.related a{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:6px 12px;text-decoration:none;font-size:14px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
.tabs button{background:var(--accent-soft);color:var(--accent)}
.tabs button.on{background:var(--accent);color:#fff}
footer{border-top:1px solid var(--line);padding:20px 0 40px;color:var(--muted);font-size:13px}
footer a{color:var(--muted);margin-right:12px}
.best{outline:2px solid var(--accent)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px}
.top nav a{color:var(--muted);text-decoration:none;font-size:15px;padding:8px 4px}
.hint{display:block;font-size:13px;color:var(--muted);margin-top:4px;line-height:1.5}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 14px}
.chips button{background:#fff;color:var(--ink);border:1px solid var(--line);font-weight:500;padding:8px 14px;border-radius:999px;font-size:15px;min-height:40px}
.chips button:hover{border-color:var(--accent);color:var(--accent)}
.share{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.share a,.share button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 16px;border-radius:10px;font-size:15px;font-weight:600;text-decoration:none;border:0;cursor:pointer;font-family:inherit}
.share .line{background:#06c755;color:#fff}
.share .copy{background:var(--accent-soft);color:var(--accent)}
.autonote{font-size:13px;color:var(--muted);margin:10px 0 0}
.crumb{font-size:14px;color:var(--muted);margin-bottom:6px}.crumb a{color:var(--muted)}
.group{margin-top:8px}.group h2{margin:24px 0 10px;font-size:18px}
button{min-height:44px}
.card select{appearance:auto}
@media (max-width:480px){h1{font-size:23px}.result .big{font-size:24px}}
"""

ADS_ON = False  # AdSense 通過後改成 True，廣告框就會回來
AD = '<div class="ad-slot" aria-hidden="true">廣告</div>' if ADS_ON else ''

# ---------------------------------------------------------------- 工具定義
TOOLS = []
def tool(slug, name, short, title, desc, body, script, article):
    TOOLS.append(dict(slug=slug, name=name, short=short, title=title, desc=desc,
                      body=body, script=script, article=article))

COMMON_JS = r"""
const $=id=>document.getElementById(id);
const num=id=>{const v=parseFloat(String($(id).value).replace(/,/g,''));return isNaN(v)?null:v};
const fmt=(n,d=0)=>Number(n).toLocaleString('zh-TW',{minimumFractionDigits:d,maximumFractionDigits:d});
const show=(html)=>{$('out').innerHTML=html};
const todayStr=()=>{const t=new Date();return t.getFullYear()+'/'+String(t.getMonth()+1).padStart(2,'0')+'/'+String(t.getDate()).padStart(2,'0')};
const parseDate=v=>{if(!v)return null;let s=String(v).trim().replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248)).replace(/^民國\s*/,'').replace(/[年月.\-－／\s]+/g,'/').replace(/日$/,'').replace(/\/+$/,'');
 let y,m,d;const p=s.split('/');
 if(p.length===1){const t=p[0];if(/^\d{8}$/.test(t)){y=+t.slice(0,4);m=+t.slice(4,6);d=+t.slice(6)}else if(/^\d{7}$/.test(t)){y=+t.slice(0,3);m=+t.slice(3,5);d=+t.slice(5)}else if(/^\d{6}$/.test(t)){y=+t.slice(0,2);m=+t.slice(2,4);d=+t.slice(4)}else return null}
 else if(p.length===3&&p.every(x=>/^\d+$/.test(x))){[y,m,d]=p.map(Number)}else return null;
 if(y<1000)y+=1911;if(y<1900||y>2100)return null;const r=new Date(y,m-1,d);if(r.getFullYear()!==y||r.getMonth()!==m-1||r.getDate()!==d)return null;return r};
const DAY=86400000;
const diffDays=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/DAY);
const LUNAR_DAYS=['','初一','初二','初三','初四','初五','初六','初七','初八','初九','初十','十一','十二','十三','十四','十五','十六','十七','十八','十九','二十','廿一','廿二','廿三','廿四','廿五','廿六','廿七','廿八','廿九','三十'];
const ZODIAC={'子':'鼠','丑':'牛','寅':'虎','卯':'兔','辰':'龍','巳':'蛇','午':'馬','未':'羊','申':'猴','酉':'雞','戌':'狗','亥':'豬'};
function lunar(d){
  const parts=new Intl.DateTimeFormat('zh-TW-u-ca-chinese',{year:'numeric',month:'long',day:'numeric'}).formatToParts(d);
  const g=t=>(parts.find(p=>p.type===t)||{}).value;
  const yn=g('yearName')||'';const day=parseInt(g('day'),10);
  return {relatedYear:parseInt(g('relatedYear'),10),yearName:yn,month:g('month'),day:day,dayText:LUNAR_DAYS[day]||String(day),zodiac:ZODIAC[yn.slice(-1)]||''};
}
"""

# 1 坪數換算
tool("ping", "坪數換算", "坪 ↔ 平方公尺 互換",
 "坪數換算｜坪換平方公尺、平方公尺換坪 線上計算",
 "輸入坪數或平方公尺，立即換算。1 坪約等於 3.3058 平方公尺，看房、裝潢、租屋都用得到。",
 r"""
<div class="row">
 <div><label for="p">坪</label><input id="p" inputmode="decimal" placeholder="例如 30"></div>
 <div><label for="m">平方公尺（㎡）</label><input id="m" inputmode="decimal" placeholder="例如 99.17"></div>
</div>
<div class="result" id="out"><span class="sub">在任一格輸入數字，另一格會自動換算。</span></div>
""",
 r"""
const R=400/121; // 1坪 = 400/121 ㎡
function fromP(){const p=num('p');if(p===null){show('<span class="sub">請輸入數字</span>');return}
 const m=p*R;$('m').value=+m.toFixed(2);show(`<div class="big">${fmt(p,2)} 坪 = ${fmt(m,2)} ㎡</div><div class="sub">約 ${fmt(p*2,1)} 張榻榻米大小（1 坪約 2 張）</div>`)}
function fromM(){const m=num('m');if(m===null){show('<span class="sub">請輸入數字</span>');return}
 const p=m/R;$('p').value=+p.toFixed(2);show(`<div class="big">${fmt(m,2)} ㎡ = ${fmt(p,2)} 坪</div><div class="sub">1 平方公尺約 0.3025 坪</div>`)}
$('p').addEventListener('input',fromP);$('m').addEventListener('input',fromM);
""",
 r"""
<h2>坪數怎麼換算？</h2>
<p>台灣的「坪」源自日本的面積單位，1 坪定義為 400/121 平方公尺，約等於 <b>3.3058 平方公尺</b>；反過來，1 平方公尺約等於 <b>0.3025 坪</b>。</p>
<ul><li>坪 → 平方公尺：坪數 × 3.3058</li><li>平方公尺 → 坪：平方公尺 × 0.3025</li></ul>
<h2>常見坪數對照表</h2>
<table><tr><th>坪</th><th>平方公尺</th></tr>
<tr><td>5 坪</td><td>約 16.53 ㎡</td></tr><tr><td>10 坪</td><td>約 33.06 ㎡</td></tr>
<tr><td>20 坪</td><td>約 66.12 ㎡</td></tr><tr><td>30 坪</td><td>約 99.17 ㎡</td></tr>
<tr><td>40 坪</td><td>約 132.23 ㎡</td></tr><tr><td>50 坪</td><td>約 165.29 ㎡</td></tr></table>
<h2>常見問題</h2>
<h3>1 坪大概多大？</h3><p>大約是兩張單人榻榻米併在一起的大小，也接近邊長 1.82 公尺的正方形。</p>
<h3>權狀坪數和室內坪數一樣嗎？</h3><p>不一樣。權狀坪數通常包含公共設施、陽台等，實際能使用的室內面積會比較小。看房時建議問清楚「室內實坪」。</p>
""")

# 2 分帳
tool("split", "分帳計算器", "聚餐、旅遊平均分攤",
 "分帳計算器｜聚餐平均分攤、含服務費 一鍵算每人多少",
 "輸入總金額與人數，自動算出每人要付多少，可加 10% 服務費，並幫你處理除不盡的零頭。",
 r"""
<div class="row">
 <div><label for="t">總金額（元）</label><input id="t" inputmode="decimal" placeholder="例如 3580"></div>
 <div><label for="n">人數</label><input id="n" inputmode="numeric" value="4"></div>
 <div><label for="s">服務費 %</label><input id="s" inputmode="decimal" value="0"></div>
</div>
<div class="chips"><button type="button" data-set="s=0">不收服務費</button><button type="button" data-set="s=10">加 10% 服務費</button><button type="button" data-set="n=2">2 人</button><button type="button" data-set="n=4">4 人</button><button type="button" data-set="n=6">6 人</button></div>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">輸入後按「計算」。</span></div>
""",
 r"""
function calc(){const t=num('t'),n=Math.floor(num('n')||0),s=num('s')||0;
 if(!t||t<=0||n<1){show('<span class="note">請輸入正確的總金額與人數</span>');return}
 const total=Math.round(t*(1+s/100));const each=total/n;const up=Math.ceil(each);const extra=up*n-total;
 let h=`<div class="big">每人 ${fmt(each,each%1?1:0)} 元</div><div class="sub">應付總額 ${fmt(total)} 元${s?`（含服務費 ${s}%）`:''}，共 ${n} 人</div>`;
 if(each%1){h+=`<p class="sub">若每人收 ${fmt(up)} 元，總共會多收 ${fmt(extra)} 元，可由收款人退回或當小費。</p>`}
 show(h)}
""",
 r"""
<h2>分帳怎麼算最公平？</h2>
<p>最常見的方式是「總金額 ÷ 人數」。如果餐廳有收 10% 服務費，要先把服務費加進總額再平分：</p>
<p><b>每人金額 =（消費金額 ×（1 + 服務費%））÷ 人數</b></p>
<h2>常見問題</h2>
<h3>除不盡怎麼辦？</h3><p>常見做法是每人無條件進位到整數元，多收的零頭由負責付款的人退回，或直接當作他的辛苦費。本工具會幫你算出多收多少。</p>
<h3>有人沒喝酒，要另外算嗎？</h3><p>可以先把共同費用平分，個人加點的品項再各自付，比較不容易有爭議。</p>
""")

# 3 油錢
tool("gas", "油錢分攤計算", "開車出遊每人分多少",
 "油錢計算機｜開車出遊油錢、過路費、停車費 分攤計算",
 "輸入里程、油耗與油價，算出這趟車程的油錢，再加上過路費、停車費，自動平分給每位乘客。",
 r"""
<div class="row">
 <div><label for="km">單程距離（公里）</label><input id="km" inputmode="decimal" placeholder="例如 150"></div>
 <div><label for="eff">油耗（公里/公升）</label><input id="eff" inputmode="decimal" placeholder="例如 13"><small class="hint">一般轎車約 10～16，不知道就填 12</small></div>
 <div><label for="price">油價（元/公升）</label><input id="price" inputmode="decimal" placeholder="填當天油價"><small class="hint">看加油站牌價，92 或 95 無鉛</small></div>
</div>
<div class="row">
 <div><label for="toll">過路費（元）</label><input id="toll" inputmode="decimal" value="0"></div>
 <div><label for="park">停車費（元）</label><input id="park" inputmode="decimal" value="0"></div>
 <div><label for="ppl">分攤人數</label><input id="ppl" inputmode="numeric" value="4"></div>
</div>
<p><label class="check"><input type="checkbox" id="rt" checked> 來回（距離 × 2）</label></p>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">輸入後按「計算」。</span></div>
""",
 r"""
function calc(){const km=num('km'),eff=num('eff'),pr=num('price'),toll=num('toll')||0,park=num('park')||0,ppl=Math.floor(num('ppl')||0);
 if(!km||!eff||!pr||ppl<1){show('<span class="note">請填寫距離、油耗、油價與人數</span>');return}
 const dist=km*($('rt').checked?2:1);const liters=dist/eff;const fuel=liters*pr;const total=fuel+toll+park;
 show(`<div class="big">每人 ${fmt(Math.ceil(total/ppl))} 元</div>
 <table><tr><td>總里程</td><td>${fmt(dist,1)} 公里</td></tr><tr><td>用油量</td><td>約 ${fmt(liters,1)} 公升</td></tr>
 <tr><td>油錢</td><td>${fmt(fuel)} 元</td></tr><tr><td>過路費＋停車費</td><td>${fmt(toll+park)} 元</td></tr>
 <tr><th>總花費</th><th>${fmt(total)} 元</th></tr></table>`)}
""",
 r"""
<h2>油錢怎麼算？</h2>
<p><b>油錢 = 總里程 ÷ 油耗（公里/公升）× 每公升油價</b></p>
<p>例如來回 300 公里、車子油耗 13 公里/公升、油價 30 元，油錢約為 300 ÷ 13 × 30 ≈ 692 元。</p>
<p>油錢加過路費、停車費，再除以要付錢的人數，就是每人要付的錢。</p>
<h2>常見問題</h2>
<h3>我的車油耗是多少？</h3><p>可以看儀表板的平均油耗，或用「加滿油 → 記下里程 → 下次加滿時看加了幾公升」的方法自己算：跑的公里數 ÷ 加的公升數。</p>
<h3>油價要填多少？</h3><p>油價每週可能調整，請填出發當天加油站的牌價，算出來最準。</p>
<h3>駕駛要不要分攤？</h3><p>看大家約定。想讓駕駛免付，人數一樣填車上所有人（包含駕駛），再勾「駕駛不用付」，就會由其他人平分，過路費、停車費也一起算。例如 4 個人勾了以後，就是 3 個人分。</p>
""")

# 4 房貸
tool("mortgage", "房貸試算", "每月要繳多少、總利息",
 "房貸試算｜本息平均攤還 每月月付金、總利息 計算（含寬限期）",
 "輸入貸款金額、年利率與年期，算出每月房貸月付金與總利息，可設定寬限期，買房前先算清楚。",
 r"""
<div class="row">
 <div><label for="amt">貸款金額（萬元）</label><input id="amt" inputmode="decimal" placeholder="例如 1000"><small class="hint">單位是「萬」，貸 1,200 萬就填 1200</small></div>
 <div><label for="rate">年利率（%）</label><input id="rate" inputmode="decimal" placeholder="例如 2.2"></div>
 <div><label for="yrs">貸款年期（年）</label><input id="yrs" inputmode="numeric" value="30"></div>
 <div><label for="grace">寬限期（年）</label><input id="grace" inputmode="numeric" value="0"><small class="hint">沒有寬限期填 0</small></div>
</div>
<div class="chips"><button type="button" data-set="yrs=20">20 年</button><button type="button" data-set="yrs=30">30 年</button><button type="button" data-set="yrs=40">40 年</button><button type="button" data-set="grace=0">無寬限期</button><button type="button" data-set="grace=3">寬限 3 年</button><button type="button" data-set="grace=5">寬限 5 年</button></div>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">輸入後按「計算」。</span></div>
""",
 r"""
function pmt(P,r,n){return r===0?P/n:P*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1)}
function calc(){const amt=num('amt'),rate=num('rate'),yrs=Math.floor(num('yrs')||0),g=Math.floor(num('grace')||0);
 if(!amt||rate===null||rate<0||yrs<1||g<0||g>=yrs){show('<span class="note">請確認金額、利率、年期；寬限期要小於年期</span>');return}
 const P=amt*10000,r=rate/100/12,n=(yrs-g)*12;const interestOnly=P*r;const m=pmt(P,r,n);
 const total=interestOnly*g*12+m*n;const interest=total-P;
 let h='';
 if(g>0){h+=`<div class="sub">寬限期 ${g} 年內，每月只繳利息</div><div class="big">${fmt(interestOnly)} 元/月</div><div class="sub" style="margin-top:8px">寬限期後 ${yrs-g} 年，每月本息</div><div class="big">${fmt(m)} 元/月</div>`}
 else{h+=`<div class="big">每月 ${fmt(m)} 元</div>`}
 h+=`<table><tr><td>貸款本金</td><td>${fmt(P)} 元</td></tr><tr><td>總利息</td><td>${fmt(interest)} 元</td></tr><tr><th>總還款</th><th>${fmt(total)} 元</th></tr></table>`;
 h+=`<p class="sub">以「本息平均攤還」、固定利率試算，實際金額以銀行核定為準。</p>`;show(h)}
""",
 r"""
<h2>房貸月付金怎麼算？</h2>
<p>台灣房貸最常見的是「本息平均攤還」：每個月繳的金額固定，前期利息佔比較高，後期本金佔比較高。公式為：</p>
<p><b>月付金 = 本金 × 月利率 ×（1+月利率）^期數 ÷［（1+月利率）^期數 − 1］</b></p>
<p>月利率 = 年利率 ÷ 12，期數 = 年期 × 12。</p>
<h2>什麼是寬限期？</h2>
<p>寬限期內只繳利息、不還本金，每月負擔較輕；但寬限期結束後，本金要在剩下的年期內還完，月付金會明顯變高，總利息也會增加。</p>
<h2>常見問題</h2>
<h3>利率會變嗎？</h3><p>多數房貸是機動利率，會隨央行升降息與銀行指標利率調整。本工具以固定利率試算，適合用來抓大概的預算。</p>
<h3>月付金佔收入多少比較安全？</h3><p>常見的參考說法是不超過家庭月收入的三分之一，但仍要看你的生活支出與其他負債。</p>
""")

# 5 特休
tool("annual-leave", "特休天數試算", "依勞基法年資計算",
 "特休天數試算｜依勞基法第38條 年資換算特休幾天（週年制）",
 "輸入到職日，依勞動基準法第 38 條計算你目前的特休天數、年資，以及下一次增加特休的日期。",
 r"""
<div class="row">
 <div><label for="start">到職日</label><input id="start" type="date"></div>
 <div><label for="calcd">計算日</label><input id="calcd" type="date"></div>
</div>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">選擇到職日後按「計算」。</span></div>
""",
 r"""
$('calcd').value=todayStr();
function monthsBetween(a,b){let m=(b.getFullYear()-a.getFullYear())*12+(b.getMonth()-a.getMonth());if(b.getDate()<a.getDate())m--;return m}
function daysFor(m){if(m<6)return 0;if(m<12)return 3;const y=Math.floor(m/12);if(y<2)return 7;if(y<3)return 10;if(y<5)return 14;if(y<10)return 15;return Math.min(30,15+(y-9))}
function addMonths(d,m){const r=new Date(d.getFullYear(),d.getMonth()+m,d.getDate());return r}
function nextStep(m){const steps=[6,12,24,36,60,120];for(const s of steps){if(m<s)return s}const y=Math.floor(m/12);return y>=24?null:(y+1)*12}
function ymd(d){return d.getFullYear()+'/'+(d.getMonth()+1)+'/'+d.getDate()+'（民國 '+(d.getFullYear()-1911)+' 年）'}
function calc(){const s=parseDate($('start').value),c=parseDate($('calcd').value);
 if(!s||!c||c<s){show('<span class="note">請確認日期（計算日要晚於到職日）</span>');return}
 const m=monthsBetween(s,c);const d=daysFor(m);const y=Math.floor(m/12),mm=m%12;
 let h=`<div class="sub">年資 ${y} 年 ${mm} 個月</div><div class="big">目前特休 ${d} 天</div>`;
 const ns=nextStep(m);
 if(ns!==null){const nd=addMonths(s,ns);h+=`<p class="sub">下一次：${ymd(nd)} 年資滿 ${ns<12?ns+' 個月':ns/12+' 年'}，特休變為 ${daysFor(ns)} 天</p>`}
 else{h+=`<p class="sub">已達法定上限 30 天</p>`}
 h+=`<p class="sub">以週年制（依到職日起算）計算。公司若採曆年制，會按比例分段給假，天數分配可能不同，請以公司規定為準。</p>`;show(h)}
""",
 r"""
<h2>勞基法特休天數表</h2>
<p>依《勞動基準法》第 38 條，勞工在同一雇主或事業單位繼續工作滿一定期間，應給予以下特別休假：</p>
<table><tr><th>年資</th><th>特休天數</th></tr>
<tr><td>6 個月以上未滿 1 年</td><td>3 天</td></tr><tr><td>1 年以上未滿 2 年</td><td>7 天</td></tr>
<tr><td>2 年以上未滿 3 年</td><td>10 天</td></tr><tr><td>3 年以上未滿 5 年</td><td>每年 14 天</td></tr>
<tr><td>5 年以上未滿 10 年</td><td>每年 15 天</td></tr><tr><td>10 年以上</td><td>每年加 1 天，最多 30 天</td></tr></table>
<h2>常見問題</h2>
<h3>特休沒休完怎麼辦？</h3><p>年度終結或離職時未休的特休，雇主應發給工資；經勞雇雙方協商，也可遞延到下一年度使用。</p>
<h3>週年制和曆年制差在哪？</h3><p>週年制從到職日起算；曆年制以每年 1/1 到 12/31 為一個週期，公司會依比例分段給假，但總天數不得少於法定標準。</p>
<h3>兼職、工讀生也有特休嗎？</h3><p>有。部分工時勞工同樣適用，但天數可能依工時比例計算。</p>
<p class="sub">資料依據：勞動基準法第 38 條。勞動部另有官方試算系統可交叉確認。</p>
""")

# 6 日期相差
tool("days-between", "日期天數計算", "兩個日期差幾天、N 天後是哪天",
 "日期計算機｜兩個日期相差幾天、幾天後是幾月幾號",
 "計算兩個日期之間相差幾天、幾週，或從某天開始往後（往前）推算 N 天是哪一天。適合算交往紀念日、倒數、到期日。",
 r"""
<h3 style="margin-top:0">兩個日期相差幾天</h3>
<div class="row">
 <div><label for="a">開始日期</label><input id="a" type="date"></div>
 <div><label for="b">結束日期</label><input id="b" type="date"></div>
</div>
<p><label class="check"><input type="checkbox" id="inc"> 包含開始當天（例如算「第幾天」）</label></p>
<button onclick="calc1()">計算相差天數</button>
<h3>N 天後是哪天</h3>
<div class="row">
 <div><label for="c">起始日期</label><input id="c" type="date"></div>
 <div><label for="nd">天數（往前請填負數）</label><input id="nd" inputmode="numeric" placeholder="例如 100"></div>
</div>
<button class="ghost" onclick="calc2()">推算日期</button>
<div class="result" id="out"><span class="sub">選一種計算方式。</span></div>
""",
 r"""
$('a').value=todayStr();$('c').value=todayStr();
const WD='日一二三四五六';
function calc1(){const a=parseDate($('a').value),b=parseDate($('b').value);if(!a||!b){show('<span class="note">請選擇兩個日期</span>');return}
 let d=diffDays(a,b);const sign=d<0?-1:1;let ad=Math.abs(d)+($('inc').checked?1:0);
 show(`<div class="big">${sign<0?'相差（反向）':'相差'} ${fmt(ad)} 天</div><div class="sub">約 ${Math.floor(ad/7)} 週又 ${ad%7} 天${$('inc').checked?'（含開始當天）':''}</div>`)}
function calc2(){const c=parseDate($('c').value),n=num('nd');if(!c||n===null){show('<span class="note">請選擇起始日期並輸入天數</span>');return}
 const r=new Date(c.getFullYear(),c.getMonth(),c.getDate()+Math.round(n));
 show(`<div class="big">${r.getFullYear()} 年 ${r.getMonth()+1} 月 ${r.getDate()} 日（星期${WD[r.getDay()]}）</div><div class="sub">從 ${$('c').value} ${n<0?'往前':'往後'} ${fmt(Math.abs(n))} 天</div>`)}
""",
 r"""
<h2>怎麼算兩個日期差幾天？</h2>
<p>一般說「相差幾天」是不含開始當天，例如 1 月 1 日到 1 月 3 日相差 2 天。如果你要算的是「交往第幾天」「上班第幾天」，通常要包含第一天，請勾選「包含開始當天」。</p>
<h2>常見用途</h2>
<ul><li>交往紀念日、寶寶出生第幾天</li><li>考試、婚禮、出國倒數</li><li>合約、保固、試用期到期日（例如 90 天後）</li></ul>
<h2>常見問題</h2>
<h3>有算到閏年嗎？</h3><p>有。本工具依實際日曆計算，會自動處理大小月與閏年 2 月 29 日。</p>
""")

# 7 農曆
tool("lunar", "國曆轉農曆", "農曆日期、生肖、干支",
 "國曆轉農曆｜國曆農曆換算、查生肖與干支年",
 "選擇國曆日期，立即查出對應的農曆日期、干支年與生肖，適合查生日、拜拜、節日。",
 r"""
<div class="row"><div><label for="d">國曆日期</label><input id="d" type="date"></div></div>
<button onclick="calc()">換算</button>
<div class="result" id="out"><span class="sub">選擇日期後按「換算」。</span></div>
""",
 r"""
$('d').value=todayStr();
function calc(){const d=parseDate($('d').value);if(!d){show('<span class="note">請選擇日期</span>');return}
 try{const L=lunar(d);
  show(`<div class="big">農曆 ${L.month}${L.dayText}</div><div class="sub">${L.yearName}年・生肖屬${L.zodiac}</div>`)}
 catch(e){show('<span class="note">你的瀏覽器不支援農曆換算，請改用 Chrome、Safari 或 Edge 最新版。</span>')}}
calc();
""",
 r"""
<h2>國曆和農曆有什麼不同？</h2>
<p>國曆（陽曆）依太陽運行，一年 365 或 366 天；農曆依月亮圓缺定月份，一個月 29 或 30 天，並用「閏月」調整與季節的落差。所以同一個農曆生日，每年對應的國曆日期都不一樣。</p>
<h2>生肖從哪天開始算？</h2>
<p>民俗上多以<b>農曆正月初一（春節）</b>作為生肖的分界，也有命理說法以立春為界。如果你的生日在 1、2 月，建議用本工具查一下當天是否已過農曆新年。</p>
<h2>十二生肖與地支</h2>
<table><tr><th>地支</th><td>子</td><td>丑</td><td>寅</td><td>卯</td><td>辰</td><td>巳</td><td>午</td><td>未</td><td>申</td><td>酉</td><td>戌</td><td>亥</td></tr>
<tr><th>生肖</th><td>鼠</td><td>牛</td><td>虎</td><td>兔</td><td>龍</td><td>蛇</td><td>馬</td><td>羊</td><td>猴</td><td>雞</td><td>狗</td><td>豬</td></tr></table>
""")

# 8 百分比
tool("percent", "百分比計算", "漲跌幅、打折、佔比",
 "百分比計算機｜漲幅跌幅、打幾折、A 是 B 的幾%",
 "四種常用百分比一次搞定：A 的 B% 是多少、A 是 B 的幾%、漲跌幅，以及台灣常用的「打幾折」折扣價。",
 r"""
<div class="tabs" id="tabs">
 <button class="on" data-m="of">A 的 B% 是多少</button><button data-m="ratio">A 是 B 的幾%</button>
 <button data-m="chg">漲跌幅</button><button data-m="disc">打折後價格</button>
</div>
<div class="row">
 <div><label for="x" id="lx">A</label><input id="x" inputmode="decimal"></div>
 <div><label for="y" id="ly">B（%）</label><input id="y" inputmode="decimal"></div>
</div>
<div class="result" id="out"><span class="sub">輸入兩個數字即可。</span></div>
""",
 r"""
let mode='of';
const LABELS={of:['數值 A','百分比 B（%）'],ratio:['數值 A','數值 B（基準）'],chg:['原本的數字','後來的數字'],disc:['原價（元）','打幾折（例如 8、75、85）']};
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>{mode=b.dataset.m;document.querySelectorAll('#tabs button').forEach(x=>x.classList.toggle('on',x===b));$('lx').textContent=LABELS[mode][0];$('ly').textContent=LABELS[mode][1];calc()});
function discRate(v){// 8→0.8, 75→0.75, 85→0.85, 9.5→0.95
 if(v<=0)return null;if(v<10)return v/10;if(v<100)return v/100;return null}
function calc(){const x=num('x'),y=num('y');if(x===null||y===null){show('<span class="sub">輸入兩個數字即可。</span>');return}
 if(mode==='of'){show(`<div class="big">${fmt(x*y/100,2)}</div><div class="sub">${fmt(x,2)} 的 ${fmt(y,2)}%</div>`)}
 else if(mode==='ratio'){if(y===0){show('<span class="note">基準 B 不能是 0</span>');return}show(`<div class="big">${fmt(x/y*100,2)}%</div><div class="sub">${fmt(x,2)} 是 ${fmt(y,2)} 的 ${fmt(x/y*100,2)}%</div>`)}
 else if(mode==='chg'){if(x===0){show('<span class="note">原本的數字不能是 0</span>');return}const c=(y-x)/Math.abs(x)*100;show(`<div class="big">${c>=0?'上漲':'下跌'} ${fmt(Math.abs(c),2)}%</div><div class="sub">差額 ${fmt(y-x,2)}</div>`)}
 else{const r=discRate(y);if(r===null){show('<span class="note">折數請填 1～99，例如 8 折填 8、75 折填 75</span>');return}show(`<div class="big">${fmt(x*r,0)} 元</div><div class="sub">打 ${y} 折 ＝ 原價 × ${+r.toFixed(3)}，省下 ${fmt(x-x*r,0)} 元（${fmt((1-r)*100,1)}% off）</div>`)}}
$('x').addEventListener('input',calc);$('y').addEventListener('input',calc);
""",
 r"""
<h2>常用百分比公式</h2>
<ul><li><b>A 的 B%</b> = A × B ÷ 100</li><li><b>A 是 B 的幾%</b> = A ÷ B × 100%</li>
<li><b>漲跌幅</b> =（新數字 − 舊數字）÷ 舊數字 × 100%</li><li><b>打 X 折</b> = 原價 × X ÷ 10（85 折 = × 0.85）</li></ul>
<h2>台灣的「打折」和英文的 % off 不一樣</h2>
<p>台灣說「打 8 折」是付原價的 80%，等於英文的 20% off；「打 75 折」是付 75%，等於 25% off。出國購物時要特別注意，別看到 30% off 就以為是打 3 折。</p>
<h2>常見問題</h2>
<h3>漲 50% 再跌 50% 會回到原點嗎？</h3><p>不會。100 漲 50% 變 150，再跌 50% 變 75，比原本少了 25%。</p>
""")

# 9 比價
tool("unit-price", "比價筆記", "大包裝真的比較便宜嗎",
 "比價計算機｜單價比較，大包裝、促銷組合哪個划算",
 "輸入不同包裝的價格與容量，自動換算每 100 克（毫升）或每個的單價，一眼看出哪個最划算。",
 r"""
<div class="row"><div><label for="unit">單位</label><select id="unit"><option value="g">克 / 毫升（以每 100 計）</option><option value="pc">個 / 包 / 片（以每 1 計）</option></select></div></div>
<table id="items"><tr><th>商品</th><th>價格（元）</th><th>容量 / 數量</th></tr>
<tr><td>A</td><td><input id="p0" inputmode="decimal"></td><td><input id="q0" inputmode="decimal"></td></tr>
<tr><td>B</td><td><input id="p1" inputmode="decimal"></td><td><input id="q1" inputmode="decimal"></td></tr>
<tr><td>C（選填）</td><td><input id="p2" inputmode="decimal" data-opt></td><td><input id="q2" inputmode="decimal" data-opt></td></tr></table>
<p><button onclick="calc()">比較</button></p>
<div class="result" id="out"><span class="sub">至少填兩組價格與容量。</span></div>
""",
 r"""
function calc(){const per=$('unit').value==='g'?100:1;const unitName=$('unit').value==='g'?'每 100 克/毫升':'每個';
 const rows=[];for(let i=0;i<3;i++){const p=num('p'+i),q=num('q'+i);if(p&&q&&p>0&&q>0)rows.push({n:'ABC'[i],u:p/q*per})}
 if(rows.length<2){show('<span class="note">至少填兩組價格與容量</span>');return}
 rows.sort((a,b)=>a.u-b.u);const best=rows[0];
 let h=`<div class="big">${best.n} 最划算</div><table>`;
 rows.forEach(r=>{h+=`<tr><td>${r.n}</td><td>${unitName} ${fmt(r.u,2)} 元</td><td>${r===best?'最便宜':'貴 '+fmt((r.u/best.u-1)*100,1)+'%'}</td></tr>`});
 show(h+'</table>')}
""",
 r"""
<h2>怎麼比價才不會被騙？</h2>
<p>關鍵是比「單價」：<b>單價 = 價格 ÷ 容量</b>。賣場常見的「第二件 6 折」、「量販包」不一定比較便宜，換算成每 100 克或每 1 個的價格就一清二楚。</p>
<h2>比價小提醒</h2>
<ul><li>促銷組合要把「總價」和「總容量」一起算，例如買二送一就是 2 件的錢買 3 件的量。</li>
<li>大包裝便宜，但如果用不完、放到過期，反而浪費。</li><li>衛生紙可用「每抽」或「每張」計算比較精準。</li></ul>
""")

# 10 年齡
tool("age", "年齡計算", "足歲、虛歲、生肖",
 "年齡計算機｜實歲足歲、虛歲、生肖 一次查",
 "輸入出生日期，算出你的實歲（足歲）幾歲幾個月幾天、民俗上的虛歲，以及生肖與活了幾天。",
 r"""
<div class="row">
 <div><label for="bd">出生日期</label><input id="bd" type="date"></div>
 <div><label for="on">計算日</label><input id="on" type="date"></div>
</div>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">選擇出生日期後按「計算」。</span></div>
""",
 r"""
$('on').value=todayStr();
function calc(){const b=parseDate($('bd').value),o=parseDate($('on').value);if(!b||!o||o<b){show('<span class="note">請確認日期</span>');return}
 let y=o.getFullYear()-b.getFullYear(),m=o.getMonth()-b.getMonth(),d=o.getDate()-b.getDate();
 if(d<0){m--;d+=new Date(o.getFullYear(),o.getMonth(),0).getDate()}if(m<0){y--;m+=12}
 let h=`<div class="big">實歲 ${y} 歲</div><div class="sub">${y} 歲 ${m} 個月 ${d} 天・已經活了 ${fmt(diffDays(b,o))} 天</div>`;
 try{const Lb=lunar(b),Lo=lunar(o);h+=`<p>虛歲 <b>${Lo.relatedYear-Lb.relatedYear+1} 歲</b>・生肖屬<b>${Lb.zodiac}</b>（${Lb.yearName}年，農曆生日 ${Lb.month}${Lb.dayText}）</p>`}catch(e){}
 show(h)}
""",
 r"""
<h2>實歲和虛歲差在哪？</h2>
<p><b>實歲（足歲）</b>：出生時 0 歲，每過一次生日加 1 歲，是法律與一般文件使用的年齡。</p>
<p><b>虛歲</b>：民間傳統算法，出生時就算 1 歲，之後每過一次<b>農曆新年</b>加 1 歲，所以虛歲通常比實歲大 1～2 歲。</p>
<h2>常見問題</h2>
<h3>為什麼虛歲可能多 2 歲？</h3><p>如果你的生日在年底，過了農曆新年還沒過生日，這段期間虛歲就會比實歲多 2 歲。</p>
<h3>民國年怎麼換算？</h3><p>民國年 + 1911 = 西元年，例如民國 80 年 = 1991 年。</p>
""")

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"new_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v3_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v4_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v5_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v6_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v7_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v8_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v9_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v10_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v11_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v13_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v14_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v15_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v16_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v17_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v18_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v19_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v20_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v21_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v22_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v23_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v24_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v25_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v26_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v27_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v28_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v29_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v30_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v31_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v32_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v33_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v34_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v35_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v36_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v37_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v38_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v39_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v40_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v41_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v42_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v43_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v44_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v45_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v47_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v48_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v49_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v50_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v51_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v52_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v53_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v54_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v55_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v56_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v57_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v58_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v59_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v60_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v61_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v62_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v65_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v66_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v64_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v67_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v68_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v69_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v70_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v71_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v73_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v74_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v75_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v76_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v77_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v78_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v79_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v80_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v81_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v82_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v83_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v84_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v85_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v86_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v87_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v88_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v89_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v90_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v91_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v92_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v93_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v94_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v95_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v96_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v97_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v98_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v99_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v100_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v101_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v102_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v103_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v104_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v105_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v106_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v107_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v108_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v109_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v110_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v111_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v112_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v113_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v114_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v115_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v116_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v117_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v118_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v119_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v63_tools.py"),encoding="utf-8").read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"v12_tools.py"),encoding="utf-8").read())

POST = r"""
(function(){document.querySelectorAll('input.dt').forEach(e=>{const t=document.createElement('small');t.className='hint dtv';e.insertAdjacentElement('afterend',t);
 const up=()=>{const v=e.value.trim();if(!v){t.textContent='可輸入 2017/3/1、20170301 或民國 106/3/1';t.style.color='';return}const d=parseDate(v);
  if(d){t.textContent='＝ '+d.getFullYear()+' 年 '+(d.getMonth()+1)+' 月 '+d.getDate()+' 日（民國 '+(d.getFullYear()-1911)+' 年）';t.style.color='var(--accent)'}else{t.textContent='看不懂這個日期，請用 2017/3/1 的格式';t.style.color='var(--danger)'}};
 e.addEventListener('input',up);e.addEventListener('change',up);e._up=up;up()})})();
(function(){
const card=document.querySelector('.card');if(!card||card.querySelector('[data-custom]'))return;
const key='twtools:'+location.pathname;
const els=[...card.querySelectorAll('input,select')].filter(e=>e.id);
const qs=new URLSearchParams(location.search);
try{const s=JSON.parse(localStorage.getItem(key)||'{}');els.forEach(e=>{if(!(e.id in s)||qs.has(e.id))return;if(e.type==='checkbox')e.checked=s[e.id];else e.value=s[e.id];e.dispatchEvent(new Event('change'))})}catch(_){}
const save=()=>{try{const s={};els.forEach(e=>s[e.id]=e.type==='checkbox'?e.checked:e.value);localStorage.setItem(key,JSON.stringify(s))}catch(_){}};
const ready=()=>els.every(e=>e.type==='checkbox'||e.dataset.opt!==undefined||e.offsetParent===null||String(e.value).trim()!=='');
let last='';const sig=()=>JSON.stringify(els.map(e=>e.type==='checkbox'?e.checked:e.value));
const run=()=>{save();const g=sig();if(g===last)return;if(typeof calc==='function'&&(ready()||last)){last=g;calc()}};
els.forEach(e=>{e.addEventListener('input',run);e.addEventListener('change',run)});
card.querySelectorAll('[data-set]').forEach(b=>b.addEventListener('click',()=>{const [id,v]=b.dataset.set.split('=');const el=document.getElementById(id);if(el){el.value=v;run()}}));
if(typeof calc==='function'&&ready()){last=sig();calc()}
})();
function copyLink(b){const u=location.href;const t=b.querySelector('span')||b;const done=()=>{t.textContent='已複製連結 ✓';setTimeout(()=>t.textContent='複製連結',2000)};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(done,()=>{prompt('複製這個連結：',u)})}else{prompt('複製這個連結：',u)}}
"""
# ---------------------------------------------------------------- 頁面樣板
FEEDBACK_URL = "https://script.google.com/macros/s/AKfycbxWDhtJjSw8HrhBXkIt3DxgMmFR1l8LR4fjArob0aS9q32f5C3tQGQD_esJEfRW4Z4WEw/exec"
def feedback_box(name):
    return f"""<details class="fb" id="fb"><summary>💬 這個工具好用嗎？給我們意見</summary>
<form onsubmit="return sendFb(event)" data-tool="{name}">
<div class="fbk"><label><input type="radio" name="kind" value="算錯了"><span>算錯了</span></label><label><input type="radio" name="kind" value="不好用"><span>不好用</span></label><label><input type="radio" name="kind" value="想要新功能"><span>想要新功能</span></label><label><input type="radio" name="kind" value="其他" checked><span>其他</span></label></div>
<textarea name="msg" rows="4" maxlength="2000" required placeholder="哪裡怪怪的、想多算什麼、想要什麼新工具，都可以說"></textarea>
<input name="contact" maxlength="200" placeholder="（選填）Email，想收到回覆再填">
<input name="website" tabindex="-1" autocomplete="off" class="hp" aria-hidden="true">
<button type="submit" class="btn">送出</button><p class="fbmsg" role="status"></p>
<p class="sub">回饋只會寄給站長，用來改善網站和回覆你，不會公開。請不要填寫身分證字號等敏感資料。詳見<a href="privacy.html">隱私權政策</a>。</p></form></details>
<script>
function sendFb(e){{e.preventDefault();const f=e.target,m=f.querySelector('.fbmsg'),b=f.querySelector('button');
const last=+(localStorage.getItem('twtools:fbt')||0);if(Date.now()-last<30000){{m.textContent='剛剛已經送出囉，請稍等一下再送。';return false}}
const d=new URLSearchParams(new FormData(f));d.set('tool',f.dataset.tool);d.set('kind',(f.querySelector('[name=kind]:checked')||{{}}).value||'其他');
b.disabled=true;m.textContent='送出中…';
fetch("{FEEDBACK_URL}",{{method:'POST',mode:'no-cors',body:d}}).then(()=>{{localStorage.setItem('twtools:fbt',Date.now());m.textContent='✅ 收到了，謝謝你！我們會認真看每一則回饋。';f.querySelector('textarea').value='';}}).catch(()=>{{m.textContent='送出失敗，請檢查網路後再試一次，或寄信到 twtool101@gmail.com';}}).finally(()=>{{b.disabled=false}});return false}}
</script>"""
FB_CSS = """
.fb{margin:18px 0;border:1px solid var(--line);border-radius:14px;background:#fff;padding:0 16px}
.fb summary{cursor:pointer;padding:14px 0;font-weight:700;color:var(--accent);list-style:none}
.fb summary::-webkit-details-marker{display:none}
.fb form{padding-bottom:14px}
.fbk{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px}
.fbk label{cursor:pointer}.fbk input{position:absolute;opacity:0}
.fbk span{display:inline-block;padding:8px 14px;border:1px solid var(--line);border-radius:999px;font-size:14px}
.fbk input:checked+span{background:var(--accent-soft);border-color:var(--accent);color:var(--accent);font-weight:700}
.fb textarea,.fb input[name=contact]{width:100%;box-sizing:border-box;font:inherit;font-size:16px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;margin-bottom:10px}
.fb .hp{position:absolute;left:-9999px;width:1px;height:1px}
.fbmsg{min-height:1.2em;margin:8px 0 0;font-weight:600}
"""
def page(title, desc, path, inner, script="", jsonld=None):
    canon = SITE_URL.rstrip("/") + "/" + path
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    js = f"<script>{COMMON_JS}{script}{POST}{globals().get('UIJS','')}</script>" if script else ""
    inner = inner.replace('type="date"', 'type="text" class="dt" inputmode="numeric" autocomplete="off" placeholder="例如 2017/03/01"')
    return f"""<!DOCTYPE html>
<html lang="zh-Hant-TW"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<!-- ADSENSE_HEAD -->
<link rel="stylesheet" href="style.css?v={__import__('hashlib').md5((CSS+FB_CSS).encode()).hexdigest()[:8]}">{ld}
</head><body class="th-{path[:-5] if path.endswith('.html') else 'home'}">
<header class="top"><div class="wrap" style="padding:12px 16px"><a class="brand" href="index.html"><span class="mark">算</span><span class="bt">台灣<em>生活</em>小工具</span></a><nav><a href="index.html">全部工具</a></nav></div></header>
<main><div class="wrap">{inner}</div></main>
<footer><div class="wrap"><a href="index.html">全部工具</a><a href="about.html">關於本站</a><a href="privacy.html">隱私權政策</a><br>© {datetime.date.today().year} {SITE_NAME}・計算結果僅供參考</div></footer>
{js}
</body></html>"""

def build():
    os.makedirs(OUT, exist_ok=True)
    w = lambda name, s: open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)
    w("style.css", (CSS + FB_CSS).strip() + "\n")
    for t in TOOLS:
        others = [o for o in TOOLS if o["slug"] != t["slug"]]
        TH=globals().get("THEME",{})
        rel = "".join(f'<li><a href="{o["slug"]}.html" style="--rt:{TH.get(o["slug"],("#0f7a5a","#e3f2ea"))[0]};--rt-soft:{TH.get(o["slug"],("#0f7a5a","#e3f2ea"))[1]}"><span class="ri">{ICONS.get(o["slug"],"")}</span>{o["name"]}</a></li>' for o in others)
        share_url = urllib.parse.quote(SITE_URL.rstrip("/") + "/" + t["slug"] + ".html", safe="")
        inner = f"""<div class="crumb"><a href="index.html">全部工具</a> › {t['name']}</div><div class="pagehead"><div class="ico">{ICONS.get(t['slug'],'')}</div><div><h1>{t['name']}</h1><div class="ptags">{''.join('<span>'+x+'</span>' for x in globals().get('PTAGS',{}).get(t['slug'],[]))}</div></div></div><p class="lead">{t['desc']}</p>
<div class="card">{t['body']}<p class="autonote">輸入後會自動計算，下次打開也會記得你填的數字（{"沒開多人共編或同步時，只存在你自己的手機或電腦裡" if t["slug"]=="split" else "只存在你自己的手機或電腦裡"}）。</p>
<div class="share"><a class="line" href="https://social-plugins.line.me/lineit/share?url={share_url}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3.1.7 0 .9l-.1.9c0 .3-.2 1 .9.5 1.1-.5 5.8-3.4 7.9-5.8C21.4 14.3 22 12.7 22 11c0-4.4-4.5-8-10-8z"/></svg>用 LINE 分享給朋友</a><button type="button" class="copy" onclick="copyLink(this)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg><span>複製連結</span></button></div></div>
{feedback_box(t['name'])}
{AD}
<article>{t['article']}</article>
{AD}
<h2>其他好用工具</h2><ul class="related">{rel}</ul>"""
        ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": t["name"],
              "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
              "inLanguage": "zh-TW", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TWD"},
              "description": t["desc"]}
        w(t["slug"] + ".html", page(t["title"], t["desc"], t["slug"] + ".html", inner, t["script"], ld))
    GROUPS = [("上班族必備", ["leave-2027","annual-leave","overtime","severance"]), ("生活理財", ["split","unit-price","electricity","red-envelope","mortgage","installment","savings","gas"])]
    bys = {t["slug"]: t for t in TOOLS}
    tiles = "".join(f'<section class="group"><h2>{g}</h2><div class="grid">' + "".join(f'<a class="tile th-{s}" href="{bys[s]["slug"]}.html"><span class="ico">{ICONS.get(s,"")}</span>{('<span class="badge">'+BADGE[s]+'</span>') if s in BADGE else ''}<b>{bys[s]["name"]}</b><small>{bys[s]["short"]}</small></a>' for s in ss if s in bys) + '</div></section>' for g, ss in GROUPS)
    HERO_T = "你的生活小幫手"   # 改這句時，hero_font.css 也要重新抽字（Noto Sans TC 900，OFL 授權）
    hero_font = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hero_font.css"), encoding="utf-8").read()
    assert all("U+%X" % ord(c) in hero_font for c in HERO_T), "大標題換字了，要重新抽字型"
    idx = f"""<style>{hero_font}</style><section class="hero"><h1>{HERO_T}</h1><p>每天已經夠忙了，這些小事還要自己算？</p><div class="htags"><span>🧰 {len(TOOLS)} 個工具</span><span>🆓 完全免費</span><span>🙌 不用註冊</span></div></section>
{updates_html()}
{tiles}{AD}
<h2>為什麼做這個網站？</h2><p>生活中常常需要算一下：特休該怎麼排最划算、加班費有沒有給足、冷氣一個月要多少電費、紅包該包多少、分期到底划不划算。本站把這些常用計算整理成簡單的小工具，不用註冊、不用下載。計算都在你的手機或電腦上完成，你填的數字也存在你自己的裝置裡；只有你開啟旅遊分帳的「多人共編」，或送出意見回饋時，那些內容才會傳到雲端。詳細說明請看<a href="privacy.html">隱私權政策</a>。</p>"""
    w("index.html", page(f"{SITE_NAME}｜2027 請假攻略、加班費、資遣費、特休 免費線上試算",
                         "免費線上試算工具：旅遊分帳、比價筆記、2027 請假攻略、加班費、資遣費、特休、電費、房貸、分期利率、存錢、紅包、油錢分攤。打開就能算，不用下載、不用註冊。", "", idx))
    about = f"""<h1>關於本站</h1><p>{SITE_NAME}是一個個人經營的免費工具網站，目標是把台灣人生活中常見的計算，做成打開就能用的小工具。</p>
<p>計算都在你的瀏覽器內完成，你填的數字只會存在你自己的裝置裡，方便下次使用，清除瀏覽器資料就會刪掉。例外有兩個：你開啟旅遊分帳的「多人共編」時，那本帳會存到雲端；你送出意見回饋時，內容會寄給站長。詳細說明請看<a href="privacy.html">隱私權政策</a>。</p>
<p>計算結果僅供參考，涉及法規、貸款等重要決定時，請以主管機關、銀行或專業人士的資訊為準。</p>
<p>如發現計算錯誤或有想要的新工具，可以在每個工具頁下方的「意見回饋」告訴我們，也歡迎來信：<a href="mailto:twtool101@gmail.com">twtool101@gmail.com</a></p>"""
    w("about.html", page(f"關於本站｜{SITE_NAME}", f"{SITE_NAME}是個人經營的免費試算網站，把加班費、特休、資遣費、旅遊分帳等台灣生活中常見的計算，做成打開就能用的小工具。", "about.html", about))
    privacy = f"""<h1>隱私權政策</h1><p>最後更新：{TODAY}</p>
<p>先說重點：你在工具裡填的數字，平常只存在你自己的手機或電腦。只有下面兩種情況，資料才會傳出去給我們保存：<b>開啟旅遊分帳的多人共編</b>、<b>送出意見回饋</b>。這兩件事都由你自己決定要不要做。</p>
<h2>誰在蒐集資料</h2><p>「{SITE_NAME}」網站，由個人經營。聯絡信箱：<a href="mailto:twtool101@gmail.com">twtool101@gmail.com</a>。</p>
<h2>平常使用工具</h2><p>計算在你的瀏覽器裡完成，我們收不到你填的數字。為了方便下次使用，這些數字會存在你的瀏覽器（localStorage），清除瀏覽器資料就會刪掉。比價筆記拍的照片只在你的裝置上辨識，不會傳出去。</p>
<h2>旅遊分帳的多人共編</h2><ul>
<li><b>什麼時候：</b>你按下「開啟多人共編」之後。沒有開啟的帳本只存在你的裝置裡。</li>
<li><b>目的：</b>讓拿到連結的朋友一起記帳、同步顯示。</li>
<li><b>存哪些資料：</b>旅程名稱、成員名字、花費項目與金額、誰付的與分給誰、公費與轉帳紀錄、幣別與匯率、記帳時間，以及你選填的店名、地點、備註等補充資料。系統會用一組隨機代號讓你匿名登入，不會取得你的姓名、Email 或電話。</li>
<li><b>誰看得到：</b>任何拿到共編連結的人都可以看和修改，站長在維護時也可能接觸到。請只把連結傳給一起出遊的人。</li>
<li><b>存在哪裡、存多久：</b>存在 Google Firebase 雲端，伺服器可能在台灣以外的地方。帳本會保留到你要求刪除，或本服務結束為止。</li>
<li><b>不開啟會怎樣：</b>還是可以自己記帳和結算，只是不能和朋友同步。</li></ul>
<p>成員名字建議用暱稱，也請不要在帳本裡填寫身分證字號、銀行帳號等敏感資料。</p>
<h2>意見回饋</h2><ul>
<li><b>目的：</b>改善網站，以及回覆你。</li>
<li><b>收到哪些資料：</b>回饋類型、你寫的內容、工具名稱、送出時間，以及你選填的 Email。</li>
<li><b>怎麼處理：</b>透過 Google Apps Script 寄到站長的 Gmail，伺服器可能在台灣以外的地方。由站長閱讀，並可能使用 AI 工具（Claude）協助整理；不會公開，也不會賣給或提供給其他人使用。</li>
<li><b>存多久：</b>網站營運期間，或到你要求刪除為止。</li>
<li><b>不留 Email 會怎樣：</b>一樣可以送出，只是我們沒辦法回覆你。</li></ul>
<h2>你的權利</h2><p>依照個人資料保護法第 3 條，你可以要求查詢或閱覽、取得複製本、補充或更正、停止蒐集處理或利用，以及刪除你的個人資料。請寄信到 <a href="mailto:twtool101@gmail.com">twtool101@gmail.com</a>，並附上共編連結，或說明是哪一則回饋，方便我們找到資料。</p>
<h2>其他網站服務</h2><p>打開本站時，你的瀏覽器會連到下面這些服務。它們和一般網站一樣，可能會記錄你的 IP 位址和瀏覽器資訊，並依各自的隱私權政策處理：</p><ul>
<li>GitHub Pages：放置本網站。</li>
<li>jsDelivr、Cloudflare Pages：比價筆記下載匯率和拍照辨識程式時使用，不會傳送你的照片或填寫的內容。</li>
<li>Google Firebase：使用旅遊分帳的多人共編時使用。</li>
<li>LINE、Google 日曆：只有你按下分享或加入日曆時才會連過去。</li></ul>
<h2>廣告、Cookie 與流量分析</h2><p>本站目前沒有放廣告，也沒有安裝流量分析工具，本站自己不使用 Cookie 追蹤你。以後如果要加入，會先更新這份政策。</p>
<h2>政策更新</h2><p>內容有變動時，會更新在這一頁，並修改最上面的日期。</p>"""
    w("privacy.html", page(f"隱私權政策｜{SITE_NAME}", f"{SITE_NAME}隱私權政策", "privacy.html", privacy))
    urls = [""] + [t["slug"] + ".html" for t in TOOLS] + ["about.html", "privacy.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{SITE_URL.rstrip('/')}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    w("sitemap.xml", sm)
    w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL.rstrip('/')}/sitemap.xml\n")
    print("built", len(TOOLS), "tools into", OUT)

build(); post36()
