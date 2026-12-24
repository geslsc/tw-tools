# v57：「記價格」：看到先記、下次特價就知道是不是真的便宜；固定拍照按鈕；檔期、買過、補以前的日期
S57 = S56
def rep57(k, a, b, n=1):
    assert S57[k].count(a) == n, (S57[k].count(a), a[:80]); S57[k] = S57[k].replace(a, b)
rep57("body", '🔍 比價格<small>看哪一個最便宜</small>', '🔍 比價格<small>現在買哪個便宜</small>')
rep57("body", '<small>先記下來、查以前的</small>', '<small>下次特價，就知道是不是真的便宜</small>')
rep57("article", "在「幫我記價」按「拍照記價」，拍標價或選網購截圖", "按最下面的「拍照記價」，拍標價；網購的按「選截圖」")
for k in ("body", "script", "article"): S57[k] = S57[k].replace("幫我記價", "記價格")
rep57("body", '<p class="sub" style="margin:0 0 10px">逛街看到先記下來，下次就知道是不是真的便宜。</p>', '<div id="ask"></div>')
HQ = '<div id="hqw"><input type="search" id="hq" placeholder="搜尋商品名稱或在哪看到" aria-label="搜尋記過的價格"></div>'
rep57("body", HQ, ""); rep57("body", '<div id="ask"></div>', '<div id="ask"></div>' + HQ.replace("搜尋商品名稱或在哪看到", "打名稱，例如 PS5"))
rep57("body", '<button type="button" class="cam" id="qcam">📷 拍照記價</button>', '<button type="button" class="cam" id="qcam">📷 用照片記</button>')
rep57("body", '<input type="file" id="qf" accept="image/*" hidden>', '<input type="file" id="qf" accept="image/*" hidden><input type="file" id="qfc" accept="image/*" capture="environment" hidden>')
rep57("body", '<div class="pbo" id="pbo" hidden>', '<div class="snap" id="snap" hidden><button type="button" class="cam" id="sncam">📷 拍照記價</button><button type="button" id="snpic">🖼️ 選截圖</button></div><div class="pbo" id="pbo" hidden>')
rep57("body", "紀錄會自動記在這支手機裡，不會傳到我們這邊。", "紀錄只存在這支手機裡，不會傳到我們這邊。放久了可能會不見，記得傳一份給自己。")
rep57("script", "$('hqw').hidden=ps.length<4&&!q;", "$('hqw').hidden=!ps.length&&!q;drawAsk(ps.length);$('vbook').classList.toggle('fnd',!!q);")
rep57("script", "ps.length?'找不到符合的商品。':", "ps.length?`還沒記過「${esc(q)}」。先記下來，下次就能比。<br><button type=\"button\" class=\"ghost\" data-nn=\"1\" style=\"margin-top:10px\">✏️ 記下「${esc(q.slice(0,12))}」</button>`:")
rep57("script", "還沒有記過商品。在「比價格」填好名稱、價格和數量，也會自動記到這裡。", "在「比價格」填好名稱、價格和數量，也會自動記到這裡。")
rep57("script", "$('qcam').onclick=()=>{$('qf').value='';$('qf').click()};", """$('qcam').onclick=$('snpic').onclick=()=>{$('qf').value='';$('qf').click()};$('sncam').onclick=()=>{$('qfc').value='';$('qfc').click()};
if(matchMedia('(pointer:coarse)').matches){$('snap').hidden=false;document.body.classList.add('snapon');let kbT=0;document.addEventListener('focusin',e=>{clearTimeout(kbT);if(e.target.matches('input:not([type=checkbox]):not([type=file]),textarea'))document.body.classList.add('kb')});document.addEventListener('focusout',()=>{clearTimeout(kbT);kbT=setTimeout(()=>document.body.classList.remove('kb'),600)})}
$('vbook').addEventListener('click',e=>{if(e.target.closest('[data-nn]'))openRec(null,{n:$('hq').value.trim().slice(0,40)})});""")
rep57("script", "$('qf').addEventListener('change',async e=>{", "['qf','qfc'].forEach(q=>$(q).addEventListener('change',async e=>{")
rep57("script", "$('pbb').prepend(s)});", "$('pbb').prepend(s)}));")
rep57("script", "openRec({...r,rd:1});", "setV('book');openRec({...r,rd:1});")
rep57("script", "function drawHist(){", r"""// ---------- 檔期：照日期先猜，記的人可以改
const CNYD={2023:[1,22],2024:[2,10],2025:[1,29],2026:[2,17],2027:[2,6],2028:[1,26],2029:[2,13],2030:[2,3],2031:[1,23],2032:[2,11],2033:[1,31],2034:[2,19],2035:[2,8],2036:[1,28]};
const EVS=['過年','母親節','618','開學','週年慶','雙 11','黑色星期五','雙 12','聖誕節'];
function evDay(t){const d=new Date(t),k=(d.getMonth()+1)*100+d.getDate(),c=CNYD[d.getFullYear()];if(c){const n=Math.round((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())-Date.UTC(d.getFullYear(),c[0]-1,c[1]))/864e5);if(n>=-21&&n<=7)return '過年'}
 return k>=425&&k<=514?'母親節':k>=610&&k<=620?'618':k>=820&&k<=910?'開學':k>=1001&&k<=1031?'週年慶':k>=1101&&k<=1112?'雙 11':k>=1120&&k<=1130?'黑色星期五':k>=1205&&k<=1213?'雙 12':k>=1218&&k<=1226?'聖誕節':''}
const evOf=r=>r.ev==='-'?'':EVS.includes(r.ev)?r.ev:evDay(r.t);
const yrT=t=>{const y=new Date(t).getFullYear(),n=new Date().getFullYear();return y===n?'今年':y===n-1?'去年':y+' 年'},whenT=r=>{const d=new Date(r.t),e=evOf(r);return dayN(r.t)<31&&!e?ago(r.t):yrT(r.t)+(e?(/^\d/.test(e)?' ':'')+e:' '+(d.getMonth()+1)+' 月')},wAt=r=>whenT(r)+(stT(r)?'，'+esc(stT(r)):'');
const b1=P=>P.rs[0].base/(P.rs[0].cnt||1),pk1=P=>{const r=P.rs[0],k=pkOf(r);return +r.q===1&&k===1&&gR(r)[0]==='c'?'':`${esc(String(+r.q))} ${UM[r.u]?UM[r.u][1]:''}${k>1?' × '+k+' 入':''}`},pp=(P,r)=>fmt(upR(r)*b1(P),b1(P)*upR(r)<100?1:0);
function nowV(P,v){const b=b1(P),c=v/b,U=P.rs.map(upR),n=U.length,k=U.filter(u=>u<c*.995).length,lo=upR(P.low),d=Math.abs(c-lo)*b,m=fmt(d,d<100?1:0),L=P.rs[0];let t,s='',g=1;
 if(Math.abs(c/lo-1)<=.005)t='👍 跟你記過的最低價一樣';else if(!k){t='🎉 比你記過的都便宜！';s=`比之前最低的少 ${m} 元`}else{s=`比最低的貴 ${m} 元`;if(n>=4&&k===1)t='👍 是你記過第 2 低的';else if(n>=6&&k===2)t='👍 是你記過第 3 低的';else{t=n===1?'比上次看到的貴':'🤔 不算便宜';g=0}}
 return `<div class="nv${g?' g':''}"><b>${t}</b>${s?`<span>${s}</span>`:''}${n<3?`<small>才記過 ${n} 次，先參考就好。</small>`:''}<button type="button" class="full" data-nowp="${P.pid}">記下今天 ${fmt(v,v%1?1:0)} 元</button></div>`}
function sumH(P){const L=P.rs[0],bt=P.rs.find(r=>r.bt),un=P.rs.filter(r=>!evOf(r)&&!promo(r)).map(upR).sort((a,b)=>a-b),row=(a,p,w)=>`<div class="sr"><span>${a}</span><b>${p} 元</b><span>${w}</span></div>`,pk=pk1(P);
 return `<div class="now"><label for="nowp">今天賣多少？${pk?`<small>（同樣 ${pk}）</small>`:''}</label><div class="nwi"><input id="nowp" data-now="${P.pid}" inputmode="decimal" maxlength="9" placeholder="例如 ${fmt(Math.round(upR(L)*b1(P))).replace(/,/g,'')}" autocomplete="off"><span>元</span></div><div id="nowv"></div></div><div class="sum">${row('最低',pp(P,P.low),wAt(P.low))}${L!==P.low?row('上次看到',pp(P,L),wAt(L)):''}${un.length>1?row('平常大約',fmt(un[un.length>>1]*b1(P)),un.length+' 次的中間價'):''}${bt?row('🛍️ 上次買',pp(P,bt),wAt(bt)):''}</div>`}
// 哪個檔期便宜：同一檔期滿兩年才算平均
function evH(P){const G={},Y=new Set();P.rs.forEach(r=>{const e=evOf(r)||'平常',y=new Date(r.t).getFullYear(),v=upR(r)*b1(P);G[e]=G[e]||{};G[e][y]=Math.min(G[e][y]||1/0,v);Y.add(y)});const ks=Object.keys(G);if(P.rs.length<3||ks.length<2)return '';
 const ys=[...Y].sort().slice(-3),av=e=>{const l=Object.values(G[e]);return l.length>1?l.reduce((a,b)=>a+b,0)/l.length:0},any=ks.some(av),D=v=>fmt(v,v<100?1:0),mn=e=>Math.min(...Object.values(G[e]));ks.sort((a,b)=>(av(a)||mn(a)+(any?1e9:0))-(av(b)||mn(b)+(any?1e9:0)));const T=ks.filter(e=>e!=='平常'&&av(e)),n=new Date().getFullYear();
 return `<h3>📅 哪個檔期比較便宜？</h3>${T.length>1?`<p class="evb">目前「<b>${T[0]}</b>」最便宜，平均 <b>${D(av(T[0]))} 元</b></p>`:''}<div class="evt"><table><tr><th></th>${ys.map(y=>`<th>${y===n?'今年':y===n-1?'去年':y}</th>`).join('')}${any?'<th>平均</th>':''}</tr>${ks.map(e=>`<tr><th>${e}</th>${ys.map(y=>`<td>${G[e][y]?D(G[e][y]):'－'}</td>`).join('')}${any?`<td><b>${av(e)?D(av(e)):'－'}</b></td>`:''}</tr>`).join('')}</table></div><p class="sub" style="margin:6px 0 14px">只看你自己記過的價格${any?'':'。同一個檔期記滿兩年，就會幫你算平均'}。</p>`}
function drawAsk(n){$('ask').innerHTML=n?'<b class="aq">看到特價了嗎？</b><p class="sub" style="margin:2px 0 8px">打名稱，看看是不是真的便宜。</p>':`<div class="ai"><b>特價是真的便宜，還是先漲再降？</b><p>看到想買的，先${$('snap').hidden?'用照片':'拍照'}記下來。下次特價，就知道有沒有比較便宜。</p><div class="ax"><i>範例</i><b>PS5　今天 13,980 元</b><span>👍 是你記過第 2 低的</span><small>最低 13,480 元，去年雙 11，momo</small></div></div>`}
document.addEventListener('input',e=>{const d=e.target.dataset;if(d.now===undefined)return;const P=prodOf(d.now),v=parseFloat(e.target.value.replace(/,/g,''));$('nowv').innerHTML=P&&v>0?nowV(P,v):''});
document.addEventListener('click',e=>{const b=e.target.closest('[data-nowp]');if(!b)return;const P=prodOf(b.dataset.nowp),v=parseFloat($('nowp').value.replace(/,/g,'')),f=P.rs[0];openRec(null,{pid:P.pid,n:f.n,p:String(v),q:String(f.q),u:f.u,pk:pkOf(f)>1?String(pkOf(f)):'',c:'TWD',sc:f.sc||''})});
const dayS=t=>{const d=new Date(t);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
const recT=(x,old)=>{const t=old?old.t:Date.now();if(!/^\d{4}-\d\d-\d\d$/.test(x.day||'')||x.day===dayS(t))return t;const [y,m,d]=x.day.split('-').map(Number),n=new Date(y,m-1,d,12).getTime();return y>2000?Math.min(n,Date.now()):t};
function evSel(x){const t=x.day?new Date(x.day+'T12:00').getTime():Date.now(),a=evDay(t);return `<option value="">自動（${a||'平常'}）</option>`+['-',...EVS].map(v=>`<option value="${v}"${x.ev===v?' selected':''}>${v==='-'?'平常，沒有活動':v}</option>`).join('')}
document.addEventListener('change',e=>{const x=QX,t=e.target;if(!x)return;if(t.dataset.bt!==undefined)x.bt=t.checked?1:0;else if(t.dataset.r==='day'){x.day=t.value;$('rev').innerHTML=evSel(x)}else if(t.dataset.r==='ev')x.ev=t.value});
function drawHist(){""")
rep57("script", """pbOpen(P.n,`<div class="hl">看過最低<br><b>${P.pl} ${P.pr(P.low)} 元</b><br>${where(P.low)} ${tagR(P.low)}${fr?`<br>沒特價時最低 ${P.pr(P.fresh)} 元（${where(P.fresh)}）`:''}</div>""", "pbOpen(P.n,`${sumH(P)}${evH(P)}")
rep57("script", """' <span class="tg ok">最低</span>':''} ${tagR(r)}""", """' <span class="tg ok">最低</span>':''}${evOf(r)?` <span class="tg evg">${evOf(r)}</span>`:''}${r.bt?' <span class="tg ok">🛍️ 有買</span>':''} ${tagR(r)}""")
rep57("script", """<div class="two2"><div><label for="ru">特價到哪天</label><input id="ru" data-r="until" type="date" value="${esc(x.until||'')}"></div></div>""", """<div class="two2"><div><label for="rdy">哪天看到的</label><input id="rdy" data-r="day" type="date" max="${today()}" value="${x.day=x.day||dayS(x.nu?Date.now():x.t||Date.now())}"></div><div><label for="ru">特價到哪天</label><input id="ru" data-r="until" type="date" value="${esc(x.until||'')}"></div></div>
<label for="rev">是什麼活動？</label><select id="rev" data-r="ev">${evSel(x)}</select><label class="btl"><input type="checkbox" data-bt="1"${x.bt?' checked':''}><span>🛍️ 這次有買</span></label>""")
rep57("script", "fr:old&&old.fr?1:0,t:old?old.t:Date.now()}", "fr:old&&old.fr?1:0,ev:EVS.includes(x.ev)||x.ev==='-'?x.ev:'',bt:x.bt?1:0,t:recT(x,old)}")
rep57("script", "'fr','kd','gp']", "'fr','kd','gp','ev','bt']")
rep57("script", "kd:s(r.kd,10),gp:", "kd:s(r.kd,10),ev:EVS.includes(r.ev)||r.ev==='-'?r.ev:'',bt:+r.bt?1:0,gp:")
rep57("script", "drawHist();\n/* ---------- 新增其他幣別", "drawHist();if(/[?&]snap=1/.test(location.search))setTimeout(()=>setV('book'),0);\n/* ---------- 新增其他幣別")
CSS += """.vt small{line-height:1.35}.snap[hidden]{display:none}.snap{position:fixed;left:0;right:0;bottom:0;z-index:40;display:flex;gap:8px;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.94);box-shadow:0 -2px 14px rgba(0,0,0,.12)}.snap button{min-height:52px;font-size:17px;flex:1;background:var(--accent-soft);color:var(--accent);padding:8px}.snap .cam{flex:1.7;background:#d9660a;color:#fff}body.snapon{padding-bottom:84px}.snapon #qcam{display:none}.snapon .qc{grid-template-columns:1fr}body.kb .snap,body:has(#sbar:not([hidden])) .snap{display:none}
.aq{font-size:18px}.ai>b{font-size:19px;line-height:1.4;display:block}.ai p{margin:6px 0 12px}.ax{position:relative;border:1.5px dashed #d9b27a;background:#fffaf0;border-radius:14px;padding:14px;margin-bottom:14px;line-height:1.6}.ax i{position:absolute;right:12px;top:-11px;background:#8a5a14;color:#fff;font-style:normal;font-size:13px;border-radius:99px;padding:1px 10px}.ax b,.ax span,.ax small{display:block}.ax span{font-weight:700;color:#1f6b32}.ax small{font-size:14px;color:var(--muted)}#hqw{margin-bottom:12px}
.now{background:#fff7e6;border-radius:16px;padding:14px;margin:4px 0 12px}.now label{margin-top:0;font-weight:700;font-size:16px;color:var(--ink)}.now label small{font-weight:400;color:var(--muted)}.nwi{display:flex;align-items:center;gap:10px}.nwi input{flex:1;min-width:0;font-size:20px;font-weight:700}.nv{margin-top:12px;background:#fdeeea;border-radius:12px;padding:12px 14px}.nv.g{background:#e4f4e8}.nv b{display:block;font-size:19px}.nv span,.nv small{display:block;font-size:15px}.nv small{color:var(--muted)}.nv button{width:100%;margin-top:10px}
.sum{margin:0 0 14px}.sr{display:grid;grid-template-columns:5.6em auto 1fr;gap:10px;align-items:baseline;padding:8px 2px;border-bottom:1px solid var(--line);font-size:15px}.sr b{font-size:18px;white-space:nowrap}.sr span:last-child{color:var(--muted)}.evt{overflow-x:auto}.evt table{width:100%;border-collapse:collapse;font-size:15px}.evt th,.evt td{padding:9px 6px;border-bottom:1px solid var(--line);text-align:right;white-space:nowrap}.evt th:first-child{text-align:left}.evb{background:#e4f4e8;border-radius:12px;padding:10px 14px;margin:8px 0}.tg.evg{background:#ece7fb;color:#4b32a8}.fnd .qc,.fnd #drafts,.fnd #kds,.fnd #shb,.fnd #hlist~h3{display:none!important}.btl{display:flex!important;align-items:center;gap:10px;min-height:48px;margin-top:10px;font-size:16px;color:var(--ink)}.btl input{width:24px!important;height:24px;flex:none;margin:0 2px 0 4px!important}
"""
_p56 = post36
def post36():
    _p56()
    fp = os.path.join(OUT, "price.webmanifest"); m = json.load(open(fp, encoding="utf-8"))
    m["shortcuts"] = [{"name": "拍照記價", "short_name": "拍照記價", "url": "unit-price.html?snap=1", "icons": [{"src": "price-192.png", "sizes": "192x192"}]}]
    json.dump(m, open(fp, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
