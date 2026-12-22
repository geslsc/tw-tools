# -*- coding: utf-8 -*-
# v18：比價計算器簡化——一個拍照鈕同時讀價格和容量、每個商品只露價格與數量（其他收進「更多」）、清空商品與刪照片、類型與每天用量收合
import re as _re
CSS += r"""
.item .pq{display:grid;grid-template-columns:1fr 1fr;gap:8px}
@media(max-width:560px){.item .pq{grid-template-columns:1fr}}
.item .hd .clr{font-size:13px;min-height:34px;padding:4px 8px;white-space:nowrap;flex:none}
.camrow .cam1{border-style:solid;background:var(--th-soft,#fff3df);color:var(--th,#e67700);border-color:var(--th,#e67700);font-size:15px;padding:10px 14px;min-height:44px}
.camrow .more{background:none;border:0;color:var(--muted);font-size:14px;font-weight:600;padding:8px 6px;min-height:40px;text-decoration:underline}
.tbox{position:relative;display:inline-block}
.tbox .thumb{display:block}
.tbox button{position:absolute;top:-8px;right:-8px;width:24px;height:24px;min-height:0;padding:0;border-radius:50%;background:#333;color:#fff;border:2px solid #fff;font-size:13px;line-height:1;display:grid;place-items:center}
.morep{margin-top:10px;padding:10px;border-radius:12px;background:#fafaf7;border:1px dashed var(--line)}
.morep .promo{margin-top:8px}
.scd,.dd{margin:0 0 12px;border:1px solid var(--line);border-radius:12px;padding:0 12px;background:#fff}
.scd summary,.dd summary{cursor:pointer;padding:10px 0;font-weight:700;font-size:15px;color:var(--th,#0f7a5a)}
.dd[open]{padding-bottom:10px}
.ocg{margin-top:10px}
.ocg>b{display:block;font-size:14px;margin-bottom:4px}
.ocg .ocrcand{margin-top:0}
.ocrcand button.on{background:var(--th,#0f7a5a);color:#fff}
.ocrcand button.on small{color:#fff}
.ocdone{margin-top:12px;width:100%}
"""
U = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b, 1)

b = U["body"]
b = rep(b, '<div class="step"><b>1</b>要比什麼？</div><p class="sub" style="margin:-4px 0 10px">選一個生活情境快速開始，也可以略過直接填</p>\n<div class="scenes" id="scenes"></div>\n<div class="tip" id="tip" style="display:none"></div>\n<div class="step"><b>2</b>填上商品</div><p class="sub" style="margin:-4px 0 10px">可以用 📷 拍包裝讀容量、拍標價讀價格；在國外買的，價格旁邊選幣別，會自動換算成台幣。比過的商品會記在「我的比價紀錄」，之後打名稱或拍照就找得到。</p>',
 '<div class="step"><b>1</b>填上要比的商品</div><p class="sub" style="margin:-4px 0 10px">按「📷 拍照」，或直接打價格和數量就好。</p>\n<details class="scd" id="scd"><summary>🧭 不知道單位怎麼選？點商品類型（可略過）</summary><div class="scenes" id="scenes"></div></details>\n<div class="tip" id="tip" style="display:none"></div>')
m = _re.search(r'<div class="step"><b>3</b>每天用多少？</div><p class="sub" style="margin:-4px 0 10px">選填，填了會算出每天、每個月要花多少</p>\n(<div class="row">.*?</small></div></div>)', b, _re.S)
assert m
b = b.replace(m.group(0), '<details class="dd" id="dd"><summary>📅 想知道每天、每個月花多少？（選填）</summary>' + m.group(1) + '</details>', 1)
b = rep(b, '<div class="ocrbtns">', '<div class="ocrbtns" id="ocrbtns">')
b = rep(b, '<button type="button" class="plain" id="clritems">清空</button>', '<button type="button" class="plain" id="clritems">全部清空</button>')
U["body"] = b

sc = U["script"]
# ---- 新的商品卡片
m = _re.search(r"function drawItems\(\)\{.*?\$\('additem'\)\.style\.display=S\.items\.length>=8\?'none':''\}", sc, _re.S)
assert m
sc = sc.replace(m.group(0), r"""function drawItems(){const s=scene();$('items').innerHTML=S.items.map((x,i)=>{const more=x.open||x.k!=='none'||!!x.st;return `<div class="item" data-i="${i}"><div class="hd"><b>${L[i]}</b><input data-k="n" value="${esc(x.n)}" placeholder="${s&&s.ex[i]?'例如 '+s.ex[i]:'商品名稱'}（選填）" maxlength="20" aria-label="商品 ${L[i]} 名稱"><button type="button" class="plain clr" data-clr="${i}" aria-label="清空商品 ${L[i]}">清空</button>${S.items.length>2?`<button type="button" class="plain clr" data-del="${i}" aria-label="移除商品 ${L[i]}">移除</button>`:''}</div>
<div class="pq"><div><label>價格</label><div class="qty"><input data-k="p" inputmode="decimal" value="${esc(x.p)}" placeholder="例如 199" style="min-width:64px;flex:1"><select data-k="c" aria-label="幣別" style="width:auto;flex:0 1 auto;max-width:50%;padding-left:8px;padding-right:22px">${curList().map(c=>`<option value="${c[0]}"${x.c===c[0]?' selected':''}>${esc(CS[c[0]]||c[1])}</option>`).join('')}<option value="__more">＋ 其他幣別…</option></select></div>${x.c!=='TWD'?`<label class="ck"><input type="checkbox" data-k="f"${x.f?' checked':''}>海外刷卡（+1.5% 手續費）</label>`:''}</div>
<div><label>數量</label><div class="qty"><input data-k="q" inputmode="decimal" value="${esc(x.q)}" placeholder="例如 500" style="min-width:0"><select data-k="u" aria-label="單位" style="width:auto;flex:none">${UNITS.map(u=>`<option value="${u[0]}"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}</select></div></div></div>
<div class="camrow"><button type="button" class="cam1" data-cam="both" data-ci="${i}">📷 拍照</button>${x.img?`<span class="tbox"><img class="thumb" src="${x.img}" alt="商品 ${L[i]} 的照片"><button type="button" data-rmimg="${i}" aria-label="刪除商品 ${L[i]} 的照片">✕</button></span>`:''}${more?'':`<button type="button" class="more" data-more="${i}">＋ 促銷、在哪買</button>`}</div>
${more?`<div class="morep"><input data-k="st" list="stlist" value="${esc(x.st||'')}" placeholder="🏪 在哪買（選填），例如 全聯、日本 松本清" maxlength="20" aria-label="商品 ${L[i]} 在哪買">
<div class="promo"><div><label>有促銷嗎？</label><select data-k="k">${Object.entries({none:'沒有促銷',second:'第二件打折',bxgy:'買幾送幾',off:'全部打折'}).map(([k,v])=>`<option value="${k}"${x.k===k?' selected':''}>${v}</option>`).join('')}</select></div>
<div><label>${VL[x.k]}</label><input data-k="v" inputmode="decimal" value="${esc(x.v)}" placeholder="${VP[x.k]}"${x.k==='none'?' disabled':''}></div></div></div>`:''}<div class="sugbox" data-sb="${i}"></div></div>`}).join('');
 $('additem').style.display=S.items.length>=8?'none':''}""", 1)
# 每天用量有填就展開
sc = rep(sc, "function drawDaily(){const s=scene(),du=dailyUnit();", "function drawDaily(){const s=scene(),du=dailyUnit();if(S.daily)$('dd').open=true;")
# 類型選了就展開並顯示
sc = rep(sc, "function drawScenes(){", "function drawScenes(){if(S.sc&&$('scd'))$('scd').open=true;{const z=SC.find(x=>x.id===S.sc);if(z&&z.d!==undefined&&$('dd'))$('dd').open=true}")
# ---- 拍照：一張照片同時讀價格與容量
sc = rep(sc, "function openOcr(){const pk=OC.mode==='pkg';$('ocrt').textContent=pk?'📷 拍包裝：讀容量':'📷 拍標價：讀價格';",
 "function openOcr(){const pk=OC.mode==='pkg';OC.pick={};$('ocrt').textContent=OC.mode==='both'?'📷 拍照：讀價格和容量':pk?'📷 拍包裝：讀容量':'📷 拍標價：讀價格';")
sc = rep(sc, "$('ocrh').textContent=pk?", "$('ocrh').textContent=OC.mode==='both'?'價格標籤、包裝都可以拍，也可以把兩個拍在同一張。按「辨識整張」就會一起找；讀錯的話，用手指框出數字再辨識一次會準很多。':pk?")
sc = rep(sc, "$('ocrcur').style.display=pk?'none':'';", "$('ocrcur').style.display=pk?'none':'';$('ocrbtns').style.display='';")
sc = rep(sc, "const cs=OC.mode==='pkg'?parsePkg(L2):parseTag(L2);OC.cands=cs;",
 "const cs=OC.mode==='pkg'?[]:parseTag(L2).filter(c=>OC.mode!=='both'||c.v>=10||c.cur);OC.cands=cs;OC.pc=OC.mode==='tag'?[]:parsePkg(L2).filter(c=>OC.mode==='pkg'||!/單位自己選/.test(c.lab));")
sc = rep(sc, "  if(OC.mode==='tag'){const all=L2.map(l=>l.t).join(' ');const sy=", "  if(OC.mode!=='pkg'){const all=L2.map(l=>l.t).join(' ');const sy=")
sc = rep(sc, "  if(OC.mode==='pkg'){S.items[OC.i].ocr=kwOf(L2);", "  if(OC.mode!=='tag'){S.items[OC.i].ocr=kwOf(L2);")
m = _re.search(r"  if\(!cs\.length\)\{omsg\(useSel\?.*?\n  if\(OC\.mode==='pkg'&&OC\.ng&&!S\.items\[OC\.i\]\.n\)\$\('ocrcand'\)\.insertAdjacentHTML\('beforeend',`[^`]*`\)\}", sc, _re.S)
assert m
sc = sc.replace(m.group(0), r"""  const pc=OC.pc,chip=(c,j,k)=>`<button type="button" data-${k}="${j}">${esc(c.lab)}${c.hint?`<small>${esc(c.hint)}</small>`:''}</button>`;
  if(!cs.length&&!pc.length){omsg(useSel?'沒有讀到數字。試試看框大一點、拍近一點、避開反光，或關掉後直接手動輸入。':'沒有讀到數字。用手指框出數字的位置再辨識一次，通常會準很多。')}
  else{omsg(OC.mode==='both'?'點一下正確的價格和容量就會填進去（排前面的可能性最高）：':OC.mode==='pkg'?'點一下正確的容量就會填進去（排第一個的可能性最高）：':'點一下正確的價格就會填進去（字最大的排前面）：');
   let h='';if(OC.mode!=='pkg')h+=`<div class="ocg"><b>💰 價格</b><div class="ocrcand">${cs.length?cs.map((c,j)=>chip(c,j,'oc')).join(''):'<span class="sub">沒讀到價格，可以框出價格再辨識，或自己輸入</span>'}</div></div>`;
   if(OC.mode!=='tag')h+=`<div class="ocg"><b>📦 容量</b><div class="ocrcand">${pc.length?pc.map((c,j)=>chip(c,j,'op')).join(''):'<span class="sub">沒讀到容量，可以框出容量再辨識，或自己輸入</span>'}</div></div>`;
   if(OC.ng&&!S.items[OC.i].n)h+=`<div class="ocg"><b>📝 商品名稱</b><div class="ocrcand"><button type="button" data-on="1" style="border-style:dashed">用「${esc(OC.ng)}」</button></div></div>`;
   h+='<button type="button" class="ocdone" data-ocdone="1">完成</button>';$('ocrcand').innerHTML=h}}""", 1)
# 套用：不立刻關掉，價格和容量都選了才自動關
m = _re.search(r"\$\('ocrcand'\)\.addEventListener\('click',e=>\{const bn=e\.target\.closest\('\[data-on\]'\).*?msg\('已填入「'\+\(OC\.mode==='pkg'\?'數量':'價格'\)\+'」，請確認數字對不對。'\)\}\);", sc, _re.S)
assert m
sc = sc.replace(m.group(0), r"""function finishOcr(){const x=S.items[OC.i],p=OC.pick||{};closeOcr();draw();calc();if(x.c!=='TWD')loadFx();
 const f=[p.p?'價格':'',p.q?'數量':'',p.n?'名稱':''].filter(Boolean);if(f.length)msg('已填入'+f.join('、')+'，請看一下數字對不對。')}
$('ocrcand').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;const x=S.items[OC.i];OC.pick=OC.pick||{};
 if(t.dataset.ocdone){finishOcr();return}
 if(t.dataset.on){x.n=OC.ng;OC.pick.n=1;t.classList.add('on');t.textContent='✓ '+t.textContent;save();return}
 if(t.dataset.oc!==undefined){const c=OC.cands[+t.dataset.oc];x.p=String(c.v);x.c=$('ocrcs').value||c.cur||x.c;if(!CUR.some(b=>b[0]===x.c)&&!S.xc.includes(x.c))S.xc.push(x.c);OC.pick.p=1}
 else if(t.dataset.op!==undefined){const c=OC.pc[+t.dataset.op];x.q=String(c.q);x.u=c.u;OC.pick.q=1}else return;
 t.parentElement.querySelectorAll('button').forEach(b=>b.classList.remove('on'));t.classList.add('on');save();
 if(OC.mode!=='both'||(OC.pick.p||!OC.cands.length)&&(OC.pick.q||!OC.pc.length))setTimeout(finishOcr,250)});""", 1)
sc = rep(sc, "async function needLangs(w){const c=OC.mode==='tag'?", "async function needLangs(w){const c=OC.mode!=='pkg'?")
# ---- 清空、刪照片、展開更多
sc = rep(sc, "$('items').addEventListener('click',e=>{const b=e.target.closest('[data-cam]');if(!b)return;",
 r"""$('items').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;
 if(t.dataset.rmimg!==undefined){const x=S.items[+t.dataset.rmimg];x.img='';x.ocr='';save();drawItems();return}
 if(t.dataset.more!==undefined){S.items[+t.dataset.more].open=true;drawItems();const st=$('items').querySelector(`.item[data-i="${t.dataset.more}"] [data-k="st"]`);if(st)st.focus();return}
 if(t.dataset.clr!==undefined){const i=+t.dataset.clr,o=S.items[i],nb=blank(o.u);nb.c=o.c;S.items[i]=nb;draw();calc();return}});
$('items').addEventListener('click',e=>{const b=e.target.closest('[data-cam]');if(!b)return;""")
sc = rep(sc, "return good/t.length>=.85&&", "if(/[$¥₩€£]|原價|原价|特價|特价|定價|售價|價格|税込|税抜|NT|元|円/.test(t))return false;return good/t.length>=.85&&")
sc = rep(sc, "  const pc=OC.pc,chip=", "  if(OC.mode!=='pkg'&&!cs.length&&(OC.mode==='tag'||!OC.pc.length)&&!OC.retry&&!LANGS.startsWith('jpn')){OC.retry=1;OC.force='jpn';omsg('第一次沒讀到價格，換成日文辨識再試一次…');setTimeout(()=>runOcr(useSel),0);return}\n  const pc=OC.pc,chip=")
sc = rep(sc, "async function needLangs(w){const c=OC.mode!=='pkg'?($('ocrcs').value||defCur()):(S.items[OC.i].c!=='TWD'?S.items[OC.i].c:defCur());", "async function needLangs(w){const c=OC.force==='jpn'?'JPY':OC.mode!=='pkg'?($('ocrcs').value||defCur()):(S.items[OC.i].c!=='TWD'?S.items[OC.i].c:defCur());")
sc = rep(sc, "OC.retry=0;", "OC.retry=0;OC.force='';")
sc = rep(sc, "setTimeout(()=>{ca=false;this.textContent='清空'},3000);return}ca=false;this.textContent='清空';", "setTimeout(()=>{ca=false;this.textContent='全部清空'},3000);return}ca=false;this.textContent='全部清空';")
U["script"] = sc
U["article"] = U["article"].replace("<li><b>📷 拍包裝</b>：讀包裝上的「500ml」「60 粒」「30 片」，連「200ml × 3 入」這種組合包也會自動乘好。</li>\n<li><b>📷 拍標價</b>：讀架上標籤的價格，有原價和特價時讓你自己點選；看到「¥」「₩」會自動切換幣別。</li>",
 "<li><b>📷 拍照</b>：拍價格標籤或包裝都可以，價格和容量會一起找出來，點一下正確的就填好了。「200ml × 3 入」這種組合包也會自動乘好；有原價和特價時讓你自己點選；看到「¥」「₩」會自動切換幣別。</li>\n<li><b>拍錯了</b>：照片右上角按「✕」刪掉照片，商品旁的「清空」可以整個重填。</li>", 1)
