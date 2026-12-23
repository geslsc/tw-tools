# v34：提醒移到名稱正下方、以前的紀錄放到另一格比、在哪看到改用點的
S34 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep34(k, a, b, n=1):
    assert S34[k].count(a) == n, (S34[k].count(a), a[:80])
    S34[k] = S34[k].replace(a, b)
CSS += """.net{margin-top:9px;background:#f4f6f8;border-radius:12px;padding:9px 11px}.nr{display:flex;gap:8px}.nr>div{flex:1.5;min-width:0}.nr .shw{flex:1}.net label{margin:0 0 4px;font-size:14px;color:var(--muted)}.net input{margin-top:0}.lk{display:flex;align-items:center;gap:10px;margin-top:7px}.lk a{font-weight:700;padding:8px 0}.sto .lkbt{display:block;background:none;border:0;color:var(--muted);font-size:14px;font-weight:600;text-decoration:underline;padding:8px 0 2px;min-height:40px;text-align:left}.item .sugbox[data-sb] .mem{margin-bottom:10px}.lkb small{display:block;color:var(--muted);font-size:13px;margin-top:3px}
.item .sugbox[data-sb] .mem{margin:8px 0 10px;padding:9px 11px}.mem .put{background:#1f6b32;color:#fff}.mem .okp{color:#1f6b32;font-weight:700;margin-top:5px}
.vbx{margin-top:8px;border-radius:12px;padding:9px 12px;background:#f0faf3;font-size:14.5px;line-height:1.5}.vbx:empty,.fbx:empty{display:none}.vbx .vd{font-weight:700;font-size:16px}.vbx .vd.up{color:#a84300}.vbx .vd.dn{color:#1f6b32}
.fbx button{margin-top:8px;min-height:40px;font-size:14.5px;padding:6px 12px}
.sto{margin-top:12px}.sto .dt{font-size:14.5px;color:var(--muted);margin-bottom:6px}.sto .sg{font-size:13px;color:var(--muted);margin:10px 0 5px}.sto input{margin-top:8px}
"""
# ---------- 在哪看到：點一下就好
rep34("script", "function drawItems(){", r"""const SG=[['超市、量販',['全聯','家樂福','好市多','大潤發','美廉社']],['超商',['7-11','全家','萊爾富','OK 超商']],['網購',['蝦皮','momo','PChome','酷澎','Yahoo 購物','露天','東森購物','淘寶','Amazon','品牌官網']],['書店',['博客來','誠品','金石堂','讀冊','二手書店']],['3C、家電',['燦坤','全國電子','順發','原價屋','Apple']],['藥妝、生活用品',['屈臣氏','康是美','寶雅']],['市場、店家',['傳統市場','夜市','百貨公司','雜貨店','藥局']],['國外',['日本 松本清','日本 唐吉訶德','韓國 Olive Young','免稅店']]],SGA=SG.flatMap(g=>g[1]);
const SGT={book:['博客來','誠品','金石堂','讀冊','momo','蝦皮'],tech:['momo','PChome','蝦皮','燦坤','全國電子','好市多'],'':['全聯','家樂福','7-11','全家','好市多','蝦皮']};
const HOST=[[/shopee|shp\.ee/,'蝦皮'],[/momo/,'momo'],[/pchome/,'PChome'],[/coupang/,'酷澎'],[/ruten/,'露天'],[/yahoo/,'Yahoo 購物'],[/etmall/,'東森購物'],[/books\.com\.tw/,'博客來'],[/eslite/,'誠品'],[/kingstone/,'金石堂'],[/taaze/,'讀冊'],[/taobao|tmall/,'淘寶'],[/amazon|amzn/,'Amazon'],[/tkec|tk3c/,'燦坤'],[/elifemall/,'全國電子'],[/sunfar/,'順發'],[/coolpc/,'原價屋'],[/apple\.com/,'Apple'],[/costco/,'好市多'],[/carrefour/,'家樂福'],[/watsons/,'屈臣氏'],[/cosmed/,'康是美'],[/poya/,'寶雅']];
const NET=new Set([...SG[2][1],'博客來','誠品','金石堂','讀冊','燦坤','全國電子','順發','原價屋','Apple']),netOf=x=>NET.has(x.st)||!!x.url||!!x.sp||/購物|商城|網|\.[a-z]{2}/i.test(x.st||'');
const urlOf=t=>{const m=String(t||'').match(/https?:\/\/[^\s"'<>]+/i);if(!m)return '';try{return new URL(m[0]).href.slice(0,500)}catch(_){return ''}},hostSt=u=>{try{const h=new URL(u).hostname.toLowerCase();return (HOST.find(p=>p[0].test(h))||[0,h.replace(/^(www|m)\./,'').slice(0,20)])[1]}catch(_){return ''}};
const stT=r=>[r.st,r.sp].filter(Boolean).join(' ');
const allH=()=>{try{return H}catch(_){try{const h=JSON.parse(localStorage.getItem('twtools:uph')||'[]');return Array.isArray(h)?h.filter(r=>r&&r.id):[]}catch(__){return []}}};
function myStores(sc){const m=[],add=s=>{s=String(s||'').trim();if(s&&!m.includes(s))m.push(s)},hs=[...allH()].sort((a,b)=>b.t-a.t);S.items.filter(x=>x.stt).sort((a,b)=>b.stt-a.stt).forEach(x=>add(x.st));if(sc)hs.filter(r=>r.sc===sc).forEach(r=>add(r.st));else hs.forEach(r=>add(r.st));return m}
function storeHTML(x,i){const sc=(i==='q'?guessOf(x.n)||x.sc:S.sc)||'',b=s=>`<button type="button" data-sto="${esc(s)}" class="${x.st===s?'on':''}">${x.st===s?'✓ ':''}${esc(s)}</button>`,t2=sc==='book'||sc==='tech',mine=myStores(t2?sc:''),hd=h=>`<div class="sto" data-sw="${i}"><div class="dt">🏪 在哪看到？${h}</div>`;let net='';
 if(x.st&&netOf(x)){const sp=[...new Set(allH().filter(r=>r.st===x.st&&r.sp&&r.sp!==x.sp).sort((a,b)=>b.t-a.t).map(r=>r.sp))].slice(0,4);net=`<div class="net"><div class="nr"><div><label>哪個賣場？</label><input data-k="sp" data-r="sp" value="${esc(x.sp||'')}" maxlength="24" placeholder="選填，例如 小明書坊"></div><div class="shw"><label>運費</label><input data-k="sh" data-r="sh" inputmode="decimal" maxlength="6" value="${esc(x.sh||'')}" placeholder="免運免填"></div></div>${sp.length?`<div class="dlc" style="margin-top:7px">${sp.map(s=>`<button type="button" data-shop="${esc(s)}">${esc(s)}</button>`).join('')}</div>`:''}${x.url?`<div class="lk"><a href="${esc(x.url)}" target="_blank" rel="noopener noreferrer">🔗 打開商品頁</a><button type="button" class="plain" data-urlx="1">移除網址</button></div>`:x.lk?'':'<button type="button" class="plain lkbt" data-lk="1">🔗 貼上商品網址，下次直接打開</button>'}</div>`}
 const lk=x.lk&&!x.url?`<div class="lkb"><input data-ur="1" inputmode="url" autocomplete="off" placeholder="長按這裡，貼上商品網址" aria-label="商品網址"><small>會自動認出是哪個網站</small></div>`:'';
 if(x.st&&!x.sm&&!x.so)return `${hd('')}<div class="dlc">${b(x.st)}<button type="button" class="mo" data-stm="1">換一家</button></div>${lk}${net}</div>`;
 const top=[...new Set([...mine.slice(0,5),...SGT[t2?sc:'']])].slice(0,t2?8:7);if(x.st&&!top.includes(x.st)&&!x.so)top.unshift(x.st);const typed=mine.concat(t2?myStores(''):[]).filter((s,k,a)=>a.indexOf(s)===k&&!SGA.includes(s)&&!top.includes(s)).slice(0,12);
 return `${hd(mine.length?'你常選的排在前面':'點一下就好')}<div class="dlc">${top.map(b).join('')}${x.sm?'':'<button type="button" class="mo" data-stm="1">更多 ▾</button>'}<button type="button" class="mo" data-lk="1">🔗 貼網址</button><button type="button" class="mo" data-stx="1">✏️ 自己打</button></div>${lk}${x.sm?(typed.length?`<div class="sg">你打過的</div><div class="dlc">${typed.map(b).join('')}</div>`:'')+SG.map(g=>{const r=g[1].filter(s=>!top.includes(s));return r.length?`<div class="sg">${g[0]}</div><div class="dlc">${r.map(b).join('')}</div>`:''}).join(''):''}${x.so?`<input data-k="st" data-r="st" value="${esc(x.st||'')}" placeholder="例如 巷口水果攤，打一次下次就能點" maxlength="20" aria-label="在哪看到">`:''}${net}</div>`}
function stoRe(w,x,i,f){const t=document.createElement('div');t.innerHTML=storeHTML(x,i);const n=t.firstElementChild;w.replaceWith(n);if(f){const e=n.querySelector(f);if(e)e.focus({preventScroll:true})}}
function storeTap(b,x,i){const w=b.closest('.sto'),d=b.dataset;let f='';if(d.sto!==undefined){const on=x.st===d.sto;x.sp=x.sh=x.url='';x.st=on?'':d.sto;x.stt=on?0:Date.now();x.sm=on&&x.sm?1:0;x.so=0;x.lk=0}else if(d.stm!==undefined)x.sm=1;else if(d.stx!==undefined){x.so=1;x.sm=x.lk=0;if(SGA.includes(x.st)){x.st='';x.sp=x.sh=x.url=''}f='[data-k="st"]'}else if(d.lk!==undefined){x.lk=1;f='[data-ur]'}else if(d.shop!==undefined)x.sp=d.shop;else if(d.urlx!==undefined){x.url='';x.lk=0}else return false;
 stoRe(w,x,i,f);return true}
// 貼上網址：認出是哪個網站，順便選好在哪看到
function urlIn(e,x,i){const u=urlOf(e.target.value);if(!u)return false;const st=hostSt(u);if(st&&st!==x.st){x.st=st;x.sp='';x.sh=''}x.url=u;x.stt=Date.now();x.lk=x.sm=x.so=0;stoRe(e.target.closest('.sto'),x,i);return true}
function drawItems(){""")
_a = S34["script"].index('<input data-k="st" list="stlist"'); _b = S34["script"].index('<label style="margin:9px 0 4px', _a)
S34["script"] = S34["script"][:_a] + "${storeHTML(x,i)}" + S34["script"][_b:]
rep34("script", "＋ 在哪買、特價到哪天", "🏪 在哪看到、特價到哪天")
rep34("script", """const st=$('items').querySelector(`.item[data-i="${t.dataset.more}"] [data-k="st"]`);if(st)st.focus();return}""", "return}")
_a = S34["script"].index('<div class="two2"><div><label for="rs">'); _b = S34["script"].index('<div><label for="ru">', _a)
S34["script"] = S34["script"][:_a] + '${storeHTML(x,"q")}<div class="two2">' + S34["script"][_b:]
rep34("script", "const b=e.target.closest('button,[data-big]');if(!b)return;const d=b.dataset;", "const b=e.target.closest('button,[data-big]');if(!b)return;const d=b.dataset;if(QX&&b.closest('.sto')){storeTap(b,QX,'q');return}")
S34["body"] = S34["body"].replace("搜尋商品名稱或在哪買", "搜尋商品名稱或在哪看到")
# ---------- 提醒：放在名稱正下方；跟以前比的結果放在算出來的單價下面
rep34("script", """<div class="pv" data-pv="${i}"></div><div class="sugbox" data-sb="${i}"></div></div>`}""", """<div class="pv" data-pv="${i}"></div><div class="vbx" data-vb="${i}" role="status"></div></div>`}""")
rep34("script", """>移除</button>`:''}</div>
<div class="pq">""", """>移除</button>`:''}</div><div class="sugbox" data-sb="${i}"></div>
<div class="pq">""")
rep34("script", """aria-label="有幾入"><i>入</i></div></div></div>
<div class="dl">${dealHTML(x,i)}""", """aria-label="有幾入"><i>入</i></div><div class="fbx" data-fb="${i}"></div></div></div>
<div class="dl">${dealHTML(x,i)}""")
rep34("script", "if(h)h.after($('gs'))}", "if(h)(h.parentNode.querySelector('[data-sb]')||h).after($('gs'))}")
_a = S34["script"].index("function memHTML("); _b = S34["script"].index("const sugAll=", _a)
S34["script"] = S34["script"][:_a] + r"""function prodFor(x){return x.pid&&prodOf(x.pid,x.id)||prodOf(pidFind(x.n,grp(x.u),x.id)||'-',x.id)}
function putAt(i){const j=S.items.findIndex((y,k)=>k!==i&&!y.p&&!y.q&&!y.n);return j>=0?j:S.items.length<8?S.items.length:-1}
function putHTML(P,i){const k=S.items.findIndex((y,j)=>j!==i&&y.src&&P.rs.some(r=>r.id===y.src));if(k>=0)return ['',`<div class="okp">✓ 已放到商品 ${L[k]} 一起比，你打的都還在</div>`];const j=putAt(i);return [j<0?'':`<button type="button" class="put" data-put="${P.low.id}">放到商品 ${L[j]} 一起比</button>`,'']}
function verdict(x,r,P){if(!P||!r||r.err||gR(P.low)!==r.g)return '';const s=x.src&&H.find(h=>h.id===x.src);if(s&&+s.p===+x.p&&+s.q===+x.q)return '';const b=P.low,c=r.cost/r.base,d=(c/upR(b)-1)*100;
 let v=d<-.5?`<div class="vd dn">🎉 比你看過的都便宜！省 ${fmt(-d,0)||1}%</div>`:d<=.5?'<div class="vd dn">👍 跟你看過的最低價一樣</div>':`<div class="vd up">比你看過的最低價貴 ${d<1?'不到 1':fmt(d,0)}%${stale(b)?'（那次是特價）':''}</div>`;
 if(d>.5&&stale(b)&&P.fresh&&P.fresh!==b){const e=(c/upR(P.fresh)-1)*100;v+=`<div>跟平常的 ${P.pr(P.fresh)} 元比：${e<-.5?`便宜 ${fmt(-e,0)||1}%`:e<=.5?'差不多':`貴 ${fmt(e,0)||1}%`}</div>`}return v}
function renderSug(i){const q=k=>$('items').querySelector(`[data-${k}="${i}"]`),box=q('sb'),x=S.items[i];if(!box||!x)return;const set=(e,h)=>{if(e&&e._h!==h){e.innerHTML=h;e._h=h}},P=prodFor(x);
 set(q('vb'),verdict(x,one(x,i),P));
 const f=P&&P.rs[0];set(q('fb'),f&&!x.q&&!x.src?`<button type="button" class="ghost" data-fillq="${f.id}">跟上次一樣 ${esc(String(f.q))} ${UM[f.u][1]}${pkOf(f)>1?' × '+pkOf(f)+' 入':''}</button>`:'');
 if(x.src){set(box,'');return}
 if(P){const [b,k]=putHTML(P,i);set(box,`<div class="mem"><div>📒 記過 ${P.rs.length} 次，最低 <b>${P.pl} ${P.pr(P.low)} 元</b><br>${where(P.low)} ${tagR(P.low)}</div>${k}${b}<button type="button" class="ghost" data-pd="${P.pid}">看以前的價格</button></div>`);return}
 const seen=new Set(),hs=findHist(x.n+' '+(x.ocr||''),x.id,1).filter(r=>!(x.np||[]).includes(r.pid)&&!seen.has(r.pid)&&seen.add(r.pid)).slice(0,2);
 set(box,hs.map(h=>{const P=prodOf(h.pid,x.id);if(!P)return '';const [b,k]=putHTML(P,i);return `<div class="mem"><div>📒 之前記過「<b>${esc(P.n)}</b>」<br>最低 ${P.pl} ${P.pr(P.low)} 元・${where(P.low)} ${tagR(P.low)}</div>${k}${b}<button type="button" class="ghost" data-same="${P.pid}">是同一個</button><button type="button" class="plain" data-nos="${P.pid}">不是</button></div>`}).join(''))}
""" + S34["script"][_b:]
rep34("script", "function addFromHist(id){const r=H.find(h=>h.id===id);if(!r)return;let i=S.items.findIndex(x=>!x.p&&!x.q&&!x.n);", "function addFromHist(id,from){const r=H.find(h=>h.id===id);if(!r)return;let i=from===undefined?S.items.findIndex(x=>!x.p&&!x.q&&!x.n):putAt(from);")
rep34("script", " if(d.fillq!==undefined){", r""" if(b0(t,x,i))return;
 if(d.put!==undefined){const r=H.find(h=>h.id===d.put);if(!r)return;if(!x.q)x.u=r.u;const hd=()=>$('items').querySelector(`.item[data-i="${i}"] .hd`),y=hd().getBoundingClientRect().top;addFromHist(d.put,i);renderSug(i);msg('');scrollBy(0,hd().getBoundingClientRect().top-y);return}
 if(d.fillq!==undefined){""")
rep34("script", "const sugAll=", "const b0=(t,x,i)=>{if(!t.closest('.sto')||!storeTap(t,x,i))return false;if(!S.sc&&!S.items.some(filled)&&SG[3][1].includes(x.st)){S.sc='book';setG('c');drawScenes();syncU();$('gs').textContent='看你選書店，先幫你用「本」來比。不對的話按「換一種」。'}calc();schedSave();return true};\nconst sugAll=")
for k in ("body", "article"):
    S34[k] = S34[k].replace("填在哪買", "選在哪看到")

# ---------- 網購：賣場、運費（算進單價）、網址
for f in ("if(!d.r)return;",): pass
rep34("script", "const NETX=0;", "") if "const NETX=0;" in S34["script"] else None
rep34("script", "img:'',st:'',ocr:''});", "img:'',st:'',sp:'',sh:'',url:'',ocr:''});")
rep34("script", "function one(x,i){const q=parseFloat(x.q),", "const dq=x=>x.u==='ben'||x.u==='jian',qv=x=>{const q=parseFloat(x.q);return q>0?q:dq(x)&&!String(x.q||'').trim()?1:q},shOf=x=>{const s=parseFloat(x.sh);return s>0&&s<1e6&&netOf(x)?s:0};\nfunction one(x,i){const q=qv(x),")
rep34("script", "const c=x.c||'TWD',fx=rateOf(c);", "const sh=shOf(x);if(sh){cost+=sh;txt+=`，含運費 ${fmt(sh)}`}const c=x.c||'TWD',fx=rateOf(c);")
rep34("script", "ptxt,cur:c}}", "ptxt,cur:c,sh}}")
rep34("script", "n=r.cnt*r.pk,q=+x.q*n,", "n=r.cnt*r.pk,q=qv(x)*n,")
rep34("script", "(r.cnt>1||r.pk>1||x.k==='off'?`${r.cnt>1?r.how:'付'} ${r.ptxt}，", "(r.cnt>1||r.pk>1||x.k==='off'||r.sh?`${r.cnt>1?r.how:'付'} ${r.ptxt}${r.sh?'（含運費）':''}，")
rep34("script", "filled=x=>parseFloat(x.q)>0,", "filled=x=>parseFloat(x.q)>0||(x.u==='ben'||x.u==='jian')&&parseFloat(x.p)>0,")
rep34("script", ":parseFloat(x.p),q=parseFloat(x.q);", ":parseFloat(x.p),q=qv(x);")
rep34("script", "+o.q!==q||(o.st||'')!==(x.st||'').trim()||", "+o.q!==q||(o.st||'')!==(x.st||'').trim()||(o.sp||'')!==(x.sp||'').trim()||shOf(o)!==shOf(x)||")
rep34("script", "&&(s.st||'')===(x.st||'')&&", "&&(s.st||'')===(x.st||'')&&(s.sp||'')===(x.sp||'')&&shOf(s)===shOf(x)&&")
rep34("script", "pkOf(o)===rec.pk&&", "pkOf(o)===rec.pk&&(o.sp||'')===rec.sp&&(o.sh||'')===rec.sh&&(o.url||'')===rec.url&&")
rep34("script", "st:(x.st||'').trim(),", "st:(x.st||'').trim(),sp:(x.sp||'').trim(),sh:shOf(x)?String(shOf(x)):'',url:urlOf(x.url),", 2)
rep34("script", "q:parseFloat(x.q)||0,pk:pkOf(x)", "q:qv(x)||0,pk:pkOf(x)")
rep34("script", "st:r.st||'',ocr:r.ocr||''};", "st:r.st||'',sp:r.sp||'',sh:r.sh?String(r.sh):'',url:urlOf(r.url),ocr:r.ocr||''};")
rep34("script", "const where=r=>[r.st?esc(r.st):'',", "const where=r=>[esc(stT(r)),")
rep34("script", "${r.st?'・'+esc(r.st):''}<br>", "${stT(r)?'・'+esc(stT(r)):''}<br>")
rep34("script", "${dealT(r)}</div><button type=\"button\" class=\"plain\" data-ed", "${dealT(r)}${shOf(r)?'・運費 '+fmt(shOf(r)):''}${urlOf(r.url)?`<br><a href=\"${esc(urlOf(r.url))}\" target=\"_blank\" rel=\"noopener noreferrer\">🔗 打開商品頁</a>`:''}</div><button type=\"button\" class=\"plain\" data-ed")
rep34("script", "r.n+' '+(r.st||'')+' '+", "r.n+' '+stT(r)+' '+")
rep34("script", "function findHist(text,exId){", "function findHist(text,exId,all){")
rep34("script", "&&!inUse.has(r.id)", "&&(all||!inUse.has(r.id))")
rep34("script", "if(!it||!k||e.target.type==='checkbox'||e.target.tagName==='SELECT')return;", "if(it&&e.target.dataset.ur){if(urlIn(e,S.items[+it.dataset.i],+it.dataset.i)){save();calc()}return}if(!it||!k||e.target.type==='checkbox'||e.target.tagName==='SELECT')return;")
rep34("script", "if(!x)return;if(d.r)x[d.r]=e.target.value;", "if(!x)return;if(d.ur){if(urlIn(e,x,'q'))recPv();return}if(d.r)x[d.r]=e.target.value;")
rep34("script", "{storeTap(b,QX,'q');return}", "{storeTap(b,QX,'q');recPv();return}")
# 以前的紀錄如果含運費，換到別的地方就不帶
# ---------- 書、3C
rep34("script", "['time','次','c',1]", "['time','次','c',1],['ben','本','c',1],['jian','件','c',1]")
rep34("script", "tip:'牙刷、刮鬍刀片、電池都能比，單位可以改成「支」「顆」「片」。'},", """tip:'牙刷、刮鬍刀片、電池都能比，單位可以改成「支」「顆」「片」。'},
 {id:'book',e:'📚',n:'書、漫畫、雜誌',u:'ben',ex:['網路書店','實體書店','二手'],tip:'同一本書比價格，記得版本要一樣（新書、二手、電子書）。網購有運費就填在「在哪看到」裡，會一起算。'},
 {id:'tech',e:'🎧',n:'3C、家電',u:'jian',ex:['耳機 momo','耳機 門市','耳機 蝦皮'],tip:'比之前先看型號、容量、顏色一不一樣，還有保固：公司貨和平行輸入的保固常常不同。'},""")
rep34("script", "const TOP=['milk','snack','veg','meat','wash','tissue'],SN={", "const TOP=['milk','snack','veg','meat','wash','tissue','book','tech'],SN={book:'書',")
rep34("script", "daily:'pc'};", "daily:'pc',book:'ben',tech:'jian'};")
rep34("script", "const GUESS=[", "const GUESS=[['tech',/手機|iphone|ipad|macbook|airpods|平板|筆電|電腦|耳機|充電|行動電源|傳輸線|滑鼠|鍵盤|螢幕|相機|鏡頭|記憶卡|隨身碟|硬碟|ssd|switch|ps5|xbox|遊戲片|喇叭|藍牙|路由器|印表機|電視|冷氣|冰箱(?!除臭)|洗衣機(?!槽|清)|除濕機|清淨機|吸塵器|掃地機|吹風機|電風扇|氣炸鍋|電鍋|微波爐|烤箱|快煮壺|咖啡機/i],['book',/書(?!包|桌|架|櫃|店|籤|套)|小說|漫畫|雜誌|繪本|字典|課本|題庫|考古題|食譜|文庫|第\\s*\\d+\\s*[集冊卷]/],")
rep34("script", "`<button type=\"button\" data-dl=\"${k}\" data-di=\"${i}\" class=\"${on?'on':''}\">${on?'✓ ':''}${t}</button>`,std=", "`<button type=\"button\" data-dl=\"${k}\" data-di=\"${i}\" class=\"${on?'on':''}\">${on?'✓ ':''}${t}</button>`,bk=dq(x),std=")
rep34("script", "const ex=x.dm||oth||['any','add','off'].includes(x.k);", "const ex=x.dm||oth||['any','add'].includes(x.k)||!bk&&x.k==='off';")
rep34("script", "<div class=\"dlc\">${DL.map(d=>b(", "<div class=\"dlc\">${bk?b('off','打折',x.k==='off'):''}${DL.filter(d=>!bk||ex||d[0]==='1+1'||x.v===d[0]).map(d=>b(")
rep34("script", "+b('off','全部打折',x.k==='off')+", "+(bk?'':b('off','全部打折',x.k==='off'))+")
rep34("script", "placeholder=\"例如 500\" aria-label=\"一入多少\"", "placeholder=\"${dq(x)?'1':'例如 500'}\" aria-label=\"一入多少\"")
rep34("script", "if(e)e.innerHTML=unitOpts(x)});", "if(e){e.innerHTML=unitOpts(x);const q=e.parentNode.querySelector('[data-k=\"q\"]');if(q)q.placeholder=dq(x)?'1':'例如 500';const w=e.closest('.item').querySelector('.dl');if(w&&w.dataset.bk!==String(dq(x))){w.dataset.bk=String(dq(x));w.innerHTML=dealHTML(x,i)}}});")
rep34("script", "f&&!x.q&&!x.src?", "f&&!x.q&&!x.src&&!(dq(f)&&+f.q===1&&pkOf(f)===1)?")
S34["script"] = S34["script"].replace('maxlength="20" aria-label="商品 ${L[i]} 名稱"','maxlength="40" aria-label="商品 ${L[i]} 名稱"').replace('data-r="n" maxlength="20"','data-r="n" maxlength="40"').replace('id="rnn" maxlength="20"','id="rnn" maxlength="40"')
rep34("script", "sT=setTimeout(()=>renderSug(i),350)", "sT=setTimeout(()=>sugAll(),350)")
rep34("script", "，拿到 ${r.cnt>1&&r.pk>1", "${n===1&&q===1?'':`，拿到 ${r.cnt>1&&r.pk>1")
rep34("script", "共 ${fmt(q,q%1?1:0)} ${u}<br>`", "共 ${fmt(q,q%1?1:0)} ${u}`}<br>`")
rep34("script", "syncU();setTimeout(()=>sugAll(),0);", "syncU();setTimeout(()=>{drawPv();sugAll()},0);")
rep34("script", " if(S.items.some(filled)||S.ug){g.innerHTML=", " if(S.items.some(filled)&&S.items.filter(filled).every(x=>grp(x.u)===grp(s.u))&&!dq({u:s.u})){S.sc=id;drawScenes();syncU();g.textContent='';save();return}\n if(S.items.some(filled)||S.ug){g.innerHTML=")
