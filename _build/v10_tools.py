# -*- coding: utf-8 -*-
# v10：比價計算器加入「幣別換算（自動匯率、刷卡手續費）」與「拍包裝／拍標價」手機端文字辨識
CSS += r"""
.camrow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:10px}
.camrow button{background:#fff;color:var(--accent-2);border:1.5px dashed var(--accent);border-radius:10px;padding:8px 10px;font-size:13px;font-weight:600;min-height:40px}
.camrow .thumb{width:44px;height:44px;object-fit:cover;border-radius:8px;border:1px solid var(--line)}
@media(max-width:560px){.item .promo>div:nth-child(1),.item .promo>div:nth-child(2){grid-column:1/-1}}
.ck{display:flex;align-items:center;gap:6px;font-size:14px;margin-top:6px;cursor:pointer}
.ck input{width:18px;height:18px;margin:0}
.fxnote{font-size:13px;color:var(--muted);margin-top:4px}
.fxbox{background:var(--accent-soft);border-radius:12px;padding:12px 14px;margin:0 0 14px;font-size:14px}
.fxbox .fxr{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:6px 0}
.fxbox input{width:110px;font-size:16px;padding:6px 8px}
.ocrm{position:fixed;inset:0;background:rgba(20,30,25,.6);z-index:50;display:flex;align-items:flex-end;justify-content:center}
.ocrm[hidden]{display:none}
.ocrbox{background:#fff;width:100%;max-width:640px;max-height:94vh;overflow:auto;border-radius:18px 18px 0 0;padding:14px 16px 20px;box-sizing:border-box}
@media(min-width:700px){.ocrm{align-items:center}.ocrbox{border-radius:18px}}
.ocrhd{display:flex;justify-content:space-between;align-items:center}
.ocrc{margin:8px 0;text-align:center}
.ocrc canvas{max-width:100%;max-height:52vh;touch-action:none;border-radius:10px;background:#eee}
.ocrbtns{display:flex;gap:8px;flex-wrap:wrap}
.ocrcand{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.ocrcand button{background:#fff;color:var(--ink);border:1.5px solid var(--accent);border-radius:12px;padding:8px 12px;font-size:15px;font-weight:700;min-height:44px}
.ocrcand button small{display:block;font-weight:400;color:var(--muted);font-size:12px}
#ocrraw{white-space:pre-wrap;font-size:12px;background:#f6f6f4;padding:8px;border-radius:8px;max-height:140px;overflow:auto}
"""
T = {t["slug"]: t for t in TOOLS}
U = T["unit-price"]
U["title"] = "比價計算機｜買菜、保養品、日本藥妝哪裡買划算，拍照讀價格、外幣自動換算台幣"
U["desc"] = "市場、超市、藥妝店、網購，或日本、韓國買的價格放在一起比：拍包裝讀容量、拍標價讀價格，外幣自動換算台幣（可加海外刷卡手續費）。連第二件 6 折、買二送一都算進去，還能算出每天、每個月花多少。"
U["short"] = "買菜、保養品、國外買，哪個划算"

def rep(s, a, b):
    assert a in s, a[:60]
    return s.replace(a, b, 1)

body = U["body"]
body = rep(body, '<div class="step"><b>2</b>填上商品</div>',
 '<div class="step"><b>2</b>填上商品</div><p class="sub" style="margin:-4px 0 10px">可以用 📷 拍包裝讀容量、拍標價讀價格；在國外買的，價格旁邊選幣別，會自動換算成台幣。</p>')
body = rep(body, '<div class="step"><b>3</b>每天用多少？</div>', '<div class="fxbox" id="fxbox" style="display:none"></div>\n<div class="step"><b>3</b>每天用多少？</div>')
body = rep(body, '<div class="result" id="out"><span class="sub">至少填兩個商品的價格和數量。</span></div>\n</div>',
 r'''<div class="result" id="out"><span class="sub">至少填兩個商品的價格和數量。</span></div>
<input type="file" id="ocrf" accept="image/*" hidden>
<div class="ocrm" id="ocr" hidden><div class="ocrbox" role="dialog" aria-modal="true" aria-labelledby="ocrt">
<div class="ocrhd"><b id="ocrt">拍包裝</b><button type="button" class="plain" id="ocrx">關閉</button></div>
<p class="sub" id="ocrh"></p>
<div class="ocrc"><canvas id="ocrcv" aria-label="照片，可以用手指框選"></canvas></div>
<div class="ocrbtns"><button type="button" id="ocrgo">辨識框起來的地方</button><button type="button" class="ghost" id="ocrall">辨識整張</button><button type="button" class="plain" id="ocrre">換一張照片</button></div>
<div class="fxr" id="ocrcur" style="margin-top:10px"><label for="ocrcs" style="margin:0">這個價格是</label><select id="ocrcs" style="width:auto"></select></div>
<p class="msg" id="ocrmsg" role="status"></p><div class="ocrcand" id="ocrcand"></div>
<details class="sub" style="margin-top:10px"><summary>看辨識到的文字</summary><pre id="ocrraw"></pre></details>
<p class="sub">照片只在你的手機或電腦上辨識，不會上傳。</p>
</div></div>
</div>''')
U["body"] = body

sc = U["script"]
sc = rep(sc, "const blank=u=>({n:'',p:'',q:'',u:u||'g',k:'none',v:''});",
 r"""const CUR=[['TWD','新台幣','',0],['JPY','日圓','¥',0],['KRW','韓元','₩',0],['USD','美元','US$',2],['CNY','人民幣','RMB ',2],['HKD','港幣','HK$',1],['THB','泰銖','฿',0],['SGD','新加坡幣','S$',2],['MYR','馬幣','RM',2],['VND','越南盾','₫',0],['EUR','歐元','€',2],['GBP','英鎊','£',2],['AUD','澳幣','A$',2]];
const CS={TWD:'元',JPY:'日圓',KRW:'韓元',USD:'美元',CNY:'人民幣',HKD:'港幣',THB:'泰銖',SGD:'新幣',MYR:'馬幣',VND:'越盾',EUR:'歐元',GBP:'英鎊',AUD:'澳幣'};
const CM=Object.fromEntries(CUR.map(c=>[c[0],c]));
const blank=u=>({n:'',p:'',q:'',u:u||'g',k:'none',v:'',c:'TWD',f:false,img:''});""")
sc = rep(sc, "if(!S||!Array.isArray(S.items)||S.items.length<2)S={sc:null,daily:'',items:[blank(),blank()]};",
 "if(!S||!Array.isArray(S.items)||S.items.length<2)S={sc:null,daily:'',items:[blank(),blank()]};\nS.fxm=S.fxm||{};S.items.forEach(x=>{if(!CM[x.c])x.c='TWD'});")
sc = rep(sc, '<div><label>價格（元）</label><input data-k="p" inputmode="decimal" value="${esc(x.p)}" placeholder="例如 199"></div>',
 r'''<div><label>價格</label><div class="qty"><input data-k="p" inputmode="decimal" value="${esc(x.p)}" placeholder="例如 199" style="min-width:64px;flex:1"><select data-k="c" aria-label="幣別" style="width:auto;flex:0 1 auto;max-width:50%;padding-left:8px;padding-right:22px">${CUR.map(c=>`<option value="${c[0]}"${x.c===c[0]?' selected':''}>${CS[c[0]]}</option>`).join('')}</select></div>${x.c!=='TWD'?`<label class="ck"><input type="checkbox" data-k="f"${x.f?' checked':''}>海外刷卡（+1.5% 手續費）</label><div class="fxnote" data-fxn="${i}"></div>`:''}</div>''')
sc = rep(sc, "${x.k==='none'?' disabled':''}></div></div></div>`).join('');",
 "${x.k==='none'?' disabled':''}></div></div><div class=\"camrow\"><button type=\"button\" data-cam=\"pkg\" data-ci=\"${i}\">📷 拍包裝（讀容量）</button><button type=\"button\" data-cam=\"tag\" data-ci=\"${i}\">📷 拍標價（讀價格）</button>${x.img?`<img class=\"thumb\" src=\"${x.img}\" alt=\"商品 ${L[i]} 的照片\">`:''}</div></div>`).join('');")
# 匯率
sc = rep(sc, "function draw(){drawScenes();drawItems();drawDaily()}",
 r"""const FXK='twtools:fx';let FX=null;try{FX=JSON.parse(localStorage.getItem(FXK)||'null')}catch(_){}
let fxLoading=false,fxFail=false;
function usedCur(){return [...new Set(S.items.map(x=>x.c).filter(c=>c&&c!=='TWD'))]}
function autoRate(c){return FX&&FX.r&&FX.r[c]>0?FX.r[c]:null}
function rateOf(c){if(c==='TWD')return 1;const m=parseFloat(S.fxm[c]);if(m>0)return m;return autoRate(c)}
async function loadFx(force){if(fxLoading)return;if(!force&&FX&&Date.now()-FX.t<6*3600e3)return;fxLoading=true;
 const urls=['https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/twd.json','https://latest.currency-api.pages.dev/v1/currencies/twd.json'];
 for(const u of urls){try{const r=await fetch(u,{cache:'no-cache'});if(!r.ok)continue;const d=await r.json();const t=d.twd;if(!t)continue;
  const o={};CUR.forEach(c=>{const v=t[c[0].toLowerCase()];if(v>0)o[c[0]]=1/v});FX={t:Date.now(),date:d.date,r:o};try{localStorage.setItem(FXK,JSON.stringify(FX))}catch(_){}fxFail=false;break}catch(_){}}
 if(!FX)fxFail=true;fxLoading=false;drawFx();calc()}
const r4=v=>v>=1?v.toFixed(3):v>=0.01?v.toFixed(4):v.toFixed(6);
function drawFx(){const us=usedCur(),b=$('fxbox');if(!us.length){b.style.display='none';return}b.style.display='';
 let h='<b>匯率（1 外幣 = 多少台幣）</b>';
 h+=us.map(c=>{const a=autoRate(c),cc=CM[c];return `<div class="fxr"><span>1 ${cc[1]} =</span><input data-fx="${c}" inputmode="decimal" value="${esc(S.fxm[c]||'')}" placeholder="${a?r4(a):'請填匯率'}" aria-label="${cc[1]}匯率"><span>元</span>${S.fxm[c]?`<button type="button" class="plain" data-fxr="${c}">改回自動</button>`:''}</div>`}).join('');
 h+=`<div class="sub">${FX&&FX.date?`自動匯率是 ${FX.date} 的國際中間價。`:fxLoading?'自動匯率載入中…':fxFail?'自動匯率暫時抓不到，請自己填匯率（可以看銀行或換匯 App）。':''}銀行現金和刷卡的實際匯率通常再貴一點，想更準就填你實際的匯率。</div>`;
 if(us.includes('JPY'))h+='<div class="sub">💡 日本標價看清楚：「税込」是含稅價；「税抜」或「本体価格」還要加 10%（食品 8%）。</div>';
 if(us.includes('KRW')||us.includes('USD'))h+='<div class="sub">💡 美國標價通常不含稅，結帳會再加州稅；韓國標價大多已含稅。</div>';
 b.innerHTML=h}
$('fxbox').addEventListener('input',e=>{const c=e.target.dataset.fx;if(!c)return;S.fxm[c]=e.target.value;calc()});
$('fxbox').addEventListener('change',e=>{if(e.target.dataset.fx)drawFx()});
$('fxbox').addEventListener('click',e=>{const c=e.target.dataset.fxr;if(!c)return;delete S.fxm[c];drawFx();calc()});
function draw(){drawScenes();drawItems();drawDaily();drawFx()}""")
# 換算進成本
sc = rep(sc, " return {n:nm,g:u[2],unit:u,base:q*u[3]*cnt,cost,cnt,txt,qtxt:`${+q} ${u[1]}`}}",
 r""" const c=x.c||'TWD',fx=rateOf(c);if(fx===null)return {err:fxLoading||!FX&&!fxFail?'匯率載入中，請稍等一下…':`請在下方填「${CM[c][1]}」的匯率`,soft:true};
 const fee=c!=='TWD'&&x.f?1.015:1,ct=cost*fx*fee,cc=CM[c];
 const ptxt=c==='TWD'?`${fmt(ct)} 元`:`${cc[2]}${fmt(cost,cc[3])}${cc[2]?'':' '+cc[1]} ≈ ${fmt(ct)} 元${fee>1?'（含刷卡費）':''}`;
 return {n:nm,g:u[2],unit:u,base:q*u[3]*cnt,cost:ct,cnt,txt,qtxt:`${+q} ${u[1]}`,ptxt,cur:c}}""")
sc = rep(sc, "<div class=\"sub\">${x.qtxt}・${fmt(x.cost)} 元</div>", "<div class=\"sub\">${x.qtxt}・${x.ptxt}</div>")
sc = rep(sc, "if(r&&r.err){show(`<span class=\"err\">${esc(r.err)}</span>`);return}",
 "if(r&&r.err){show(r.soft?`<span class=\"sub\">${esc(r.err)}</span>`:`<span class=\"err\">${esc(r.err)}</span>`);return}")
sc = rep(sc, " const pr=its.filter(x=>x.cnt>1);",
 r""" const fc=[...new Set(its.map(x=>x.cur).filter(c=>c!=='TWD'))];
 if(fc.length){h+=`<p class="sub">已換算成台幣比較。匯率：${fc.map(c=>`1 ${CM[c][1]} = ${r4(rateOf(c))} 元${S.fxm[c]?'（自訂）':''}`).join('、')}${its.some(x=>x.ptxt.includes('刷卡'))?'；勾選刷卡的已加 1.5% 手續費':''}。</p>`;
  if(its.some(x=>x.cur==='TWD'))h+='<p class="sub">⚠ 國外買還要想到：行李重量、能不能帶回台灣、保存期限，以及回國後壞了能不能退換。</p>'}
 const pr=its.filter(x=>x.cnt>1);""")
# 換幣別時重畫
sc = rep(sc, "$('items').addEventListener('change',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;S.items[+it.dataset.i][k]=e.target.value;",
 "$('items').addEventListener('change',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;S.items[+it.dataset.i][k]=e.target.type==='checkbox'?e.target.checked:e.target.value;if(k==='c'){drawItems();drawFx();if(e.target.value!=='TWD')loadFx()}")
sc = rep(sc, "$('items').addEventListener('input',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k)return;",
 "$('items').addEventListener('input',e=>{const it=e.target.closest('.item'),k=e.target.dataset.k;if(!it||!k||e.target.type==='checkbox')return;")
sc = rep(sc, "draw();calc();\n", "draw();calc();if(usedCur().length)loadFx();\n" + r"""
/* ---------- 拍照辨識（Tesseract.js，在瀏覽器內辨識，照片不上傳） ---------- */
const OC={i:0,mode:'pkg',base:null,sel:null,drag:null};
const TJS='https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js';
let WKP=null,ocrBusy=false;
function loadScript(src){return new Promise((ok,no)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=()=>no(new Error('load'));document.head.appendChild(s)})}
function omsg(t){$('ocrmsg').textContent=t||''}
function getWorker(){if(WKP)return WKP;WKP=(async()=>{if(!window.Tesseract)await loadScript(TJS);
 return Tesseract.createWorker(['eng','chi_tra'],1,{workerPath:'https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/worker.min.js',corePath:'https://cdn.jsdelivr.net/npm/tesseract.js-core@5.1.1',logger:m=>{if(!ocrBusy)return;const p=m.progress?Math.round(m.progress*100)+'%':'';
  omsg(m.status==='recognizing text'?'辨識中… '+p:(localStorage.getItem('twtools:ocrok')?'準備辨識程式… ':'第一次使用要下載辨識程式（約 5 MB），之後會快很多… ')+p)}})})();
 WKP.catch(()=>{WKP=null});return WKP}
const cv=()=>$('ocrcv');
function paint(){const c=cv(),g=c.getContext('2d'),b=OC.base;if(!b)return;c.width=b.width;c.height=b.height;g.drawImage(b,0,0);
 const s=OC.sel;if(s&&s.w>4&&s.h>4){g.fillStyle='rgba(0,0,0,.45)';g.fillRect(0,0,c.width,s.y);g.fillRect(0,s.y+s.h,c.width,c.height-s.y-s.h);g.fillRect(0,s.y,s.x,s.h);g.fillRect(s.x+s.w,s.y,c.width-s.x-s.w,s.h);
  g.strokeStyle='#18a06b';g.lineWidth=Math.max(3,c.width/200);g.strokeRect(s.x,s.y,s.w,s.h)}}
function pt(e){const c=cv(),r=c.getBoundingClientRect();return {x:(e.clientX-r.left)*c.width/r.width,y:(e.clientY-r.top)*c.height/r.height}}
cv().addEventListener('pointerdown',e=>{if(!OC.base)return;cv().setPointerCapture(e.pointerId);OC.drag=pt(e);OC.sel=null;paint()});
cv().addEventListener('pointermove',e=>{if(!OC.drag)return;const p=pt(e),d=OC.drag;OC.sel={x:Math.max(0,Math.min(d.x,p.x)),y:Math.max(0,Math.min(d.y,p.y)),w:Math.abs(p.x-d.x),h:Math.abs(p.y-d.y)};paint()});
const endDrag=()=>{if(!OC.drag)return;OC.drag=null;if(OC.sel&&(OC.sel.w<12||OC.sel.h<8))OC.sel=null;paint();$('ocrgo').disabled=!OC.sel};
cv().addEventListener('pointerup',endDrag);cv().addEventListener('pointercancel',endDrag);
function openOcr(){const pk=OC.mode==='pkg';$('ocrt').textContent=pk?'📷 拍包裝：讀容量':'📷 拍標價：讀價格';
 $('ocrh').textContent=pk?'用手指在照片上框出容量，例如「500ml」「60 粒」「200ml × 3 入」。框得剛好最準，也可以直接辨識整張。':'用手指框出價格數字，框得剛好最準。標籤上有原價和特價的話，等一下可以自己點選。';
 $('ocrcand').innerHTML='';$('ocrraw').textContent='';omsg('');$('ocrcur').style.display=pk?'none':'';$('ocrcs').innerHTML=CUR.map(c=>`<option value="${c[0]}"${S.items[OC.i].c===c[0]?' selected':''}>${c[1]}${c[2]&&c[0]!=='TWD'?'（'+c[2].trim()+'）':''}</option>`).join('');$('ocrgo').disabled=true;$('ocr').hidden=false;document.body.style.overflow='hidden'}
function closeOcr(){$('ocr').hidden=true;document.body.style.overflow='';OC.base=null}
$('ocrx').onclick=closeOcr;$('ocr').addEventListener('click',e=>{if(e.target===$('ocr'))closeOcr()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('ocr').hidden)closeOcr()});
$('ocrre').onclick=()=>{$('ocrf').value='';$('ocrf').click()};
$('items').addEventListener('click',e=>{const b=e.target.closest('[data-cam]');if(!b)return;OC.i=+b.dataset.ci;OC.mode=b.dataset.cam;$('ocrf').value='';$('ocrf').click();getWorker().catch(()=>{})});
$('ocrf').addEventListener('change',async e=>{const f=e.target.files&&e.target.files[0];if(!f)return;
 let im;try{im=await createImageBitmap(f,{imageOrientation:'from-image'})}catch(_){try{im=await new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=URL.createObjectURL(f)})}catch(__){alert('這張照片打不開，請換一張');return}}
 const W=im.width,H=im.height,k=Math.min(1,2000/Math.max(W,H)),c=document.createElement('canvas');c.width=Math.round(W*k);c.height=Math.round(H*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);
 OC.base=c;OC.sel=null;
 const t=document.createElement('canvas'),tk=96/Math.max(c.width,c.height);t.width=Math.round(c.width*tk);t.height=Math.round(c.height*tk);t.getContext('2d').drawImage(c,0,0,t.width,t.height);
 S.items[OC.i].img=t.toDataURL('image/jpeg',.6);save();drawItems();
 openOcr();paint()});
function prep(src,sel){let x=0,y=0,w=src.width,h=src.height;if(sel){x=sel.x;y=sel.y;w=sel.w;h=sel.h}
 const sc=sel?Math.min(4,Math.max(1,140/h)):1,c=document.createElement('canvas');c.width=Math.round(w*sc)+40;c.height=Math.round(h*sc)+40;
 const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.imageSmoothingQuality='high';g.drawImage(src,x,y,w,h,20,20,w*sc,h*sc);
 const d=g.getImageData(0,0,c.width,c.height),a=d.data,hist=new Array(256).fill(0);
 for(let i=0;i<a.length;i+=4){const v=Math.round(a[i]*.299+a[i+1]*.587+a[i+2]*.114);a[i]=v;hist[v]++}
 const n=a.length/4;let lo=0,hi=255,s=0;while(lo<255&&(s+=hist[lo])<n*.02)lo++;s=0;while(hi>0&&(s+=hist[hi])<n*.02)hi--;
 let dark=0;for(let v=0;v<128;v++)dark+=hist[v];const inv=dark>n*.6;const sp=Math.max(1,hi-lo);
 for(let i=0;i<a.length;i+=4){let v=(a[i]-lo)*255/sp;v=v<0?0:v>255?255:v;if(inv)v=255-v;a[i]=a[i+1]=a[i+2]=v}
 g.putImageData(d,0,0);return c}
function norm(t){t=t.replace(/([\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af])\s+(?=[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af])/g,'$1').replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248)).replace(/[，､]/g,',').replace(/[．。]/g,'.').replace(/[ｘＸ✕✖╳]/g,'x').replace(/[＊]/g,'*').replace(/[＄]/g,'$').replace(/[￥]/g,'¥');
 for(let r=0;r<2;r++)t=t.replace(/(\d)[Oo]/g,'$10').replace(/[Oo](\d)/g,'0$1').replace(/(\d)[Il|]/g,'$11').replace(/[I|](\d)/g,'1$1');return t}
function lines(data){const L2=[];(data.blocks||[]).forEach(b=>(b.paragraphs||[]).forEach(p=>(p.lines||[]).forEach(l=>L2.push({t:l.text,h:l.bbox?l.bbox.y1-l.bbox.y0:0}))));
 if(!L2.length)String(data.text||'').split('\n').forEach(t=>L2.push({t,h:0}));return L2.map(l=>({t:norm(l.t).trim(),h:l.h})).filter(l=>l.t)}
const UNITRE='(毫升|公升|公克|公斤|ml|mL|ML|Ml|cc|CC|kg|KG|Kg|gm|g|G|L|l|克|升|粒|顆|錠|片|枚|抽|入|包|袋|捲|支|caps?|tabs?|tablets?|capsules?|pcs|sheets?)';
function umap(s){s=s.toLowerCase();if(/^(毫升|ml|cc)$/.test(s))return 'ml';if(/^(公升|升|l)$/.test(s))return 'l';if(/^(公克|克|g|gm)$/.test(s))return 'g';if(/^(公斤|kg)$/.test(s))return 'kg';
 if(/^(粒|顆|錠|caps?|tabs?|tablets?|capsules?)$/.test(s))return 'ball';if(/^(片|枚|sheets?)$/.test(s))return 'piece';if(s==='抽')return 'sheet';if(s==='捲')return 'roll';if(s==='支')return 'stick';if(/^(包|袋)$/.test(s))return 'pack';
 const cu=S.items[OC.i].u;return UM[cu]&&UM[cu][2]==='c'?cu:'pc'}
const MULT='(?:入|包|瓶|罐|袋|盒|個|條|pcs|packs?)?';
function parsePkg(L2){const out=[],seen=new Set(),add=(q,u,lab,h,pr)=>{q=Math.round(q*1000)/1000;const k=q+u;if(!(q>0)||q>100000||seen.has(k))return;seen.add(k);out.push({q,u,lab,s:pr*1000+h})};
 const all=L2.map(l=>l.t).join('\n');
 L2.forEach(l=>{const t=l.t;let m;const n0=out.length;
  const r1=new RegExp('(\\d+(?:\\.\\d+)?)\\s*'+UNITRE+'(?![a-zA-Z])\\s*[xX*×]\\s*(\\d{1,3})\\s*'+MULT,'g');while(m=r1.exec(t)){const u=umap(m[2]);add(+m[1]*+m[3],u,`${+m[1]} ${UM[u][1]} × ${m[3]} = ${fmt(+m[1]*+m[3],(+m[1]*+m[3])%1?2:0)} ${UM[u][1]}`,l.h,3)}
  const r2=new RegExp('(\\d{1,3})\\s*(?:入|包|瓶|罐|袋|盒|個|pcs)\\s*[xX*×]?\\s*(\\d+(?:\\.\\d+)?)\\s*'+UNITRE+'(?![a-zA-Z])','g');while(m=r2.exec(t)){const u=umap(m[3]);if(/^(入|包|袋)$/.test(m[3]))continue;add(+m[1]*+m[2],u,`${m[1]} × ${+m[2]} ${UM[u][1]} = ${fmt(+m[1]*+m[2],(+m[1]*+m[2])%1?2:0)} ${UM[u][1]}`,l.h,3)}
  const r3=new RegExp('(\\d+(?:\\.\\d+)?)\\s*'+UNITRE+'(?![a-zA-Z])','g');while(m=r3.exec(t)){if(out.length>n0&&/^(入|包|袋)$/.test(m[2]))continue;if(/^[lL]$/.test(m[2])&&!/\./.test(m[1])&&+m[1]>20)continue;const u=umap(m[2]);add(+m[1],u,`${+m[1]} ${UM[u][1]}`,l.h,/^[gGlL]$/.test(m[2])?1:2)}});
 out.sort((a,b)=>b.s-a.s);
 if(!out.length){const nums=[...all.matchAll(/\d+(?:\.\d+)?/g)].map(m=>+m[0]).filter(v=>v>0&&v<100000);[...new Set(nums)].slice(0,6).forEach(v=>out.push({q:v,u:S.items[OC.i].u,lab:`${v}（單位自己選）`,s:0}))}
 return out.slice(0,6)}
const SYM=[['NT$','TWD'],['NTD','TWD'],['US$','USD'],['HK$','HKD'],['S$','SGD'],['A$','AUD'],['RM','MYR'],['RMB','CNY'],['¥','JPY'],['円','JPY'],['₩','KRW'],['원','KRW'],['€','EUR'],['£','GBP'],['฿','THB'],['₫','VND'],['元','TWD']];
function parseTag(L2){const out=[],seen=new Set(),maxH=Math.max(1,...L2.map(l=>l.h));
 L2.forEach(l=>{const t=l.t,re=/(NT\$|NTD|US\$|HK\$|S\$|A\$|RMB|RM|[$¥₩€£฿₫])?\s*(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d{1,2}))?\s*(元|円|원|₫)?/g;let m;
  while(m=re.exec(t)){const raw=m[2].replace(/,/g,'');if(raw.length>7)continue;const v=+(raw+(m[3]?'.'+m[3]:''));if(!(v>0))continue;
   const after=t.slice(re.lastIndex,re.lastIndex+4),before=t.slice(Math.max(0,m.index-6),m.index);
   if(new RegExp('^\\s*'+UNITRE+'(?![a-zA-Z])').test(after)&&!m[1]&&!m[4])continue;
   if(/^\s*[\/\-:年月日%折]/.test(after)||/[\/\-:]$/.test(before))continue;
   const sym=m[1]||m[4]||'',cur=(SYM.find(s=>s[0]===sym)||[])[1]||'';
   let s=(l.h/maxH)*100+(sym?40:0)+(/特價|特价|優惠|促銷|會員|会員|セール|税込|NOW|SALE/i.test(t)?25:0)-(/原價|原价|定價|建議|通常|was/i.test(t)?20:0)-(raw.length>5?15:0)-(v<10&&!sym?30:0);
   const k=v+'|'+cur;if(seen.has(k))continue;seen.add(k);
   out.push({v,cur,s,lab:fmt(v,m[3]?2:0),hint:/原價|原价|定價/.test(t)?'原價':/特價|優惠|促銷|会員|會員/.test(t)?'特價':(cur&&cur!=='TWD'?CM[cur][1]:'')})}});
 out.sort((a,b)=>b.s-a.s);return out.slice(0,6)}
async function runOcr(useSel){if(!OC.base||ocrBusy)return;ocrBusy=true;$('ocrgo').disabled=$('ocrall').disabled=true;$('ocrcand').innerHTML='';omsg('準備辨識程式…');
 try{const w=await getWorker();const img=prep(OC.base,useSel?OC.sel:null);const r=await w.recognize(img,{},{blocks:true,text:true});try{localStorage.setItem('twtools:ocrok','1')}catch(_){}
  const L2=lines(r.data);$('ocrraw').textContent=L2.map(l=>l.t).join('\n')||'（沒有讀到文字）';
  const cs=OC.mode==='pkg'?parsePkg(L2):parseTag(L2);OC.cands=cs;
  if(OC.mode==='tag'){const all=L2.map(l=>l.t).join(' ');const dc=(cs.find(c=>c.cur&&c.cur!=='TWD')||{}).cur||(/[\u3040-\u30ff]|税込|税抜|本体|円/.test(all)?'JPY':/[\uac00-\ud7af]/.test(all)?'KRW':'');if(dc)$('ocrcs').value=dc}
  if(!cs.length){omsg(useSel?'沒有讀到數字。試試看框大一點、拍近一點、避開反光，或關掉後直接手動輸入。':'沒有讀到數字。用手指框出數字的位置再辨識一次，通常會準很多。')}
  else{omsg(OC.mode==='pkg'?'點一下正確的容量就會填進去（排第一個的可能性最高）：':'點一下正確的價格就會填進去（字最大的排前面）：');
   $('ocrcand').innerHTML=cs.map((c,j)=>`<button type="button" data-oc="${j}">${esc(c.lab)}${c.hint?`<small>${esc(c.hint)}</small>`:''}</button>`).join('')+'<button type="button" class="plain" data-oc="-1">都不對，自己輸入</button>'}}
 catch(err){omsg('辨識程式載入失敗，請確認網路連線後再試一次，或直接手動輸入。')}
 finally{ocrBusy=false;$('ocrall').disabled=false;$('ocrgo').disabled=!OC.sel}}
$('ocrgo').onclick=()=>runOcr(true);$('ocrall').onclick=()=>runOcr(false);
$('ocrcand').addEventListener('click',e=>{const b=e.target.closest('[data-oc]');if(!b)return;const j=+b.dataset.oc,x=S.items[OC.i];
 if(j>=0){const c=OC.cands[j];if(OC.mode==='pkg'){x.q=String(c.q);x.u=c.u}else{x.p=String(c.v);x.c=$('ocrcs').value||c.cur||x.c}}
 closeOcr();draw();calc();if(x.c!=='TWD')loadFx();
 const it=$('items').querySelector(`.item[data-i="${OC.i}"] input[data-k="${OC.mode==='pkg'?'q':'p'}"]`);if(it){it.focus();it.select&&it.select()}
 if(j>=0)msg('已填入「'+(OC.mode==='pkg'?'數量':'價格')+'」，請確認數字對不對。')});
""")
U["script"] = sc
U["article"] = r"""
<h2>拍照就能填：拍包裝讀容量、拍標價讀價格</h2>
<ul><li><b>📷 拍包裝</b>：讀包裝上的「500ml」「60 粒」「30 片」，連「200ml × 3 入」這種組合包也會自動乘好。</li>
<li><b>📷 拍標價</b>：讀架上標籤的價格，有原價和特價時讓你自己點選；看到「¥」「₩」會自動切換幣別。</li>
<li><b>用手指框出數字最準</b>：只辨識框起來的地方，不會被其他字干擾。拍近一點、避開反光效果更好。</li>
<li>照片只在你的手機或電腦上辨識，不會上傳到任何地方。辨識不一定百分之百正確，填入後請看一下數字。</li></ul>
<h2>國外買比較便宜嗎？外幣自動換算</h2>
<p>在日本藥妝店、韓國超市看到台灣也有賣的東西，價格旁邊選「日圓」「韓元」，就會用每天更新的匯率換算成台幣，再換算成每毫升、每顆一起比。用信用卡付款可以勾「海外刷卡」，加上常見的 1.5% 手續費。</p>
<ul><li>日本標價看清楚「税込」（含稅）或「税抜」（未含稅，要再加 10%，食品 8%）。</li>
<li>有退稅的話，可以直接填退稅後的價格。</li>
<li>也要想到行李重量、液體能不能帶上飛機，以及回台灣後壞了能不能退換。</li></ul>
""" + U["article"]
