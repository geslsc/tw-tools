// ---------- 範例清單：打開先看用起來怎樣。資料只放在畫面上，不存、不同步、不備份；關掉就變回自己的
function dmMk(){H=[];WL=[{id:'dmw',n:'日用品',it:[{id:'d1',n:'衛生紙'},{id:'d2',n:'鮮奶'},{id:'d3',n:'洗衣精'},{id:'d4',n:'牙膏',b:{t:Date.now()-864e5,w:'',n:'牙膏',st:'全聯',p:'59 元'}}]}];
 [['d1','衛生紙','159','100','sheet','10','家樂福','none','',2],['d1','衛生紙','199','100','sheet','10','全聯','bxgy','1+1',1],['d1','衛生紙','129','100','sheet','8','全家','none','',6],['d2','鮮奶','92','936','ml','','全聯','none','',1],['d2','鮮奶','98','936','ml','','7-11','none','',3]].forEach(a=>{const r=recMk(Object.assign(blank('g'),{n:a[1],p:a[2],q:a[3],u:a[4],pk:a[5],st:a[6],k:a[7],v:a[8]}))||recMk(Object.assign(blank('g'),{n:a[1],p:a[2],q:a[3],u:a[4],pk:a[5],st:a[6]}));if(!r)return;r.t=Date.now()-a[9]*864e5;r.li='dmw';r.wi=a[0];r.w='';H.push(r)});H.sort((a,b)=>b.t-a.t)}
function dmIn(){if(DM)return;DM={H,WL};dmMk();document.body.classList.add('dm');openWl('dmw')}
{const c=pbClose;pbClose=function(){const d=DM;if(d){rvX();DM=null;H=d.H;WL=d.WL;document.body.classList.remove('dm')}c();if(d){wCur=null;drawHist();wlDraw()}}}
function dmOn(){return !BK.dm&&!DM&&H.filter(okR).length<3}
function dmCard(){return dmOn()?'<div class="dmc"><button type="button" class="gpb" data-dm="in"><span class="e">🧺</span><span class="m"><b>日用品 <i class="tg ok">範例</i></b><span>點進來看看用起來怎樣，隨便按沒關係</span></span><span class="ar">›</span></button><button type="button" class="plain" data-dm="x">不需要，刪掉範例</button></div>':''}
{const w=wlDraw;wlDraw=function(){w();const e=$('hdm');if(e){const h=dmCard();if(e._h!==h){e.innerHTML=h;e._h=h}}}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-dm]');if(b){e.stopPropagation();const k=b.dataset.dm;if(k==='in')dmIn();else if(k==='out')pbClose();else{BK.dm=1;bks();wlDraw();rvToast('範例刪掉了',()=>{delete BK.dm;bks();wlDraw()})}return}
 if(DM&&e.target.closest('[data-ph],[data-shp],[data-w="inv"],[data-w^="tell"],[data-w="pst"],[data-cmpp],[data-hi]')){e.stopPropagation();e.preventDefault();rvToast('這是範例，這顆在自己的清單裡就能用')}},true);
wlDraw();
// 打名稱時，直接看到會自動排進哪一類、跟幾樣一起比
function rkdUp(){const x=QX,n=$('rn');if(!x||!n||!(x.nu||x.dr)){return}let e=$('rkd');if(!e){n.insertAdjacentHTML('afterend','<p id="rkd" role="status"></p>');e=$('rkd')}const P=x.pid&&prodOf(x.pid),k=String(x.n||'').trim()&&(P?kdOf(P):x.kd||kdG(x.n)),c=k?kdRank(k).it.filter(p=>nkey(p.n)!==nkey(x.n)).length:0,t=k?`🏆 自動排進「${kdE(k)} ${k}」${c?`，跟另外 ${c} 樣一起比`:''}`:'';if(e.textContent!==t)e.textContent=t}
{const p=recPv;recPv=function(){p();rkdUp()}}
document.addEventListener('input',e=>{if(e.target.id==='rn')rkdUp()});
