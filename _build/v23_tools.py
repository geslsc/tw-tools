# -*- coding: utf-8 -*-
# v23：首頁「最近更新」＋標籤直接寫多了什麼功能
BADGE.clear()
BADGE.update({"split": "外幣、公費都能記", "unit-price": "特價真假看得出來", "leave-2027": "最多排 30 天", "severance": "失業給付也能算",
              "electricity": "新工具", "red-envelope": "新工具", "installment": "新工具", "savings": "新工具"})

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
   _two(("🏢 公司給的資遣費", "60,000 元", "離職後 30 天內"), ("🏛️ 政府發的失業給付", "24,000 元", "每月，最多 6 個月")) + '<span class="eg">範例：月薪 4 萬、35 歲，有提前 30 天通知</span>',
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
NEWS_ID = "2026-12-29c"
NEWS_BAR = "存完的東西，馬上找得到了"
NEWS = [
 ("12/29", "unit-price", "存完的東西，馬上找得到", "剛記的、剛比過的，都在最上面的「剛剛記的」。存完也會問你接下來想做什麼，例如跟其他的放一起比。"),
 ("12/29", "unit-price", "同步放到最上面了", "按最上面的「同步」就能開始。手機、桌面圖示、電腦的紀錄會一樣，旅遊分帳也有。"),
 ("12/29", "unit-price", "買車、買家電，不只比價格", "安裝費、回饋、贈品可以一起算，保固和備註也會並排給你看。還多了汽車、機車、精品包、冷氣等種類。"),
 ("12/29", "split", "第一次用？先看一本範例帳本", "還沒開始記帳的人，會看到「墾丁兩天一夜」範例，點進去看看記好的帳長怎樣，隨便按都不會存。"),
 ("12/29", "split", "找不到的外幣，可以自己加", "幣別選「其他幣別」，打國家就能找。真的沒有的，自己取名字、填 1 塊等於多少台幣就好，一起記帳的朋友也看得到。"),
 ("12/29", "unit-price", "找不到的外幣，每個地方都能自己加", "點進商品記「今天看到多少錢」時，也能選「其他幣別」，打國家就能找，或是自己取名字、填匯率。"),
 ("12/29", "unit-price", "想買清單，找人一起用", "打開清單按「找人一起用」，把連結傳到 LINE，大家都能加東西、記價格，誰買了什麼也看得到。"),
 ("12/29", "unit-price", "同一種東西，一次比好幾家", "在「比價格」把全聯、家樂福、日本的價格一家一家加進去，馬上看到哪家最便宜，比完自動記起來。"),
 ("12/29", "unit-price", "按錯了可以復原，也能返回上一頁", "剛記好或剛刪掉的，按「復原」就回來。第一次用的人，還有範例清單可以先逛逛。"),
 ("12/28", "unit-price", "拍標價，讀得更準了", "點一下照片上的價格就填好，日本的標價也看得懂，還會幫你換成日圓。第一次用要先準備大約 20 MB，建議連 Wi-Fi。"),
 ("12/28", "unit-price", "拍了沒空填？換個地方也能接著填", "還沒填完的照片會排在最上面提醒你。開了「我的同步」，在別的手機、電腦也看得到；照片會先上鎖，填完雲端就清掉。"),
 ("12/28", "unit-price", "比價筆記變簡單了", "記價格只要打名稱和多少錢，容量和店家之後再點。拍照也能點包裝上的重量，直接幫你填。"),
 ("12/28", "unit-price", "日本標價選完稅，馬上看到付多少", "點含稅或未稅，下面就寫店裡付多少日圓、大約多少台幣。想買清單打完名稱，也可以直接記價格了。"),
 ("12/28", "unit-price", "網購截圖填錯了，點照片就能換價格", "點一下照片放大，再點你要的價格。也修好打字時格子被鍵盤擋住的問題。"),
 ("12/28", "unit-price", "比價計算器改名叫「比價筆記」了", "現在能記價格、列想買清單，不只是算一次就關掉，所以換個名字。用法一樣，你記過的都還在。"),
 ("12/28", "unit-price", "出國買東西，退稅後多少錢一起算", "日本標價分含稅、未稅，點一下就幫你加好。會退稅的勾起來，直接跟台灣的價錢比。"),
 ("12/28", "unit-price", "想買清單來了", "想到要買什麼先記下來，以前記過的會告訴你最低多少。看到好價格，拍下來就知道便不便宜。"),
 ("12/28", "unit-price", "記價格更好懂了", "畫面變簡單，打名稱會找以前記過的。買 1 送 1 會寫清楚拿到幾份，外幣也能馬上換成台幣。"),
 ("12/27", "split", "跨年出去玩，花費一起記", "加完名字就能傳連結給朋友。朋友點一下自己的名字，花了多少都幫他記好了，先盡情玩，回家再算。"),
 ("12/27", "unit-price", "換手機，紀錄也能帶著走", "用「我的同步」配對一次，網頁、手機桌面圖示和新手機的紀錄都會一樣。比價和旅遊分帳都能用。"),
 ("12/26", "unit-price", "拍貨架，點一下價格就填好", "一張照片有好多標籤也沒關係，點你要的那個價格就好，名稱看得清楚也會一起填。日本的標價也可以試試。"),
 ("12/26", "split", "錢給了沒？轉帳、現金都記得住", "按「已經給了」會先讓你看清楚誰給誰、多少錢，再選轉帳或現金，不怕按錯。"),
 ("12/25", "unit-price", "這次特價，真的有比較便宜嗎？", "填今天的價格，馬上告訴你是不是記過最低的，還看得到哪個檔期最便宜。"),
 ("12/25", "unit-price", "不想打字，拍照就能記價格", "拍標價或選網購截圖，先幫你填好名稱和價格，看一下對不對就好。"),
 ("12/25", "unit-price", "要比什麼，更好找了", "種類分好大類，點開就找得到，公仔、包包也能建比價群組。傳給自己的備份，也會寫出存了哪些商品。"),
 ("12/25", "unit-price", "衣服、包包、玩具也能記", "打名稱就會自動換單位，外套用件、鞋子用雙，不用自己找。"),
 ("12/24", "split", "一起記帳，比較不怕記錯", "先幫你選好自己，按錯可以復原；好像記過了，也會提醒你。"),
 ("12/24", "home", "下次不用再找網址", "在手機桌面放一個圖示，像 App 一樣點一下就開，不用下載。點這裡看怎麼做。"),
 ("12/24", "split", "約朋友出去玩，花費一起記", "按「用 LINE 傳這本帳」，會附上一段邀請的話；對方點開，先看到旅程名稱。"),
 ("12/24", "unit-price", "比價變簡單了", "只留下要填的格子，最多 8 個一起比，自動從便宜排到貴。"),
 ("12/23", "unit-price", "逛了好幾家，到底哪家最便宜？", "建一個比價群組，逛到一家加一家，自動從便宜排到貴。"),
 ("12/23", "unit-price", "誰最便宜，一眼就看到", "買 3 送 1、一組 6 入、網購運費，按一按就算好，不用自己換算。"),
 ("12/23", "unit-price", "發現便宜的，一鍵傳給朋友", "朋友點開就看得到比較結果，還能加上他看到的價格一起比。"),
 ("12/23", "split", "公費會提醒誰還沒繳", "先記好每人要繳多少，收到一個按一個，不怕忘記收。"),
 ("12/23", "split", "公費不夠，記得是誰先墊的", "一個人墊、很多人湊都可以，最後會算好該還誰多少。"),
 ("12/23", "split", "可以記外幣、收公費了", "填日圓、韓元會自動換成台幣，公費剩多少隨時看得到。"),
 ("12/23", "split", "酒錢、各點各的可以分開算", "沒喝酒的人不用一起分，服務費也會照比例算。"),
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
