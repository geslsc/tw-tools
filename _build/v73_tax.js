// ---------- 國外買東西：標價含稅還是未稅、會不會退稅。勾了退稅就用退稅後的錢來比
const TXF=['tx','tr','rf','rv','ru'],TXN={JPY:'税込、税抜'};
const jpFood=d=>d>='2027-04-01'&&d<='2029-03-31'?1:8;
const txDay=x=>/^\d{4}-\d\d-\d\d$/.test(x.day||'')?x.day:x.t?dayS(x.t):today();
const txFd=x=>x.tr?x.tr==='f':!/酒|beer|wine/i.test(x.n||'')&&SGP[0][2].concat('supp').includes(QX===x?recSc(x):guessOf(x.n)||S.sc||'');
const txR=x=>x.c!=='JPY'?0:txFd(x)?jpFood(txDay(x)):10;
// 店裡付多少、大約退多少；cost 是這幾份的標價（不含運費）
function txCalc(x,cost){if(!x.c||x.c==='TWD')return {pay:cost,back:0};const R=txR(x);let pay=cost;if(x.c==='JPY'&&x.tx)pay=Math.floor(cost*(1+R/100)+1e-6);if(!x.rf)return {pay,back:0};if(x.c==='JPY')return {pay,back:pay-Math.ceil(pay/(1+R/100)-1e-6)};const v=parseFloat(x.rv);if(!(v>0))return {pay,err:'還沒填大約可以退多少'};const back=x.ru==='$'?v:pay*v/100;return back<pay?{pay,back}:{pay,err:'退稅的錢比價錢還多，再看一下'}}
const cyT=(c,v)=>{const k=CM[c];return `${k[2]}${fmt(v,k[3])}${k[2]?'':' '+k[1]}`};
const txLine=(x,r)=>r.back?`<span class="gtr">🧾 大約退 ${cyT(r.cur,r.back)}，<b>退稅後 ${cyT(r.cur,r.pay-r.back)} ≈ ${fmt(r.cost)} 元</b></span>`+(x.c==='JPY'&&r.pay-r.back<5000?'<span class="gtw">⚠ 單買這個不到 5,000 日圓，要跟同一家店的其他東西一起買才能退</span>':x.c==='KRW'&&r.pay<15000?'<span class="gtw">⚠ 單買這個不到 15,000 韓元，要跟同一家店的其他東西一起結帳才能退</span>':''):'';
function txHTML(x){if(!x.c||x.c==='TWD'||!CM[x.c])return '';const b=(a,v,t,on)=>`<button type="button" data-txa="${a}" data-txv="${v}" class="${on?'on':''}" aria-pressed="${!!on}">${on?'✓ ':''}${t}</button>`,J=x.c==='JPY',f=txFd(x);
 return `<div class="txb">${J?`<div class="dt">標價是哪一種？</div><div class="dlc">${b('tx','','含稅（税込）',!x.tx)}${b('tx','1','未稅（税抜）',x.tx)}</div>`:''}<label class="ck"><input type="checkbox" data-txc="1"${x.rf?' checked':''}>🧾 這個會退稅</label>${J&&(x.tx||x.rf)?`<div class="dt">稅是多少？</div><div class="dlc">${b('tr','g','一般、酒 10%',!f)}${b('tr','f',`食品 ${jpFood(txDay(x))}%`,f)}</div>`:''}${x.rf?`${J?'':`<div class="txv"><span>大約退</span><input data-txi="1" inputmode="decimal" maxlength="9" value="${esc(x.rv||'')}" placeholder="例如 ${x.ru==='$'?'1000':'7'}" aria-label="大約退多少"><div class="dlc">${b('ru','','%',x.ru!=='$')}${b('ru','$',esc(CM[x.c][1]),x.ru==='$')}</div></div>`}<div class="sub">${J?'同一天在同一家店，未稅滿 5,000 日圓才能退。先付含稅價，離開日本時在機場退，可能會扣手續費。':x.c==='KRW'?'一張收據含稅滿 15,000 韓元才能退，通常退 6%～9%。看退稅單上的金額最準。':'每個國家規定不同，看退稅單上的金額最準。'}</div>`:''}</div>`}
const txF=(x,r)=>x.c&&x.c!=='TWD'&&(x.tx||x.rf)?{tx:x.tx?1:0,tr:x.c==='JPY'?txFd(x)?'f':'g':'',rf:x.rf?1:0,rv:String(x.rv||''),ru:x.ru==='$'?'$':'',py:r&&r.pay?+(+r.pay).toFixed(2):0}:{};
const txK=x=>x.c==='TWD'?'':[x.tx?1:0,x.rf?1:0,x.tx||x.rf?txFd(x)?'f':'g':'',x.rf?x.rv||'':'',x.rf?x.ru||'':''].join();
function txOf(e){if(e.target.closest('#rfx'))return [QX,-1];const it=e.target.closest('#items .item');return it?[S.items[+it.dataset.i],+it.dataset.i]:[null]}
function txGo(x,i){if(i<0){recFx();recPv()}else{const y=document.querySelector(`#items .item[data-i="${i}"] .txb`),h=y&&y.parentElement;if(y){y.outerHTML=txHTML(x)}save();calc();sugAll()}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-txa]');if(!b)return;const [x,i]=txOf(e);if(!x)return;const k=b.dataset.txa,v=b.dataset.txv;x[k]=k==='tx'?+v:v;if(k==='ru')x.rv='';txGo(x,i)});
document.addEventListener('change',e=>{if(!e.target.dataset.txc)return;const [x,i]=txOf(e);if(!x)return;x.rf=e.target.checked?1:0;txGo(x,i);if(x.rf&&x.c!=='JPY'){const w=i<0?$('rfx'):document.querySelector(`#items .item[data-i="${i}"]`);goField(w.querySelector('[data-txi]'))}});
document.addEventListener('input',e=>{if(!e.target.dataset.txi)return;const [x,i]=txOf(e);if(!x)return;x.rv=e.target.value.replace(/,/g,'').trim();if(i<0)recPv();else{save();calc();sugAll()}});
