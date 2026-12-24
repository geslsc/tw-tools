# v45：比價新手引導：開頭一句話＋小範例＋三個入口；看範例；一次只提示下一步
S45 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep45(k, a, b, n=1):
    assert S45[k].count(a) == n, (k, S45[k].count(a), a[:80])
    S45[k] = S45[k].replace(a, b)
_k45 = [k for k, v in S45.items() if isinstance(v, str) and v.startswith("市場、超市、藥妝店、網購，或日本")]
assert len(_k45) >= 1, list(S45)
LEAD45 = "大包裝一定比較划算嗎？填上價格、重量或容量，馬上從便宜排到貴，最多 8 個一起比。"
CSS += """#eg{margin:0 0 16px;padding:12px;border-radius:12px;background:#f3f4f2;color:#4a544f;font-size:15px;line-height:1.55}#eg[hidden]{display:none}#vcmp.nw1>.step+p{display:none}#eg .t{display:block;margin-bottom:8px;font-weight:700;color:#1f2d27}#eg .t i{font-style:normal;font-size:13px;margin-right:6px;padding:2px 8px;border-radius:6px;background:#5f6b66;color:#fff}#eg .r{display:grid;grid-template-columns:auto 1fr auto;gap:2px 10px}#eg .r b{color:#0f7a55}#eg .a{display:block;margin-top:8px;padding-top:8px;border-top:1px dashed #c9cfcb;font-weight:700;color:#0b5e41}
.nx{display:flex;align-items:center;gap:8px;margin:-2px 0 10px;padding:9px 12px;border-radius:10px;background:#fff3e0;color:#7a3d00;font-size:15px;font-weight:700;line-height:1.45}.nx button{margin-left:auto;flex:none;min-height:40px;padding:6px 12px;border:0;border-radius:10px;background:#0f7a55;color:#fff;font-size:15px;font-weight:700}"""
for k in _k45: S45[k] = LEAD45
rep45("body", '<div id="vcmp"><div class="step"><b>1</b>填上要比的商品</div>', '''<div id="vcmp"><div id="eg" hidden><span class="t"><i>舉例</i>洗衣精，買哪一種最便宜？</span><span class="r"><span>大罐</span><span>2,000 毫升</span><span>199 元</span><span>補充包</span><span>1,500 毫升</span><span>129 元</span><span>家庭號</span><span>4,000 毫升</span><span>380 元</span></span><span class="a">🏆 補充包最便宜，家庭號第二，大罐最貴</span></div>
<div class="step"><b>1</b>換你比比看</div>''')
rep45("script", "calc1();mark();$('shc').hidden=!CMP}", "calc1();mark();$('shc').hidden=!CMP;guide()}")
S45["script"] += r"""
window._gok=1;
// ---------- 新手引導
var QE={jin:'1',kg:'1',l:'2',g:'500',ml:'500',sheet:'100',ball:'60',piece:'30'};function ugrp(x){return UM[x.u][2]}function pkv(x){return pkOf(x)>1||x.md||['tissue','snack'].includes(S.sc)}
var qLab=x=>{const g=ugrp(x),b=$('items').querySelector(`.item[data-i="${S.items.indexOf(x)}"]`),k=pkv(x)||!!b&&!b.classList.contains('fold'),a=k?'一入':'';return dq(x)?`有幾${UM[x.u][1]}？`:(g==='m'?a+(k?'多重':'有多重'):g==='v'?a+(k?'容量多少':'容量多少'):`${a}有幾${UM[x.u][1]}`)+(k?'？有幾入？':'？')};
function nwOn(){return !BK.g||!!window._gs}function blankAll(){return !S.items.some(x=>x.n||x.p||x.img||String(x.q||'').trim())}
function relab(){const nw=nwOn();S.items.forEach((x,i)=>{const b=$('items').querySelector(`.item[data-i="${i}"]`);if(!b)return;const l=b.querySelector('[data-ql]'),q=b.querySelector('[data-k="q"]'),h=(P,t)=>nw?(P?'<em class="rq ok">✓</em>':`<em class="rq">${t}</em>`):'';
 const pl=b.querySelector('[data-pl]'),H1=h(x.k==='any'||parseFloat(x.p)>0,'要填'),H2=qLab(x)+(dq(x)&&!String(x.q||'').trim()?(nw?'<em class="rq ok">1 '+UM[x.u][1]+'就不用填</em>':''):h(qv(x)>0,'要填'));
 if(pl._h!==H1){pl._h=H1;pl.innerHTML=(b.classList.contains('fold')?'多少錢？':'一份的價格')+H1}if(l._h!==H2){l._h=H2;l.innerHTML=(/容量/.test(H2)?'':'📏 ')+H2}
 if(!dq(x)){const e='例如 '+(QE[x.u]||'6');if(q.placeholder!==e)q.placeholder=e}})}
function guide(){if(!window._gok)return;const old=$('vcmp').querySelector('.nx');let i=-1,t='',b=0,wh=0;const nw=nwOn(),p0=nw&&!S.sc&&!window._oth&&!window._sk&&blankAll(),V=$('vcmp').classList;relab();
 $('eg').hidden=!nw;V.toggle('nw1',nw);V.toggle('pk0',p0);V.toggle('nosc',!S.sc);V.toggle('nocmp',!CMP);
 if(nw&&!p0){const it=S.items.slice(0,2),P=x=>x.k==='any'||parseFloat(x.p)>0,Q=x=>qv(x)>0;i=it.findIndex(x=>!P(x)||!Q(x));
  if(i>=0){const x=it[i],one=dq(x);t=!P(x)&&!Q(x)?(i?'👉 再填下一個，一樣填「要填」的就好':'👉 只要填有寫「要填」的格子'):!P(x)?(one?(i?'👉 再填下一個的價錢':'👉 只要填價錢就好'):'👉 還差一格：多少錢？'):'👉 還差一格：'+qLab(x).split('？')[0]+'？看包裝'}
  else if(CMP){i=1;t='✅ 比好了！還能再加商品';b=1;if(!BK.g){BK.g=1;window._gs=1;bks()}}else i=-1}
 const box=wh?document.querySelector('.wh'):i>=0&&t?$('items').querySelector(`.item[data-i="${i}"]`):null;if(old&&box&&old.parentElement===box&&old.dataset.t===t)return;if(old)old.remove();if(!box)return;
 const d=document.createElement('div');d.className='nx';d.dataset.t=t;d.setAttribute('role','status');d.innerHTML=`<span>${t}</span>`+(b?'<button type="button" data-see="1">看誰便宜 ↓</button>':'');if(b)box.appendChild(d);else box.prepend(d)}
const seeOut=()=>$('out').scrollIntoView({behavior:'smooth',block:'center'});
$('scenes').addEventListener('click',e=>{const b=e.target.closest('[data-s]');if(!b||!nwOn()||!S.sc)return;const it=$('items').querySelector('.item');if(it)setTimeout(()=>scrollTo({top:it.getBoundingClientRect().top+scrollY-70,behavior:'smooth'}),60)});
$('items').addEventListener('click',e=>{if(e.target.closest('[data-see]'))seeOut()});
$('scenes').addEventListener('click',e=>{if(!e.target.closest('[data-oth]'))return;window._oth=1;drawScenes();guide()});
$('items').addEventListener('click',e=>{const b=e.target.closest('[data-md]');if(!b)return;S.items[+b.dataset.md].md=1;save();draw();calc();const n=$('items').querySelector(`.item[data-i="${b.dataset.md}"] .dl button`);if(n)n.focus({preventScroll:true})});
if(H.length&&!BK.g){BK.g=1;bks()}draw();calc();
"""

_a45 = "<li><b>用手指框出數字最準</b>"
rep45("article", _a45, "<li><b>網購截圖也可以</b>：把蝦皮的商品頁截圖選進來，會自動找出價格、容量和商品名稱，你確認後按「完成」就好。價格寫「券後價」的，是用了折價券之後的價格；一頁有很多款時，記得確認是你要的那一款。其他購物網站也能試，讀錯可以自己改。</li>\n" + _a45)
rep45("script", "OC.bak=null;closeOcr();draw();calc();", "OC.bak=null;closeOcr();draw();calc();setTimeout(()=>{const n=$('vcmp').querySelector('.nx');if(n)n.scrollIntoView({behavior:'smooth',block:n.querySelector('button')?'center':'start'})},80);")
CSS += "#vcmp .nx{scroll-margin-top:76px}\n"

# 只露出要填的格子，其他收在一顆按鈕裡
rep45("body", '要比什麼？（單位會自動選好）', '要比什麼？點一個')
rep45("body", '用什麼來比？', '包裝上寫的是哪一種？')
rep45("script", "more=x.open||!!x.st||!!x.until;return `<div class=\"item\"", "fd=!(x.md||x.open||x.until||x.sh||x.sp||x.url||x.k!=='none'||pkOf(x)>1),more=!fd&&(x.open||!!x.st||!!x.until);return `<div class=\"item${fd?' fold':''}${pkv(x)?' pkv':''}${dq(x)&&!String(x.q||'').trim()?' dq1':''}\"")
rep45("script", "${s&&s.ex[i]?'例如 '+s.ex[i]:'商品名稱'}（選填）\" maxlength=\"40\"", "名稱（可以不寫）\" maxlength=\"40\"")
rep45("script", "<div><label>一份的價格</label><div class=\"qty\"><input data-k=\"p\"", "<div><label data-pl>一份的價格</label><div class=\"qty\"><input data-k=\"p\"")
rep45("script", "<div><label>一入多少？有幾入？</label><div class=\"qp\"><input data-k=\"q\" inputmode=\"decimal\" value=", "<div><label data-ql>一入多少？有幾入？</label><div class=\"qp\"><input data-k=\"q\" inputmode=\"decimal\" value=")
rep45("script", '在哪看到、特價到哪天</button>`}</div>\n', '在哪看到、特價到哪天</button>`}</div>${fd?`<button type="button" class="mdb" data-md="${i}">${x.st?`🏪 ${esc(x.st)}<small>＋ 有打折、買一送一、一組好幾包</small>`:`＋ 有打折、買一送一、一組好幾包<small>也能記在哪看到。都沒有就跳過</small>`}</button>`:\'\'}\n')
rep45("script", ":ex?'':'<button type=\"button\" class=\"mo\" data-more-sc=\"1\">更多 ▾</button>');", ":ex?'':'<button type=\"button\" class=\"mo\" data-more-sc=\"1\">更多 ▾</button>')+(!S.sc&&window._gok&&nwOn()&&!window._oth?'<button type=\"button\" class=\"mo\" data-oth=\"1\">🤷 都不是</button>':'');")
CSS += """.item.fold .dl,.item.fold .camrow .more,.item.fold:not(.pkv) .qp i,.item.fold:not(.pkv) .qp [data-k="pk"]{display:none!important}.item.fold.dq1 .pq>div:nth-child(2){display:none}.mdb{display:block;width:100%;min-height:44px;margin-top:10px;padding:9px 12px;border:1px dashed #b9c1bc;border-radius:12px;background:transparent;color:#46524c;font-size:15px;text-align:left}.mdb small{display:block;margin-top:2px;font-size:13px;font-weight:400;line-height:1.5;color:#6b756f}.rq{font-style:normal;font-size:13px;font-weight:700;margin-left:6px;padding:1px 7px;border-radius:6px;background:#c2410c;color:#fff}.rq.ok{background:#e3f4ec;color:#0b5e41}
#vcmp.nw1 #tip,#vcmp.nw1:not(.nosc) .wh .u,#vcmp.nw1:not(.nosc) #ugs,#vcmp.nw1.nocmp #dd,#vcmp.pk0 #additem,#vcmp.pk0 .wh .u,#vcmp.pk0 #ugs,#vcmp.pk0 #items,#vcmp.pk0 #clritems,#vcmp.pk0 #tzb,#vcmp.pk0 #out,#vcmp.pk0 #umsg{display:none!important}
"""

# 文字：不誇大拍照、不只比兩個
S45["title"] = "比價計算機｜買菜、保養品、日本藥妝哪裡買划算，算單價、記最低價、外幣自動換算台幣"
rep45("body", "比兩個以上的商品", "看哪一個最便宜")
rep45("body", "＋ 再加一個商品</button>", "＋ 再加一個（最多 8 個）</button>")
rep45("body", "至少填兩個商品的價格和數量。", "填好第 2 個商品，就會開始比。")
rep45("script", "至少填兩個商品的價格和數量。", "填好第 2 個商品，就會開始比。")
rep45("body", "按「📷 拍照」，或照著標價打。多包裝記得填「幾入」。", "填價格、重量或容量就能比。有打折、買一送一，按「＋」再填。")
rep45("script", '📷 拍照</button>${x.img', '📷 拍照代替打字<small>可能讀錯，要再看一下</small></button>${x.img')
_i = S45["article"].index("<h2>拍照就能填"); _j = S45["article"].index("<h2>逛街先記下來")
_ph = S45["article"][_i:_j]
S45["article"] = S45["article"][:_i] + S45["article"][_j:]
def _p(a, b):
    global _ph
    assert _ph.count(a) == 1, a
    _ph = _ph.replace(a, b)
_p("拍照就能填：拍包裝讀容量、拍標價讀價格", "懶得打字，可以試試拍照")
_p("拍價格標籤或包裝都可以，價格和容量會一起找出來，點一下正確的就填好了。", "拍價格標籤或包裝，會試著找出價格和容量，你再點正確的。字太小、反光、手寫的常常讀不到，直接打比較快。")
_p("會自動找出價格、容量和商品名稱，你確認後按「完成」就好。", "會試著找出價格、容量和商品名稱，看過沒錯再按「完成」。")
rep45("article", "<h2>國外買比較便宜嗎", _ph + "<h2>國外買比較便宜嗎")
CSS += """.cam1 small{display:block;margin-top:2px;font-size:13px;font-weight:400}#vcmp .item .cam1{background:transparent;color:#46524c;border:1px solid #c9cfcb}
"""

S45["script"] = S45["script"].replace("單價最低", "最划算")
