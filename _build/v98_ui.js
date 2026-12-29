// ---------- 比住宿：不管網站寫每晚還是全部，都換成「每人每晚」再比
const stL=()=>{try{return JSON.parse(localStorage.getItem('twtools:stay')||'{}')||{}}catch(_){return {}}};
function isSt(x){return !!x&&(x.ks==='住宿'||kX(x)==='住宿')}
function nN(v,m){const n=Math.round(+v);return n>=1?Math.min(n,m):1}
gqT.h=['🛏️','早餐、取消、離車站多遠？','這幾樣常常比差幾百塊重要'];
gqV.h=x=>[x.hb==='y'?'有早餐':x.hb==='n'?'沒早餐':'',x.hc==='y'?'可免費取消':x.hc==='n'?'不能取消':'',+x.hw?`車站 ${+x.hw} 分`:''].filter(Boolean).slice(0,2).join('，');
const seg=(k,x,l)=>`<div class="sgm">${l.map(o=>`<button type="button" data-hk="${k}" data-hv="${o[0]}" aria-pressed="${String(x[k]||'')===o[0]}" class="${String(x[k]||'')===o[0]?'on':''}">${o[1]}</button>`).join('')}</div>`;
const stp=(k,x,t,u)=>`<div class="stp"><span>${t}</span><button type="button" data-hs="${k}|-1" aria-label="${t}少一">－</button><b>${nN(x[k],99)} ${u}</b><button type="button" data-hs="${k}|1" aria-label="${t}多一">＋</button></div>`;
const stForm=x=>`<p class="stq">網站寫的這個價格是？</p>${seg('hpn',x,[['','全部的錢'],['y','每晚的錢']])}<div class="stw">${stp('hn',x,'住幾晚','晚')}${stp('hp',x,'幾個人','人')}</div><p class="sth">同一趟旅行，下一間會自動帶入一樣的天數和人數。</p>`;
const hForm=x=>`<div class="xr"><b class="xl">🍳 有早餐嗎？</b>${seg('hb',x,[['y','有'],['n','沒有'],['','不確定']])}</div><div class="xr"><b class="xl">↩️ 可以免費取消嗎？</b>${seg('hc',x,[['y','可以'],['n','不行'],['','不確定']])}</div><div class="xr"><label for="xhw">🚉 離最近的車站，走路幾分鐘？</label><div class="xi"><input id="xhw" data-xk="hw" inputmode="numeric" maxlength="3" placeholder="例如 5" value="${esc(String(x.hw||''))}" autocomplete="off"><span>分鐘</span></div></div>`;
// 跟著名稱切換：是住宿就換成住宿的問題
function stUp(){const x=QX,b=$('pbb');if(!x||!b||!$('rp')||!$('rfx'))return;const on=isSt(x);b.classList.toggle('stay',on);const T=(s,t)=>{const e=b.querySelector(s);if(e&&e.textContent!==t)e.textContent=t},old=$('stb');
 if(!on){if(old){old.remove();const h=b.querySelector('.gq[data-g="h"]');if(h)h.hidden=true;T('label[for=rn]','這是什麼？');T('label[for=rp]','多少錢？');T('.gq[data-g="st"] .gqh b','在哪一家看到的？')}return}
 if(x.tx||x.rf){x.tx=0;x.rf=0}
 if(!x.hn){const l=stL();x.hn=l.n||1;x.hp=l.p||2}if(!x.hp)x.hp=1;
 if(!old||!old.isConnected||$('rfx').nextElementSibling!==old){if(old)old.remove();$('rfx').insertAdjacentHTML('afterend',`<div id="stb">${stForm(x)}</div>`)}
 $('rn').placeholder='例如 東橫INN 新宿';$('rp').placeholder='例如 18000';
 const g=b.querySelector('.gq[data-g="x"]');if(g&&!b.querySelector('.gq[data-g="h"]')){g.insertAdjacentHTML('beforebegin',gqMk(['h']).replace(/^<div class="gqs">|<\\/div>$/g,''));b.querySelector('.gq[data-g="h"] .gqb').innerHTML=hForm(x)}
 const h=b.querySelector('.gq[data-g="h"]');if(h)h.hidden=false;T('label[for=rn]','哪一間？');T('label[for=rp]','網站上寫多少錢？');T('.gq[data-g="st"] .gqh b','在哪個網站看到的？');T('.gq[data-g="st"] .gqh small','例如 Booking.com、Agoda、官網');T('.gq[data-g="x"] .gqh b','還有其他要付、會拿回的錢嗎？');T('.gq[data-g="x"] .gqh small','稅金、清潔費、度假村費、回饋');T('.gq[data-g="n"] .gqh small','例如 1/20 入住、房間 12 平方公尺');T('label[for=xxf] small','稅金、清潔費、度假村費。填全部加起來多少');
 const e=h&&h.querySelector('em');if(e){const v=gqV.h(x),t=(v||'填')+' ›';if(e.textContent!==t)e.textContent=t;e.className=v?'v':''}}
{const u=exUp;exUp=function(){u();stUp()}}
{const e=exOn;exOn=function(x){return isSt(x)||e(x)}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-hk],[data-hs]');if(!b||!QX)return;const x=QX;if(b.dataset.hk){x[b.dataset.hk]=b.dataset.hv;const s=b.parentElement;s.querySelectorAll('button').forEach(o=>{const on=o===b;o.classList.toggle('on',on);o.setAttribute('aria-pressed',on)})}else{const [k,d]=b.dataset.hs.split('|');x[k]=Math.max(1,Math.min(k==='hn'?60:20,nN(x[k],99)+ +d));b.parentElement.querySelector('b').textContent=`${x[k]} ${k==='hn'?'晚':'人'}`;try{localStorage.setItem('twtools:stay',JSON.stringify({n:nN(x.hn,60),p:nN(x.hp,20)}))}catch(_){}}recPv()});
function stT2(r){return `${nN(r.hn,60)} 晚 ${nN(r.hp,20)} 人`}function ppn(r){return effC(r)/nN(r.hn,60)/nN(r.hp,20)}
{const p=recPv;recPv=function(){p();stUp();const x=QX,e=$('rpv');if(!x||!e||!isSt(x)||x.ms&&MS)return;const r=recMk(x.n?x:{...x,n:'－'});e.innerHTML=r?`<div class="xsum"><b>每人每晚 ${m0(ppn(r))} 元</b><small>${stT2(r)}，全部約 ${m0(effC(r))} 元${+r.xf||+r.xb?`（${exT(r)}）`:''}</small></div>`:''}}
{const k=recK;recK=function(x){return x.ks||k(x)}}
// 入口：比價格裡直接有「比住宿」
{const c=cmDraw;cmDraw=function(){c();const d=$('cmc').querySelector('[data-cm="diff"]');if(d)d.insertAdjacentHTML('afterend','<button type="button" class="cmb" data-stay="1"><i>🏨</i><span><b>出去玩，比住宿</b><small>飯店、民宿，看每人每晚多少錢</small></span><em>›</em></button>')}}
function stGo(){const L=prods().filter(P=>kdOf(P)==='住宿');if(L.length){openTbl([...L].sort((a,b)=>vR(bst(a)[0]||a.rs[0])-vR(bst(b)[0]||b.rs[0]))[0].pid);return}stNew()}
function stNew(){FN=null;openRec(null,{ks:'住宿'});$('pbt').textContent='記一間住宿'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-stay],[data-stn]');if(!b)return;if(b.dataset.stn)stNew();else stGo()});
cmDraw();
