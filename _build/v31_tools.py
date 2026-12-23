# -*- coding: utf-8 -*-
# v31：比價計算器第一步「好輸入」——幾入、優惠用按的、每個商品下面直接寫出算法
# 新欄位 pk＝一份有幾入（空白＝1）；k 新增 add（加 N 元多 1 件）、any（任選 n 件 m 元，v＝'n/m'，不看上面的價格）
S31 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep31(k, a, b, n=1):
    assert S31[k].count(a) == n, (S31[k].count(a), a[:100])
    S31[k] = S31[k].replace(a, b)
CSS += """
/* ---- v31 比價：幾入、優惠按鈕 ---- */
.item .pq{grid-template-columns:1fr}@media(min-width:700px){.item .pq{grid-template-columns:1fr 1.35fr}}
.qp{display:flex;align-items:center;gap:6px}.qp input[data-k=q]{flex:1 1 80px;min-width:0}.qp select{width:auto;flex:none;padding-left:10px;padding-right:24px}.qp input[data-k=pk]{flex:0 0 58px;width:58px;min-width:0;text-align:center;padding-left:4px;padding-right:4px}.qp i{font-style:normal;color:var(--muted);flex:none}
.dl{margin-top:12px}.dl .dt{font-size:14.5px;color:var(--muted);margin-bottom:6px}.dlc{display:flex;flex-wrap:wrap;gap:6px}
.dlc button{background:#fff;color:var(--ink);border:1.5px solid var(--line);border-radius:999px;font-size:14.5px;font-weight:500;padding:7px 12px;min-height:40px}.dlc button.on{background:var(--th,#b35c00);border-color:var(--th,#b35c00);color:#fff;font-weight:700}.dlc button.mo{border-style:dashed;color:var(--muted)}
.dli{display:flex;flex-wrap:wrap;align-items:center;gap:7px;margin-top:9px;font-size:15.5px}.dli input{width:74px;text-align:center;padding:9px 6px}
.pv{margin-top:11px;border-radius:11px;background:var(--th-soft,#fff3df);padding:9px 12px;font-size:14.5px;line-height:1.55}.pv b{font-size:16.5px}.pv.er{background:#fdecec;color:#a61e1e}.pv:empty{display:none}
"""
rep31("body", '按「📷 拍照」，或直接打價格和數量就好。', '按「📷 拍照」，或照著標價打。多包裝記得填「幾入」。')
S = "script"
# ---------- 輸入區
rep31(S, "k:'none',v:'',c:defCur()", "k:'none',v:'',pk:'',c:defCur()")
rep31(S, "const more=x.open||x.k!=='none'||!!x.st;", "const more=x.open||!!x.st;")
_s = S31[S]; _i = _s.index('<div><label>數量</label>'); _j = _s.index('<div class="camrow">', _i)
S31[S] = _s[:_i] + """<div><label>一入多少？有幾入？</label><div class="qp"><input data-k="q" inputmode="decimal" value="${esc(x.q)}" placeholder="例如 500" aria-label="一入多少"><select data-k="u" aria-label="單位">${UNITS.map(u=>`<option value="${u[0]}"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}</select><i>×</i><input data-k="pk" inputmode="numeric" maxlength="4" value="${esc(x.pk||'')}" placeholder="1" aria-label="有幾入"><i>入</i></div></div></div>
<div class="dl">${dealHTML(x,i)}</div>
""" + _s[_j:]
rep31(S, "＋ 促銷、在哪買", "＋ 在哪買")
_s = S31[S]; _i = _s.index('\n<div class="promo"><div><label>有促銷嗎？'); _j = _s.index("</div>`:''}<div class=\"sugbox\"", _i)
S31[S] = _s[:_i] + _s[_j:]
rep31(S, "</div>`:''}<div class=\"sugbox\"", "</div>`:''}<div class=\"pv\" data-pv=\"${i}\"></div><div class=\"sugbox\"")
rep31(S, 'inputmode="decimal" value="${esc(x.p)}" placeholder="例如 199"', 'inputmode="decimal" value="${x.k===\'any\'?\'\':esc(x.p)}"${x.k===\'any\'?\' disabled\':\'\'} placeholder="${x.k===\'any\'?\'填下面的任選價\':\'例如 199\'}"')
rep31(S, "<label>價格</label>", "<label>一份的價格</label>")
rep31(S, "function drawItems(){", r"""// ---------- 優惠：常用的直接按，其他收在「更多」
const pkOf=x=>{const n=parseInt(x.pk,10);return n>0?n:1};
const bg=v=>{const m=String(v||'').match(/^(\d*)\s*[+＋送]\s*(\d*)$/);return m?[+m[1]||0,+m[2]||0]:[0,0]},anyOf=v=>{const m=String(v||'').split('/');return [parseInt(m[0],10)||0,parseFloat(m[1])||0]};
const DL=[['1+1','買 1 送 1'],['2+1','買 2 送 1'],['3+1','買 3 送 1']];
function dealHTML(x,i){const b=(k,t,on)=>`<button type="button" data-dl="${k}" data-di="${i}" class="${on?'on':''}">${on?'✓ ':''}${t}</button>`,std=x.k==='bxgy'&&!x.cu&&DL.some(d=>d[0]===x.v),oth=x.k==='bxgy'&&!std;
 const ex=x.dm||oth||['any','add','off'].includes(x.k);let f='';const inp=(p,v,ph,l)=>`<input data-dv="${p}" data-di="${i}" inputmode="decimal" maxlength="7" autocomplete="off" value="${v||''}" placeholder="${ph}" aria-label="${l}">`;
 if(oth){const [a,c]=bg(x.v);f=`買 ${inp('b',a,'5','買幾')} 送 ${inp('g',c,'2','送幾')}`}
 else if(x.k==='second')f=`第 2 件打 ${inp('v',esc(x.v),'6','第二件打幾折')} 折`;
 else if(x.k==='off')f=`打 ${inp('v',esc(x.v),'85','打幾折')} 折`;
 else if(x.k==='add')f=`再加 ${inp('v',esc(x.v),'1','加多少元')} 元，多 1 件`;
 else if(x.k==='any'){const [a,c]=anyOf(x.v);f=`任選 ${inp('n',a,'3','任選幾件')} 件，共 ${inp('m',c,'99','總共多少')} ${esc(CS[x.c]||CM[x.c][1])}`}
 return `<div class="dt">🏷️ 有優惠就按一下</div><div class="dlc">${DL.map(d=>b(d[0],d[1],std&&x.v===d[0])).join('')}${b('second','第 2 件打折',x.k==='second')}${ex?b('any','任選幾件',x.k==='any')+b('add','加 1 元多 1 件',x.k==='add')+b('off','全部打折',x.k==='off')+b('oth','買幾送幾',oth):`<button type="button" class="mo" data-dl="more" data-di="${i}">更多 ▾</button>`}</div>${f?`<div class="dli">${f}</div>`:''}`}
// 每個商品下面的一行：付多少、拿到多少、單價
function perOf(its,g){if(g==='m'){if(its.some(x=>x.unit[0]==='jin'||x.unit[0]==='liang'))return [600,'每台斤'];if(its.every(x=>x.unit[0]==='kg'))return [1000,'每公斤'];return its.every(x=>x.one<=50)?[1,'每 1 公克']:[100,'每 100 公克']}
 if(g==='v'){if(its.every(x=>x.unit[0]==='l'))return [1000,'每公升'];return its.every(x=>x.one<=50)?[1,'每 1 毫升']:[100,'每 100 毫升']}
 const us=[...new Set(its.map(x=>x.unit[1]))];return [1,'每'+(us.length===1?' 1 '+us[0]:' 1 件')]}
function drawPv(){const R=S.items.map((x,i)=>one(x,i));S.items.forEach((x,i)=>{const e=$('items').querySelector(`[data-pv="${i}"]`),r=R[i];if(!e)return;e.className='pv'+(r&&r.err&&!r.soft?' er':'');if(!r){e.innerHTML='';return}if(r.err){e.textContent=r.err.replace(r.nm+' ','');return}
  const [per,pl]=perOf(R.filter(y=>y&&!y.err&&y.g===r.g),r.g),n=r.cnt*r.pk,q=+x.q*n,u=r.unit[1];
  e.innerHTML=(r.cnt>1||r.pk>1||x.k==='off'?`${r.cnt>1?r.how:'付'} ${r.ptxt}，拿到 ${r.cnt>1&&r.pk>1?`${r.cnt} 份、`:''}${n>1?`${n} ${r.pk>1?'入':'份'}，`:''}共 ${fmt(q,q%1?1:0)} ${u}<br>`:'')+`<b>${pl} ${fmt(r.cost/r.base*per,2)} 元</b>${n>1&&r.g!=='c'?`・平均每${r.pk>1?'入':'份'} ${fmt(r.cost/n,1)} 元`:''}`})}
function drawItems(){""")
# ---------- 計算
_s = S31[S]; _i = _s.index("function one(x,i){"); _j = _s.index(" const c=x.c||'TWD',fx=rateOf(c)", _i)
S31[S] = _s[:_i] + r"""function one(x,i){const q=parseFloat(x.q),A=anyOf(x.v),p=x.k==='any'?A[1]:parseFloat(x.p),pk=pkOf(x);if(!(q>0)||x.k!=='any'&&!(p>0))return null;const nm=x.n.trim()||'商品 '+L[i],u=UM[x.u];let cnt=1,cost=p,txt='單買 1 份',how='付';const bad=t=>({err:`${nm} ${t}`,nm:nm,soft:true});
 if(x.k==='second'){if(!x.v)return bad('還沒填第 2 件打幾折');const r=rate(x.v);if(r===null)return {err:`${nm} 的折數看不懂`,nm};cnt=2;cost=p+p*r;txt=`買 2 份（第 2 件 ${x.v} 折）`;how='買 2 份付'}
 else if(x.k==='bxgy'){const [b,g]=bg(x.v);if(!(b>0&&g>0))return bad('還沒填買幾送幾');cnt=b+g;cost=p*b;txt=`買 ${b} 送 ${g}`;how=`付 ${b} 份`}
 else if(x.k==='add'){const a=parseFloat(x.v);if(!(a>=0))return bad('還沒填要加多少元');cnt=2;cost=p+a;txt=`加 ${a} 元多 1 件`;how='買 2 份付'}
 else if(x.k==='any'){if(!(A[0]>0&&A[1]>0))return bad('還沒填任選幾件、多少錢');cnt=A[0];cost=A[1];txt=`任選 ${A[0]} 件`;how=`買 ${A[0]} 份付`}
 else if(x.k==='off'){if(!x.v)return bad('還沒填打幾折');const r=rate(x.v);if(r===null)return {err:`${nm} 的折數看不懂`,nm};cost=p*r;txt=`打 ${x.v} 折`}
""" + _s[_j:]
rep31(S, "soft:true};\n const fee", "soft:true,nm};\n const fee")
rep31(S, "base:q*u[3]*cnt,cost:ct,cnt,txt,qtxt:`${+q} ${u[1]}`", "base:q*u[3]*cnt*pk,one:q*u[3],pk,how,cost:ct,cnt,txt,qtxt:`${+q} ${u[1]}${pk>1?` × ${pk} 入`:''}`")
rep31(S, "function calc(){save();const its=[];msg('');", "function calc(){save();drawPv();const its=[];msg('');")
_s = S31[S]; _i = _s.index("const g=gs[0];let per,pl;"); _j = _s.index(" its.forEach(x=>{x.up=x.cost/x.base*per", _i)
S31[S] = _s[:_i] + """const g=gs[0],[per,pl]=perOf(its,g);if(g==='c'){const us=[...new Set(its.map(x=>x.unit[1]))];if(us.length>1)msg('提醒：有的用「'+us.join('」、有的用「')+'」計算，請確認是同樣的東西在比。')}
""" + _s[_j:]
rep31(S, "買一次${b.cnt>1?'（'+b.cnt+' 件）':''}", "買一次${b.cnt>1?'（'+b.cnt+' 份）':''}")
rep31(S, "${x.cnt} 件`).join('、')} 才有這個單價，只買 1 件不算", "${x.cnt} 份`).join('、')} 才有這個單價，只買 1 份不算")
rep31(S, "$('daily').addEventListener('input'", r"""function redeal(i){const el=$('items').querySelector(`.item[data-i="${i}"] .dl`);if(el)el.innerHTML=dealHTML(S.items[i],i)}
$('items').addEventListener('click',e=>{const t=e.target.closest('[data-dl]');if(!t)return;const i=+t.dataset.di,x=S.items[i],k=t.dataset.dl,was=x.k;if(k==='more'){x.dm=1;redeal(i);return}
 const std=/^\d\+\d$/.test(k),on=t.classList.contains('on');x.cu=0;if(on){x.k='none';x.v='';x.dm=0}else if(std){x.k='bxgy';x.v=k}else if(k==='oth'){x.k='bxgy';x.v='';x.cu=1}else{x.k=k;x.v=k==='add'?'1':''}
 if((was==='any')!==(x.k==='any')){drawItems()}else redeal(i);calc();const f=$('items').querySelector(`.item[data-i="${i}"] .dli input`);if(f&&!f.value)f.focus({preventScroll:true})});
$('items').addEventListener('input',e=>{const d=e.target.dataset;if(d.dv===undefined)return;const x=S.items[+d.di],q=p=>e.target.closest('.dli').querySelector(`[data-dv="${p}"]`).value.trim();
 x.v=x.k==='bxgy'?q('b')+'+'+q('g'):x.k==='any'?q('n')+'/'+q('m'):e.target.value.trim();calc()});
$('daily').addEventListener('input'""")
# ---------- 拍照：「200ml × 3 入」直接填到「幾入」
rep31(S, "add=(q,u,lab,h,pr)=>{q=Math.round(q*1000)/1000;const k=q+u;", "add=(q,u,lab,h,pr,pk)=>{q=Math.round(q*1000)/1000;const k=q*(pk||1)+u;")
rep31(S, "out.push({q,u,lab,s:pr*1000+h})}", "out.push({q,u,lab,pk:pk||1,s:pr*1000+h})}")
rep31(S, "add(+m[1]*+m[3],u,", "add(+m[1],u,"); rep31(S, "${UM[u][1]}`,l.h,3)}\n  const r2", "${UM[u][1]}`,l.h,3,+m[3])}\n  const r2")
rep31(S, "add(+m[1]*+m[2],u,", "add(+m[2],u,"); rep31(S, "${UM[u][1]}`,l.h,3)}\n  const r3", "${UM[u][1]}`,l.h,3,+m[1])}\n  const r3")
rep31(S, "x.q=String(c.q);x.u=c.u;", "x.q=String(c.q);x.u=c.u;x.pk=c.pk>1?String(c.pk):'';")
# ---------- 紀錄：記住幾入和優惠
rep31(S, "const small=r.base/(r.cnt||1)<=200;", "const small=r.base/(r.cnt||1)/pkOf(r)<=50;")
rep31(S, "${esc(String(r.q))} ${UM[r.u]?UM[r.u][1]:''}・${pr}・", "${esc(String(r.q))} ${UM[r.u]?UM[r.u][1]:''}${pkOf(r)>1?' × '+pkOf(r)+' 入':''}・${pr}${dealT(r)}・")
rep31(S, "function recHTML(r,btns){", "function dealT(r){const v=esc(r.v||'');return r.k==='bxgy'?`・買 ${v.replace('+',' 送 ')}`:r.k==='second'?`・第 2 件 ${v} 折`:r.k==='off'?`・打 ${v} 折`:r.k==='add'?`・加 ${v} 元多 1 件`:r.k==='any'?`・任選 ${anyOf(r.v)[0]} 件`:''}\nfunction recHTML(r,btns){")
rep31(S, "p:String(r.p),q:String(r.q),u:r.u,", "p:r.k==='any'?'':String(r.p),q:String(r.q),pk:r.pk?String(r.pk):'',u:r.u,")
rep31(S, "S.items.forEach((x,i)=>{const p=parseFloat(x.p),q=parseFloat(x.q);", "S.items.forEach((x,i)=>{const p=x.k==='any'?anyOf(x.v)[1]:parseFloat(x.p),q=parseFloat(x.q);")
rep31(S, "(s.k||'none')===x.k)return}", "(s.k||'none')===x.k&&(s.v||'')===(x.v||'')&&pkOf(s)===pkOf(x))return}")
rep31(S, "p,q,u:x.u,k:x.k,", "p,q,pk:pkOf(x),u:x.u,k:x.k,")
rep31(S, "o.v===rec.v&&", "o.v===rec.v&&pkOf(o)===rec.pk&&")
rep31(S, "用「促銷」選項就能算進去", "按下面的優惠按鈕就能算進去")
