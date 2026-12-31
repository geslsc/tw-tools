// ---------- 看到想買的先放著；同一種放第二個，就自動排好
const lkU=k=>k==='住宿'?'間':CLS[k]||(BIGK.has(k)?'台':'樣'),lkN=k=>({'住宿':'飯店','手機、平板':'手機','電腦、螢幕':'電腦','包包、背包':'包包','皮夾、錢包':'皮夾','褲子、裙子':'褲裙','帽子、配件':'帽子','遊戲機、遊戲':'遊戲','保溫瓶、杯子':'杯子','鍋具、餐具':'鍋具','滑鼠、鍵盤':'滑鼠鍵盤','樂高、積木':'積木'})[k]||k;
Object.assign(CLS,{'包包、背包':'個','皮夾、錢包':'個','行李箱':'個','外套':'件','上衣':'件','褲子、裙子':'件','帽子、配件':'個','鞋子':'雙','耳機':'副','吹風機':'支','眼鏡':'副','飾品':'件','遊戲機、遊戲':'款','寢具':'件','保溫瓶、杯子':'個','鍋具、餐具':'個','滑鼠、鍵盤':'個','樂高、積木':'盒'});
const LKP={'咖啡機':'例如 迪朗奇 全自動咖啡機','手機、平板':'例如 iPhone 17','冷氣':'例如 日立 一對一冷氣','包包、背包':'例如 The North Face 後背包'};
function lkAdd(k,n){FN=null;if(k==='住宿'){stNew();return}openRec(null,k?{ks:k}:{n});$('pbt').textContent=k?`放一${lkU(k)}${lkN(k)}進來`:'放進來';if(k){const i=$('rn');if(LKP[k])i.placeholder=LKP[k];else i.placeholder='牌子、型號都可以';if(DUR.has(k))$('rp').placeholder='例如 1980';autoU();recPv();gqUp();rkdUp();goField(i)}else goField($('rp'))}
function lkGo(j){const i=$(j||'lkn'),n=i.value.trim();if(!n){goField(i);return}i.value='';if(/^(住宿|飯店|旅館|民宿|訂房)$/.test(n))lkAdd('住宿');else{const k=kdG(n);if(k==='住宿'){stNew();$('rn').value=n;$('rn').dispatchEvent(new Event('input',{bubbles:true}));goField($('rp'))}else if(BIGK.has(k)&&(n===k||n===lkN(k)))lkAdd(k);else lkAdd('',n)}}
$('lkg').onclick=()=>lkGo();$('lkn').addEventListener('keydown',e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();lkGo()}});
// 同一種的，便宜的在前面；飯店只看沒放進旅程的，不同趟不混在一起
function lkL(k){return k==='住宿'?stLo().map(P=>({P,r:[...P.rs].sort((a,b)=>vR(a)-vR(b))[0]})).sort((a,b)=>vR(a.r)-vR(b.r)):prods().filter(P=>kdOf(P)===k).map(P=>({P,r:[...P.rs].sort((a,b)=>effC(a)-effC(b))[0]})).sort((a,b)=>effC(a.r)-effC(b.r))}
// 一句話講重點：只拿兩邊都有填的來說
function lkSay(L,pid,k){const me=L.find(o=>o.P.pid===pid),b=me===L[0]?L[1]:L[0];if(!me||!b)return '';const st=k==='住宿',v=o=>st?ppn(o.r):effC(o.r),d=Math.round(v(me)-v(b)),u=lkU(k),un=st?'每人每晚':'',p=[],q=[],g=(r,f)=>pqG(r)[f];
 const A=me.r,B=b.r;if(+A.xw&&+B.xw&&+A.xw!==+B.xw)(+A.xw>+B.xw?p:q).push(+A.xw>+B.xw?`保固比較久（${xwT(A.xw)}）`:`保固比較短（${xwT(A.xw)}）`);
 if(A.xg&&!B.xg)p.push(`有送${esc(A.xg)}`);if(g(A,'mlk')&&g(B,'mlk')&&(g(A,'mlk')==='n')!==(g(B,'mlk')==='n'))g(A,'mlk')==='n'?q.push('不能打奶泡'):p.push('可以打奶泡');if(g(A,'grd')&&g(B,'grd')&&g(A,'grd')!==g(B,'grd'))g(A,'grd')==='y'?p.push('有磨豆'):q.push('沒有磨豆');
 {const a=g(A,'iz'),c=g(B,'iz');if(a&&c&&a!==c){const x=+a||0,y=+c||0;(x>y?p:q).push(x?`可以分 ${x} 期 0 利率`:'不能分期')}}
 if(st){if(A.hb&&B.hb&&A.hb!==B.hb)A.hb==='y'?p.push('有早餐'):q.push('沒有早餐');if(+A.hw&&+B.hw&&+A.hw!==+B.hw)+A.hw<+B.hw?p.push('離車站比較近'):q.push('離車站比較遠')}
 const m=d===0?`跟${esc(b.P.n)}一樣價格`:me===L[0]?`${un}比${esc(b.P.n)}<b>便宜 ${m0(-d)} 元</b>`:`${un}比最便宜的${esc(b.P.n)}<b>貴 ${m0(d)} 元</b>`;return `剛放的這${u}，${m}${d>0?(p.length?`，不過${p.join('、')}`:'')+(q.length?`，而且${q.join('、')}`:''):(p.length?`，而且${p.join('、')}`:'')+(q.length?`，不過${q.join('、')}`:'')}。`}
{const f=finDraw;finDraw=function(){f();const r=FN&&H.find(h=>h.id===FN.id),b=$('pbb');if(!r||r.li)return;const P=prodOf(r.pid),k=P&&kdOf(P);if(!P||!BIGK.has(k))return;const L=lkL(k),n=L.length,u=lkU(k),t=lkN(k),cw=b.querySelector('.cw'),x=b.querySelector('.nxs');if(!cw||!x||!L.some(o=>o.P.pid===P.pid))return;
 const add=nxB(`data-lkv="${esc(k)}"`,'＋',`又看到別${u}？放進來`,n>1?'會一起排進去比':`有第 2 ${u}，就自動排好給你比`),fs=x.querySelector('.nxb'),w=b.querySelector('.whr');if(fs&&fs.matches('[data-tbl],[data-nxa]'))fs.remove();x.insertAdjacentHTML('afterbegin',add);if(w)w.textContent='📍 放在首頁的「你在看的」，想到再打開。';
 if(n<2){$('pbt').textContent='先放好了 👍';cw.insertAdjacentHTML('afterend',`<div class="lkh">還沒要買也沒關係，先放著。<br>下次看到別${u}${esc(t)}，也放進來，<b>自動排在一起給你比</b>。</div>`);return}
 $('pbt').textContent=`你在看 ${n} ${u}${t}`;let h;TVO=1;TBL=[];try{h=cTbl(L.slice(0,6).map(o=>({r:o.r,n:o.P.n})))}finally{TVO=0}
 cw.insertAdjacentHTML('afterend',`<div class="lkh"><b class="t">✨ 幫你排好了</b>${lkSay(L,P.pid,k)}</div>${h}`)}}
// 首頁：你在看的。飯店照旅程分開；這裡有的，「剛剛記的」就不重複列
var LKR=0,LKS=new Set(),LKK=new Set(),lkAl=0;const lkSh=()=>!$('hi').hidden||!$('vcmp').hidden||DM;
function lkAny(){return !!LKR&&!DM&&(prods().some(P=>BIGK.has(kdOf(P)))||stLs().some(x=>x.L.length))}
function lkCnt(){if(!LKR)return 0;const K=new Set(prods().map(kdOf).filter(k=>k&&k!=='住宿'&&BIGK.has(k))),d=kdList().filter(R=>R.k!=='住宿'&&(!K.has(R.k)||R.me));return K.size+d.length+(stLo().length?1:0)+stLs().filter(x=>x.L.length).length}
function lkG(){const G=[],S=new Set();if(lkSh())return G;
 stLs().forEach(({l,L})=>L.length&&G.push({k:'住宿',t:l.n,at:`data-lkw="${l.id}"`,ad:`data-lkt="${l.id}"`,L:L.map(o=>({n:o.n,r:o.r,p:o.r.pid})).sort((a,b)=>vR(a.r)-vR(b.r))}));
 prods().forEach(P=>{const k=kdOf(P);if(!BIGK.has(k)||S.has(k))return;S.add(k);const L=lkL(k);if(L.length)G.push({k,t:'',at:`data-lko="${esc(k)}"`,ad:`data-lkv="${esc(k)}"`,L:L.map(o=>({n:o.P.n,r:o.r,p:o.P.pid}))})});
 const T=g=>Math.max(...g.L.map(o=>o.r.t));return G.sort((a,b)=>T(b)-T(a))}
// 剛開始用（記了 1、2 樣）：先維持簡單的樣子；第 3 樣、開了同步或清單，就換成平常的首頁
function lkMid(){const n=H.filter(okR).length;return n>0&&n<3&&!BK.fo&&!DM&&$('hi').hidden&&$('vcmp').hidden&&!SY.on()&&!WL.some(l=>l.sid||l.it.length)&&!H.some(r=>r.gp)}
function lkDraw(){const e=$('lkw');if(!e)return;const A=lkG(),R=lkAl?A:A.slice(0,4);LKS=new Set(A.flatMap(g=>g.L.map(o=>o.p)));LKK=new Set(A.map(g=>g.k));const M=lkMid();document.body.classList.toggle('lkmid',M);document.body.classList.toggle('lkall',M&&prods().every(P=>LKS.has(P.pid)));if(M&&!BK.fm){BK.fm=1;bks()}const nw=!M&&BK.fm===1&&!$('vbook').hidden&&!DM&&$('hi').hidden;e.hidden=!M&&(tbC()!=='g'||!R.length&&!nw);
 const h=(nw?'<div class="lkf" role="status"><span><b>記 3 樣了，功能都打開了 🎉</b><br>可以比特價、列想買清單，想用再用。</span><button type="button" class="ghost" data-lkf="n">知道了</button></div>':'')+(R.length?`${M?'<h3>👀 你在看的</h3>':''}${R.map(({k,t,at,ad,L})=>{const n=L.length,a=L[0],z=L[n-1],st=k==='住宿',v=o=>m0(st?ppn(o.r):effC(o.r)),u=lkU(k),w=st?'每人每晚 ':'';return `<div class="lkr${L.some(o=>o.p===JNP)?' nw':''}"><button type="button" class="o" ${at}><i>${kdE(k)}</i><span><b>${t?`${esc(t)}　${n} ${u}`:`${n} ${u}${esc(lkN(k))}`}</b><small>${n>1?`最便宜：${esc(a.n)}<br>${w}${v(a)}${v(a)!==v(z)?`～${v(z)}`:''} 元`:`${esc(a.n)}・${w}${v(a)} 元<br>再放 1 ${u}，就自動排好`}</small></span></button><button type="button" class="a" ${ad}><em>＋</em>又看到<br>別${u}</button></div>`}).join('')}${A.length>R.length?`<button type="button" class="plain" data-lkf="a">看全部 ${A.length} 種 ›</button>`:''}`:'')+(M?`<div class="lkx"><h3>還在看什麼？</h3><div class="lki"><input id="lkn2" maxlength="40" placeholder="例如 飯店、鞋子" autocomplete="off" enterkeyhint="go" aria-label="還在看什麼"><button type="button" data-lkf="g">放進來</button></div><button type="button" class="full plain" data-lkf="o">打開全部功能（比特價、想買清單…） ›</button></div>`:'');if(e._h!==h){e._h=h;e.innerHTML=h}}
{const j=jrDraw;jrDraw=function(){lkDraw();j()}}
{const j=jnShow;jnShow=function(){if(JNF&&$('pbo').hidden&&LKS.has(JNP)){JNF=0;if(tbC()!=='g')tbGo('g');jrDraw();const e=$('lkw').querySelector('.nw');if(e){window.scrollTo({top:Math.max(0,$('lkw').getBoundingClientRect().top+scrollY-90),behavior:'smooth'});e.classList.add('flash');setTimeout(()=>e.classList.remove('flash'),2600)}return}j()}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lkv],[data-lko],[data-lkw],[data-lkt]');if(!b)return;const d=b.dataset;if(d.lkv){lkAdd(d.lkv);return}if(d.lkt){stIn(d.lkt);return}if(d.lkw){const l=wL(d.lkw);if(l&&wtG(l).some(x=>x[0]==='住宿'))openWt(l.id,'住宿');else if(l)openWl(l.id);return}
 const k=d.lko,L=lkL(k);if(L.length<2)openProd(L[0].P.pid);else if(k==='住宿')stLoose();else{openKd(k);$('pbb').querySelectorAll('p').forEach(p=>{if(p.textContent.startsWith('再加一家的價格'))p.remove()})}});
document.addEventListener('click',e=>{const b=e.target.closest('[data-lkf]');if(!b)return;const k=b.dataset.lkf;if(k==='g'){lkGo('lkn2');return}if(k==='a'){lkAl=1;drawHist();return}if(k==='o'){BK.fo=1;BK.fm=2}else BK.fm=2;bks();drawHist()});document.addEventListener('keydown',e=>{if(e.target.id==='lkn2'&&e.key==='Enter'&&!e.isComposing){e.preventDefault();lkGo('lkn2')}});
LKR=1;
// 打開時先看「你在看的」；裡面是空的，才停在想買清單
if(TB==='w'&&lkAny())TB='';
drawHist();
// ---------- 說明：「換我記一個」這些按鈕，直接帶到那一步
document.addEventListener('click',e=>{const b=e.target.closest('[data-gdg]');if(!b)return;const k=b.dataset.gdg;if(k==='a')openRec();else if(k==='c')lkAdd('住宿');else if(k==='s')$('syt0').click();else{tbGo('w');openWl(WL[0].id)}});
// 點開一則說明，就停在那一則的開頭；上一則會自己收起來
document.querySelectorAll('article details.hwq').forEach(d=>d.addEventListener('toggle',()=>{if(!d.open)return;document.querySelectorAll('article details.hwq[open]').forEach(o=>{if(o!==d)o.open=false});const go=()=>{const h=document.querySelector('header.top'),y=d.getBoundingClientRect().top+scrollY-(h?h.offsetHeight:0)-8;if(Math.abs(y-scrollY)>3)scrollTo({top:y,behavior:'instant'})};go();requestAnimationFrame(go)}));
