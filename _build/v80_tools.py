# v80：容量可以不填。沒填的用「一份」記（單位 nq），自己一組，不跟知道容量的混在一起排
def rep80(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep80("const UM=Object.fromEntries(UNITS.map(u=>[u[0],u]));", "const UM=Object.fromEntries(UNITS.map(u=>[u[0],u]));UM.nq=['nq','份','c',1];")
rep80("(gR(r)===g||g==='c'&&gR(r)[0]==='c')", "(gR(r)===g||g==='c'&&gR(r)[0]==='c'&&r.u!=='nq')")
rep80("function perR(r){const u=r.u,g=gR(r);", "function perR(r){const u=r.u,g=gR(r);if(u==='nq')return [1,'一份'];")
rep80("const wPer=u=>{const g=UM[u][2];return ", "const wPer=u=>{const g=UM[u][2];return u==='nq'?[1,'一份']:")
rep80("gdT=r=>`", "gdT=r=>r.u==='nq'?`${pkOf(r)>1?pkOf(r)+' 入，':''}還沒填容量`:`")
# 知道容量的優先排；沒填的放下面
rep80("const g=Object.values(gs).sort((a,b)=>b.length-a.length),m=(g[0]", "const g=Object.values(gs).sort((a,b)=>(a[0].u==='nq')-(b[0].u==='nq')||b.length-a.length),m=(g[0]")
rep80("const gs=Object.values(by).sort((a,b)=>b.length-a.length),m=gs[0]||[]", "const gs=Object.values(by).sort((a,b)=>(a[0].r.u==='nq')-(b[0].r.u==='nq')||b.length-a.length),m=gs[0]||[]")
_n = "⚠ 單位不一樣，沒辦法一起排："
S56["script"] = S56["script"].replace('<p class="kg">' + _n + "</p><div class=\"rk\">${R.no.map(x=>", '<p class="kg">${nqH(R.no.map(x=>x.r))}</p><div class="rk">${R.no.map(x=>').replace('<p class="kg">' + _n + "</p><div class=\"rk\">${R.no.map(r=>", '<p class="kg">${nqH(R.no)}</p><div class="rk">${R.no.map(r=>')
assert S56["script"].count("nqH(") == 2
# 清單裡的每一列：補容量
rep80('<div class="dt2">${wWho(l,r)}${where(r)} ${tagR0(r)}', '<div class="dt2">${r.u===\'nq\'?`<button type="button" class="nqb" data-ed="${r.id}">📏 補容量</button>`:\'\'}${wWho(l,r)}${where(r)} ${tagR0(r)}')
# 表單
rep80("const a=recNo(x),e=recErr(x,r);return a.length?", "const a=recNo(x),e=recErr(x,r);{const y=nqOk(x)&&one({...x,u:'nq',q:'1'},0);if(y&&!y.err)return `${getT({...x,k:x.k},y).replace(/，拿到.*?(?=<\\/span>)/,'')}<b>✓ 可以先存起來</b><span class=\"gtw nqt\">知道${recQw(x)}再補，才能比哪個真的便宜。</span>`}return a.length?")
rep80('aria-label="有幾入"><i>入</i></div>\n<div class="dl" id="rdl">', 'aria-label="有幾入"><i>入</i></div><div id="rvq"></div>\n<div class="dl" id="rdl">')
S56["script"] = S56["script"].rstrip("\n") + r"""
const nqH=l=>l.every(r=>r.u==='nq')?'📏 還沒填容量，不知道大小，先不排名：':l.some(r=>r.u==='nq')?'⚠ 單位不一樣，或還沒填容量，沒辦法一起排：':'⚠ 單位不一樣，沒辦法一起排：';
const nqOk=x=>{const a=recNo(x);return a.length===1&&a[0]===recQw(x)&&!(qv(x)>0)};
{const or=openRec;openRec=function(r,o){const f=y=>{if(!y||y.u!=='nq')return y;const z={...y,q:'',nqe:1};z.u=uFor(guessOf(y.n),y.n)||'g';if(z.u==='nq')z.u='g';return z};or(f(r),f(o));volDraw()};
 const sr=saveRec;saveRec=function(){const x=QX;if(x&&nqOk(x)){const y=one({...x,u:'nq',q:'1'},0);if(y&&!y.err){x.u='nq';x.q='1'}}sr()};
 const pv=recPv;recPv=function(){pv();volDraw()};
 const af=addFromHist;addFromHist=function(id,...a){af(id,...a);let c=0;S.items.forEach(x=>{if(x.u==='nq'){x.u=uFor(guessOf(x.n),x.n)||'g';x.q='';c=1}});if(c){draw();calc()}}}
// 少打字：上次的容量、常見的容量，點一下就填
const VOL={milk:[['330','ml'],['600','ml'],['1000','ml'],['2000','ml']],wash:[['400','ml'],['700','ml'],['1000','ml'],['2000','ml']],skin:[['30','ml'],['50','ml'],['100','ml']],rice:[['1','kg'],['2','kg'],['5','kg']]};
function volL(x){const k=nkey(x.n),o=[],s=new Set(),add=(q,u,pk,t)=>{const i=q+u+pk;if(s.has(i)||o.length>4)return;s.add(i);o.push({q,u,pk,t})};
 if(k.length>1)H.filter(r=>okR(r)&&r.u!=='nq'&&r.id!==x.id&&!dq(r)&&(nkey(r.n)===k||nkey(r.n).includes(k)||k.includes(nkey(r.n)))).sort((a,b)=>b.t-a.t).slice(0,20).forEach(r=>{if(o.length<2)add(String(r.q),r.u,pkOf(r),1)});
 (VOL[recSc(x)]||[]).forEach(([q,u])=>add(q,u,1,0));return o}
function volDraw(){const x=QX,e=$('rvq');if(!x||!e)return;const on=!(parseFloat(x.q)>0)&&!dq(x)&&x.n.trim()&&(x.nu||x.dr||x.nqe),l=on?volL(x):[],h=!on?'':`<p class="nqp">不知道可以先跳過${l.length?'，或點一個：':'。'}</p>${l.length?`<div class="dlc">${l.map((v,i)=>`<button type="button" data-vq="${i}">${v.t?'上次 ':''}${v.q} ${UM[v.u][1]}${v.pk>1?` × ${v.pk}`:''}</button>`).join('')}</div>`:''}`;if(e._h!==h){e._h=h;e.innerHTML=h}}
document.addEventListener('click',e=>{const b=e.target.closest('[data-vq]'),x=QX;if(!b||!x)return;const v=volL(x)[+b.dataset.vq];if(!v)return;x.q=v.q;x.u=v.u;x.pk=v.pk>1?String(v.pk):'';x.qa=0;x.uu=1;$('rq').value=x.q;$('pbb').querySelector('[data-r=u]').value=x.u;$('pbb').querySelector('[data-r=pk]').value=x.pk;recLab();recPv()});
"""
CSS += ".nqb{float:right;min-height:40px;padding:6px 12px;font-size:14px;margin:0 0 4px 8px;background:var(--accent-soft);color:var(--accent);border:0;border-radius:10px;font-weight:700}#rvq .nqp{font-size:14.5px;color:var(--muted);margin:7px 0 5px}#rvq .dlc{margin:0}.pv .nqt{color:inherit}\n"
rep80("f:v=>fmt(v*per,v*per>=100?0:1)", "f:v=>fmt(v*per,v*per>=100||m[0]&&m[0].u==='nq'&&Math.abs(v*per-Math.round(v*per))<.005?0:1)")
rep80("${R.one?'':'・'+esc(prT(r))}${dealT(r)}", "${r.u==='nq'?'・還沒填容量':R.one?'':'・'+esc(prT(r))}${dealT(r)}")
rep80('`<span class="lo">最低 ${R.one', '`<span class="lo">${r.u===\'nq\'&&R.on.length<2?\'\':\'最低 \'}${R.one')
