# v92：旅遊分帳的範例帳本。只放在畫面上，不存、不同步、不上雲端；結束就變回自己的
def rep92(k, a, b, n=1): rep50(k, a, b, n)
rep92("body", '<div class="syc" id="syn" hidden></div>', '<div id="dmb"><span id="dmt">🧪 這是範例，隨便按，不會存</span><button type="button" id="dmo">結束範例</button></div><div class="syc" id="syn" hidden></div>')
rep92("body", '<div id="metop"></div>', '<div id="hdm"></div><div id="metop"></div>')
rep92("script", "const save=()=>{const c=D.cur;pull();", "const save=()=>{if(DT)return;const c=D.cur;pull();")
rep92("script", "function pull(){let o=null;", "let DT=null;\nfunction pull(){if(DT)return false;let o=null;")
rep92("script", "SY.init({apply(M){", "SY.init({dm:()=>!!DT,apply(M){dtOut();")
rep92("script", "addEventListener('hashchange',()=>{if(/^#trip=/", "addEventListener('hashchange',()=>{if(/^#(trip|c)=/.test(location.hash))dtOut();if(/^#trip=/")
rep92("script", "function cloud(){if(!FB_CFG)", "function cloud(){if(!FB_CFG||DT)")
rep92("script", "function draw(){const S=T();drawTrips();", "function draw(){const S=T();dtCard();drawTrips();")
rep92("script", "$('newtrip').onclick=()=>{", "$('newtrip').onclick=()=>{dtOut();")
rep92("script", "// ---------- 事件\n", """// ---------- 範例帳本
function dtMk(){const h=36e5,t=Date.now(),E=(id,item,amt,by,ago,d,to)=>({id,item,amt,by,to:to||['a','b','c'],t:t-ago*h,...(d?{d:JSON.stringify(d)}:{})});
 return {cur:'dt',trips:[{id:'dt',name:'墾丁兩天一夜',me:'a',solo:0,t,members:[{id:'a',name:'小安'},{id:'b',name:'小美'},{id:'c',name:'阿凱'}],exp:[E('e1','民宿',6000,'a',30,{k:'stay',f:{hotel:'海邊小屋',nights:'1'}}),E('e2','海鮮晚餐',2400,'b',26,{k:'meal',f:{meal:'晚餐'},s:[{n:'啤酒',a:600,to:['b','c']}]}),E('e3','油錢',900,'c',5,{k:'gas',f:{}})]}]}}
function dtIn(){if(DT)return;closeSet();askDel(0);stopSync();DT=D;D=dtMk();document.body.classList.add('dm');reopen();const b=$('dmb');scrollTo(0,Math.max(0,b.getBoundingClientRect().top+scrollY-80))}
function dtOut(){if(!DT)return;D=DT;DT=null;document.body.classList.remove('dm');const o=$('odd');if(o)o.hidden=true;msg('smsg','');reopen()}
// 還沒開始記帳的人才看得到；刪掉就不再出現
function dtCard(){const e=$('hdm'),on=!DT&&!D.nodm&&!/^#(c|trip)=/.test(location.hash)&&!D.trips.some(t=>t.cloud||t.members.length||t.exp.length);const h=on?'<div class="dmc"><button type="button" class="gpb" data-dt="in"><span class="e">🧳</span><span class="m"><b>墾丁兩天一夜 <i class="tg ok">範例</i></b><span>點進來看看記好的帳長怎樣，隨便按沒關係</span></span><span class="ar">›</span></button><button type="button" class="plain" data-dt="x">不需要，刪掉範例</button></div>':'';if(e._h!==h){e.innerHTML=h;e._h=h}}
let dtTm=0;const dtSay=t=>{const e=$('dmt');e.textContent=t;clearTimeout(dtTm);dtTm=setTimeout(()=>{e.textContent='🧪 這是範例，隨便按，不會存'},5000)};
document.addEventListener('click',e=>{const b=e.target.closest('[data-dt],#dmo');if(b){e.stopPropagation();if(b.id==='dmo'){dtOut();scrollTo(0,0)}else if(b.dataset.dt==='in')dtIn();else{D.nodm=1;save();draw()}return}
 if(DT&&e.target.closest('[data-iv="1"],#gocloud,#deltrip')){e.stopPropagation();e.preventDefault();dtSay(e.target.id==='deltrip'?'這是範例，按右邊「結束範例」就會關掉':'這是範例，不能傳。自己的帳本就可以傳給朋友')}},true);
// ---------- 事件
""")
CSS += """
#splitapp #dmb{position:sticky;top:74px;z-index:8;box-shadow:0 3px 10px rgba(0,0,0,.12)}.dm #syn,.dm #splitapp .syc,.dm #importbox{display:none!important}#splitapp #hdm:empty{display:none}#splitapp #hdm .dmc{margin:14px 0 4px}#splitapp .dmc .gpb{border:1.5px dashed #e3a5bd}
#mysum .msw em{color:#fff!important}.dm #ctag{display:none}
"""
