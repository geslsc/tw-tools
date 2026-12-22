# -*- coding: utf-8 -*-
# v21：旅遊分帳——情境補充欄位（餐費服務費、住宿早餐…，全部可不填）＋「分開算」（酒錢、各點各的）
# 補充資料存在花費的 d 欄位（JSON 文字，上限 6000 字）；沒填任何補充資料就不寫 d，格式和舊帳本完全一樣
SP = {t["slug"]: t for t in TOOLS}["split"]
def rep(k, a, b):
    assert SP[k].count(a) == 1, (SP[k].count(a), a[:70])
    SP[k] = SP[k].replace(a, b, 1)

# ---------- 畫面
def _t(i, lab, ph, n=30, num=False):
    return f'<div><label for="d_{i}">{lab}</label><input id="d_{i}" data-d="{i}" placeholder="{ph}" maxlength="{n}" autocomplete="off"{" inputmode=" + chr(34) + "decimal" + chr(34) if num else ""}></div>'
def _s(i, lab, opts):
    return f'<div><label for="d_{i}">{lab}</label><select id="d_{i}" data-d="{i}"><option value="">不填</option>' + "".join(f"<option>{o}</option>" for o in opts) + "</select></div>"
def _p(k, inner):
    return f'<div class="kp" data-kp="{k}" style="display:none">{inner}</div>'
def _row(*a):
    return '<div class="row">' + "".join(a) + "</div>"

a = SP["body"].index('<details id="gasbox">'); b = SP["body"].index("</details>", a) + len("</details>")
GAS = SP["body"][a:b]; SP["body"] = SP["body"][:a] + "%%PARTS%%" + SP["body"][b:]
GAS = GAS.replace("沒有加油收據？用里程估算油錢", "沒有收據？用里程估算油錢").replace('<p class="sub" style="margin:8px 0 0">有加油收據的話，直接按上面的「⛽ 油錢」，填加油總金額就好。</p>', "")

PANELS = '<div class="kbox" id="kbox" style="display:none"><div class="kh"><b id="ktitle"></b><span class="sub">補充資料，都可以不填</span></div>' + \
 _p("meal", '<label>服務費</label><div class="chips" id="svc"><button type="button" class="on" data-sv="">沒有</button><button type="button" data-sv="in">已含</button><button type="button" data-sv="add">另加</button><span class="svr" id="svr" style="display:none"><input id="svrate" value="10" inputmode="decimal" maxlength="4" autocomplete="off" aria-label="服務費幾趴"> %</span></div>' + _row(_t("shop", "店名", "例如 阿婆海產"), _s("meal", "哪一餐", ["早餐", "午餐", "下午茶", "晚餐", "宵夜"]))) + \
 _p("stay", _row(_t("hotel", "住哪裡", "例如 海景民宿"), _s("bf", "早餐", ["有早餐", "沒有早餐"])) + _row(_t("nights", "住幾晚", "例如 2", 3, True), _t("rooms", "幾間房", "例如 2", 3, True), _t("fee", "清潔費等加收（元）", "例如 400", 8, True))) + \
 _p("gas", _row(_t("liter", "加了幾公升", "例如 35.5", 7, True), _t("station", "加油站", "例如 中油 恆春站")) + GAS) + \
 _p("toll", _row(_t("road", "路段", "例如 台北到高雄"), _s("dir", "去程還是回程", ["去程", "回程", "來回"]))) + \
 _p("park", _row(_t("place", "停在哪裡", "例如 墾丁大街"), _t("dur", "停多久", "例如 3 小時", 20))) + \
 _p("ticket", _row(_t("qty", "幾張", "例如 4", 4, True), _t("unit", "一張多少（元）", "自動算出總金額", 8, True), _t("spot", "景點", "例如 海生館"))) + \
 '<div>' + '<label for="d_note">備註</label><input id="d_note" data-d="note" placeholder="想記什麼都可以" maxlength="60" autocomplete="off"></div></div>'

QUICK = [("油錢", "⛽"), ("過路費", "🛣️"), ("停車費", "🅿️"), ("住宿", "🏨"), ("餐費", "🍜"), ("門票", "🎫")]
a = SP["body"].index('<div class="chips" id="quick">'); b = SP["body"].index("</div>", a) + 6
SP["body"] = SP["body"][:a] + '<div class="chips" id="quick">' + "".join(f'<button type="button" data-q="{q}">{i} {q}</button>' for q, i in QUICK) + "</div>" + SP["body"][b:]
rep("body", '<label>分給誰</label>\n<div class="chips" id="sharers"></div>', PANELS + '\n<label id="sharelab">分給誰</label>\n<div class="chips" id="sharers"></div>')
rep("body", "%%PARTS%%", '<div class="parts" id="partbox" style="display:none"><div id="parts"></div><div class="pacts"><button type="button" class="ghost" id="addpart">＋ 有人要分開算</button><button type="button" class="ghost" id="solo">各點各的</button></div></div>\n<div class="calc" id="calc" aria-live="polite"></div>')

CSS += """
/* ---- v21 旅遊分帳：情境欄位與分開算 ---- */
.kbox{background:var(--th-soft,#fdebf1);border-radius:14px;padding:12px 14px 14px;margin:0 0 14px}
.kh{display:flex;flex-wrap:wrap;gap:2px 10px;align-items:baseline;margin-bottom:8px}.kh b{color:var(--th)}.kh .sub{font-size:13px;color:var(--muted)}
.kbox .row{grid-template-columns:repeat(auto-fit,minmax(min(128px,100%),1fr))}
.kbox .chips{margin-bottom:12px}.kbox details{background:#fff}
#quick button.on{border-color:var(--th);background:var(--th-soft);color:var(--th);font-weight:700}
.svr{display:inline-flex;align-items:center;gap:4px;font-weight:700;color:var(--th)}.svr input{width:64px;padding:7px 8px;font-size:16px;text-align:center;min-height:40px}
.part{border:1.5px solid var(--line);border-radius:14px;padding:12px;margin-bottom:10px;background:#fff}
.part .pl{display:grid;grid-template-columns:minmax(0,1fr) 112px 44px;gap:8px;align-items:center}
.part.solo{padding:8px 12px}.part.solo .pl{grid-template-columns:minmax(2.5em,auto) minmax(0,1fr) 88px 32px}
.part .pl b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:6em}
.part input{padding:10px;font-size:16px}
.part .px{background:transparent;color:var(--muted);padding:0;font-size:22px;font-weight:400}
.part .chips{margin:4px 0 0}.part small{display:block;margin-top:8px;font-size:13px;color:var(--muted)}
.pacts{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}.pacts button{font-size:15px;padding:9px 14px}
.calc:empty{display:none}.calc{border:1px solid var(--line);border-left:4px solid var(--th);border-radius:12px;padding:10px 14px;margin:0 0 14px;font-size:15px}
.calc.bad{border-color:var(--danger);color:var(--danger)}
.calc .who{display:flex;flex-wrap:wrap;gap:2px 16px;margin-top:4px}.calc .who b{font-variant-numeric:tabular-nums}
.exp .x{font-size:13px;color:var(--ink);margin-top:2px;overflow-wrap:anywhere}
"""

# ---------- 計算：每一筆花費，每個人該付多少
rep("script", "function settle(S){", r"""const KN={meal:'餐費',stay:'住宿',gas:'油錢',toll:'過路費',park:'停車費',ticket:'門票'},KI={meal:'🍜',stay:'🏨',gas:'⛽',toll:'🛣️',park:'🅿️',ticket:'🎫'},NK=Object.fromEntries(Object.entries(KN).map(([k,v])=>[v,k]));
const KF={meal:['shop','meal'],stay:['hotel','bf','nights','rooms','fee'],gas:['liter','station'],toll:['road','dir'],park:['place','dur'],ticket:['qty','unit','spot']};
const dCache=new Map();
// 讀出補充資料；共編的朋友也能寫入，所以每一格都重新檢查型別
function dOf(x){if(typeof x.d!=='string'||!x.d)return null;if(dCache.has(x.d))return dCache.get(x.d);let o=null;
 try{const r=JSON.parse(x.d);if(r&&typeof r==='object'){const f={};if(r.f&&typeof r.f==='object')for(const k in r.f)f[k]=String(r.f[k]).slice(0,60);
  o={k:Object.prototype.hasOwnProperty.call(KN,r.k)?r.k:'',f,sv:r.sv==='in'||r.sv==='add'?r.sv:'',r:+r.r>0&&+r.r<=100?+r.r:10,e:+r.e>0?+r.e:0,b:+r.b>0?+r.b:0,
   s:(Array.isArray(r.s)?r.s:[]).slice(0,40).filter(p=>p&&+p.a>0&&Array.isArray(p.to)).map(p=>({n:String(p.n||'').slice(0,20),a:+p.a,to:p.to.map(String),o:p.o?1:0}))}}}catch(_){}
 if(dCache.size>800)dCache.clear();dCache.set(x.d,o);return o}
const touches=(x,id)=>{const d=dOf(x);return x.by===id||x.to.includes(id)||!!d&&d.s.some(p=>p.to.includes(id))};
function shareOf(x,ids){const ok=new Set(ids),uq=a=>[...new Set(a)].filter(i=>ok.has(i)),d=dOf(x);let main=uq(x.to);const ps=(d?d.s:[]).map(p=>({a:p.a,to:uq(p.to)})).filter(p=>p.to.length);
 const sp=ps.reduce((s,p)=>s+p.a,0),base=Math.max(d&&d.b||x.amt,sp),rest=base-sp,o={};if(!main.length)main=uq(ps.flatMap(p=>p.to));if(!main.length||!(base>0))return null;
 const f=x.amt/base,put=(a,to)=>to.forEach(i=>{o[i]=(o[i]||0)+a*f/to.length});ps.forEach(p=>put(p.a,p.to));if(rest>0)put(rest,main);return o}
function settle(S){""")
rep("script", "S.exp.forEach(x=>{const to=x.to.filter(id=>ix.has(id));if(!ix.has(x.by)||!to.length)return;\n  if(isPay(x)){",
              "S.exp.forEach(x=>{const to=x.to.filter(id=>ix.has(id));if(!ix.has(x.by))return;\n  if(isPay(x)){if(!to.length)return;")
rep("script", "paid[ix.get(x.by)]+=x.amt;to.forEach(id=>owe[ix.get(id)]+=x.amt/to.length)});",
              "const sh=shareOf(x,ids);if(!sh)return;paid[ix.get(x.by)]+=x.amt;for(const id in sh)owe[ix.get(id)]+=sh[id]});")

# ---------- 花費清單、複製文字
rep("script", "function draw(){const S=T();", r"""const isAll=(S,to)=>to.slice().sort().join()===S.members.map(m=>m.id).sort().join();
const names=(S,to)=>isAll(S,to)?'全部人':to.map(j=>mName(S,j)).join('、');
function infoOf(x){const d=dOf(x);if(!d)return '';const f=d.f,o=[],A=(v,t)=>{if(v)o.push(t||v)};
 A(f.meal);A(f.shop);if(d.sv)o.push((d.sv==='in'?'已含 ':'另加 ')+d.r+'% 服務費 '+fmt(x.amt-d.b)+' 元');
 A(f.hotel);A(f.nights,f.nights+' 晚');A(f.rooms,f.rooms+' 間房');A(f.bf);A(+f.fee>0,'含加收 '+fmt(+f.fee)+' 元');
 if(+f.nights>0&&!d.s.length&&x.to.length)o.push('每人每晚 '+fmt(x.amt/+f.nights/x.to.length)+' 元');
 A(f.liter,f.liter+' 公升');A(f.station);A(f.dir);A(f.road);A(f.place);A(f.dur,'停 '+f.dur);A(f.spot);if(+f.qty>0&&+f.unit>0&&Math.round(f.qty*f.unit)===Math.round(d.e))o.push(f.qty+' 張 × '+fmt(+f.unit)+' 元');A(f.note);return o.join('・')}
function partsOf(S,x){const d=dOf(x);if(!d||!d.s.length)return '';const sp=d.s.reduce((s,p)=>s+p.a,0),rest=d.b-sp;
 return '分開算：'+d.s.map(p=>p.o?`${names(S,p.to)} ${p.n?p.n+' ':''}${fmt(p.a)}`:`${p.n||'項目'} ${fmt(p.a)}（${names(S,p.to)}）`).join('、')+(rest>.5?`；剩下 ${fmt(rest)} 由${names(S,x.to)}平分`:'')+(d.sv?'；服務費照比例加':'')}
function draw(){const S=T();""")
rep("script", "先付・分給 ${x.to.slice().sort().join()===S.members.map(m=>m.id).slice().sort().join()?'全部人':x.to.map(j=>esc(mName(S,j))).join('、')}${x._p&&S.cloud?'<span class=\"syncing\">同步中…</span>':''}</div></div>",
              "先付${partsOf(S,x)?'':'・分給 '+esc(names(S,x.to))}${x._p&&S.cloud?'<span class=\"syncing\">同步中…</span>':''}</div>${infoOf(x)?`<div class=\"x\">${esc(infoOf(x))}</div>`:''}${partsOf(S,x)?`<div class=\"x\">${esc(partsOf(S,x))}</div>`:''}</div>")
rep("script", "ex.map(x=>`・${x.item||'花費'} ${fmt(x.amt)} 元（${mName(S,x.by)} 付）`)",
              "ex.map(x=>`・${x.item||'花費'} ${fmt(x.amt)} 元（${mName(S,x.by)} 付）${[infoOf(x),partsOf(S,x)].filter(Boolean).map(t=>'\\n　'+t).join('')}`)")

# ---------- 儲存（雲端／本機）
rep("script", "data={item:x.item,amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()};const loc", "data={item:x.item,amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()};if(x.d)data.d=x.d;const loc")
rep("script", "batch.set(ref.collection('exp').doc(x.id),{item:String(x.item||'').slice(0,30),amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()})", "batch.set(ref.collection('exp').doc(x.id),Object.assign({item:String(x.item||'').slice(0,30),amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()},x.d?{d:x.d}:{}))")
rep("script", "S.exp.filter(x=>x.by===id||x.to.includes(id)).length", "S.exp.filter(x=>touches(x,id)).length")

# ---------- 表單
rep("script", "const r=$('renm');if(r&&document.activeElement!==r)", "const ms=S.members.map(m=>m.id+m.name).join();if(ms!==partSig){partSig=ms;drawParts()}else calcForm();\n const r=$('renm');if(r&&document.activeElement!==r)")
rep("script", "// ---------- 畫面\n", r"""// ---------- 表單：情境欄位與分開算
let kind='',sv='',parts=[],partSig=null;
const nv=v=>{const n=parseFloat(String(v==null?'':v).replace(/,/g,''));return isNaN(n)?0:n};
function showParts(){const m=kind==='meal',q=kind==='stay'||kind==='ticket';$('partbox').style.display=m||q||parts.length?'':'none';const a=$('addpart');a.className=m||parts.length?'ghost':'plain';a.textContent=m||parts.length?'＋ 有人要分開算':'有人付的金額不一樣？';
 $('solo').style.display=m&&!parts.some(p=>p.o)&&T().members.length>1?'':'none'}
function setKind(k){kind=k;if(k!=='meal'&&parts.length){const n=parts.filter(p=>nv(p.a)>0||p.n.trim());if(n.length!==parts.length){parts=n;drawParts()}}showParts();$('kbox').style.display=k?'':'none';$('ktitle').textContent=k?KI[k]+' '+KN[k]:'';document.querySelectorAll('.kp').forEach(e=>{e.style.display=e.dataset.kp===k?'':'none'});
 document.querySelectorAll('#quick button').forEach(b=>b.classList.toggle('on',NK[b.dataset.q]===k));calcForm()}
function setSv(v){sv=v;document.querySelectorAll('#svc button').forEach(b=>b.classList.toggle('on',b.dataset.sv===v));$('svr').style.display=v?'':'none';calcForm()}
// 表單目前的數字：e 填的金額、b 服務費前的金額、amt 最後總金額
function formNow(){const e=Math.round(nv($('am').value)),fee=kind==='stay'?Math.max(0,Math.round(nv($('d_fee').value))):0,rt=Math.min(100,Math.max(0,nv($('svrate').value))),v=kind==='meal'&&rt>0?sv:'',sub=e+fee;
 return {e,fee,sv:v,rt,b:v==='in'?Math.round(sub*1e4/(100+rt))/100:sub,amt:v==='add'?Math.round(sub*(100+rt)/100):sub}}
const realParts=()=>parts.filter(p=>nv(p.a)>0).map(p=>({n:p.n.trim().slice(0,20),a:Math.round(nv(p.a)*100)/100,to:[...p.to],o:p.o?1:0}));
function packD(){const F=formNow(),f={};if(kind)[...KF[kind],'note'].forEach(k=>{const v=$('d_'+k).value.trim();if(v)f[k]=v});const s=realParts();
 if(!Object.keys(f).length&&!s.length&&!F.sv)return '';return JSON.stringify(Object.assign({k:kind,f,sv:F.sv,e:F.e,b:F.b,s},F.sv?{r:F.rt}:{}))}
function drawParts(){const S=T(),ids=new Set(S.members.map(m=>m.id));parts.forEach(p=>{p.to=new Set([...p.to].filter(i=>ids.has(i)))});parts=parts.filter(p=>!p.o||p.to.size);
 $('parts').innerHTML=parts.map((p,i)=>p.o?`<div class="part solo"><div class="pl"><b>${esc(mName(S,[...p.to][0]))}</b><input data-pn="${i}" value="${esc(p.n)}" maxlength="20" placeholder="餐點" aria-label="點了什麼（可不填）"><input data-pa="${i}" value="${esc(p.a)}" inputmode="decimal" maxlength="9" placeholder="多少元" aria-label="多少元"><button type="button" class="px" data-px="${i}" aria-label="移除這一項">×</button></div></div>`
  :`<div class="part"><div class="pl"><input data-pn="${i}" value="${esc(p.n)}" maxlength="20" placeholder="例如 酒、甜點" aria-label="分開算的項目名稱"><input data-pa="${i}" value="${esc(p.a)}" inputmode="decimal" maxlength="9" placeholder="多少元" aria-label="多少元"><button type="button" class="px" data-px="${i}" aria-label="移除這一項">×</button></div><small>這一項算誰的？（可以選很多人）</small><div class="chips">${S.members.map(m=>`<button type="button" class="${p.to.has(m.id)?'on':''}" data-pt="${i}" data-m="${m.id}">${esc(m.name)}</button>`).join('')}</div></div>`).join('');
 showParts();calcForm()}
function calcForm(){const S=T(),c=$('calc'),F=formNow(),s=realParts(),sp=s.reduce((a,p)=>a+p.a,0);$('sharelab').lastChild.textContent=parts.length?'剩下的由誰平分':'分給誰';c.className='calc';
 if(!(F.amt>0)||!(s.length||F.sv||F.fee)){c.innerHTML='';return}
 if(sp>F.b+.5){c.className='calc bad';c.textContent=`分開算的加起來是 ${fmt(sp)} 元，比帳單的 ${fmt(F.b)} 元還多，請檢查一下。`;return}
 const o=shareOf({amt:F.amt,to:[...sel],d:JSON.stringify({b:F.b,s})},S.members.map(m=>m.id))||{};
 c.innerHTML=`這筆總共 <b>${fmt(F.amt)} 元</b>${F.sv?`（含服務費 ${fmt(F.amt-F.b)} 元）`:''}${F.fee?`（含加收 ${fmt(F.fee)} 元）`:''}${s.length?`<br>分開算 ${fmt(sp)} 元，剩下 ${fmt(Math.max(0,F.b-sp))} 元平分${F.sv?'，服務費照比例加':''}`:''}<div class="who">${S.members.filter(m=>o[m.id]>0).map(m=>`<span>${esc(m.name)} <b>${fmt(o[m.id])}</b></span>`).join('')}</div>`}
function clearExtra(){document.querySelectorAll('[data-d]').forEach(e=>{e.value=''});$('svrate').value='10';$('gasmsg').textContent='';parts=[];setKind('');setSv('');drawParts()}
function loadExtra(x){clearExtra();const d=dOf(x);if(!d){setKind(NK[x.item]||'');return}setKind(d.k);$('svrate').value=d.r;setSv(d.sv);[...(KF[d.k]||[]),'note'].forEach(k=>{if(d.f[k])$('d_'+k).value=d.f[k]});
 parts=d.s.map(p=>({n:p.n,a:String(p.a),to:new Set(p.to),o:p.o}));if(d.e)$('am').value=d.e;drawParts()}

// ---------- 畫面
""")
rep("script", "function resetForm(){editId=null;", "function resetForm(){clearExtra();editId=null;")
rep("script", "$('quick').onclick=e=>{const q=e.target.dataset.q;if(!q)return;$('it').value=q;$('am').focus()};", r"""$('quick').onclick=e=>{const q=e.target.dataset.q;if(!q)return;const it=$('it'),v=it.value.trim(),k=NK[q];if(kind===k){setKind('');if(v===q)it.value='';return}if(!v||NK[v])it.value=q;setKind(k);jumpTo($('am'))};
// 自動跳到欄位（手機）：iPhone 如果在同一瞬間「捲動＋叫出鍵盤」，會用舊位置再推一次畫面，造成亂跳。
// 所以先讓一個固定在目標位置的隱形輸入格叫出鍵盤，頁面捲好之後，再把游標交給真正的欄位。
const headB=()=>{const h=document.querySelector('header.top');return h?Math.max(0,h.getBoundingClientRect().bottom):0},touch=()=>matchMedia('(pointer:coarse)').matches;
const VV=window.visualViewport,KBAR=70; // KBAR：iPhone 鍵盤上方那條浮動工具列的高度
function fixPos(e){if(!e||document.activeElement!==e)return;const o=VV?VV.offsetTop:0,H=VV?VV.height:innerHeight,kb=H<innerHeight-120,b=e.getBoundingClientRect(),t=b.top-o,hb=Math.max(0,headB()-o);
 if(t<hb+4||(kb&&b.bottom-o>H-KBAR))window.scrollBy({top:t-hb-80,behavior:'instant'})}
function jumpTo(e){if(!e)return;if(!touch()){e.focus();return}
 const old=document.getElementById('kbghost');if(old)old.remove();
 const top=headB()+80,g=document.createElement('input');g.id='kbghost';g.type='text';g.inputMode=e.inputMode||'text';g.tabIndex=-1;g.autocomplete='off';g.setAttribute('aria-hidden','true');
 g.style.cssText=`position:fixed;top:${top}px;left:24px;width:60px;height:44px;opacity:0;font-size:16px;border:0;padding:0;pointer-events:none;z-index:-1`;
 document.body.appendChild(g);g.focus({preventScroll:true});window.scrollBy({top:e.getBoundingClientRect().top-top,behavior:'instant'});
 setTimeout(()=>{if(document.activeElement===g){e.focus({preventScroll:true});if(g.value){e.value+=g.value;e.dispatchEvent(new Event('input',{bubbles:true}))}}g.remove();if(window.top===window.self)setTimeout(()=>fixPos(e),650)},150)}
// 自己點欄位時由手機處理；鍵盤出來後只檢查一次，真的被蓋住才移動（包在別的頁面裡時不處理）
if(VV&&window.top===window.self&&touch()){let tm=0;VV.addEventListener('resize',()=>{clearTimeout(tm);tm=setTimeout(()=>{const e=document.activeElement;if(e&&e.tagName==='INPUT'&&$('splitapp').contains(e))fixPos(e)},300)})}
$('svc').onclick=e=>{const v=e.target.dataset.sv;if(v!==undefined)setSv(v)};
$('kbox').addEventListener('input',e=>{const k=e.target.dataset.d;if(k==='qty'||k==='unit'){const v=Math.round(nv($('d_qty').value)*nv($('d_unit').value));if(v>0)$('am').value=v}calcForm()});
$('am').addEventListener('input',calcForm);
$('addpart').onclick=()=>{if(parts.length>=40)return;if(T().members.length<2){msg('emsg','先加入至少 2 個人');return}parts.push({n:'',a:'',to:new Set(),o:0});drawParts();const i=$('parts').querySelector(`[data-pn="${parts.length-1}"]`);jumpTo(i)};
$('solo').onclick=()=>{T().members.forEach(m=>parts.push({n:'',a:'',to:new Set([m.id]),o:1}));drawParts();const i=$('parts').querySelector('.solo [data-pa]');jumpTo(i)};
$('parts').addEventListener('input',e=>{const d=e.target.dataset;if(d.pn!==undefined)parts[d.pn].n=e.target.value;if(d.pa!==undefined)parts[d.pa].a=e.target.value;calcForm()});
$('parts').addEventListener('click',e=>{const d=e.target.dataset;if(d.px!==undefined){parts.splice(+d.px,1);drawParts()}else if(d.pt!==undefined){const t=parts[d.pt].to;t.has(d.m)?t.delete(d.m):t.add(d.m);e.target.classList.toggle('on',t.has(d.m));calcForm()}});""")
rep("script", "$('adde').onclick=()=>{const S=T(),amt=num('am');msg('emsg','');", "$('adde').onclick=()=>{const S=T(),F=formNow(),amt=F.e>0?F.amt:0;msg('emsg','');")
rep("script", " if(!sel.size){msg('emsg','至少選一個人分攤');return}", r""" const ps=realParts(),sp=ps.reduce((a,p)=>a+p.a,0);
 if(parts.some(p=>!p.o&&p.n.trim()&&!(nv(p.a)>0))){msg('emsg','分開算的項目還沒填多少錢；不需要的話按 × 移除');return}
 const no=ps.find(p=>!p.to.length);if(no){msg('emsg',`「${no.n||'分開算的項目'}」還沒選算誰的`);return}
 if(sp>F.b+.5){msg('emsg','分開算的金額加起來比帳單還多，請檢查一下');return}
 if(!sel.size&&!(ps.length&&F.b-sp<=.5)){msg('emsg',ps.length?`還剩 ${fmt(F.b-sp)} 元沒有人分，請選由誰平分`:'至少選一個人分攤');return}
 const to=S.members.map(m=>m.id).filter(id=>sel.size?sel.has(id):ps.some(p=>p.to.includes(id))),dd=packD();
 if(dd.length>6000){msg('emsg','分開算的項目太多了，請拆成兩筆記');return}""")
rep("script", "to:S.members.map(m=>m.id).filter(id=>sel.has(id)),t:old?old.t:undefined};", "to,t:old?old.t:undefined};if(dd)x.d=dd;")
rep("script", "$('am').value=x.amt;sel=new Set(x.to);drawMembers();", "$('am').value=x.amt;sel=new Set(x.to);loadExtra(x);drawMembers();")
rep("script", "已填好，按「記下這筆」`};", "已填好，按「記下這筆」`;calcForm()};")

# ---------- 說明文字
a = SP["article"].index("<h3>有人只吃一部分怎麼辦？</h3>"); b = SP["article"].index("<h3>油錢怎麼記？</h3>")
SP["article"] = SP["article"][:a] + """<h3>有人喝酒、有人不喝，怎麼分？</h3><p>先填整張帳單的總金額，按「🍜 餐費」，再按「＋ 有人要分開算」，填酒錢多少、選有喝的人。剩下的錢會自動由大家平分。例如 4 個人吃了 3,000 元，其中 800 元的酒只有 2 個人喝，喝酒的人每人付 950 元，沒喝的每人付 550 元。</p>
<h3>餐點是各點各的怎麼辦？</h3><p>按「🍜 餐費」，再按「各點各的」，每個人會有自己的一格，填他點了多少錢就好。一起吃的小菜不用填，會自動由大家平分。</p>
<h3>餐廳有收服務費怎麼算？</h3><p>按「🍜 餐費」，總金額裡已經有服務費就選「已含」，還沒加就選「另加」。預設是 10%，店家收的不一樣可以直接改數字。有分開算的項目時，填菜單上的價錢就好，服務費會照每個人吃的比例加上去。</p>
""" + SP["article"][b:]
rep("article", "沒有收據的話，展開「用里程估算油錢」。", "沒有收據的話，按「⛽ 油錢」後展開「用里程估算油錢」。")
