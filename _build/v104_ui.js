// ---------- 範例：比住宿、買冷氣。隨便按，不會存
const DMX={st:{k:'住宿',e:'🏨',t:'日本住宿',s:'三間飯店，看每人每晚多少錢',d:[
 {n:'東橫INN 新宿',p:'18000',c:'JPY',tw:'3700',st:'Agoda',hn:3,hp:2,hpn:'y',hb:'y',hc:'y',hw:5,xf:'600',xl:'住宿稅'},
 {n:'淺草 小木屋民宿',p:'9600',st:'Airbnb',hn:3,hp:2,hb:'n',hc:'n',hw:14,xf:'1200',xl:'清潔費、服務費',nt:'有廚房可以煮'},
 {n:'上野 溫泉飯店',p:'14800',st:'官網',hn:3,hp:2,hb:'y',hc:'y',hw:8,nt:'有大浴場'}]},
 ac:{k:'冷氣',e:'❄️',t:'買冷氣',s:'安裝費、補助、保固，一起算進去',d:[
 {n:'日立 變頻冷氣',p:'32000',st:'全國電子',xf:'3500',xl:'安裝費、舊機回收',xb:'2000',xr:'節能補助',xw:'3',nt:'月底可能再降'},
 {n:'大金 變頻冷氣',p:'36900',st:'燦坤',xb:'3000',xr:'節能補助、點數',xg:'電風扇',xq:'800',xw:'7'},
 {n:'國際牌 變頻冷氣',p:'29900',st:'momo',xf:'5000',xl:'安裝費、運費',xw:'1'}]}};
let dmSt=null;
function dmGo(k){const D=DMX[k];if(!D||DM)return;if(!$('pbo').hidden)pbClose();try{dmSt=localStorage.getItem('twtools:stay')}catch(_){}DM={H,WL};H=[];WL=[];D.d.forEach((a,i)=>{const {tw,...o}=a,mk=z=>recMk(Object.assign(blank('g'),{c:'TWD'},D.k==='住宿'?{ks:'住宿'}:{},z));let r=mk(o);if(!r&&tw)r=mk({...o,p:tw,c:'TWD'});if(!r)return;r.kd=D.k;r.pid=r.pid||r.id;r.t=Date.now()-i*36e5;H.push(r)});document.body.classList.add('dm');NV=[];openKd(D.k)}
{const c=pbClose;pbClose=function(){const d=!!DM;c();if(d&&!DM){try{dmSt===null?localStorage.removeItem('twtools:stay'):dmSt&&localStorage.setItem('twtools:stay',dmSt)}catch(_){}}}}
{const c=dmIn;dmIn=function(){try{dmSt=localStorage.getItem('twtools:stay')}catch(_){}c()}}
const dmBt=k=>`<button type="button" class="gpb" data-dm="${k}"><span class="e">${DMX[k].e}</span><span class="m"><b>${DMX[k].t} <i class="tg ok">範例</i></b><span>${DMX[k].s}</span></span><span class="ar">›</span></button>`;
{const c=dmCard;dmCard=function(){const h=c();return h&&h.replace('<button type="button" class="plain" data-dm="x">',dmBt('st')+dmBt('ac')+'<button type="button" class="plain" data-dm="x">')}}
window.addEventListener('click',e=>{const t=e.target;if(!t.closest)return;const b=t.closest('[data-dm]');if(b&&DMX[b.dataset.dm]){e.stopPropagation();dmGo(b.dataset.dm);return}if(DM&&t.closest('[data-tbs],[data-sga],[data-kds]')){e.stopPropagation();e.preventDefault();rvToast('這是範例，這顆在自己的紀錄裡就能用')}},true);
{const c=cmDraw;cmDraw=function(){c();const m=$('cmc');if(!m||!m.querySelector('[data-stay]')||m.querySelector('.dmr'))return;const p=[...m.children].pop();p.insertAdjacentHTML('beforebegin','<div class="dmr"><span>🧪 先看範例：</span><button type="button" data-dm="st">🏨 日本住宿</button><button type="button" data-dm="ac">❄️ 買冷氣</button></div>')}}
wlDraw();cmDraw();
