# v45：比價新手引導：開頭一句話＋小範例＋三個入口；看範例；一次只提示下一步
S45 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep45(k, a, b, n=1):
    assert S45[k].count(a) == n, (k, S45[k].count(a), a[:80])
    S45[k] = S45[k].replace(a, b)
_k45 = [k for k, v in S45.items() if isinstance(v, str) and v.startswith("市場、超市、藥妝店、網購，或日本")]
assert len(_k45) >= 1, list(S45)
LEAD45 = "大包裝一定比較划算嗎？填兩個商品，馬上告訴你誰比較便宜。拍標價、蝦皮截圖也能讀。"
CSS += """#vcmp.st0>:not(#st){display:none!important}#vcmp:not(.st0)>#st{display:none}#st .q{font-size:clamp(17px,5.1vw,20px);font-weight:700;line-height:1.4;margin:2px 0 10px}#st .egv{display:grid;grid-template-columns:1fr 1fr;gap:10px}#st .egv>div{position:relative;border:1.5px solid #e2e5e8;border-radius:14px;padding:12px 8px;text-align:center;font-size:15px;line-height:1.55;background:#fff}#st .egv .em{font-size:34px;line-height:1.2;display:block}#st .egv .pr{font-size:21px;font-weight:700}#st .egv .up{display:block;margin-top:6px;padding-top:6px;border-top:1px dashed #d5d9dd;font-size:14px;color:#5f6b66}#st .egv .w{border-color:#0f7a55;background:#f0faf5}#st .egv .w .up{color:#0f7a55;font-weight:700}#st .an{margin:10px 0 16px;padding:10px 12px;border-radius:12px;background:#e3f4ec;color:#0b5e41;font-weight:700;text-align:center;line-height:1.5}
#st .hw{font-weight:700;margin:0 0 8px}#st .go{display:flex;width:100%;align-items:center;gap:12px;text-align:left;min-height:62px;margin:0 0 8px;padding:10px 14px;border-radius:14px;border:1.5px solid #d5d9dd;background:#fff;color:#1f2d27;font-size:17px;font-weight:700;line-height:1.35}#st .go i{font-style:normal;font-size:26px;flex:none}#st .go small{display:block;font-size:14px;font-weight:400;color:#5f6b66}#st .go.m{background:#0f7a55;border-color:#0f7a55;color:#fff}#st .go.m small{color:#e3f4ec}
.nx{display:flex;align-items:center;gap:8px;margin:-2px 0 10px;padding:9px 12px;border-radius:10px;background:#fff3e0;color:#7a3d00;font-size:15px;font-weight:700;line-height:1.45}.nx button{margin-left:auto;flex:none;min-height:40px;padding:6px 12px;border:0;border-radius:10px;background:#0f7a55;color:#fff;font-size:15px;font-weight:700}#dmb{position:sticky;top:62px;z-index:5;margin:0 0 12px;padding:12px;border-radius:12px;background:#212529;color:#fff;font-size:15px;line-height:1.5}#dmb[hidden]{display:none}#dmb div{display:flex;gap:8px;margin-top:8px}#dmb button{flex:1;min-height:44px;border:0;border-radius:10px;font-size:15px;font-weight:700;background:#fff;color:#212529}#dmb button.m{background:#ffb74d}#vcmp.dm #items,#vcmp.dm .wh{opacity:.96}#vcmp.dm #additem,#vcmp.dm #clritems,#vcmp.dm #dd,#vcmp.dm #shc,#vcmp.dm .wh,#vcmp.dm #howb{display:none!important}.step #howb{margin-left:auto;min-height:40px;padding:4px 10px;font-size:14px}
"""
for k in _k45: S45[k] = LEAD45
rep45("body", '<div id="vcmp"><div class="step"><b>1</b>填上要比的商品</div>', '''<div id="vcmp"><div id="st"><p class="q">洗衣精，買大罐還是補充包？</p>
<div class="egv"><div><span class="em">🧴</span>大罐<br>2,000 毫升<br><span class="pr">199 元</span><span class="up">每 100 毫升<br>9.95 元</span></div><div class="w"><span class="em">🛍️</span>補充包<br>1,500 毫升<br><span class="pr">129 元</span><span class="up">每 100 毫升<br>8.6 元</span></div></div>
<p class="an">🏆 補充包比較便宜！大罐貴了約 16%</p>
<p class="hw">換你比比看，想怎麼開始？</p>
<button type="button" class="go m" data-go="cam"><i>📷</i><span>用拍照或截圖<small>拍價格標籤、包裝，或蝦皮的截圖</small></span></button>
<button type="button" class="go" data-go="key"><i>✏️</i><span>我自己打<small>填價格和容量就好，名稱可以不寫</small></span></button>
<button type="button" class="go" data-go="eg"><i>👀</i><span>先看範例怎麼填<small>幫你填好上面的洗衣精，看一次就懂</small></span></button></div>
<div id="dmb" hidden>👀 這是範例，不會存起來。<br>每個商品只要填「價格」和「容量」，下面就會告訴你誰便宜。<div><button type="button" data-dm="see">看結果 ↓</button><button type="button" class="m" data-dm="out">換我自己填</button></div></div>
<div class="step"><b>1</b>填上要比的商品<button type="button" class="plain" id="howb">❓ 怎麼用</button></div>''')
rep45("script", "const save=()=>{try{localStorage.setItem(KEY", "var DM=null;const save=()=>{if(DM)return;try{localStorage.setItem(KEY")
rep45("script", "function recordAll(){let ch=false;", "function recordAll(){if(DM)return;let ch=false;")
rep45("script", "calc1();mark();$('shc').hidden=!CMP}", "calc1();mark();$('shc').hidden=!CMP;guide()}")
rep45("script", "const setV=v=>{", "const setV=v=>{if(DM&&v!=='cmp')demoOff();")
S45["script"] += r"""
// ---------- 新手引導
function guide(){if(!window._how&&$('vcmp').classList.contains('st0')&&S.items.some(x=>x.n||x.p||x.img))$('vcmp').classList.remove('st0');const old=$('vcmp').querySelector('.nx');let i=-1,t='',b=0,wh=0;
 if(!DM&&(!BK.g||window._gs)&&!$('vcmp').classList.contains('st0')){const it=S.items.slice(0,2),P=x=>x.k==='any'||parseFloat(x.p)>0,Q=x=>qv(x)>0;i=it.findIndex(x=>!P(x)||!Q(x));
  if(i===0&&!S.sc&&!window._sk&&!it.some(x=>x.n||x.p||x.img||String(x.q||'').trim())){wh=1;t='👉 先點你要比的東西，找不到就直接往下填'}
  else if(i>=0){const x=it[i];t=!P(x)?(i?'👉 換第二個商品，一樣填價格和容量':'👉 先填第一個商品的價格，或按下面的「📷 拍照」'):'👉 再填它有多大，例如 500 公克、6 入'}
  else if(CMP){i=1;t='✅ 比好了！';b=1;if(!BK.g){BK.g=1;bks();window._gs=1}}else i=-1}
 const box=wh?document.querySelector('.wh'):i>=0&&t?$('items').querySelector(`.item[data-i="${i}"]`):null;if(old&&box&&old.parentElement===box&&old.dataset.t===t)return;if(old)old.remove();if(!box)return;
 const d=document.createElement('div');d.className='nx';d.dataset.t=t;d.setAttribute('role','status');d.innerHTML=`<span>${t}</span>`+(b?'<button type="button" data-see="1">看誰便宜 ↓</button>':'');if(b)box.appendChild(d);else box.prepend(d)}
const seeOut=()=>$('out').scrollIntoView({behavior:'smooth',block:'center'}),st0=o=>{if(!o)window._how=0;$('vcmp').classList.toggle('st0',o);guide()};
const upTo=()=>{const y=document.querySelector('.vt').getBoundingClientRect().top+scrollY-70;scrollTo(0,Math.max(0,y))};
function demoOn(){if(DM)return;recordAll();save();DM=S;const m=(n,p,q)=>({...blank('ml'),n,p,q,c:'TWD'});S={...S,sc:'wash',daily:'',ug:0,items:[m('洗衣精 大罐','199','2000'),m('洗衣精 補充包','129','1500')]};$('vcmp').classList.add('dm');$('dmb').hidden=false;st0(false);draw();calc();upTo()}
function demoOff(){if(!DM)return;S=DM;DM=null;$('vcmp').classList.remove('dm');$('dmb').hidden=true;draw();calc();if(S.items.some(x=>x.c!=='TWD'))loadFx()}
$('st').onclick=e=>{const b=e.target.closest('[data-go]');if(!b)return;const g=b.dataset.go;if(g==='eg'){demoOn();return}st0(false);if(g==='cam'){window._sk=1;guide();const c=$('items').querySelector('[data-cam]');if(c)c.click();upTo();return}upTo()};
$('scenes').addEventListener('click',e=>{const b=e.target.closest('[data-s]');if(!b||BK.g||DM||!S.sc)return;const it=$('items').querySelector('.item');if(it)setTimeout(()=>scrollTo({top:it.getBoundingClientRect().top+scrollY-70,behavior:'smooth'}),60)});
$('dmb').onclick=e=>{const b=e.target.closest('[data-dm]');if(!b)return;if(b.dataset.dm==='see')seeOut();else{demoOff();upTo()}};
$('howb').onclick=()=>{window._how=1;st0(true);upTo()};
$('items').addEventListener('click',e=>{if(e.target.closest('[data-see]'))seeOut()});
// 範例裡的格子只能看
['click','pointerdown','focusin'].forEach(k=>$('items').addEventListener(k,e=>{if(!DM)return;e.stopPropagation();e.preventDefault();if(k==='focusin')e.target.blur();if(k==='click'){demoOff();upTo()}},true));
if(!BK.g&&!H.length&&!S.items.some(x=>x.n||x.p||x.img||String(x.q||'').trim()))st0(true);else guide();
"""

_a45 = "<li><b>用手指框出數字最準</b>"
rep45("article", _a45, "<li><b>網購截圖也可以</b>：把蝦皮的商品頁截圖選進來，會自動找出價格、容量和商品名稱，你確認後按「完成」就好。價格寫「券後價」的，是用了折價券之後的價格；一頁有很多款時，記得確認是你要的那一款。其他購物網站也能試，讀錯可以自己改。</li>\n" + _a45)
rep45("script", "OC.bak=null;closeOcr();draw();calc();", "OC.bak=null;closeOcr();draw();calc();setTimeout(()=>{const n=$('vcmp').querySelector('.nx');if(n)n.scrollIntoView({behavior:'smooth',block:n.querySelector('button')?'center':'start'})},80);")
CSS += "#vcmp .nx{scroll-margin-top:76px}\n"
