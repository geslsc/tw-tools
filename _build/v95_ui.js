// ---------- 存完以後：一定看得到存到哪、下一步能做什麼
var JNP='',JNF=0;
const jrG=()=>{try{const a=JSON.parse(localStorage.getItem('twtools:jr')||'[]');return Array.isArray(a)?a:[]}catch(_){return []}};
function jnSet(pid){if(!pid)return;JNP=pid;JNF=1;if(DM)return;try{localStorage.setItem('twtools:jr',JSON.stringify([pid,...jrG().filter(p=>p!==pid)].slice(0,6)))}catch(_){}}
const CLS={'手機、平板':'支','手錶':'支','精品包':'個','精品':'件','珠寶':'件','家具':'件'},clsN=(k,n)=>`${n} ${BIGK.has(k)?CLS[k]||'台':'樣'}${esc(k)}`;
const kOth=P=>{const k=kdOf(P);return k?kdRank(k).it.filter(q=>q.pid!==P.pid).length:0};
function jrRow(P){const L=[...(P.fresh?P.rs.filter(r=>!stale(r)):P.rs)].sort((a,b)=>vR(a)-vR(b)),r=L[0]||P.rs[0],n=P.rs.length,e=effC(r)!==r.twd;return `<button type="button" class="jrr${JNP===P.pid?' new':''}" data-pd3="${P.pid}">${P.img?`<img src="${P.img}" alt="">`:`<span class="e">${P.ic||'🏷️'}</span>`}<span class="m"><b>${esc(P.n)}${JNP===P.pid?' <i>剛存好</i>':''}</b><span>${n>1?`${n} 個價格・👑 `:''}${stT(r)?esc(stT(r))+' ':''}<b>${e?`算完約 ${m0(effC(r))} 元`:pdT(r)}</b></span></span><span class="ar">›</span></button>`}
function jrDraw(){const e=$('jr');if(!e)return;const ps=prods(),bk=!$('vbook').hidden,by=new Map(ps.map(P=>[P.pid,P])),l=[...jrG().map(p=>by.get(p)).filter(Boolean),...ps].filter((P,i,a)=>a.indexOf(P)===i).slice(0,3),off=!l.length||!DM&&typeof SEL!=='undefined'&&SEL||$('hq').value.trim()||bk&&tbC()==='p'||!bk&&CMV==='diff'||!$('hi').hidden;e.hidden=!!off;const h=off?'':`<div class="jrh"><b>🕒 ${bk?'剛剛記的':'剛剛比過、記過的'}</b>${ps.length>3?`<button type="button" class="plain" data-jra="1">看全部 ${ps.length} 樣 ›</button>`:''}</div>${l.map(jrRow).join('')}`;if(e._h!==h){e._h=h;e.innerHTML=h}}
{const d=drawHist;drawHist=function(){d();jrDraw()};const s=setV;setV=function(v){s(v);jrDraw()};const c=cmDraw;cmDraw=function(){c();jrDraw()}}
// 關掉視窗後，畫面停在剛存好的那一個，亮一下
function jnShow(){if(!JNF||!$('pbo').hidden)return;JNF=0;jrDraw();const e=document.querySelector(`#jr .jrr[data-pd3="${JNP}"]`)||document.querySelector(`#hlist [data-pd="${JNP}"]`);if(!e||!e.offsetParent)return;const t=e.closest('#jr')||e;window.scrollTo({top:Math.max(0,t.getBoundingClientRect().top+scrollY-110),behavior:'smooth'});e.classList.add('flash');setTimeout(()=>e.classList.remove('flash'),2600)}
{const c=pbClose;pbClose=function(){const f=JNF&&!DM;c();if(f)setTimeout(jnShow,430)}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-pd3],[data-jra],[data-gohm],[data-nxa],[data-dmk],[data-jsx]');if(!b)return;const d=b.dataset;if(d.pd3)openProd(d.pd3);else if(d.jra){setV('book');tbGo('p');$('hqw').scrollIntoView({block:'center'})}else if(d.gohm)pbClose();else if(d.nxa){FN=null;openRec(null,{})}else if(d.dmk)dmKeep(d.dmk.split(','));else if(d.jsx){BK.jsx=1;bks();jsDraw()}});
{const s=saveRec;saveRec=function(){const id=QX&&QX.id;s();const r=H.find(h=>h.id===id);if(r&&okR(r)&&!r.li)jnSet(r.pid)}}
{const m=msPut;msPut=function(){const p=m();if(p)jnSet(p);return p}}
// 存好之後的畫面：高單價的不問多重、不拿不同的車說「有更便宜的」
const nxB=(a,i,t,s)=>`<button type="button" class="nxb" ${a}><i>${i}</i><span><b>${t}</b><small>${s}</small></span><em>›</em></button>`;
const nxCmp=(P,k,n)=>!k?'':n?nxB(`data-kd="${esc(k)}"`,'⚖️',`跟另外 ${clsN(k,n)}${BIGK.has(k)?'放一起比':'比'}`,BIGK.has(k)?'價格、保固、贈品、備註排在一起看':'看哪個最划算'):BIGK.has(k)?nxB('data-nxa="1"','⚖️',`再記一個${esc(k)}，就能放一起比`,'價格、保固、贈品會排在一起看'):'';
{const f=finDraw;finDraw=function(){f();const r=FN&&H.find(h=>h.id===FN.id),b=$('pbb');if(!r)return;const P=prodOf(r.pid),g=b.querySelector('.sgo');if(!P||!g||r.li&&!DM)return;const k=kdOf(P),big=BIGK.has(k),cw=b.querySelector('.cw');
 if(big)b.querySelectorAll('.fh,.fh + .sub,.fl,.dlc,.fqx').forEach(e=>e.remove());else{const h=b.querySelector('.fh');if(h){h.textContent='補一下會更準（可以不填）';const s=h.nextElementSibling;if(s&&s.classList.contains('sub'))s.remove()}}
 const dm=DM?`<div class="dmw"><b>🧪 這裡是範例，不會存</b><button type="button" data-dmk="${r.id}">記到我自己的</button></div>`:'';if(cw)cw.insertAdjacentHTML('afterend',dm||'<p class="whr">📍 存在首頁的「剛剛記的」，隨時可以再打開。</p>');
 const x=[nxCmp(P,k,kOth(P)),nxB(`data-msf="${r.pid}"`,'🏪','別家也有賣？加上別家的價格','同一個東西，看哪一家便宜'),big&&!hasX(r)&&!r.nt?nxB(`data-ed="${r.id}"`,'🎁','補上店家、保固、贈品、備註','填了會幫你算完再比'):'',big?'':nxB('id="fmo"','🏷️','有優惠、特價期限','再填一點'),nxB('id="fpt"','🛒','放進想買清單','下次買東西時提醒自己')].join('');
 g.className='nxw';g.removeAttribute('style');g.innerHTML=`<h3 class="fh">接下來想做什麼？</h3><div class="nxs">${x}</div><div class="nxg"><button type="button" class="full" id="fok">好了，回首頁</button></div>`}}
// 商品頁：先看結果，再加價格；剛存好的會說存到哪裡
var OKB='';
{const o=openProd;openProd=function(pid){const ok=OKB;OKB='';o(pid);const b=$('pbb'),P=prodOf(pid);if(!P||!$('prl'))return;const k=kdOf(P),n=kOth(P),nw=b.querySelector('.now'),pl=$('prl'),tb=b.querySelector('[data-tbl]'),ms=b.querySelector('[data-msp]'),mo=b.querySelector('.pmo .ab');
 if(nw){(tb||pl).after(nw);const l=nw.querySelector('label');if(l)l.firstChild.textContent=P.rs.length>1?'又看到一個價格？':'別家賣多少？今天又看到多少？'}
 if(ms&&mo){ms.className='ghost';ms.textContent='🏪 一次加好幾家的價格';mo.prepend(ms)}
 if(n&&k)(nw||pl).insertAdjacentHTML('afterend',`<button type="button" class="full ln" data-kd="${esc(k)}">⚖️ 跟另外 ${clsN(k,n)}${BIGK.has(k)?'放一起比':'比'}</button>`);
 if(ok){pl.insertAdjacentHTML('beforebegin',`<div class="okb"><b>✓ ${ok}</b><small>存在首頁的「剛剛記的」，隨時可以再打開。</small></div>`);b.insertAdjacentHTML('beforeend','<div class="nxg"><button type="button" class="full" data-gohm="1">好了，回首頁</button></div>')}}}
// 「存好了」已經寫在最上面時，復原也放在那裡，不再跳一條黑色的蓋住按鈕
let OKU=null;{const t=rvToast;rvToast=function(x,f,done){const k=!$('pbo').hidden&&$('pbb').querySelector('.okb');if(k&&f&&!done){rvX();OKU=f;k.insertAdjacentHTML('beforeend','<button type="button" data-oku="1">復原</button>');return}t(x,f,done)}}
document.addEventListener('click',e=>{if(e.target.closest('[data-oku]')&&OKU){const f=OKU;OKU=null;f()}});
// 沒打名稱就要離開：先問一句，不會默默不見
let nmG=null;function nmAsk(go){nmG=go;if($('nmq'))return;document.querySelector('.pbo').insertAdjacentHTML('beforeend','<div class="nvq" id="nmq" role="alertdialog" aria-labelledby="nmt"><div><b id="nmt">這是什麼東西？</b><p>取個名字才會留下來，之後找得到。</p><input id="nmi" maxlength="40" placeholder="例如 巧克力" autocomplete="off"><button type="button" class="full" data-nm="s">存起來</button><button type="button" class="full plain" data-nm="n">不用留，看看就好</button></div></div>');goField($('nmi'))}
const nmNeed=()=>MS&&QX&&QX.ms&&!MS.off&&!String(QX.n||'').trim()&&msCal().L.some(o=>o.r);
window.addEventListener('click',e=>{if(!e.target.closest)return;const n=e.target.closest('[data-nm]');if(n){e.stopPropagation();const v=$('nmi').value.trim();if(n.dataset.nm==='s'&&!v){$('nmi').focus();return}$('nmq').remove();if(n.dataset.nm==='n'){MS.off=1;pbClose();return}QX.n=v;$('rn').value=v;$('rn').dispatchEvent(new Event('input',{bubbles:true}));setTimeout(()=>{const b=$('pbb').querySelector('[data-mok]');if(b)b.click()},30);return}
 if(e.target.closest('[data-mok],#pbx')&&!$('nmq')&&nmNeed()){e.stopPropagation();e.preventDefault();nmAsk()}},true);
// 範例裡記的，可以一鍵搬到自己的
function dmKeep(ids){const s=new Set(ids),R=H.filter(r=>s.has(r.id)).map(r=>{const o={...r};['li','wi','w'].forEach(k=>delete o[k]);return o});if(!DM||!R.length)return;FN=null;MS=null;QX=null;pbClose();const p=nid();R.forEach(r=>{r.pid=p;H.push(r)});hsave();jnSet(p);setTimeout(jnShow,450);rvToast('✓ 記到你自己的了')}
// 桌面圖示第一次打開：最上面就能貼配對碼
function jsDraw(){const e=$('jsy');if(!e)return;const on=alone()&&!SY.on()&&!BK.jsx&&!DM&&H.filter(okR).length<3;e.hidden=!on;document.body.classList.toggle('jsyon',on);const h=on?'<b>👋 在 LINE 或網頁記過嗎？</b><p>那些紀錄還在，貼上配對碼，就會出現在這裡。</p><div class="syb"><button type="button" class="full" data-sy="how">📋 貼上配對碼</button><button type="button" class="plain" data-jsx="1">以前沒記過</button></div>':'';if(e._h!==h){e._h=h;e.innerHTML=h}}
{const d=drawHist;drawHist=function(){d();jsDraw()};const s=window.syDraw;window.syDraw=on=>{if(s)s(on);jsDraw();pvDraw()}}
let PV=false;function pvDraw(){const e=$('prv');if(e)e.hidden=!PV||SY.on()}isPriv().then(v=>{PV=v;pvDraw()});
jsDraw();jrDraw();
