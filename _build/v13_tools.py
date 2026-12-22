# -*- coding: utf-8 -*-
# v13：比價計算器——幣別自動判斷（時區、更多貨幣符號、日韓文辨識）＋比價紀錄（在哪買、自動記錄、名稱／照片比對找回）
import re as _re
CSS += r"""
.stl{margin:8px 0 2px}
.stl input{font-size:15px;padding:8px 10px}
.tzb{background:#eef6ff;color:#1c4f8f;border-radius:10px;padding:8px 12px;font-size:14px;margin:0 0 10px}
.sugbox:empty{display:none}
.sugbox,.osug{background:#fffbea;border:1px solid #f3df9c;border-radius:12px;padding:10px 12px;margin-top:10px;font-size:14px}
.sugbox b,.osug b{display:block;margin-bottom:6px}
.hrec{display:flex;gap:10px;align-items:center;padding:8px 0;border-top:1px dashed #eadfb8}
.hrec:first-of-type{border-top:0}
.hrec img,.hrec .noimg{width:40px;height:40px;border-radius:8px;object-fit:cover;flex:none;background:#f1efe6;display:grid;place-items:center;font-size:18px}
.hrec .ht{flex:1;min-width:0;line-height:1.45}
.hrec .ht small{display:block;color:var(--muted);font-size:12.5px}
.hrec button{flex:none;font-size:13px;padding:6px 10px;min-height:36px;border-radius:9px}
.hist{margin-top:16px;border:1px solid var(--line);border-radius:14px;padding:0 14px;background:#fff}
.hist summary{cursor:pointer;padding:12px 0;font-weight:700;color:var(--th,#0f7a5a)}
.hist .hlist{max-height:420px;overflow:auto;padding-bottom:6px}
.hist .hrec{border-top:1px solid var(--line)}
.hist input[type=search]{margin-bottom:6px;font-size:16px}
"""
U = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b, 1)

body = U["body"]
body = rep(body, '<p class="sub" style="margin:-4px 0 10px">可以用 📷 拍包裝讀容量、拍標價讀價格；在國外買的，價格旁邊選幣別，會自動換算成台幣。</p>',
 '<p class="sub" style="margin:-4px 0 10px">可以用 📷 拍包裝讀容量、拍標價讀價格；在國外買的，價格旁邊選幣別，會自動換算成台幣。比過的商品會記在「我的比價紀錄」，之後打名稱或拍照就找得到。</p>\n<p class="tzb" id="tzb" hidden></p>')
body = rep(body, '<input type="file" id="ocrf" accept="image/*" hidden>',
 r'''<details class="hist" id="hist"><summary>📒 我的比價紀錄（<span id="hcnt">0</span> 筆）</summary>
<input type="search" id="hq" placeholder="搜尋商品名稱或在哪買" aria-label="搜尋比價紀錄">
<div class="hlist" id="hlist"></div>
<p class="sub" style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap"><span>紀錄只存在這支手機（或這台電腦）的瀏覽器裡，最多 200 筆。</span><button type="button" class="plain" id="hclr">全部清除</button></p>
</details>
<datalist id="stlist"><option value="全聯"><option value="家樂福"><option value="好市多"><option value="大潤發"><option value="美廉社"><option value="屈臣氏"><option value="康是美"><option value="寶雅"><option value="7-11"><option value="全家"><option value="傳統市場"><option value="蝦皮"><option value="momo"><option value="PChome"><option value="日本 松本清"><option value="日本 唐吉訶德"><option value="韓國 Olive Young"><option value="免稅店"></datalist>
<input type="file" id="ocrf" accept="image/*" hidden>''')
U["body"] = body

sc = U["script"]
# ---- 時區 → 幣別
sc = rep(sc, "const blank=u=>(", r"""const TZ=(()=>{try{return Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(_){return ''}})();
const TZMAP=[[/^Asia\/Tokyo$/,'JPY','日本'],[/^Asia\/Seoul$/,'KRW','韓國'],[/^Asia\/Hong_Kong$/,'HKD','香港'],[/^Asia\/Macau$/,'MOP','澳門'],[/^Asia\/(Shanghai|Chongqing|Harbin|Urumqi)$/,'CNY','中國大陸'],
 [/^Asia\/Bangkok$/,'THB','泰國'],[/^Asia\/Singapore$/,'SGD','新加坡'],[/^Asia\/(Kuala_Lumpur|Kuching)$/,'MYR','馬來西亞'],[/^Asia\/(Ho_Chi_Minh|Saigon)$/,'VND','越南'],[/^Asia\/Manila$/,'PHP','菲律賓'],[/^Asia\/(Jakarta|Makassar|Jayapura|Pontianak)$/,'IDR','印尼'],
 [/^Asia\/(Kolkata|Calcutta)$/,'INR','印度'],[/^Asia\/Dubai$/,'AED','阿聯'],[/^Asia\/Phnom_Penh$/,'KHR','柬埔寨'],[/^Asia\/Vientiane$/,'LAK','寮國'],[/^Asia\/(Yangon|Rangoon)$/,'MMK','緬甸'],[/^Asia\/(Kathmandu|Katmandu)$/,'NPR','尼泊爾'],[/^Asia\/Colombo$/,'LKR','斯里蘭卡'],
 [/^Asia\/Ulaanbaatar$/,'MNT','蒙古'],[/^Asia\/(Jerusalem|Tel_Aviv)$/,'ILS','以色列'],[/^Asia\/Qatar$/,'QAR','卡達'],[/^Asia\/Riyadh$/,'SAR','沙烏地阿拉伯'],[/^Asia\/Tbilisi$/,'GEL','喬治亞'],[/^Asia\/Almaty$/,'KZT','哈薩克'],[/^Asia\/(Tashkent|Samarkand)$/,'UZS','烏茲別克'],
 [/^Asia\/(Dhaka|Dacca)$/,'BDT','孟加拉'],[/^Asia\/Karachi$/,'PKR','巴基斯坦'],[/^Asia\/Brunei$/,'BND','汶萊'],[/^Asia\/Amman$/,'JOD','約旦'],[/^Indian\/Maldives$/,'MVR','馬爾地夫'],
 [/^Europe\/Prague$/,'CZK','捷克'],[/^Europe\/Budapest$/,'HUF','匈牙利'],[/^Europe\/Warsaw$/,'PLN','波蘭'],[/^Europe\/Zurich$/,'CHF','瑞士'],[/^Europe\/Stockholm$/,'SEK','瑞典'],[/^Europe\/Oslo$/,'NOK','挪威'],[/^Europe\/Copenhagen$/,'DKK','丹麥'],[/^Atlantic\/Reykjavik$/,'ISK','冰島'],
 [/^Europe\/Bucharest$/,'RON','羅馬尼亞'],[/^Europe\/Sofia$/,'BGN','保加利亞'],[/^Europe\/Istanbul$/,'TRY','土耳其'],[/^Europe\/Moscow$/,'RUB','俄羅斯'],[/^Europe\/(London|Belfast)$/,'GBP','英國'],
 [/^Europe\/(Paris|Berlin|Rome|Madrid|Amsterdam|Vienna|Athens|Helsinki|Lisbon|Dublin|Brussels|Zagreb|Ljubljana|Bratislava|Tallinn|Riga|Vilnius|Luxembourg|Malta|Monaco|Vatican|San_Marino|Andorra)$/,'EUR','歐洲'],
 [/^America\/(Toronto|Vancouver|Montreal|Edmonton|Winnipeg|Halifax|Regina|St_Johns)$/,'CAD','加拿大'],[/^America\/(Mexico_City|Cancun|Tijuana|Monterrey|Merida)$/,'MXN','墨西哥'],[/^America\/Sao_Paulo$/,'BRL','巴西'],[/^America\/Argentina\//,'ARS','阿根廷'],[/^America\/Santiago$/,'CLP','智利'],[/^America\/Lima$/,'PEN','秘魯'],[/^America\/Bogota$/,'COP','哥倫比亞'],
 [/^(America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Anchorage|Detroit|Boise|Indiana\/.*|Kentucky\/.*|Puerto_Rico)|Pacific\/(Honolulu|Guam|Saipan))$/,'USD','美國'],
 [/^Australia\//,'AUD','澳洲'],[/^Pacific\/Auckland$/,'NZD','紐西蘭'],[/^Pacific\/Fiji$/,'FJD','斐濟'],[/^Pacific\/(Tahiti|Noumea)$/,'XPF','法屬太平洋'],
 [/^Africa\/Cairo$/,'EGP','埃及'],[/^Africa\/Casablanca$/,'MAD','摩洛哥'],[/^Africa\/Johannesburg$/,'ZAR','南非'],[/^Africa\/Nairobi$/,'KES','肯亞']];
const TZHIT=(TZMAP.find(x=>x[0].test(TZ))||[]);const TZC=TZHIT[1]&&CM[TZHIT[1]]?TZHIT[1]:null;const TZN=TZHIT[2]||'';
const defCur=()=>TZC||'TWD';const nid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const blank=u=>(""")
sc = rep(sc, "const blank=u=>({n:'',p:'',q:'',u:u||'g',k:'none',v:'',c:'TWD',f:false,img:''});",
 "const blank=u=>({id:nid(),n:'',p:'',q:'',u:u||'g',k:'none',v:'',c:defCur(),f:false,img:'',st:'',ocr:''});")
sc = rep(sc, "S.items.forEach(x=>{if(!CM[x.c])x.c='TWD'});",
 "S.items.forEach(x=>{if(!CM[x.c])x.c='TWD';if(!x.id)x.id=nid();if(x.st===undefined)x.st=''});if(TZC&&!CUR.some(c=>c[0]===TZC)&&!S.xc.includes(TZC))S.xc.push(TZC);")
# ---- 在哪買欄位、建議框
sc = rep(sc, "</button>`:''}</div>\n<div class=\"promo\">",
 "</button>`:''}</div>\n<div class=\"stl\"><input data-k=\"st\" list=\"stlist\" value=\"${esc(x.st||'')}\" placeholder=\"🏪 在哪買（選填），例如 全聯、日本 松本清\" maxlength=\"20\" aria-label=\"商品 ${L[i]} 在哪買\"></div>\n<div class=\"promo\">")
sc = rep(sc, "alt=\"商品 ${L[i]} 的照片\">`:''}</div></div>`).join('');",
 "alt=\"商品 ${L[i]} 的照片\">`:''}</div><div class=\"sugbox\" data-sb=\"${i}\"></div></div>`).join('');")
# ---- 新商品沿用上一個幣別
sc = rep(sc, "S.items.push(blank(last?last.u:'g'));", "{const nb=blank(last?last.u:'g');if(last&&last.c)nb.c=last.c;if(last&&last.st)nb.st=last.st;S.items.push(nb)}")
# ---- 拍標價：幣別判斷順序 符號 > 時區 > 日韓文 > 商品原本的
sc = rep(sc, "${S.items[OC.i].c===c[0]?' selected':''}", "${(S.items[OC.i].c!=='TWD'?S.items[OC.i].c:defCur())===c[0]?' selected':''}")
old_dc = _re.search(r"  if\(OC\.mode==='tag'\)\{const all=L2\.map\(l=>l\.t\)\.join\(' '\);const dc=.*?if\(dc\)\$\('ocrcs'\)\.value=dc\}", sc, _re.S)
assert old_dc
sc = sc.replace(old_dc.group(0), r"""  if(OC.mode==='tag'){const all=L2.map(l=>l.t).join(' ');const sy=(cs.find(c=>c.cur)||{}).cur;
   const scr=/[\uac00-\ud7af]{1,}/.test(all)&&!/[\u3040-\u30ff]/.test(all)?'KRW':/[\u3040-\u30ff]|税込|税抜|円|本体|価格/.test(all)?'JPY':'';
   const dc=sy||scr||TZC||(S.items[OC.i].c!=='TWD'?S.items[OC.i].c:'');
   if(dc&&CM[dc]){if(![...$('ocrcs').options].some(o=>o.value===dc))$('ocrcs').insertAdjacentHTML('beforeend',`<option value="${dc}">${esc(CM[dc][1])}</option>`);$('ocrcs').value=dc;
    if((dc==='JPY'&&!LANGS.startsWith('jpn')||dc==='KRW'&&!LANGS.startsWith('kor'))&&!OC.retry){OC.retry=1;omsg(dc==='JPY'?'看起來是日本的標價，改用日文辨識再讀一次…':'看起來是韓國的標價，改用韓文辨識再讀一次…');setTimeout(()=>runOcr(useSel),0);return}
    $('ocrcur').querySelector('label').textContent=sy?'看標價上的符號，這個價格是':TZC&&dc===TZC?`手機時區在${TZN}，這個價格是`:'這個價格是'}}
  if(OC.mode==='pkg'){S.items[OC.i].ocr=kwOf(L2);save();const g=nameGuess(L2);OC.ng=g;const hs=findHist(S.items[OC.i].ocr+' '+g,S.items[OC.i].id);OC.hs=hs;renderOsug(hs)}""", 1)
# 新版 parseTag：更多貨幣符號、歐式數字格式
m = _re.search(r"const SYM=\[.*?\];\nfunction parseTag\(L2\)\{.*?out\.sort\(\(a,b\)=>b\.s-a\.s\);return out\.slice\(0,6\)\}", sc, _re.S)
assert m
sc = sc.replace(m.group(0), r"""const PRE=[['NT$','TWD'],['NTD','TWD'],['US$','USD'],['HK$','HKD'],['NZ$','NZD'],['C$','CAD'],['A$','AUD'],['S$','SGD'],['R$','BRL'],['MOP','MOP'],['RMB','CNY'],['RM','MYR'],['CHF','CHF'],['Rp','IDR'],['S/','PEN'],['¥','JPY'],['₩','KRW'],['€','EUR'],['£','GBP'],['฿','THB'],['₫','VND'],['₺','TRY'],['₱','PHP'],['₹','INR'],['₪','ILS'],['₽','RUB'],['W','KRW'],['$','']];
const SUF=[['元','TWD'],['円','JPY'],['圓','TWD'],['원','KRW'],['₫','VND'],['Kč','CZK'],['Kcv','CZK'],['Kc','CZK'],['Ft','HUF'],['zł','PLN'],['zl','PLN'],['€','EUR'],['CHF','CHF'],['kr','KR'],['Kr','KR'],['lei','RON'],['лв','BGN'],['₺','TRY'],['TL','TRY'],['₽','RUB'],['руб','RUB'],['บาท','THB'],['baht','THB']];
const rx=a=>a.map(s=>s[0]).sort((x,y)=>y.length-x.length).map(s=>s.replace(/[$.*+?^(){}|[\]\\\/]/g,'\\$&')).join('|');
const TAGRE=new RegExp('('+rx(PRE)+')?\\s*(\\d{1,3}(?:[,.\\u00a0 ]\\d{3})+|\\d+)(?![\\d])(?:[.,](\\d{1,2})(?!\\d))?\\s*('+rx(SUF)+')?(?![A-Za-z\\d])','g');
function curOf(sym,list){const c=(list.find(s=>s[0]===sym)||[])[1];if(c==='KR')return ['SEK','NOK','DKK','ISK'].includes(TZC)?TZC:'SEK';return c||''}
function parseTag(L2){const out=[],seen=new Set(),maxH=Math.max(1,...L2.map(l=>l.h));
 L2.forEach(l=>{const t=l.t;TAGRE.lastIndex=0;let m;
  while(m=TAGRE.exec(t)){if(!m[2])continue;const raw=m[2].replace(/[,.\u00a0 ]/g,'');if(raw.length>7)continue;const v=+(raw+(m[3]?'.'+m[3]:''));if(!(v>0))continue;
   const after=t.slice(TAGRE.lastIndex,TAGRE.lastIndex+4),before=t.slice(Math.max(0,m.index-6),m.index);
   if(new RegExp('^\\s*'+UNITRE+'(?![a-zA-Z])').test(after)&&!m[1]&&!m[4])continue;
   if(/^\s*[\/\-:年月日%折]/.test(after)||/[\/\-:]$/.test(before))continue;
   const cur=(m[1]?curOf(m[1],PRE):'')||(m[4]?curOf(m[4],SUF):''),sym=m[1]||m[4]||'';
   let s=(l.h/maxH)*100+(sym?40:0)+(/特價|特价|優惠|促銷|會員|会員|セール|税込|NOW|SALE|AKCE|akce/i.test(t)?25:0)-(/原價|原价|定價|建議|通常|was|本体/i.test(t)?20:0)-(raw.length>5?15:0)-(v<10&&!sym?30:0);
   const k=v+'|'+cur;if(seen.has(k))continue;seen.add(k);
   out.push({v,cur,s,lab:fmt(v,m[3]?2:0),hint:/原價|原价|定價|本体/.test(t)?'原價':/特價|優惠|促銷|会員|會員|税込/.test(t)?(/税込/.test(t)?'含稅價':'特價'):(cur&&cur!=='TWD'&&CM[cur]?CM[cur][1]:'')})}});
 out.sort((a,b)=>b.s-a.s);return out.slice(0,6)}""", 1)
# 日韓文辨識：依幣別／時區追加語言
sc = rep(sc, "try{const w=await getWorker();", "try{const w=await getWorker();await needLangs(w);")
sc = rep(sc, "$('ocrgo').onclick=()=>runOcr(true);", r"""let LANGS='eng+chi_tra';
async function needLangs(w){const c=OC.mode==='tag'?($('ocrcs').value||defCur()):(S.items[OC.i].c!=='TWD'?S.items[OC.i].c:defCur());
 const want=(c==='JPY'?['jpn','eng']:c==='KRW'?['kor','eng']:['eng','chi_tra']).join('+');if(want===LANGS)return;
 omsg(c==='JPY'?'下載日文辨識資料（約 2 MB）…':c==='KRW'?'下載韓文辨識資料（約 2 MB）…':'切換辨識語言…');await w.reinitialize(want.split('+'));LANGS=want}
$('ocrgo').onclick=()=>runOcr(true);""")
# 套用候選：加入非預設幣別到清單；品名建議
sc = rep(sc, "else{x.p=String(c.v);x.c=$('ocrcs').value||c.cur||x.c}}",
 "else{x.p=String(c.v);x.c=$('ocrcs').value||c.cur||x.c;if(!CUR.some(b=>b[0]===x.c)&&!S.xc.includes(x.c))S.xc.push(x.c)}}")
sc = rep(sc, "'<button type=\"button\" class=\"plain\" data-oc=\"-1\">都不對，自己輸入</button>'}}",
 "'<button type=\"button\" class=\"plain\" data-oc=\"-1\">都不對，自己輸入</button>'}\n  if(OC.mode==='pkg'&&OC.ng&&!S.items[OC.i].n)$('ocrcand').insertAdjacentHTML('beforeend',`<button type=\"button\" data-on=\"1\" style=\"border-style:dashed\">📝 商品名稱用「${esc(OC.ng)}」</button>`)}")
sc = rep(sc, "$('ocrcand').addEventListener('click',e=>{const b=e.target.closest('[data-oc]');if(!b)return;",
 "$('ocrcand').addEventListener('click',e=>{const bn=e.target.closest('[data-on]');if(bn){S.items[OC.i].n=OC.ng;save();bn.textContent='✓ 已填入商品名稱';bn.disabled=true;return}const b=e.target.closest('[data-oc]');if(!b)return;")
sc = rep(sc, "$('ocrcand').innerHTML='';$('ocrraw').textContent='';omsg('');", "$('ocrcand').innerHTML='';$('ocrraw').textContent='';omsg('');$('osug').innerHTML='';OC.ng='';OC.hs=[];OC.retry=0;")
# ---- 比價紀錄
sc = rep(sc, "draw();calc();if(usedCur().length)loadFx();", r"""draw();calc();if(usedCur().length||TZC)loadFx();
if(TZC){$('tzb').hidden=false;$('tzb').textContent=`📍 手機時區在${TZN}，新商品的價格預設用「${CM[TZC][1]}」，拍標價也會自動用這個幣別。不對的話可以自己改。`}
/* ---------- 比價紀錄 ---------- */
const HK='twtools:uph';let H=[];try{H=JSON.parse(localStorage.getItem(HK)||'[]')}catch(_){H=[]}if(!Array.isArray(H))H=[];
const hsave=()=>{H.sort((a,b)=>b.t-a.t);if(H.length>200)H.length=200;try{localStorage.setItem(HK,JSON.stringify(H))}catch(_){H.forEach((r,j)=>{if(j>60)r.img=''});try{localStorage.setItem(HK,JSON.stringify(H))}catch(__){}}drawHist()};
function toks(s){s=String(s||'').toLowerCase();const t=new Set();(s.match(/[a-z]{2,}|[a-z]*\d+[a-z]*/g)||[]).forEach(w=>{if(!/^\d+$/.test(w)||w.length>=2)t.add(w)});
 (s.match(/[\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af]+/g)||[]).forEach(w=>{if(w.length===1)t.add(w);for(let i=0;i<w.length-1;i++)t.add(w.slice(i,i+2))});
 ['ml','g','kg','l','cc','mg','x'].forEach(u=>t.delete(u));return t}
function kwOf(L2){return L2.map(l=>l.t).join(' ').replace(new RegExp('\\d+(?:\\.\\d+)?\\s*'+UNITRE+'(?![a-zA-Z])','g'),' ').replace(/[^A-Za-z0-9\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af ]+/g,' ').replace(/\s+/g,' ').trim().slice(0,160)}
function nameGuess(L2){const ok=L2.filter(l=>{const t=l.t.replace(/\s+/g,' ').trim();if(t.length<2||t.length>24)return false;if(new RegExp('\\d+(?:\\.\\d+)?\\s*'+UNITRE).test(t))return false;
  const good=(t.match(/[A-Za-z\u3400-\u9fff\u3040-\u30ff\uac00-\ud7af0-9 \-]/g)||[]).length;return good/t.length>=.85&&/[A-Za-z]{3,}|[\u3400-\u9fff]{2,}/.test(t)}).sort((a,b)=>b.h-a.h);
 return ok.slice(0,2).map(l=>l.t.trim()).join(' ').slice(0,20)}
function findHist(text,exId){const q=toks(text);if(q.size<1)return [];const inUse=new Set(S.items.map(x=>x.src).filter(Boolean));
 return H.filter(r=>r.id!==exId&&!inUse.has(r.id)).map(r=>{const rt=toks(r.n+' '+(r.ocr||''));let hit=0;q.forEach(w=>{if(rt.has(w))hit++});return {r,s:hit/Math.min(q.size,Math.max(rt.size,1))}}).filter(x=>x.s>=.5).sort((a,b)=>b.s-a.s||b.r.t-a.r.t).slice(0,3).map(x=>x.r)}
const PER={m:[100,'每 100 公克'],v:[100,'每 100 毫升']};
function perTxt(r){const g=UM[r.u]?UM[r.u][2]:'c';if(!(r.base>0))return '';let per=1,pl='每 1 '+(UM[r.u]?UM[r.u][1]:'件');if(g!=='c'){const small=r.base/(r.cnt||1)<=200;per=small?1:100;pl=small?(g==='m'?'每 1 公克':'每 1 毫升'):PER[g][1]}return `${pl} ${fmt(r.twd/r.base*per,2)} 元`}
function recHTML(r,btns){const d=new Date(r.t),cc=CM[r.c]||CM.TWD;const pr=r.c==='TWD'?`${fmt(+r.p)} 元`:`${cc[2]}${fmt(+r.p,cc[3])}${cc[2]?'':' '+cc[1]}`;
 return `<div class="hrec">${r.img?`<img src="${r.img}" alt="">`:'<span class="noimg">🛒</span>'}<div class="ht"><b style="display:inline;margin:0">${esc(r.n||'（沒有名稱）')}</b>${r.st?`・${esc(r.st)}`:''}<small>${esc(String(r.q))} ${UM[r.u]?UM[r.u][1]:''}・${pr}・${perTxt(r)}・${d.getMonth()+1}/${d.getDate()}</small></div>${btns(r)}</div>`}
function renderSug(i){const box=$('items').querySelector(`[data-sb="${i}"]`);if(!box)return;const x=S.items[i];const hs=findHist(x.n+' '+(x.ocr||''),x.id);
 box.innerHTML=hs.length?'<b>📒 之前比過類似的商品</b>'+hs.map(r=>recHTML(r,r=>`<button type="button" class="ghost" data-hadd="${r.id}">加入比較</button>`)).join(''):''}
function renderOsug(hs){$('osug').innerHTML=hs.length?'<div class="osug"><b>📒 之前比過類似的商品</b>'+hs.map(r=>recHTML(r,r=>`<button type="button" class="ghost" data-hadd="${r.id}">加入比較</button>`)).join('')+'</div>':''}
function addFromHist(id){const r=H.find(h=>h.id===id);if(!r)return;let i=S.items.findIndex(x=>!x.p&&!x.q&&!x.n);
 const it={id:nid(),src:r.id,n:r.n,p:String(r.p),q:String(r.q),u:r.u,k:r.k||'none',v:r.v||'',c:CM[r.c]?r.c:'TWD',f:!!r.f,img:r.img||'',st:r.st||'',ocr:r.ocr||''};
 if(!CUR.some(b=>b[0]===it.c)&&!S.xc.includes(it.c))S.xc.push(it.c);
 if(i<0){if(S.items.length>=8){alert('最多比 8 個商品，請先移除一個');return}S.items.push(it);i=S.items.length-1}else S.items[i]=it;
 draw();calc();if(it.c!=='TWD')loadFx();msg(`已把「${r.n||'商品'}」（${r.st||'之前的紀錄'}）加進來一起比。`)}
let hT=0;function schedSave(){clearTimeout(hT);hT=setTimeout(recordAll,2500)}
function recordAll(){let ch=false;S.items.forEach((x,i)=>{const p=parseFloat(x.p),q=parseFloat(x.q);if(!(p>0&&q>0)||!(x.n||x.img||x.st))return;const r1=one(x,i);if(!r1||r1.err)return;
  if(x.src){const s=H.find(h=>h.id===x.src);if(s&&s.n===x.n&&+s.p===p&&+s.q===q&&s.u===x.u&&s.c===x.c&&(s.st||'')===(x.st||'')&&(s.k||'none')===x.k)return}
  const rec={id:x.id,n:x.n.trim(),p,q,u:x.u,k:x.k,v:x.v,c:x.c,f:!!x.f,st:(x.st||'').trim(),img:x.img||'',ocr:x.ocr||'',twd:r1.cost,base:r1.base,cnt:r1.cnt,t:Date.now()};
  const j=H.findIndex(h=>h.id===x.id);if(j>=0){const o=H[j];if(o.n===rec.n&&o.p===p&&o.q===q&&o.u===rec.u&&o.c===rec.c&&o.st===rec.st&&o.k===rec.k&&o.v===rec.v&&o.img===rec.img)return;H[j]=rec}else H.push(rec);ch=true});
 if(ch)hsave()}
function drawHist(){$('hcnt').textContent=H.length;const q=$('hq').value.trim();const qt=toks(q);
 const list=q?H.filter(r=>(r.n+' '+(r.st||'')+' '+(r.ocr||'')).toLowerCase().includes(q.toLowerCase())||[...qt].every(w=>toks(r.n+' '+(r.st||'')+' '+(r.ocr||'')).has(w))):H;
 $('hlist').innerHTML=list.length?list.map(r=>recHTML(r,r=>`<span style="display:flex;flex-direction:column;gap:4px"><button type="button" class="ghost" data-hadd="${r.id}">加入比較</button><button type="button" class="plain" data-hdel="${r.id}">刪除</button></span>`)).join(''):`<p class="sub">${H.length?'找不到符合的紀錄。':'還沒有紀錄。填好商品名稱（或拍照、填在哪買）和價格、數量，就會自動記下來。'}</p>`}
const _calc0=calc;calc=function(){_calc0();schedSave()};
document.addEventListener('click',e=>{const a=e.target.closest('[data-hadd]');if(a){const inModal=!!a.closest('#ocr');if(inModal)closeOcr();addFromHist(a.dataset.hadd);return}
 const d=e.target.closest('[data-hdel]');if(d){H=H.filter(h=>h.id!==d.dataset.hdel);hsave()}});
$('hq').addEventListener('input',drawHist);
let hc=false;$('hclr').onclick=function(){if(!H.length)return;if(!hc){hc=true;this.textContent='再按一次確認全部清除';setTimeout(()=>{hc=false;this.textContent='全部清除'},3000);return}hc=false;this.textContent='全部清除';H=[];hsave()};
let sT=0;$('items').addEventListener('input',e=>{const k=e.target.dataset.k;if(k!=='n')return;const it=e.target.closest('.item');if(!it)return;const i=+it.dataset.i;clearTimeout(sT);sT=setTimeout(()=>renderSug(i),350)});
window.addEventListener('pagehide',recordAll);document.addEventListener('visibilitychange',()=>{if(document.hidden)recordAll()});
drawHist();""")
U["script"] = sc
# 拍照框：放之前比過的建議
U["body"] = rep(U["body"], '<details class="sub" style="margin-top:10px"><summary>看辨識到的文字</summary>', '<div id="osug"></div>\n<details class="sub" style="margin-top:10px"><summary>看辨識到的文字</summary>')
U["article"] = rep(U["article"], "<h2>國外買比較便宜嗎？外幣自動換算</h2>", r"""<h2>比價紀錄：之後看到一樣的東西，馬上知道上次多少錢</h2>
<ul><li>填了商品名稱（或拍照、填在哪買）和價格、數量，會自動記到「📒 我的比價紀錄」。</li>
<li>下次打商品名稱、或拍包裝照片，看到以前比過類似的商品，會跳出提醒，一鍵就能加進來一起比。</li>
<li>紀錄只存在你自己的手機或電腦瀏覽器裡，不會上傳；換手機或清除瀏覽器資料就不會留著。</li></ul>
<h2>國外買比較便宜嗎？外幣自動換算</h2>
<p>出國時手機會自動換成當地時區，本站會依時區把價格預設成當地貨幣（例如在東京就用日圓），拍標價時也會看標價上的符號（¥、₩、€、Kč、₺……）自動判斷；在日本、韓國還會自動加上日文、韓文辨識。</p>""")
