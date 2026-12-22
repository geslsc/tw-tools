# -*- coding: utf-8 -*-
# v14：旅遊分帳加入「已轉帳」確認：結算的每一筆轉帳可以標記已轉帳（也可只轉一部分），共編時同步，可取消
import re as _re
CSS += r"""
.transfer{flex-wrap:wrap}
.transfer .pbtn{margin-left:auto;display:flex;gap:6px;flex-wrap:wrap}
.transfer .pbtn button{font-size:13px;padding:6px 10px;min-height:36px;border-radius:9px}
.transfer .ppart{flex-basis:100%;display:flex;gap:6px;align-items:center;margin-top:8px}
.transfer .ppart input{width:120px;font-size:16px;padding:6px 8px}
.paid{display:flex;align-items:center;gap:8px;flex-wrap:wrap;background:#eefaf3;border:1px solid #bfe7cf;border-radius:12px;padding:8px 12px;margin:6px 0;font-size:14.5px}
.paid .amt{font-weight:700;color:#1b7a46}
.paid small{color:var(--muted)}
.paid button{margin-left:auto;font-size:13px;padding:4px 10px;min-height:34px}
.exp.pay{background:#f3fbf6}
.exp.pay .t{color:#1b7a46}
.allpaid{background:#eefaf3;border-radius:12px;padding:12px 14px;font-weight:700;color:#1b7a46;margin:12px 0}
"""
SP = {t["slug"]: t for t in TOOLS}["split"]
sc = SP["script"]

m = _re.search(r"function settle\(S\)\{.*?return \{paid,owe,net,tr:tr\.filter\(t=>t\[2\]>0\)\}\}", sc, _re.S)
assert m
sc = sc.replace(m.group(0), r"""const PAYI='✅ 已轉帳';const isPay=x=>x.item===PAYI&&x.to&&x.to.length===1;
function settle(S){const ids=S.members.map(m=>m.id),ix=new Map(ids.map((id,i)=>[id,i])),n=ids.length,paid=Array(n).fill(0),owe=Array(n).fill(0),sent=Array(n).fill(0),got=Array(n).fill(0);
 S.exp.forEach(x=>{const to=x.to.filter(id=>ix.has(id));if(!ix.has(x.by)||!to.length)return;
  if(isPay(x)){sent[ix.get(x.by)]+=x.amt;got[ix.get(to[0])]+=x.amt;return}
  paid[ix.get(x.by)]+=x.amt;to.forEach(id=>owe[ix.get(id)]+=x.amt/to.length)});
 const net=paid.map((p,i)=>p-owe[i]+sent[i]-got[i]);const cr=[],db_=[];
 net.forEach((v,i)=>{if(v>0.5)cr.push([i,v]);else if(v<-0.5)db_.push([i,-v])});
 cr.sort((a,b)=>b[1]-a[1]);db_.sort((a,b)=>b[1]-a[1]);const tr=[];let a=0,b=0;
 while(a<db_.length&&b<cr.length){const x=Math.min(db_[a][1],cr[b][1]);tr.push([db_[a][0],cr[b][0],Math.round(x)]);db_[a][1]-=x;cr[b][1]-=x;if(db_[a][1]<0.5)a++;if(cr[b][1]<0.5)b++}
 return {paid,owe,net,sent,got,tr:tr.filter(t=>t[2]>0),pays:S.exp.filter(isPay).sort((a,b)=>(a.t||0)-(b.t||0))}}""", 1)

m = _re.search(r"function draw\(\)\{const S=T\(\);drawTrips\(\);drawMembers\(\);drawCloud\(\);.*?\n show\(h\);save\(\)\}", sc, _re.S)
assert m
sc = sc.replace(m.group(0), r"""function draw(){const S=T();drawTrips();drawMembers();drawCloud();if(!S.cloud)setTag();
 const ex=S.exp.filter(x=>!isPay(x)),total=ex.reduce((s,x)=>s+x.amt,0);
 const tm=x=>{if(!x.t)return '';const d=new Date(x.t);return `${d.getMonth()+1}/${d.getDate()} ${String(d.getHours()).padStart(2,'0')}:${String(d.getMinutes()).padStart(2,'0')}`};
 $('list').innerHTML=S.exp.map(x=>isPay(x)?`<div class="exp pay"><div><div class="t">✅ ${esc(mName(S,x.by))} 已轉帳給 ${esc(mName(S,x.to[0]))}</div><div class="m">結清紀錄・${tm(x)}</div></div><div style="display:flex;align-items:center;gap:2px;flex-wrap:wrap;justify-content:flex-end"><span class="amt">${fmt(x.amt)} 元</span><button type="button" class="plain" data-de="${x.id}">取消</button></div></div>`
  :`<div class="exp${editId===x.id?' editing':''}"><div><div class="t">${esc(x.item||'花費')}</div><div class="m">${esc(mName(S,x.by))} 先付・分給 ${x.to.slice().sort().join()===S.members.map(m=>m.id).slice().sort().join()?'全部人':x.to.map(j=>esc(mName(S,j))).join('、')}</div></div><div style="display:flex;align-items:center;gap:2px;flex-wrap:wrap;justify-content:flex-end"><span class="amt">${fmt(x.amt)} 元</span><button type="button" class="plain" data-ee="${x.id}">修改</button><button type="button" class="plain" data-de="${x.id}">刪除</button></div></div>`).join('');
 if(S.members.length<2||!ex.length){show('<span class="sub">先加入至少 2 個人，再記下花費。</span>');save();return}
 const r=settle(S);
 let h=`<div class="sub">「${esc(S.name)}」總共花了</div><div class="big">${fmt(total)} 元</div><div class="sub">平均每人 ${fmt(total/S.members.length)} 元</div>`;
 if(r.tr.length){h+=`<h3 style="margin:14px 0 4px">${r.pays.length?'還沒結清的轉帳':'要這樣轉帳就結清了'}</h3><p class="sub" style="margin:0 0 6px">轉完帳按「✓ 已轉帳」，大家就知道這筆結清了${S.cloud?'（共編的朋友也會同步看到）':''}。</p>`+r.tr.map(t=>{const k=S.members[t[0]].id+'_'+S.members[t[1]].id;return `<div class="transfer" data-tk="${k}"><b>${esc(S.members[t[0]].name)}</b><span class="arrow">→ 轉給 →</span><b>${esc(S.members[t[1]].name)}</b><span class="amt">${fmt(t[2])} 元</span><span class="pbtn"><button type="button" data-pay="${k}" data-amt="${t[2]}">✓ 已轉帳</button><button type="button" class="plain" data-ppart="${k}">只轉一部分</button></span></div>`}).join('')}
 else h+=r.pays.length?'<div class="allpaid">🎉 全部結清了！大家都轉完帳了。</div>':'<p><b>大家剛好打平，不用轉帳 🎉</b></p>';
 if(r.pays.length)h+=`<h3 style="margin:14px 0 4px">已經轉帳的</h3>`+r.pays.map(x=>`<div class="paid">✅ <b>${esc(mName(S,x.by))}</b> → <b>${esc(mName(S,x.to[0]))}</b><span class="amt">${fmt(x.amt)} 元</span><small>${tm(x)}</small><button type="button" class="plain" data-unpay="${x.id}">取消</button></div>`).join('');
 h+=`<details><summary>每個人的明細</summary><table><tr><th>成員</th><th>先付了</th><th>應分攤</th>${r.pays.length?'<th>已轉出／收到</th>':''}<th>還差</th></tr>`+S.members.map((m,i)=>`<tr><td>${esc(m.name)}</td><td>${fmt(r.paid[i])}</td><td>${fmt(r.owe[i])}</td>${r.pays.length?`<td>${r.sent[i]?'轉出 '+fmt(r.sent[i]):''}${r.sent[i]&&r.got[i]?'<br>':''}${r.got[i]?'收到 '+fmt(r.got[i]):''}${!r.sent[i]&&!r.got[i]?'—':''}</td>`:''}<td>${Math.abs(r.net[i])<0.5?'0':(r.net[i]>0?'+':'')+fmt(r.net[i])}</td></tr>`).join('')+`</table><p class="sub">「還差」是正的代表別人還要轉給他，負的代表他還要轉出去。</p></details>`;
 show(h);save()}
function markPaid(k,amt){const S=T(),[a,b]=k.split('_');if(!(amt>0)||!S.members.some(m=>m.id===a)||!S.members.some(m=>m.id===b))return;
 opSaveExp({item:PAYI,amt:Math.round(amt*100)/100,by:a,to:[b]}).then(()=>msg('smsg',`已記下：${mName(S,a)} 轉給 ${mName(S,b)} ${fmt(amt)} 元。按「取消」可以改回來。`))}
$('out').addEventListener('click',e=>{const t=e.target;
 if(t.dataset.pay){markPaid(t.dataset.pay,+t.dataset.amt);return}
 if(t.dataset.unpay){opDelExp(t.dataset.unpay);return}
 if(t.dataset.ppart){const row=t.closest('.transfer');if(row.querySelector('.ppart'))return;const k=t.dataset.ppart;const full=+row.querySelector('[data-pay]').dataset.amt;
  row.insertAdjacentHTML('beforeend',`<span class="ppart"><input inputmode="decimal" placeholder="轉了多少" aria-label="這次轉了多少元"><span>元</span><button type="button" data-pok="${k}">記下</button><button type="button" class="plain" data-pcx>取消</button></span>`);
  const inp=row.querySelector('.ppart input');inp.focus();inp.addEventListener('keydown',ev=>{if(ev.key==='Enter'){ev.preventDefault();row.querySelector('[data-pok]').click()}});return}
 if(t.dataset.pok){const row=t.closest('.transfer'),v=parseFloat(row.querySelector('.ppart input').value),full=+row.querySelector('[data-pay]').dataset.amt;
  if(!(v>0)){row.querySelector('.ppart input').focus();return}if(v>full+0.5&&!confirm(`輸入的 ${fmt(v)} 元比要轉的 ${fmt(full)} 元還多，確定要記下嗎？`))return;markPaid(t.dataset.pok,v);return}
 if(t.dataset.pcx!==undefined){t.closest('.ppart').remove()}});""", 1)

sc = sc.replace("$('copytxt').onclick=function(){const S=T();if(S.members.length<2||!S.exp.length){msg('smsg','還沒有可以結算的花費');return}const r=settle(S),total=S.exp.reduce((s,x)=>s+x.amt,0);",
 "$('copytxt').onclick=function(){const S=T();const ex=S.exp.filter(x=>!isPay(x));if(S.members.length<2||!ex.length){msg('smsg','還沒有可以結算的花費');return}const r=settle(S),total=ex.reduce((s,x)=>s+x.amt,0);", 1)
a = "t+=r.tr.length?r.tr.map(x=>`${S.members[x[0]].name} → ${S.members[x[1]].name}：${fmt(x[2])} 元`).join('\\n'):'大家打平，不用轉帳';"
assert a in sc
sc = sc.replace(a, "t+=r.tr.length?(r.pays.length?'還沒結清：\\n':'')+r.tr.map(x=>`${S.members[x[0]].name} → ${S.members[x[1]].name}：${fmt(x[2])} 元`).join('\\n'):(r.pays.length?'🎉 全部結清了':'大家打平，不用轉帳');\n if(r.pays.length)t+='\\n\\n已轉帳：\\n'+r.pays.map(x=>`✅ ${mName(S,x.by)} → ${mName(S,x.to[0])}：${fmt(x.amt)} 元`).join('\\n');", 1)
a = "t+=`\\n\\n明細：\\n`+S.exp.map("
assert a in sc
sc = sc.replace(a, "t+=`\\n\\n明細：\\n`+ex.map(", 1)
SP["script"] = sc
SP["article"] = SP["article"].replace("<h2>", "<h2>轉完帳記得按「✓ 已轉帳」</h2><p>結算出來的每一筆轉帳，轉完之後按「✓ 已轉帳」就會記下來，還沒轉的會留在「還沒結清」。只先轉一部分也可以按「只轉一部分」填金額。多人共編時，朋友那邊也會同步看到誰已經轉了；按錯了按「取消」就能改回來。</p>\n<h2>", 1)
