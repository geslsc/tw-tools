// ---------- 按住刪除鍵：iPhone 只要網頁在忙，就會停止連續刪除。刪的時候先不算，停手再一起算
let DLT=0,DLE=null;const TCH=matchMedia('(pointer:coarse)').matches;
function dlRun(){clearTimeout(DLT);const e=DLE;DLE=null;if(e&&e.isConnected)e.dispatchEvent(new Event('input',{bubbles:true}))}
if(TCH){addEventListener('input',e=>{if(!e.isTrusted)return;const t=e.target;if(/^delete(Content|Word|SoftLine|HardLine)Backward$/.test(e.inputType||'')&&!e.isComposing&&goInput(t)){if(DLE&&DLE!==t)dlRun();e.stopImmediatePropagation();DLE=t;clearTimeout(DLT);DLT=setTimeout(dlRun,700);clxUp(t);return}
 if(DLE===t){clearTimeout(DLT);DLE=null}else if(DLE)dlRun()},true);
 for(const n of ['focusout','pointerdown','click','pagehide'])addEventListener(n,()=>{if(DLE)dlRun()},true);addEventListener('keydown',e=>{if(DLE&&e.key==='Enter')dlRun()},true);
 const k=kbFit;kbFit=function(p){if(!DLE)k(p)}}
// 一次清空：打錯一長串，按一下就好
let CLXI=null;
function clxUp(t){let b=$('clx');if(!TCH||!t||!goInput(t)||t.tagName==='TEXTAREA'||t.readOnly||!/^(text|search|url|)$/.test(t.getAttribute('type')||'')||t.offsetWidth<150||!t.offsetParent){if(b)b.hidden=true;return}
 if(!b){b=document.createElement('button');b.type='button';b.id='clx';b.tabIndex=-1;b.setAttribute('aria-label','清空這一格');b.innerHTML='<i>✕</i>'}
 if(CLXI!==t||!b.isConnected||b.parentNode!==t.offsetParent){if(CLXI&&CLXI!==t)CLXI.style.paddingRight='';CLXI=t;t.offsetParent.appendChild(b);t.style.paddingRight='42px'}
 const l=t.offsetLeft+t.offsetWidth-44+'px',p=t.offsetTop+(t.offsetHeight-44)/2+'px';if(b.style.left!==l)b.style.left=l;if(b.style.top!==p)b.style.top=p;if(b.hidden!==!t.value)b.hidden=!t.value}
if(TCH){document.addEventListener('focusin',e=>{if(goInput(e.target))clxUp(e.target)});document.addEventListener('input',e=>{if(e.target===document.activeElement)clxUp(e.target)});document.addEventListener('focusout',()=>{const b=$('clx');if(b)b.hidden=true;if(CLXI){CLXI.style.paddingRight='';CLXI=null}});
 addEventListener('pointerdown',e=>{const b=e.target.closest&&e.target.closest('#clx');if(b)e.preventDefault()},true);addEventListener('mousedown',e=>{if(e.target.closest&&e.target.closest('#clx'))e.preventDefault()},true);
 const go=e=>{if(!e.target.closest||!e.target.closest('#clx'))return;e.preventDefault();e.stopPropagation();const t=CLXI;if(!t||!t.value)return;t.value='';t.dispatchEvent(new Event('input',{bubbles:true}));t.focus();clxUp(t)};addEventListener('touchend',go,{capture:true,passive:false});addEventListener('click',go,true)}
// ---------- 放錯類：名稱看得出是什麼，就問要不要放過去；自己換過的不再問
const KSP=['冷氣','冰箱','洗衣機','電視','咖啡機'];
function kSure(n){const k=kdG(n);if(k!=='家電')return k;const s=nk(n),d=KD.find(d=>KSP.includes(d[1])&&d[2].test(s));return d?d[1]:k}
function kMis(P){const o=kdSet(P.pid);if(!o||o==='-'||(BK.kx||{})[P.pid])return '';const k=kSure(P.n);return k&&k!==o&&KD.some(d=>d[1]===o)&&!gpS(1).has(o)&&(o==='家電'||kdRank(k).it.length)?k:''}
function kMove(pid,k,say){const o=H.filter(r=>r.pid===pid).map(r=>[r.id,r.kd||'']),P=prodOf(pid);H.forEach(r=>{if(r.pid===pid)r.kd=k});kNo(pid);hsave();if(say)rvToast(`「${P.n.slice(0,12)}${P.n.length>12?'…':''}」放到${lkN(k)}了`,()=>{const m=new Map(o);H.forEach(r=>{if(m.has(r.id))r.kd=m.get(r.id)});hsave()})}
function kNo(pid){BK.kx={...(BK.kx||{}),[pid]:1};bks()}
{const l=lkDraw;lkDraw=function(){l();const e=$('lkw');if(!e)return;e.querySelectorAll('.lks').forEach(x=>x.remove());if(e.hidden||DM)return;let c=0;prods().forEach(P=>{if(c>1)return;const k=kMis(P);if(!k)return;const b=[...e.querySelectorAll('[data-lko]')].find(x=>x.dataset.lko===kdOf(P)),n=kdRank(k).it.length;if(!b)return;c++;b.closest('.lkr').insertAdjacentHTML('afterend',`<div class="lks" role="status">${kdE(k)} 「${esc(P.n)}」看起來是<b>${esc(lkN(k))}</b>${n?`，要跟另外 ${n} ${lkU(k)}放一起比嗎？`:'，要換過去嗎？'}<div><button type="button" data-kmv="${P.pid}" data-to="${esc(k)}">好，放過去</button><button type="button" class="ghost" data-kmn="${P.pid}">不用</button></div></div>`)})}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-kmv],[data-kmn]');if(!b)return;if(b.dataset.kmn){kNo(b.dataset.kmn);lkDraw()}else kMove(b.dataset.kmv,b.dataset.to,1)});
// 在「家電」按＋又看到別台，打的卻是咖啡機：自己放到咖啡機
{const r=rkdUp;rkdUp=function(){const x=QX;if(x&&x.nu&&x.ks==='家電'&&!x.km){const k=kSure(x.n);if(KSP.includes(k)){x.ks=k;if(x.kd)x.kd=k;autoU();recPv()}}r()}}
document.addEventListener('change',e=>{if(e.target.id==='rks'&&QX){QX.km=1;if(QX.pid)kNo(QX.pid)}},true);
{const o=openRec;openRec=function(r,p){o(r,p);if(QX&&!QX.nu&&!QX.dr)rkdUp()}}
// 商品頁最上面就看得到分在哪一類
{const o=openProd;openProd=function(pid){o(pid);const P=prodOf(pid),b=$('pbb');if(!P||!$('prl')||b.querySelector('.pkd'))return;const k=kdOf(P),h=`<div class="pkd"><span>${k?`${kdE(k)} 分在「${esc(k)}」`:'🗂️ 還沒有分類'}</span><button type="button" class="ghost" data-kdc="${pid}">${k?'換分類':'選分類'}</button></div>`,q=b.querySelector('.okb');if(q)q.insertAdjacentHTML('afterend',h);else b.insertAdjacentHTML('afterbegin',h);const m=b.querySelector('.pmo [data-kdc]');if(m)m.remove()}}
{const o=openKdc;openKdc=function(pid){o(pid);const P=prodOf(pid);if(!P)return;$('pbt').textContent='換到哪一類？';const p=$('pbb').querySelector('p');if(p)p.innerHTML=`<b>${esc(P.n)}</b><br><span class="sub">同一類的，會排在一起比。</span>`;const k=kSure(P.n);if(k&&k!==kdOf(P)&&p)p.insertAdjacentHTML('afterend',`<div class="kg1">看名稱，應該是這一類<button type="button" data-kdp="${esc(k)}">${kdE(k)} ${esc(k)}</button></div>`);const g=$('pbb').querySelector('.kg');if(g&&g.textContent==='你有的群組')g.textContent='你在用的分類'}}
{const o=kdPut;kdPut=function(k){if(window._kdp&&String(k||'').trim())kNo(window._kdp);o(k)}}
// ---------- 比價格：跟記價格同一份種類。論重量、個數的直接填；一次看一個的（咖啡機、包包）帶去並排比
const CK1={'汽機車用品':['daily','pc'],'酒類':['milk','ml'],'食用油':['milk','ml'],'醬油':['milk','ml'],'冷凍食品':['snack','g'],'調味料':['snack','g'],'燕麥、麥片':['snack','g'],'起司、奶油':['snack','g'],'罐頭':['snack','g'],'牙膏':['daily','g'],'衛生棉':['diaper','piece'],'常備藥':['supp','ball'],'貓食':['pet','kg'],'狗食':['pet','kg'],'奶粉':['snack','g'],'副食品':['snack','g']};
const ckU=k=>CK1[k]||(i=>i?[i,KU2[k]||uFor(i,k)]:['daily',KU2[k]||'pc'])(guessOf(k)),ckB=k=>`<button type="button" data-ck="${esc(k)}">${kdE(k)} ${esc(k)}</button>`;
let CKO='';
function ckG(){let h=kgHTML(ckB,()=>false);if(CKO)h=h.replace(new RegExp('<details class="kmore kgx" name="kg">(?=<summary>[^<]*'+CKO+')'),'<details class="kmore kgx" name="kg" open>');return `<div class="ckf"><input id="ckq" maxlength="20" placeholder="打字找，例如 貓砂、冷氣" autocomplete="off" enterkeyhint="search" aria-label="找種類"><div class="dlc" id="ckr"></div></div>`+h}
function ckFind(){const v=nk($('ckq').value).trim(),r=$('ckr');if(!v){r.innerHTML='';return}const A=KG.flatMap(g=>g[2]),g=kdG(v),l=[...new Set([...(A.includes(g)?[g]:[]),...A.filter(k=>k.toLowerCase().includes(v))])].slice(0,6);r.innerHTML=l.length?l.map(ckB).join(''):'<span class="sub">找不到，換個說法，或在下面找找看</span>'}
$('scenes').addEventListener('input',e=>{if(e.target.id==='ckq')ckFind()});$('scenes').addEventListener('keydown',e=>{if(e.target.id==='ckq'&&e.key==='Enter'&&!e.isComposing){e.preventDefault();ckFind();const b=$('ckr').querySelector('button');if(b)b.click()}});
function ckCard(){const k=CKB,n=k==='住宿'?prods().filter(P=>kdOf(P)==='住宿').length:lkL(k).length,u=lkU(k),t=esc(lkN(k));$('tip').style.display='none';$('scenes').innerHTML=`<div class="ckc"><b>${kdE(k)} ${t}，不用填重量</b><p>${k==='住宿'?'填幾晚、幾個人，就幫你算每人每晚多少錢。':`看到一${u}就記一${u}。記兩${u}，就自動並排，告訴你差在哪。`}${n?`<br>你已經記過 <b style="display:inline;font-size:inherit">${n} ${u}</b>。`:''}</p>${n>1?`<button type="button" data-ckv="1">⚖️ 看這 ${n} ${u}的比較</button>`:''}<button type="button"${n>1?' class="ghost"':''} data-cka="1">＋ 記${n?'下':''}一${u}${t}</button><button type="button" class="plain" data-ckx="1">‹ 換一種</button></div>`;return 1}
function ckTap(b){const d=b.dataset;if(d.ckx){CKB='';scMore=true;if(S.sc)scOpen=true;drawScenes();return 1}
 if(d.cka){lkAdd(CKB);return 1}if(d.ckv){if(CKB==='住宿')stGo0();else openKd(CKB);return 1}
 if(d.s==='tech'&&S.sc!=='tech'){CKO='大家電';scMore=true;if(S.sc)scOpen=true;drawScenes();const e=$('scenes').querySelector('details[open]');CKO='';if(e)e.scrollIntoView({block:'center'});return 1}
 const k=d.ck;if(!k)return 0;if(BIGK.has(k)||k==='住宿'){CKB=k;drawScenes();$('scenes').scrollIntoView({block:'center'});return 1}
 const [id,u]=ckU(k),mt=S.items.every(x=>!x.p&&!x.q);gsHome();$('gs').textContent='';scOpen=scMore=false;S.sc=id;S.ug=0;S.ck=k;S.cke=kdE(k);const ch=setG(grp(u),u);if(mt)S.items.forEach(x=>{if(!filled(x))x.u=u});if(mt)S.daily='';draw();calc();if(ch)$('gs').textContent=`已經填的商品也改成「${UM[u][1]}」了，請看一下數字對不對。`;return 1}
// 打了名稱，上面的種類跟著變；選了種類沒打名稱，店家也照種類給
{const a=autoSc;autoSc=function(i){const s0=S.sc,k=kdG(S.items[i]&&S.items[i].n);a(i);const o=S.ck||'';if(k&&!BIGK.has(k)&&k!=='住宿'&&ckU(k)[0]===S.sc){S.ck=k;S.cke=kdE(k)}else if(S.sc!==s0)S.ck='';if((S.ck||'')!==o){drawScenes();save()}}}
{const s=stK;stK=function(x){return s(x)||(S.ck&&S.sc&&S.items.includes(x)?ZC[S.ck]||'':'')}}
{const s=setV;setV=function(v){if(CKB){CKB='';scMore=false;drawScenes()}s(v)}}
document.addEventListener('click',e=>{if(e.target.closest('[data-cm]')&&CKB){CKB='';drawScenes()}},true);
drawHist();
{const d=drawScenes;drawScenes=function(){d();$('vcmp').classList.toggle('ckon',!!CKB)}}
