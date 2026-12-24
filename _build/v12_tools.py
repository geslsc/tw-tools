# -*- coding: utf-8 -*-
# v12：全站介面美化——每個工具有自己的主題色、標頭標籤、欄位小圖示、單位放進輸入框、結果與文章排版
THEME = {
 "leave-2027": ("#e8590c", "#fff0e6"), "annual-leave": ("#0c8599", "#e3f6f8"), "overtime": ("#1c64d6", "#e7f0fd"),
 "severance": ("#7048e8", "#efeafd"), "split": ("#d6336c", "#fdebf1"), "unit-price": ("#e67700", "#fff3df"),
 "electricity": ("#c99400", "#fff8db"), "red-envelope": ("#c92a2a", "#fdecec"), "mortgage": ("#0f7a5a", "#e3f2ea"),
 "installment": ("#5f3dc4", "#eeebfb"), "savings": ("#2b8a3e", "#e6f5e9"), "gas": ("#1971c2", "#e6f1fb"),
}
PTAGS = {
 "leave-2027": ["🗓️ 2027 最新行事曆", "🏖️ 連假怎麼請", "📲 一鍵加入行事曆"],
 "annual-leave": ["⚖️ 依勞基法第 38 條", "💵 算特休折現", "📆 還剩幾天"],
 "overtime": ["⚖️ 依勞基法第 24 條", "🧾 對照薪資單", "📅 整個月一次算"],
 "severance": ["⚖️ 新舊制都能算", "🛟 失業給付", "✅ 待辦清單"],
 "split": ["👥 多人一起記帳", "⛽ 油錢分攤", "🔗 一個連結分享"],
 "unit-price": ["🏆 最多比 8 個", "💱 外幣換算台幣", "🏷️ 促銷也能算"],
 "electricity": ["⚡ 台電最新電價", "❄️ 冷氣一個月多少", "🌞 夏月／非夏月"],
 "red-envelope": ["🧧 吉利數字", "💒 喜宴行情", "🕊️ 白包禮數"],
 "mortgage": ["🏠 寬限期", "💸 提前還款試算", "📊 負擔比"],
 "installment": ["📈 真實年利率", "💳 信用卡分期", "🧮 手續費換算"],
 "savings": ["🎯 存錢目標", "📈 含利息計算", "🗓️ 每月存多少"],
 "gas": ["⛽ 依最新油價", "🚗 共乘分攤", "🛣️ 來回里程"],
}
CSS += r"""
/* ---- v12 介面美化 ---- */
.pagehead{position:relative;background:linear-gradient(135deg,var(--th-soft,#e3f2ea),#fff 70%);border:1px solid var(--line);border-radius:20px;padding:16px;margin:0 0 12px;overflow:hidden;align-items:center}
.pagehead::after{content:"";position:absolute;right:-30px;top:-40px;width:140px;height:140px;border-radius:50%;background:var(--th,#0f7a5a);opacity:.08}
.pagehead .ico{background:var(--th,#0f7a5a);color:#fff;box-shadow:0 6px 16px -6px var(--th,#0f7a5a)}
.pagehead h1{margin:0}
.ptags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.ptags span{font-size:12.5px;font-weight:700;color:var(--th,#0f7a5a);background:#fff;border:1px solid var(--th-soft,#e3f2ea);border-radius:999px;padding:3px 10px;white-space:nowrap}
.step b{background:var(--th,#0f7a5a)}
.step{padding-top:4px}
.card .step:not(:first-child){border-top:1px dashed var(--line);padding-top:16px}
.lic{display:inline-block;margin-right:5px;font-size:14px;line-height:1;transform:translateY(1px)}
.uf{position:relative}
.uf input{padding-right:56px}
.ufu{position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:14px;font-weight:700;color:var(--th,#0f7a5a);background:var(--th-soft,#e3f2ea);border-radius:8px;padding:2px 8px;pointer-events:none}
.result{border-left:5px solid var(--th,#0f7a5a);background:linear-gradient(180deg,var(--th-soft,#e3f2ea),#fff 85%)}
.result .big{color:var(--th,#0b5e45)}
.result .big::before{content:"✨ ";font-size:.7em;vertical-align:.15em}
.kpi{box-shadow:0 2px 8px -4px rgba(16,40,30,.15)}
.kpi b{color:var(--th,#17201b)}
.result table th,article table th{background:var(--th-soft,#e3f2ea);color:var(--ink);border-bottom:0}
.result table th:first-child,article table th:first-child{border-radius:8px 0 0 8px}
.result table th:last-child,article table th:last-child{border-radius:0 8px 8px 0}
article table tr:nth-child(even) td{background:#fafbf9}
article h2{position:relative;padding-left:14px}
article h2::before{content:"";position:absolute;left:0;top:.2em;bottom:.2em;width:5px;border-radius:4px;background:var(--th,#0f7a5a)}
article h3{display:flex;gap:8px;align-items:flex-start}
article h3::before{content:"Q";flex:none;width:22px;height:22px;border-radius:7px;background:var(--th,#0f7a5a);color:#fff;font-size:13px;display:grid;place-items:center;margin-top:2px}
article ul{list-style:none;padding-left:0}
article ul li{position:relative;padding-left:26px;margin:6px 0}
article ul li::before{content:"✓";position:absolute;left:2px;top:1px;width:18px;height:18px;border-radius:50%;background:var(--th-soft,#e3f2ea);color:var(--th,#0f7a5a);font-size:12px;font-weight:800;display:grid;place-items:center}
article ol{padding-left:0;counter-reset:s;list-style:none}
article ol li{counter-increment:s;position:relative;padding-left:32px;margin:8px 0}
article ol li::before{content:counter(s);position:absolute;left:0;top:1px;width:22px;height:22px;border-radius:50%;background:var(--th,#0f7a5a);color:#fff;font-size:13px;font-weight:700;display:grid;place-items:center}
.share a,.share button{gap:6px}
.share svg{width:18px;height:18px}
.related a{display:inline-flex;align-items:center;gap:6px;padding:6px 12px 6px 6px}
.related .ri{width:24px;height:24px;border-radius:7px;display:grid;place-items:center;background:var(--rt-soft,#e3f2ea);color:var(--rt,#0f7a5a)}
.related .ri svg{width:15px;height:15px}
.tile .ico{background:var(--th-soft);color:var(--th)}
.tile{border-top:4px solid var(--th,#0f7a5a)}
.hero{background:linear-gradient(135deg,#0f7a5a,#13946d 60%,#1aa37a)}
.hero .htags{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;position:relative;z-index:1}
.hero .htags span{background:rgba(255,255,255,.16);border-radius:999px;padding:4px 12px;font-size:13px;font-weight:700;color:#fff}
.group h2::before{margin-right:6px}
.group:nth-of-type(2) h2::before{content:"💼"}
.group:nth-of-type(3) h2::before{content:"🏡"}
"""
for slug, (c, s) in THEME.items():
    CSS += f".th-{slug}{{--th:{c};--th-soft:{s}}}\n"

UIJS = r"""
(function(){
const IC=[[/年齡|歲/,'🎂'],[/日期|哪一天|到職|離職|最後工作日|上班日|生日|出發|開始/,'📅'],[/利率|年利|%|％|折數|打幾折/,'📈'],[/時數|小時|幾點/,'⏰'],[/度數|用電|瓦|電器/,'⚡'],[/公里|油價|油耗|加油|里程/,'⛽'],
 [/人數|成員|幾個人|扶養|眷屬|誰付|分給/,'👥'],[/促銷/,'🏷️'],[/數量|容量|每天大約用/,'📦'],[/年資|年期|年限|寬限|月數|幾個月|期數|天數|期間|幾年|多久|第幾年/,'🗓️'],[/價格|薪|工資|收入|金額|費|元|錢|預算|貸款|頭期|存|紅包|月付|還多少/,'💰'],
 [/關係|場合|身分|交情/,'🤝'],[/名稱|項目|商品/,'📝']];
function deco(root){root.querySelectorAll('label').forEach(l=>{if(l.closest('.fbk,.ck,.check,.ocrm,.fb,.addcur')||l.querySelector('input,select,textarea'))return;
  if(l.htmlFor){const i=document.getElementById(l.htmlFor);if(i&&i.closest('.uf')){for(const n of l.childNodes)if(n.nodeType===3&&/（[^）]*）\s*$/.test(n.textContent))n.textContent=n.textContent.replace(/（[^）]*）\s*$/,'')}}
  if(l.querySelector('.lic'))return;const m=IC.find(x=>x[0].test(l.textContent));if(m)l.insertAdjacentHTML('afterbegin','<span class="lic" aria-hidden="true">'+m[1]+'</span>')})}
const card=document.querySelector('main .card');if(!card)return;
card.querySelectorAll('label[for]').forEach(l=>{const m=l.textContent.trim().match(/^(.*?)（(元|萬元|%|％|年|天|小時|度|公里|個月|人|次|瓦)）$/);if(!m)return;const i=document.getElementById(l.htmlFor);
 if(!i||i.tagName!=='INPUT'||i.closest('.qty,.uf,.ocrm')||i.parentElement.children.length>2&&i.parentElement.tagName!=='DIV')return;
 const w=document.createElement('div');w.className='uf';i.before(w);w.appendChild(i);w.insertAdjacentHTML('beforeend','<span class="ufu" aria-hidden="true">'+m[2].replace('％','%')+'</span>')});
deco(card);let q=0;new MutationObserver(()=>{if(q)return;q=requestAnimationFrame(()=>{q=0;deco(card)})}).observe(card,{childList:true,subtree:true,characterData:true});
})();
"""
