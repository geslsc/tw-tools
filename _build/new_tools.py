# -*- coding: utf-8 -*-
# 新增：條件複雜型工具（2027 請假攻略、加班費、資遣費）
import datetime as _dt, json as _json

HOL2027 = {  # 2027 行政機關辦公日曆表（人事總處 2026/5/21 公布）；全年無補班
 "2027-01-01":"元旦","2027-02-04":"小年夜","2027-02-05":"除夕","2027-02-06":"春節","2027-02-07":"春節",
 "2027-02-08":"春節","2027-02-09":"春節補假","2027-02-10":"春節補假","2027-03-01":"和平紀念日補假",
 "2027-02-28":"和平紀念日","2027-04-04":"兒童節","2027-04-05":"清明節","2027-04-06":"兒童節補假",
 "2027-04-30":"勞動節補假","2027-05-01":"勞動節","2027-06-09":"端午節","2027-09-15":"中秋節",
 "2027-09-28":"教師節","2027-10-10":"國慶日","2027-10-11":"國慶日補假","2027-10-25":"光復節",
 "2027-12-24":"行憲紀念日補假","2027-12-25":"行憲紀念日","2027-12-31":"元旦補假",
 "2028-01-01":"元旦",
}

def _days():
    d=_dt.date(2026,12,26); end=_dt.date(2028,1,9); out=[]
    while d<=end:
        k=d.isoformat(); out.append((d, d.weekday()>=5 or k in HOL2027)); d+=_dt.timedelta(1)
    return out

def best_plans(k, limit=5):
    days=_days(); n=len(days); res=[]
    for l in range(n):
        if days[l][1] and l>0 and days[l-1][1]: continue  # 從假期第一天起算
        used=0; r=l
        while r<n:
            if not days[r][1]:
                if used==k: break
                used+=1
            r+=1
        r-=1
        while r>l and not days[r][1]: pass_=0; break
        length=r-l+1
        if used==0 or days[l][0].year!=2027 and days[r][0].year!=2027: continue
        if not days[l][1] and False: continue
        res.append((length,used,days[l][0],days[r][0]))
    res.sort(key=lambda x:(-x[0],x[2])); picked=[]
    for x in res:
        if any(not(x[3]<p[2] or x[2]>p[3]) for p in picked): continue
        picked.append(x)
        if len(picked)>=limit: break
    return picked

# 驗證：2027 放假總日數應為 121
_cnt=sum(1 for d,off in _days() if d.year==2027 and off)
assert _cnt==121, _cnt

WD="一二三四五六日"
def _f(d): return f"{d.month}/{d.day}（{WD[d.weekday()]}）"
_rows="".join(
  f"<tr><td>請 {k} 天</td><td>連休 {p[0]} 天</td><td>{_f(p[2])}～{_f(p[3])}</td></tr>"
  for k in (1,2,3,5) for p in best_plans(k,1))

HOL_JS=_json.dumps(HOL2027,ensure_ascii=False)

tool("leave-2027", "2027 請假攻略", "輸入特休天數，排出最長連假",
 "2027 請假攻略｜輸入特休天數，自動算出最划算的連假（116 年行事曆）",
 "依人事總處公布的 2027（民國 116 年）行事曆，輸入你想用的特休天數，自動排出全年最划算的請假方案：請幾天、能連休幾天、從哪天休到哪天。",
 r"""
<div class="row">
 <div><label for="k">想請幾天假</label><select id="k"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option></select></div>
 <div><label for="mon">月份</label><select id="mon"><option value="0">全年</option>
 <option value="1">1 月</option><option value="2">2 月</option><option value="3">3 月</option><option value="4">4 月</option><option value="5">5 月</option><option value="6">6 月</option>
 <option value="7">7 月</option><option value="8">8 月</option><option value="9">9 月</option><option value="10">10 月</option><option value="11">11 月</option><option value="12">12 月</option></select></div>
</div>
<div class="result" id="out"></div>
""",
 "const HOL="+HOL_JS+";"+r"""
const WD='日一二三四五六';
const iso=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');
const DAYS=[];for(let d=new Date(2026,11,26);d<=new Date(2028,0,9);d=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)){const k=iso(d);DAYS.push({d,off:d.getDay()===0||d.getDay()===6||!!HOL[k],name:HOL[k]||''})}
const f=d=>`${d.getFullYear()!==2027?d.getFullYear()+'/':''}${d.getMonth()+1}/${d.getDate()}（${WD[d.getDay()]}）`;
function plans(k,mon){const n=DAYS.length,res=[];
 for(let l=0;l<n;l++){if(DAYS[l].off&&l>0&&DAYS[l-1].off)continue;let used=0,r=l;
  while(r<n){if(!DAYS[r].off){if(used===k)break;used++}r++}r--;
  if(used===0)continue;const a=DAYS[l].d,b=DAYS[r].d;if(a.getFullYear()!==2027&&b.getFullYear()!==2027)continue;
  if(mon&&a.getMonth()+1!==mon&&b.getMonth()+1!==mon)continue;if(r-l+1<used+2)continue;
  const leave=[];for(let i=l;i<=r;i++)if(!DAYS[i].off)leave.push(DAYS[i].d);const names=[...new Set(DAYS.slice(l,r+1).map(x=>x.name.replace('補假','')).filter(Boolean))];
  res.push({len:r-l+1,used,a,b,leave,names})}
 res.sort((x,y)=>y.len-x.len||x.a-y.a);const out=[];
 for(const x of res){if(out.some(p=>!(x.b<p.a||x.a>p.b)))continue;out.push(x);if(out.length>=6)break}return out}
function calc(){const k=+$('k').value,mon=+$('mon').value;const ps=plans(k,mon);
 if(!ps.length){show('<span class="sub">這個月份找不到適合的方案，換個月份試試。</span>');return}
 let h=`<div class="big">請 ${ps[0].used} 天，最多連休 ${ps[0].len} 天</div><table><tr><th>連休</th><th>期間</th><th>要請假的日子</th></tr>`;
 ps.forEach(p=>{h+=`<tr><td><b>${p.len} 天</b><div class="sub">請 ${p.used} 休 ${p.len}${p.names.length?'・'+p.names.join('、'):''}</div></td><td>${f(p.a)}～${f(p.b)}</td><td>${p.leave.map(f).join('<br>')}</td></tr>`});
 show(h+'</table><p class="sub">依政府行政機關辦公日曆表，民間企業請以公司行事曆為準。</p>')}
$('k').onchange=calc;$('mon').onchange=calc;calc();
""",
 f"""
<h2>2027 年國定假日與連假一覽</h2>
<p>人事行政總處已公布 116 年（2027 年）政府行政機關辦公日曆表，全年放假 121 天，<b>全年沒有補班日</b>。國定假日遇到週六會在前一個上班日補假，遇到週日則在下一個上班日補假。</p>
<table><tr><th>假期</th><th>放假期間</th><th>天數</th></tr>
<tr><td>元旦</td><td>1/1（五）～1/3（日）</td><td>3 天</td></tr>
<tr><td>春節</td><td>2/4（四）～2/10（三）</td><td>7 天</td></tr>
<tr><td>228 和平紀念日</td><td>2/27（六）～3/1（一）</td><td>3 天</td></tr>
<tr><td>兒童節、清明節</td><td>4/3（六）～4/6（二）</td><td>4 天</td></tr>
<tr><td>勞動節</td><td>4/30（五）～5/2（日）</td><td>3 天</td></tr>
<tr><td>端午節</td><td>6/9（三）</td><td>1 天</td></tr>
<tr><td>中秋節</td><td>9/15（三）</td><td>1 天</td></tr>
<tr><td>教師節</td><td>9/28（二）</td><td>1 天</td></tr>
<tr><td>國慶日</td><td>10/9（六）～10/11（一）</td><td>3 天</td></tr>
<tr><td>光復節</td><td>10/23（六）～10/25（一）</td><td>3 天</td></tr>
<tr><td>行憲紀念日</td><td>12/24（五）～12/26（日）</td><td>3 天</td></tr>
<tr><td>2028 元旦</td><td>12/31（五）～2028/1/2（日）</td><td>3 天</td></tr></table>
<h2>2027 最划算的請假方案</h2>
<table><tr><th>請假天數</th><th>最多連休</th><th>期間</th></tr>{_rows}</table>
<p>想看每個月份的方案，用上面的工具選月份即可。</p>
<h2>常見問題</h2>
<h3>民間公司也照這個放假嗎？</h3><p>這份行事曆適用政府行政機關。民間企業依勞動基準法辦理，國定假日一樣要放，但補假、調移的安排可能和公家機關不同，請以公司公告為準。</p>
<h3>端午節、中秋節為什麼沒有連假？</h3><p>2027 年端午、中秋都落在星期三，教師節落在星期二，前後都是上班日，所以沒有連假。教師節只要請 9/27（一）一天，就能連休 4 天。</p>
""")

tool("overtime", "加班費試算", "平日、休息日、國定假日都能算",
 "加班費試算｜平日、休息日、國定假日、例假日加班費怎麼算（勞基法第 24 條）",
 "輸入月薪或時薪、加班日類型與時數，依勞動基準法自動算出加班費，並列出每一段時數的計算方式。",
 r"""
<div class="tabs" id="paytype"><button class="on" data-t="m">月薪制</button><button data-t="h">時薪制</button></div>
<div class="row">
 <div><label for="pay" id="lpay">月薪（元）</label><input id="pay" inputmode="decimal" placeholder="例如 36000"><small class="hint">固定每月領的津貼、全勤獎金也要加進去</small></div>
 <div><label for="dt">加班的日子</label><select id="dt"><option value="w">平日（正常上班日）</option><option value="r">休息日（通常是週六）</option><option value="h">國定假日／特休日</option><option value="x">例假日（通常是週日）</option></select></div>
 <div><label for="hr" id="lhr">加班時數（下班後多做幾小時）</label><input id="hr" inputmode="decimal" placeholder="例如 2 或 1.5"><small class="hint">30 分鐘填 0.5</small></div>
</div>
<div class="chips"><button type="button" data-set="hr=1">1 小時</button><button type="button" data-set="hr=2">2 小時</button><button type="button" data-set="hr=4">4 小時</button><button type="button" data-set="hr=8">8 小時</button></div>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">輸入後按「計算」。</span></div>
""",
 r"""
let pt='m';
document.querySelectorAll('#paytype button').forEach(b=>b.onclick=()=>{pt=b.dataset.t;document.querySelectorAll('#paytype button').forEach(x=>x.classList.toggle('on',x===b));$('lpay').textContent=pt==='m'?'月薪（元）':'時薪（元）';$('pay').value='';$('pay').placeholder=pt==='m'?'例如 36000':'例如 196';$('pay').focus();show('<span class="sub">請輸入'+(pt==='m'?'月薪':'時薪')+'。</span>')});
$('dt').onchange=()=>{$('lhr').textContent=$('dt').value==='w'?'加班時數（下班後多做幾小時）':'當天實際工作時數'};
function seg(h,a,b){return Math.max(0,Math.min(h,b)-a)}
function calc(){const pay=num('pay'),h=num('hr'),t=$('dt').value;
 if(!pay||pay<=0||h===null||h<=0){show('<span class="note">請輸入薪資與時數</span>');return}
 const hw=pt==='m'?pay/30/8:pay;const rows=[];let warn='';
 if(t==='w'){if(h>4)warn='平日正常工時加上加班，一天不得超過 12 小時（加班最多 4 小時）。';
  rows.push(['第 1～2 小時',seg(h,0,2),4/3,'4/3'],['第 3～4 小時',seg(h,2,4),5/3,'5/3'])}
 else if(t==='r'){if(h>12)warn='休息日出勤一天不得超過 12 小時。';
  rows.push(['第 1～2 小時',seg(h,0,2),4/3,'1 又 1/3'],['第 3～8 小時',seg(h,2,8),5/3,'1 又 2/3'],['第 9～12 小時',seg(h,8,12),8/3,'2 又 2/3'])}
 else if(t==='h'){if(h>12)warn='一天工作不得超過 12 小時。';
  rows.push(['8 小時內（加發一日工資）',h>0?8:0,1,'加倍發給'],['第 9～10 小時',seg(h,8,10),4/3,'4/3'],['第 11～12 小時',seg(h,10,12),5/3,'5/3'])}
 else{warn='例假日原則上不得要求出勤，只有天災、事變或突發事件才可以，而且事後必須補假休息。';
  rows.push(['當日（加發一日工資）',8,1,'加倍發給'])}
 let total=0,tb='<table><tr><th>時段</th><th>時數</th><th>倍率</th><th>金額</th></tr>';
 rows.filter(r=>r[1]>0).forEach(r=>{const amt=hw*r[1]*r[2];total+=amt;tb+=`<tr><td>${r[0]}</td><td>${+r[1].toFixed(2)}</td><td>${r[3]}</td><td>${fmt(amt)} 元</td></tr>`});
 tb+='</table>';
 show(`<div class="big">加班費 ${fmt(total)} 元</div><div class="sub">平日每小時工資 ${fmt(hw,1)} 元${pt==='m'?'（月薪 ÷ 30 ÷ 8）':''}</div>${tb}${warn?`<p class="note">${warn}</p>`:''}<p class="sub">這是另外加發在原本薪資之外的金額。</p>`)}
""",
 r"""
<h2>加班費怎麼算？</h2>
<p>先算出「平日每小時工資」，再依加班的日子和時數乘上法定倍率。月薪制的平日每小時工資 = 月薪 ÷ 30 ÷ 8。月薪裡如果有每月固定發的獎金（例如全勤獎金），也要算進去。</p>
<table><tr><th>加班日</th><th>時段</th><th>倍率</th></tr>
<tr><td rowspan="2">平日</td><td>第 1～2 小時</td><td>4/3</td></tr><tr><td>第 3～4 小時</td><td>5/3</td></tr>
<tr><td rowspan="3">休息日</td><td>第 1～2 小時</td><td>1 又 1/3</td></tr><tr><td>第 3～8 小時</td><td>1 又 2/3</td></tr><tr><td>第 9～12 小時</td><td>2 又 2/3</td></tr>
<tr><td>國定假日、特休</td><td>8 小時內</td><td>加發 1 日工資；超過 8 小時依平日加班倍率</td></tr>
<tr><td>例假日</td><td>僅限天災、事變、突發事件</td><td>加發 1 日工資，且要補假</td></tr></table>
<h2>常見問題</h2>
<h3>休息日只做 1 小時，可以算 4 小時嗎？</h3><p>不行。現行規定是依實際出勤時數計算，做多少算多少。</p>
<h3>加班可以換補休嗎？</h3><p>可以，但要勞工自己同意，而且補休時數要依工作時數 1:1 換算。補休期限屆滿沒休完，雇主要依原本的加班費標準發錢。</p>
<h3>主管說「月薪已包含加班費」合法嗎？</h3><p>如果約定的薪資扣掉加班費後低於基本工資，或實際加班費超過約定額度，雇主仍要補發差額。有疑問可以撥打勞動部 1955 專線詢問。</p>
<p class="sub">資料依據：勞動基準法第 24、32、39、40 條。勞動部另有官方加班費試算系統可交叉確認。</p>
""")

tool("severance", "資遣費試算", "新制、舊制年資一次算",
 "資遣費試算｜勞退新制、舊制資遣費怎麼算，附預告期間",
 "輸入平均工資與年資，依勞工退休金條例與勞動基準法自動計算資遣費，新制、舊制年資都能算，並告訴你雇主應提前幾天預告。",
 r"""
<div class="row">
 <div><label for="avg">平均月薪（元）</label><input id="avg" inputmode="decimal" placeholder="例如 42000"><small class="hint">薪水每月差不多的話直接填月薪；有加班費、獎金的話，用最近 6 個月薪水總和 ÷ 6</small></div>
 <div><label for="s">到職日</label><input id="s" type="date"><small class="hint">2005/7/1 前到職的人，填 2005/7/1，舊制年資在下方另外填</small></div>
 <div><label for="e">離職日（資遣日）</label><input id="e" type="date"></div>
</div>
<p><label class="check"><input type="checkbox" id="hasold"> 我在 2005/7/1 之前就在同一家公司（有保留舊制年資）</label></p>
<div class="row" id="oldbox" style="display:none">
 <div><label for="oy">舊制年資：年</label><input id="oy" inputmode="numeric" value="0"></div>
 <div><label for="om">月</label><input id="om" inputmode="numeric" value="0"></div>
 <div><label for="od">日</label><input id="od" inputmode="numeric" value="0"></div>
</div>
<button onclick="calc()">計算</button>
<div class="result" id="out"><span class="sub">輸入後按「計算」。</span></div>
""",
 r"""
$('e').value=todayStr();
$('hasold').onchange=()=>{$('oldbox').style.display=$('hasold').checked?'grid':'none'};
function ymd(a,b){let y=b.getFullYear()-a.getFullYear(),m=b.getMonth()-a.getMonth(),d=b.getDate()-a.getDate();
 if(d<0){m--;d+=new Date(b.getFullYear(),b.getMonth(),0).getDate()}if(m<0){y--;m+=12}return [y,m,d]}
function notice(y,m){const mo=y*12+m;if(mo<3)return '未滿 3 個月：法律未規定預告期間';if(mo<12)return '應於 10 日前預告';if(y<3)return '應於 20 日前預告';return '應於 30 日前預告'}
function calc(){const avg=num('avg'),s=parseDate($('s').value),e=parseDate($('e').value);
 if(!avg||!s||!e||e<=s){show('<span class="note">請輸入平均工資，並確認離職日晚於到職日</span>');return}
 const [y,m,d]=ymd(s,e);let base=0.5*(y+(m+d/30)/12);let capped=false;if(base>6){base=6;capped=true}
 const newAmt=avg*base;let h='',oldAmt=0,oldBase=0;
 if($('hasold').checked){const oy=Math.floor(num('oy')||0),om=Math.floor(num('om')||0),od=Math.floor(num('od')||0);
  oldBase=oy+(om+(od>0?1:0))/12;oldAmt=avg*oldBase}
 const total=newAmt+oldAmt;
 h+=`<div class="big">資遣費約 ${fmt(total)} 元</div><table>`;
 h+=`<tr><td>新制年資</td><td>${y} 年 ${m} 個月 ${d} 天</td></tr><tr><td>新制基數</td><td>${base.toFixed(4)} 個月${capped?'（已達上限 6 個月）':''}</td></tr><tr><td>新制資遣費</td><td>${fmt(newAmt)} 元</td></tr>`;
 if(oldBase>0)h+=`<tr><td>舊制基數</td><td>${oldBase.toFixed(4)} 個月</td></tr><tr><td>舊制資遣費</td><td>${fmt(oldAmt)} 元</td></tr>`;
 h+=`</table><p><b>預告期間：</b>${notice(y,m)}。雇主沒有預告的話，要另外發給預告期間的工資。</p><p class="sub">試算僅供參考，實際金額以雇主核算或勞工局認定為準。</p>`;show(h)}
""",
 r"""
<h2>資遣費怎麼算？</h2>
<p><b>勞退新制</b>（2005 年 7 月 1 日以後的年資）：每滿 1 年發給 0.5 個月平均工資，未滿 1 年依比例計算，<b>最高 6 個月</b>。</p>
<p><b>勞退舊制</b>（保留的舊制年資）：每滿 1 年發給 1 個月平均工資，剩餘月數依比例計算，未滿 1 個月以 1 個月計。</p>
<p>同時有新、舊制年資的人，兩段分開算再加總。</p>
<h2>平均工資是什麼？</h2>
<p>平均工資是離職前 6 個月的工資總額除以 6。要算進去的包括本薪、每月固定的津貼和獎金、加班費等經常性給與；年終獎金、三節獎金這類非經常性的通常不算。</p>
<h2>資遣預告期間</h2>
<table><tr><th>年資</th><th>雇主應提前預告</th></tr>
<tr><td>3 個月以上、未滿 1 年</td><td>10 日</td></tr><tr><td>1 年以上、未滿 3 年</td><td>20 日</td></tr><tr><td>3 年以上</td><td>30 日</td></tr></table>
<p>預告期間內，勞工每週可以請 2 天有薪的謀職假。</p>
<h2>常見問題</h2>
<h3>資遣費什麼時候要給？</h3><p>新制資遣費應在終止勞動契約後 30 日內發給。</p>
<h3>被資遣可以領失業給付嗎？</h3><p>符合就業保險資格的話可以，記得向雇主要「非自願離職證明書」，再到就業服務站辦理。</p>
<p class="sub">資料依據：勞工退休金條例第 12 條、勞動基準法第 16、17 條。勞動部有官方資遣費試算可交叉確認。</p>
""")

KEEP = ["leave-2027","overtime","severance","annual-leave","mortgage","split","gas","unit-price"]
TOOLS[:] = [t for s in KEEP for t in TOOLS if t["slug"]==s]
