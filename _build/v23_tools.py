# -*- coding: utf-8 -*-
# v23：首頁「最近更新」＋標籤直接寫多了什麼功能
BADGE.clear()
BADGE.update({"split": "外幣、公費都能記", "unit-price": "特價真假看得出來", "leave-2027": "最多排 30 天", "severance": "失業給付也能算",
              "gas": "油價自動更新", "electricity": "新工具", "red-envelope": "新工具", "installment": "新工具", "savings": "新工具"})

# ---------- 首頁：每次打開輪流顯示一張主題大卡片（數字都是用本站工具算出來的）
def _card(slug, tag, title, box, checks, cta, bg):
    ck = "".join(f'<span class="ck">{c}</span>' for c in checks)
    return f'<a class="hc" href="{slug}.html" style="background:{bg}"><span class="bt">{tag}</span><b class="ht">{title}</b><span class="bill">{box}</span>{ck}<span class="bb">{cta} →</span></a>'
_two = lambda a, b: f'<span class="two"><span class="p">{a[0]}<strong>{a[1]}</strong><em>{a[2]}</em></span><span class="q">{b[0]}<strong>{b[1]}</strong><em>{b[2]}</em></span></span>'
_days = "".join(f'<span class="{"lv" if d in (11,12) else ""}">{w}<b>{d}</b></span>' for d, w in zip(range(4, 15), "四五六日一二三四五六日"))
CARDS = [
 _card("split", "✈️ 旅遊分帳", "4 個人吃居酒屋，<br>只有 2 個人喝酒，怎麼分？",
   '<span class="h"><span>帳單 <b>¥22,000</b></span><span>其中酒 <b>¥4,400</b></span></span>' + _two(("🍺 有喝的，每人", "¥6,600", "約 1,386 元"), ("🥤 沒喝的，每人", "¥4,400", "約 924 元")) + '<span class="eg">範例，以 1 日圓 ＝ 0.21 元計算</span>',
   ["填日圓、韓元，自動換成台幣", "先收公費，隨時看還剩多少", "最後列出誰要轉給誰、多少錢"], "我也來分分看", "linear-gradient(135deg,#b81f54,#d6336c 70%,#e0523f)"),
 _card("unit-price", "🛒 比價筆記", "看到特價，<br>真的有比較便宜嗎？",
   '<span class="cmpr w"><span><b>上次看到 ✅ 比較便宜</b>量販店，洗髮精 1 瓶</span><strong>159 元</strong></span><span class="cmpr"><span><b>今天特價</b>藥妝店，同一瓶</span><strong>179 元<em>貴 20 元</em></strong></span>',
   ["拍照就能記下看過的價格", "列想買清單，還能找朋友一起記", "大小包裝、日本買的也能一起比"], "開始記第一筆", "linear-gradient(135deg,#8f4d00,#c26a00 75%,#d97706)"),
 _card("leave-2027", "🏖️ 2027 請假攻略", "春節只請 2 天，<br>可以連休 11 天",
   f'<span class="h"><span>連休 <b>2/4～2/14</b></span><span>只要請 <b>2/11、2/12</b></span></span><span class="dys">{_days}</span>',
   ["選你想請幾天，排出最長的連假", "哪幾天要請，直接標給你看", "一鍵加到手機行事曆"], "幫我排連假", "linear-gradient(135deg,#0b6e80,#0c8599 70%,#12a0a0)"),
 _card("overtime", "⏰ 加班費試算", "月薪 4 萬、加班 8 次，<br>該領多少加班費？",
   '<span class="one">平日加班，每次 2 小時 × 8 次<strong>3,556 元</strong><em>另外加發，不含原本的月薪</em></span>',
   ["平日、休息日、國定假日分開算", "整個月的加班一次算完", "跟薪資單對，看有沒有少給"], "算我的加班費", "linear-gradient(135deg,#164fae,#1c64d6 70%,#3b7de0)"),
 _card("severance", "🛟 被資遣了怎麼辦", "做滿 3 年被資遣，<br>可以拿到哪些錢？",
   _two(("🏢 公司給的資遣費", "60,000 元", "離職後 30 天內"), ("🏛️ 政府發的失業給付", "24,060 元", "每月，最多 6 個月")) + '<span class="eg">範例：月薪 4 萬、35 歲，有提前 30 天通知</span>',
   ["資遣費、失業給付一次算", "要拿哪些文件，列成清單", "每一步的期限都幫你標好"], "算我能拿多少", "linear-gradient(135deg,#5a35c7,#7048e8 75%,#8560ee)"),
 _card("installment", "💳 分期真實利率", "店家說 0 利率分期，<br>真的沒多付錢嗎？",
   '<span class="h"><span>一次付清 <b>28,500 元</b></span><span>分 6 期 <b>每期 5,000 元</b></span></span><span class="one">其實等於年利率<strong>17.83%</strong><em>總共多付 1,500 元</em></span>',
   ["填每期金額，就知道真的利率", "手續費也能換算成利率", "告訴你該分期還是一次付清"], "看我多付多少", "linear-gradient(135deg,#a61e4d,#c2255c 70%,#d6457a)"),
 _card("electricity", "⚡ 電費試算", "夏天冷氣每天開 8 小時，<br>一個月多花多少？",
   '<span class="one">變頻冷氣，一般小家庭<strong>821 元</strong><em>一個月大約多出來的電費</em></span>',
   ["冷氣、除濕機、電暖器都能算", "填度數，看電費怎麼算出來的", "夏月、非夏月的電價分開算"], "算我家的電費", "linear-gradient(135deg,#7a5200,#a86f00 75%,#bd8200)"),
 _card("red-envelope", "🧧 紅包要包多少", "好朋友結婚，2 個人去，<br>紅包要包多少？",
   '<span class="h"><span>喜宴一桌 <b>18,000 元</b></span><span>餐費 <b>約 3,600 元</b></span></span><span class="tri"><span>剛好<strong>3,600</strong></span><span class="m">大方<strong>6,000</strong></span><span>很有心意<strong>6,600</strong></span></span>',
   ["看交情和人數，建議 3 種金額", "自動避開有 4 的數字", "滿月、入厝、白包也能查"], "看我該包多少", "linear-gradient(135deg,#b02525,#d03030 70%,#df4f4f)"),
 _card("mortgage", "🏠 房貸試算", "房貸 1,000 萬，提早還<br>100 萬可以省多少？",
   _two(("💰 少付的利息", "約 66.5 萬", "總共省下"), ("🗓️ 提早還完", "3 年 7 個月", "不用繳那麼久")) + '<span class="eg">範例：利率 2.2%、30 年，第 5 年後還 100 萬</span>',
   ["每個月要繳多少，馬上知道", "有寬限期也能算", "看看收入負不負擔得起"], "算我的房貸", "linear-gradient(135deg,#0b6b57,#0c856c 70%,#1a9b80)"),
 _card("annual-leave", "🌴 特休天數試算", "特休還有 5 天沒休完，<br>可以換多少錢？",
   '<span class="one">月薪 4 萬，還剩 5 天<strong>6,667 元</strong><em>年度結束或離職時，公司要給你</em></span>',
   ["填到職日，就知道有幾天特休", "扣掉休過的，看還剩幾天", "剩下的假，幫你排最長連假"], "查我的特休", "linear-gradient(135deg,#1d6b35,#2b8a3e 70%,#40a055)"),
 _card("gas", "🚗 油錢分攤計算", "4 個人開車出去玩，<br>油錢過路費怎麼分？",
   '<span class="h"><span>油錢 <b>1,200</b></span><span>過路費 <b>300</b></span><span>停車 <b>200</b></span></span><span class="one">每個人出<strong>425 元</strong></span>',
   ["沒留收據，用里程也能估", "過路費、停車費一起算", "駕駛可以不用出錢"], "算每人出多少", "linear-gradient(135deg,#364fc7,#4263eb 75%,#5c7cfa)"),
 _card("savings", "🎯 存錢目標計算", "明年想存 10 萬出國，<br>每個月要存多少？",
   '<span class="one">從現在開始存 1 年<strong>每月 8,277 元</strong><em>一天大約 276 元，年利率用 1.5% 算</em></span>',
   ["填目標金額，算每個月存多少", "也能反過來算要存多久", "利息會一起算進去"], "算我要存多少", "linear-gradient(135deg,#862e9c,#9c36b5 70%,#ae4ec4)"),
]
_ord = "split unit-price leave-2027 overtime installment electricity severance red-envelope mortgage annual-leave gas savings".split()
CARDS = [next(c for c in CARDS if f'href="{o}.html"' in c) for o in _ord]
assert len(CARDS) == len(TOOLS) == len(set(_ord))   # 以後新增工具，也要幫它做一張大卡片
# 最近更新：最新的放最上面；改了內容就把 NEWS_ID 換一個字，看過的人才會再看到通知
NEWS_ID = "2027-01-02a"
NEWS_BAR = "過年請假、包紅包，先排好"
NEWS = [
 ("1/2", "leave-2027", "請假訊息，幫你寫好", "選傳給主管、同事還是客人，再選語氣，一則訊息就寫好了。可以換寫法、自己改，改好直接用 LINE 傳。太晚才請，也會先幫你說不好意思。"),
 ("1/2", "leave-2027", "點日曆，自己排要請哪天", "過年和整年的連假，點一下日曆就能改成你要的日子，馬上看到能連休幾天。公司放的跟政府不一樣，也可以改。"),
 ("1/2", "red-envelope", "過年紅包，列名單幫你算", "選好包給誰，就有常見又吉利的金額。全部加起來要多少、要換幾張新鈔，直接算給你看，明年還能照著包。"),
 ("1/2", "leave-2027", "怕忘記請假，放進行事曆", "選一天提醒你，寫好的請假訊息會一起放在提醒裡。太晚才提醒，會先跟你說。"),
 ("1/1", "severance", "失業給付，照 2027 新制算", "最高金額提高了，1～5 月離職的人會用前 6 個月平均來算，金額更準。等待期縮短成 7 天，提早找到工作的獎金也變多。"),
 ("12/31", "unit-price", "放錯分類，會問你要不要換", "咖啡機放到「家電」去了？會問你要不要跟其他咖啡機放一起比，按一下就好。也可以點商品，在最上面按「換分類」自己選。"),
 ("12/31", "unit-price", "比哪個划算，種類變多了", "跟「記價格」用同一份種類，也能打字找。找貓砂，就換成適合的單位；找咖啡機、包包，就帶你去並排比。"),
 ("12/31", "unit-price", "打錯字，按 ✕ 一次清空", "用手機打字時，格子右邊會出現 ✕，按一下整格清空，不用一個字一個字刪。"),
 ("12/31", "unit-price", "想買的先放著，自動幫你比", "看到咖啡機、包包、飯店，先記下來。同一種有兩個，就自動排在一起，直接告訴你差在哪。首頁的「你在看的」找得到。"),
 ("12/31", "unit-price", "分期 0 利率、直接減價，也能比", "高單價的會問可以分幾期、要哪家銀行的卡，比較時寫出每期約多少錢。優惠多了「直接減價」。"),
 ("12/31", "unit-price", "文具、運動、課程，也認得了", "多了 29 種，例如文具、腳踏車、嬰兒用品、健身房、搬家。打完名稱，就會問適合的問題。"),
 ("12/31", "unit-price", "說明重寫，跟著圖做就會", "用生活裡會遇到的情況來說明，圖上直接標出要按哪裡。手機打字時，欄位也比較不會跳來跳去。"),
 ("12/30", "gas", "油價不用自己查了", "打開就看得到中油最新牌價，每天自動檢查。沒有收據時，選油種、填里程，就能算出每人分多少。"),
 ("12/30", "split", "各點各的，總金額自動加", "記餐費時按「各點各的」，填每個人點多少錢，總金額就會自己加好，不用另外算。"),
 ("12/30", "split", "沒有加油收據，也能算油錢", "記油錢時點開「沒有收據？」，填里程和油耗，金額就自動算好，換油種也會跟著變。"),
 ("12/30", "unit-price", "記什麼，就列常買到的店", "打「巧克力」會列超商、超市，打「貓砂」會列寵物店，不會再出現訂房網站。放一起比的標價，也改成打折前的價格。"),
 ("12/30", "unit-price", "要登入才有的價格，會標出來", "有些訂房網站，登入會員才會比較便宜。記住宿時選「要登入會員」，傳給別人也看得懂。以前貼的訂房網址如果沒存完整，會提醒你重貼。"),
 ("12/30", "unit-price", "想買清單，也能放一起比", "想住的飯店放進同一張清單，按「放一起比」就並排給你看。傳給另一半，看到的是同一張表。每趟旅行分開放，不會混在一起。"),
 ("12/30", "unit-price", "不要的，一次刪掉好幾樣", "在「記過的商品」最下面，或打開想買清單，按「一次刪除好幾樣」，勾一勾就好。刪錯了可以復原。"),
 ("12/29", "unit-price", "出國訂飯店，可以放一起比了", "按「比價格」→「出去玩，比住宿」。網站寫每晚或全部的錢都可以，會幫你換成每人每晚，早餐、免費取消、離車站也一起看。"),
 ("12/29", "unit-price", "買車、買手機、買家電，不只比價格", "安裝費、補助、贈品可以一起算，保固和備註也並排給你看。想看誰最便宜，切換成「排名看」就好。"),
 ("12/29", "unit-price", "截圖一次選好幾張，幫你填", "飯店截圖一起選進來，同一間會合成一筆。填好後看一下對不對，再存起來。"),
 ("12/29", "unit-price", "打完名稱，就知道要問你什麼", "打 iPhone 會問空機還是綁約，打冷氣會問適合幾坪，打飯店會問住幾晚。沒猜到的，可以自己選種類。"),
 ("12/29", "unit-price", "跟家人朋友一起比、一起買", "比較表和比好的價格都能傳到 LINE。想買清單按「找人一起用」，大家都能加東西、記價格。"),
 ("12/29", "unit-price", "記過的，更好找也不怕按錯", "剛記好的都在最上面的「剛剛記的」，按錯了可以復原。第一次用，也有範例可以先逛逛。"),
 ("12/28", "unit-price", "拍標價就能記，日本的也可以", "點一下照片上的價格就填好。日圓會換成台幣，含稅、退稅也會算。第一次用要先準備大約 20 MB，建議連 Wi-Fi。"),
 ("12/28", "unit-price", "手機、電腦，紀錄都一樣", "按最上面的「同步」配對一次就好，換手機也帶得走。旅遊分帳也能用。"),
 ("12/29", "split", "第一次用？先看一本範例帳本", "打開「墾丁兩天一夜」，看看記好的帳長怎樣，隨便按都不會存。"),
 ("12/29", "split", "什麼外幣都能記", "日圓、韓元會自動換成台幣。找不到的幣別，自己取名字、填 1 塊等於多少台幣就好。"),
 ("12/27", "split", "約朋友出去玩，花費一起記", "加完名字，把連結傳到 LINE。朋友點一下自己的名字，就能一起記，錢給了沒也看得到。"),
 ("12/23", "split", "公費、酒錢，都算得清楚", "公費誰還沒繳、誰先墊的都記得住。沒喝酒的人，也不用一起分酒錢。"),
 ("12/24", "home", "下次不用再找網址", "在手機桌面放一個圖示，像 App 一樣點一下就開，不用下載。點這裡看怎麼做。"),
 ("12/22", "leave-2027", "請假天數可以選更多", "最多能排到請 30 天。"),
]
def updates_html():
    by = {t["slug"]: t for t in TOOLS}
    n = "".join(f'<a class="nw" id="nwadd" href="#add"><img class="ico" src="home-180.png" alt="" width="44" height="44"><span><small>{d}・全部工具</small><b>{t}</b><span>{x}</span></span></a>' if s == "home" else f'<a class="nw th-{s}" href="{s}.html"><span class="ico">{ICONS.get(s,"")}</span><span><small>{d}・{by[s]["name"]}</small><b>{t}</b><span>{x}</span></span></a>' for d, s, t, x in NEWS)
    return f"""<button type="button" class="nbar" id="nbar" hidden><span class="nt">NEW</span><span>{NEWS_BAR}</span><i>看更新 ›</i></button>
<div class="deck" id="deck" role="region" aria-label="工具介紹">{"".join(CARDS).replace('class="hc"','class="hc on"',1)}</div>
<div class="dnav" id="dnav" hidden><button type="button" id="dprev" aria-label="看上一個">‹</button><span class="dc" id="dnum"></span><button type="button" id="dnext">看下一個 ›</button></div>
<div class="nwrap" id="nwrap" hidden><div class="nsheet" role="dialog" aria-modal="true" aria-labelledby="nh"><div class="nhd"><h2 id="nh">🔔 最近更新</h2><button type="button" id="nx" aria-label="關閉">✕</button></div>{n}</div></div>
<script>(function(){{var $=function(i){{return document.getElementById(i)}},get=function(k){{try{{return localStorage.getItem(k)}}catch(e){{return null}}}},set=function(k,v){{try{{localStorage.setItem(k,v)}}catch(e){{}}}};
var c=[].slice.call(document.querySelectorAll('#deck .hc')),n=c.length,i=(parseInt(get('twtools:hero'),10)+1)%n;if(!(i>=0))i=0;set('twtools:hero',i);
var T=7000,WAIT=15000,tm=0,stop=matchMedia('(prefers-reduced-motion: reduce)').matches,vis=true,hov=false;
function show(k){{i=(k+n)%n;c.forEach(function(x,j){{x.classList.toggle('on',j===i);x.setAttribute('aria-hidden',j!==i);x.tabIndex=j===i?0:-1}});$('dnum').textContent=(i+1)+'／'+n;set('twtools:hero',i)}}
function arm(ms){{clearTimeout(tm);if(!stop)tm=setTimeout(tick,ms||T)}}
function tick(){{if(vis&&!hov&&!document.hidden&&$('nwrap').hidden&&!$('deck').contains(document.activeElement))show(i+1);arm()}}
function user(k){{show(k);arm(WAIT)}}
show(i);arm();$('dnav').hidden=false;$('dnext').onclick=function(){{user(i+1)}};$('dprev').onclick=function(){{user(i-1)}};
$('deck').addEventListener('pointerenter',function(e){{if(e.pointerType==='mouse')hov=true}});$('deck').addEventListener('pointerleave',function(){{hov=false}});
if(window.IntersectionObserver)new IntersectionObserver(function(e){{vis=e[e.length-1].intersectionRatio>=.5;if(vis)arm()}},{{threshold:[0,.5]}}).observe($('deck'));
var x0=null,y0=0;$('deck').addEventListener('touchstart',function(e){{x0=e.touches[0].clientX;y0=e.touches[0].clientY;arm(WAIT)}},{{passive:true}});$('deck').addEventListener('touchend',function(e){{if(x0===null)return;var d=e.changedTouches[0].clientX-x0,v=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(d)>45&&Math.abs(d)>Math.abs(v)*1.5)user(i+(d<0?1:-1))}});
var id='{NEWS_ID}',seen=get('twtools:news')===id,last=null,nav=document.querySelector('header.top nav'),bell=document.createElement('button');bell.type='button';bell.className='bell';bell.innerHTML='🔔 更新'+(seen?'':'<span class="rd"></span>');nav.innerHTML='';nav.appendChild(bell);$('nbar').hidden=seen;
function open(){{last=document.activeElement;$('nwrap').hidden=false;document.body.style.overflow='hidden';set('twtools:news',id);$('nbar').hidden=true;var r=bell.querySelector('.rd');if(r)r.remove();$('nx').focus()}}function close(){{$('nwrap').hidden=true;document.body.style.overflow='';if(last&&last.offsetParent)last.focus()}}
bell.onclick=open;$('nbar').onclick=open;$('nx').onclick=close;$('nwrap').onclick=function(e){{if(e.target===this)close()}};document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!$('nwrap').hidden)close()}})}})()</script>"""
CSS += """
/* ---- 首頁：輪流的主題卡片、更新通知 ---- */
body .hero{background:linear-gradient(135deg,#0b3d2e,#125240)}.hero h1{color:#ffd966;font-family:herotitle,-apple-system,'PingFang TC','Noto Sans TC',sans-serif;font-weight:900;font-size:30px}.hero p{color:#e4f2eb}.hero .htags span{background:rgba(255,255,255,.14);color:#fff}
#nbar[hidden],#dnav[hidden],#nwrap[hidden]{display:none}
.deck{display:grid;margin:12px 0 0}.hc{grid-area:1/1;display:flex;flex-direction:column;visibility:hidden;opacity:0;transition:opacity .25s;color:#fff;border-radius:20px;padding:18px;text-decoration:none;min-width:0}.hc.on{visibility:visible;opacity:1}
.hc .bt{align-self:flex-start;font-size:13.5px;font-weight:700;border-radius:999px;padding:2px 11px;background:rgba(255,255,255,.2)}.hc .ht{font-size:22px;line-height:1.4;margin:9px 0 0}
.hc .bill{display:block;background:#fff;color:var(--ink);border-radius:14px;padding:12px 14px;margin:12px 0}
.hc .bill .h{display:flex;justify-content:space-between;gap:8px;font-size:14px;color:var(--muted);border-bottom:1px dashed var(--line);padding-bottom:8px;margin-bottom:10px}.hc .bill .h b{color:var(--ink)}
.hc .two{display:grid;grid-template-columns:1fr 1fr;gap:8px}.hc .two>span{border-radius:12px;padding:9px 6px;text-align:center;font-size:13px;line-height:1.45;background:#f1f3f5}.hc .two .p{background:#fdebf1}.hc .two strong{display:block;font-size:20px;line-height:1.3}.hc .two em,.hc .one em{font-style:normal;font-size:12.5px;color:var(--muted)}
.hc .one{display:block;text-align:center;font-size:14.5px;padding:8px 0}.hc .one strong{display:block;font-size:30px;line-height:1.3}.hc .h+.one{padding:0}
.hc .eg{display:block;font-size:12px;color:var(--muted);margin-top:8px;text-align:center}
.hc .dys{display:grid;grid-template-columns:repeat(11,1fr);gap:3px}.hc .dys span{text-align:center;font-size:11px;line-height:1.3;background:#e3f6f8;border-radius:7px;padding:5px 0}.hc .dys b{display:block;font-size:13px}.hc .dys .lv{background:#e8590c;color:#fff}
.hc .ck{display:block;font-size:15px;line-height:1.45;padding:3px 0 3px 24px;position:relative;font-weight:600}.hc .ck::before{content:"✓";position:absolute;left:2px;font-weight:900}
.hc .bb{display:block;text-align:center;background:#fff;color:#1f2328;font-weight:800;font-size:17px;border-radius:13px;padding:11px;margin-top:auto}.hc .ck:last-of-type{margin-bottom:0}.hc .ck+.bb{margin-top:auto}.hc .ck:nth-last-child(2){margin-bottom:13px}
.hc .cmpr{display:flex;align-items:center;justify-content:space-between;gap:8px;border-radius:12px;padding:9px 12px;background:#f1f3f5;font-size:14px;line-height:1.4}.hc .cmpr+.cmpr{margin-top:8px}.hc .cmpr b{display:block;font-size:15px}.hc .cmpr strong{text-align:right;font-size:18px;line-height:1.2;white-space:nowrap}.hc .cmpr strong em{display:block;font-style:normal;font-weight:500;font-size:12px;color:var(--muted)}.hc .cmpr.w{background:#e7f7ee;outline:2px solid #2b8a3e}.hc .cmpr.w strong{color:#1f7a35}
.dnav{display:flex;align-items:center;justify-content:space-between;padding:6px 4px 0}.dnav button{background:none;color:var(--accent);font-size:15px;padding:6px 8px;min-height:44px}.dnav #dprev{font-size:24px;line-height:1;min-width:44px}.dc{display:flex;align-items:center;gap:4px;font-size:14px;color:var(--muted);font-variant-numeric:tabular-nums}
.hc .tri{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}.hc .tri span{border-radius:12px;background:#f1f3f5;text-align:center;font-size:13px;padding:9px 2px}.hc .tri .m{background:#fff0d9}.hc .tri strong{display:block;font-size:19px;line-height:1.3}
.bell{position:relative;background:rgba(255,255,255,.18);color:#fff;font-size:14.5px;padding:6px 13px;min-height:38px;border-radius:999px}.bell .rd{position:absolute;right:1px;top:0;width:11px;height:11px;border-radius:50%;background:#ff4d4f;border:2px solid var(--accent)}
.nbar{display:flex;align-items:center;gap:9px;width:100%;text-align:left;background:#fff8e6;color:#5c4400;border:1px solid #f0dca8;border-radius:13px;padding:9px 12px;margin:12px 0 0;font-size:14.5px;font-weight:700}.nbar:hover{background:#fff3d1}.nbar .nt{flex:none;background:#e03131;color:#fff;font-size:11px;border-radius:6px;padding:1px 6px}.nbar i{margin-left:auto;flex:none;font-style:normal;color:#b85c00}
.nwrap{position:fixed;inset:0;z-index:50;background:rgba(15,25,20,.5);display:flex;align-items:flex-end;justify-content:center}.nsheet{background:#fff;border-radius:20px 20px 0 0;width:100%;max-width:560px;max-height:82vh;overflow-y:auto;padding:6px 18px calc(18px + env(safe-area-inset-bottom))}@media(min-width:700px){.nwrap{align-items:center}.nsheet{border-radius:20px}}
.nhd{position:sticky;top:-6px;background:#fff;display:flex;justify-content:space-between;align-items:center;padding:10px 0 6px}.nhd h2{margin:0;font-size:19px}.nhd button{background:#f1f3f5;color:var(--ink);min-width:44px;padding:0}
.nw{display:flex;gap:12px;padding:12px 0;border-top:1px solid var(--line);text-decoration:none;color:var(--ink)}.nw .ico{flex:none;width:38px;height:38px;border-radius:11px;display:grid;place-items:center;background:var(--th-soft);color:var(--th)}.nw .ico svg{width:20px;height:20px}.nw small{display:block;font-size:12.5px;color:var(--th);font-weight:700}.nw b{display:block;font-size:16px;line-height:1.4}.nw span span{font-size:14px;color:var(--muted);line-height:1.5}
@media(max-width:350px){.hc .dys b{font-size:12px}.hc .two strong{font-size:18px}}
"""
