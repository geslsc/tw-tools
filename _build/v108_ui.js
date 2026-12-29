// ---------- 比住宿：先問是接著比，還是比新的一趟，不會直接跳進上一次的
const stLs=()=>WL.map(l=>({l,L:[...new Map(wtA(l).filter(o=>o.r.hn).map(o=>[nkey(o.n),o])).values()]})).filter(x=>x.L.length);
function stGo(){const all=prods().filter(P=>kdOf(P)==='住宿');if(!all.length){stNew();return}openStg()}
const stLo=()=>{const S=new Set(stLs().flatMap(x=>x.L.map(o=>nkey(o.n))));return prods().filter(P=>kdOf(P)==='住宿'&&!S.has(nkey(P.n)))};
var openStg=nvW(function(){QX=null;const A=stLs(),B=stLo(),nm=a=>a.slice(0,3).map(esc).join('、')+(a.length>3?'…':''),c=(at,e,t,n,s)=>`<button type="button" class="wtc" ${at}><i>${e}</i><span><b>${t}</b><small>${n} 間：${s}</small></span><em>›</em></button>`;
 pbOpen('比住宿：要比哪一趟？',`<h3 class="wh3">接著比之前的</h3>${A.map(x=>c(`data-stl="${x.l.id}"`,wLc(x.l.n),esc(x.l.n),x.L.length,nm(x.L.map(o=>o.n)))).join('')}${B.length?c('data-stl="-"','🏨',A.length?'其他記過的住宿':'之前記過的住宿',B.length,nm(B.map(P=>P.n))):''}<h3 class="wh3">要去別的地方？</h3><button type="button" class="full" data-stw="1">＋ 比新的一趟</button><p class="sub" style="margin:8px 0 0">會另外開一張清單，不會跟上面的混在一起。</p>`)},()=>({k:'stg',f:()=>openStg()}));
function stLoose(){const B=stLo().sort((a,b)=>vR(bst(a)[0]||a.rs[0])-vR(bst(b)[0]||b.rs[0]));if(!B.length)return;const p=B[0].pid;if(!tbG()[p]){const ok=new Set(B.map(P=>P.pid)),x=prods().filter(P=>kdOf(P)==='住宿'&&!ok.has(P.pid)).map(P=>P.pid);if(x.length)tbP(p,{a:[],x})}openTbl(p)}
function stTrip(v){v=String(v||'').trim();if(!v){const n=$('wav');if(n)n.focus();return}const n=(/住宿|飯店|民宿|旅館/.test(v)?v:v.slice(0,14)+'住宿').slice(0,16),h=WL.find(l=>l.n===n),l=h||{id:'w'+nid(),n,it:[]};if(!h){WL.push(l);wsv();wlDraw()}NV=[];openWl(l.id);if(!h)stIn(l.id)}
function stIn(id){FN=null;openRec(null,{li:id,ks:'住宿'});$('pbt').textContent=`${(wL(id)||{}).n}：記一間`}
document.addEventListener('click',e=>{const b=e.target.closest('[data-stl],[data-stw],[data-stc],[data-sta]');if(!b)return;const d=b.dataset;if(d.stl){if(d.stl==='-')stLoose();else{const l=wL(d.stl),g=l&&wtG(l).find(x=>x[0]==='住宿');g?openWt(l.id,'住宿'):openWl(d.stl)}}
 else if(d.stw){wAsk('這次要去哪裡玩？','例如 京都','','','sty',`<div class="dlc" style="margin-top:10px">${['東京','大阪','京都','沖繩','首爾','曼谷','花蓮','墾丁'].map(n=>`<button type="button" data-stc="${n}">${n}</button>`).join('')}</div>`)}
 else if(d.stc)stTrip(d.stc);else if(d.sta)stIn(d.sta)});
window.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-w="sty"]');if(!b)return;e.stopPropagation();stTrip($('wav').value)},true);
window.addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.isComposing&&e.target.id==='wav'&&$('pbb').querySelector('[data-w="sty"]')){e.preventDefault();e.stopPropagation();stTrip(e.target.value)}},true);
// 住宿清單：主要的按鈕就是「記一間」
{const f=wtFix;wtFix=function(l){f(l);if(!wtS(l))return;const p=$('pbb').querySelector('[data-w="adp"]');if(p)p.textContent='💰 記一間的價格';$('pbb').querySelectorAll('.sub').forEach(e=>{if(e.children.length===0)e.textContent=e.textContent.replace('誰買了也看得到','誰訂了也看得到')})}}
// ---------- 分享的網址：內容先上鎖放雲端，網址就短了；沒網路才用原本的長網址
const SHS=new Map(),SURL='https://geslsc.github.io/tw-tools/s?openExternalBrowser=1#g';
{const o=pack;pack=async function(L,key){const p=await o(L,key);if(!key||DM)return p;const c=p.url.split('#'+key+'=')[1],k=key+c;let s=SHS.get(k);if(!s){wToast('正在準備連結…',0,7000);try{s=await Promise.race([SY.shortPut(c),new Promise((_,n)=>setTimeout(()=>n(0),6000))]);SHS.set(k,s)}catch(_){}const t=$('wto');if(t)t.hidden=true}return s?{...p,url:SURL+key+'='+s}:p}}
const shUrl=(t,k)=>t.length-k>110?esc(t.slice(k,k+46))+'…':esc(t.slice(k));
// 圖示看「記的是什麼」，不只看名稱：FDS Plaisir 這種名字也認得出是飯店
function itK(l,i){const R=wRec(l,i);return R.some(r=>r.hn)?'住宿':(R.find(r=>r.kd&&r.kd!=='-')||{}).kd||kdG(i.n)}
function wIcI(l,i){const k=itK(l,i)||(l.it.length>1&&!guessOf(i.n)&&l.it.some(x=>itK(l,x)==='住宿')&&/住宿/.test(l.n)?'住宿':'');return k&&KD.some(d=>d[1]===k)?kdE(k):wIc(i.n)}
// 存進清單的飯店、家電：不問重量和超市，直接回到清單看比較
{const o=openFin;openFin=function(id){const r=H.find(h=>h.id===id);if(r&&r.li&&!DM&&noQ(r)&&wL(r.li)){FN=null;NV=[];openWl(r.li);wToast(`✓ 記好了：${r.n}`);return}o(id)}}
// ---------- 一次刪除好幾樣：勾起來一起刪，刪錯 8 秒內可以復原
const bdRow=(v,e,n,s)=>`<label><input type="checkbox" value="${esc(v)}"><span>${e} ${esc(n)}<small>${s}</small></span></label>`,bdG=(t,h,n)=>`<div class="bdg"><h3 class="wh3">${t}${n>1?`<button type="button" class="plain" data-bda="1">全部勾選</button>`:''}</h3><div class="gpk">${h}</div></div>`;
const bdF=x=>`${x}<div class="bdf"><button type="button" class="full" id="bdo" disabled>先勾要刪除的</button></div>`;
var openBd=nvW(function(){QX=null;const dr=H.filter(r=>r.dr).sort((a,b)=>b.t-a.t),G=new Map();prods().forEach(P=>{const k=kdOf(P)||'其他';if(!G.has(k))G.set(k,[]);G.get(k).push(P)});const A=[...G].filter(x=>x[0]!=='其他'),O=G.get('其他');if(O)A.push(['其他',O]);
 pbOpen('一次刪除好幾樣',bdF(`<p class="sub" style="margin:0">勾起來的會一起刪掉。刪錯了，8 秒內可以復原。</p>${dr.length?bdG('⏳ 還沒填完的',dr.map(r=>bdRow('d:'+r.id,'📷',r.n||'還沒有名稱',ago(r.t))).join(''),dr.length):''}${A.map(([k,L])=>bdG(`${k==='其他'?'🛒':kdE(k)} ${esc(k)}`,L.map(P=>bdRow('p:'+P.pid,'',P.n,`${P.rs.length>1?`${P.rs.length} 筆價格，會全部刪掉`:pdT(P.rs[0])}${P.rs.some(wShr)?'<br>👥 在一起用的清單裡，大家那邊也會不見':''}`)).join(''),L.length)).join('')}`))},()=>({k:'bd',f:()=>openBd()}));
var openWbd=nvW(function(id){const l=wL(id);if(!l)return;QX=null;const it=[...l.it.filter(i=>!i.b),...l.it.filter(i=>i.b)];pbOpen('一次刪除好幾樣',bdF(`<p class="sub" style="margin:0">從「${esc(l.n)}」拿掉。${l.sid?'<b>大家那邊也會不見。</b>':''}刪錯了，8 秒內可以復原。</p>${bdG('清單裡的',it.map(i=>{const n=wRec(l,i).filter(r=>r.li===id).length;return bdRow('i:'+i.id,wIcI(l,i),i.n,(i.b?'已經'+(itK(l,i)==='住宿'?'訂':'買')+'了':'')+(n?`${i.b?'・':''}記了 ${n} 筆價格`:i.b?'':'還沒有價格'))}).join(''),it.length)}<label class="wmx"><input type="checkbox" id="bdp"><span><b>在這張清單記的價格也刪掉</b><small>不勾的話，價格會留在「記過的商品」。</small></span></label>`));$('pbb').dataset.bl=id;wCur=null},id=>({k:'wbd:'+id,f:()=>openWbd(id)}));
const bdV=()=>[...$('pbb').querySelectorAll('.bdg input:checked')].map(i=>i.value);
function bdU(){const b=$('bdo');if(!b)return;const n=bdV().length;delete b.dataset.sure;b.disabled=!n;b.textContent=n?`🗑 刪除勾起來的 ${n} 樣`:'先勾要刪除的';$('pbb').querySelectorAll('.bdg').forEach(g=>{const a=g.querySelector('[data-bda]');if(a)a.textContent=g.querySelector('input:not(:checked)')?'全部勾選':'全部取消'})}
$('pbb').addEventListener('change',e=>{if(e.target.closest('.bdg')||e.target.id==='bdp')bdU()});
document.addEventListener('click',e=>{const b=e.target.closest('#bdb,[data-bdw],[data-bda],#bdo');if(!b)return;if(b.id==='bdb'){NV=[];openBd()}else if(b.dataset.bdw)openWbd(b.dataset.bdw);
 else if(b.dataset.bda){const g=b.closest('.bdg'),on=!!g.querySelector('input:not(:checked)');g.querySelectorAll('input').forEach(i=>i.checked=on);bdU()}
 else{const V=bdV();if(!V.length)return;const wb=V[0][0]==='i';if(!b.dataset.sure){b.dataset.sure=1;b.textContent=`確定刪除這 ${V.length} 樣？再按一次`;return}wb?bdWl(V):bdPr(V)}});
function bdPr(V){const p=new Set(V.filter(v=>v[0]==='p').map(v=>v.slice(2))),d=new Set(V.filter(v=>v[0]==='d').map(v=>v.slice(2))),ids=H.filter(r=>r.dr?d.has(r.id):!r.gp&&p.has(r.pid)).map(r=>r.id);pbClose();delRec(ids,`已刪除 ${V.length} 樣`)}
function bdWl(V){const l=WL.find(x=>x.it.some(i=>V.includes('i:'+i.id)));if(!l)return;const s=new Set(V.map(v=>v.slice(2))),was=l.it.slice(),dp=$('bdp')&&$('bdp').checked,R=dp?H.filter(r=>r.li===l.id&&was.some(i=>s.has(i.id)&&wRec(l,i).includes(r))):[],rs=new Set(R.map(r=>r.id)),keep=dp?[]:H.filter(r=>r.li===l.id&&!l.sid&&was.some(i=>s.has(i.id)&&wRec(l,i).includes(r))).map(r=>[r,r.li,r.wi]);
 l.it=l.it.filter(i=>!s.has(i.id));if(rs.size)H=H.filter(r=>!rs.has(r.id));keep.forEach(([r])=>{r.li='';r.wi=''});wLog(l,`拿掉了 ${s.size} 樣`);wsv();hsave();NV=[];openWl(l.id);
 rvToast(`已刪除 ${s.size} 樣`,()=>{const h=new Set(l.it.map(i=>i.id)),x=l.it.filter(i=>!was.some(w=>w.id===i.id));l.it=[...x,...was.filter(i=>h.has(i.id)||s.has(i.id))];const q=new Set(H.map(r=>r.id));H.push(...R.filter(r=>!q.has(r.id)));keep.forEach(([r,a,b])=>{const z=H.find(y=>y.id===r.id);if(z){z.li=a;z.wi=b}});wLog(l,`放回了 ${s.size} 樣`);wsv();hsave();if(!$('pbo').hidden&&NV.length&&/^wl:/.test(NV[NV.length-1].k))openWl(l.id)},()=>R.forEach(r=>r.ph&&!H.some(h=>h.id===r.id)&&phDel(r.id)))}
$('shb').insertAdjacentHTML('afterend','<button type="button" class="ghost shb" id="bdb" hidden>🗑 一次刪除好幾樣</button>');
{const o=selDraw;selDraw=function(){o();const b=$('bdb');if(b)b.hidden=!!SEL||!!DM||prods().length+H.filter(r=>r.dr).length<2}}
{const o=openWl;openWl=function(id,k){o(id,k);const l=wL(id),r=$('pbb').querySelector('[data-w="ren"]');if(l&&l.it.length>1&&r&&!DM)r.insertAdjacentHTML('beforebegin',`<button type="button" class="full plain" data-bdw="${id}">🗑 一次刪除好幾樣</button>`)}}
selDraw();
