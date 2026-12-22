# -*- coding: utf-8 -*-
# v29：用公費付錢但公費不夠 → 才跳出「差的錢誰先墊」（一個人或很多人湊）
# 墊的錢記在同一筆花費的 d.v＝[{i:成員, a:墊多少（跟這筆同幣別）}]；公費實付＝總額 − 墊的
S29 = {t["slug"]: t for t in TOOLS}["split"]
def rep29(k, a, b, n=1):
    assert S29[k].count(a) == n, (S29[k].count(a), a[:90])
    S29[k] = S29[k].replace(a, b)
CSS += """
/* ---- v29 公費不夠時，誰先墊 ---- */
.fsb{background:#fff4ec;border:1.5px solid #f0b48a;border-radius:14px;padding:13px 14px;margin:0 0 16px}.fsb .hd{font-weight:700;color:#8a3b00;line-height:1.5}.fsb .q{margin:8px 0 7px;font-size:15px}
.fsb .chips{margin:0}.fsb .chips button::before{content:"○";display:inline-block;width:1.25em;color:#a9b3ad;font-weight:700}.fsb .chips button.on{font-weight:700}.fsb .chips button.on::before{content:"✓";color:inherit}
.fsb .am{display:flex;align-items:center;gap:10px;margin-top:8px}.fsb .am b{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}.fsb .am input{width:130px;text-align:right;padding:9px 12px}
.fsb .st{font-size:14.5px;font-weight:700;margin-top:9px;color:#a84300}.fsb .st.ok{color:#1f7a35}
.fsb .or{border-top:1px dashed #f0b48a;margin-top:12px;padding-top:9px;font-size:14px;color:var(--muted)}.fsb .or div{display:flex;flex-wrap:wrap;gap:7px;margin-top:6px}.fsb .or button{background:#fff;color:#5c4400;border:1.5px solid #e2c988;min-height:40px;padding:6px 12px;font-size:14.5px;font-weight:600}
"""
rep29("body", '<label id="sharelab">分給誰</label>', '<div id="fshort"></div>\n<label id="sharelab">分給誰</label>')
# ---------- 資料
rep29("script", "px:+r.px>0?+r.px:1,", "px:+r.px>0?+r.px:1,v:(Array.isArray(r.v)?r.v:[]).slice(0,30).filter(o=>o&&typeof o.i==='string'&&+o.a>0).map(o=>({i:o.i.slice(0,20),a:+o.a})),")
rep29("script", "let fundEdit='';", """let fundEdit='';
// 這筆公費花費裡，大家先墊的錢：a 是這筆的幣別、t 是台幣；加起來不會超過總額
function advOf(S,x){if(x.by!==FUND||isPay(x)||isFA(x))return [];const d=dOf(x);if(!d||!d.v.length)return [];const r=d.c?d.x:1;let left=faceOf(x);const seen=new Set();
 return d.v.filter(o=>S.members.some(m=>m.id===o.i)&&!seen.has(o.i)&&seen.add(o.i)).map(o=>{const a=Math.min(o.a,left);left-=a;return {i:o.i,a,t:a*r}}).filter(o=>o.a>0)}
const sumA=(l,k)=>l.reduce((s,o)=>s+o[k],0);
function payerT(S,x){const v=advOf(S,x);if(!v.length)return x.by===FUND?'💰 公費 付':mName(S,x.by)+' 先付';const c=curOf(x),f=faceOf(x)-sumA(v,'a'),m=n=>c==='TWD'?fmt(n):mon(n,c);return [f>.004?'💰 公費付 '+m(f):'',...v.map(o=>mName(S,o.i)+'墊 '+m(o.a))].filter(Boolean).join('、')}""")
rep29("script", "!!d&&d.s.some(p=>p.to.includes(id))}", "!!d&&(d.s.some(p=>p.to.includes(id))||d.v.some(o=>o.i===id))}")
rep29("script", "if(!sh)return;paid[ix.get(x.by)]+=x.amt;", "if(!sh)return;const av=advOf(S,x);paid[ix.get(x.by)]+=x.amt-sumA(av,'t');av.forEach(o=>{paid[ix.get(o.i)]+=o.t});")
rep29("script", "used:sum(e),back:sum(out),left:sum(c)+sum(inn)-sum(e)-sum(out),tw:tw(c)+tw(inn)-tw(e)-tw(out),keep}}", "used:sum(e)-av,back:sum(out),left:sum(c)+sum(inn)-sum(e)+av-sum(out),tw:tw(c)+tw(inn)-tw(e)+at-tw(out),keep}}")
rep29("script", " const k=byT(A).map(", " const ve=e.flatMap(x=>advOf(S,x)),at=sumA(ve,'t'),av=one?sumA(ve,'a'):at;\n const k=byT(A).map(")
# ---------- 表單：只有公費不夠才出現
rep29("script", "function drawFHint(){", r"""let fsP=new Set(),fsA={},fsT=new Set(),fsO=null,fsBack=false;
const clearShort=()=>{fsP=new Set();fsA={};fsT=new Set();fsO=null};
// 回傳 {left 公費還有多少, need 還差多少}，都用這筆花費的幣別；夠付就回傳 null
function shortNow(){const S=T(),F=formNow();if($('pb').value!==FUND||!(F.e>0)||!(F.amt>0)||!(F.x>0))return null;
 if(fsO&&fsO.amt===F.amt&&fsO.c===F.c)return {left:F.amt-fsO.need,need:fsO.need,old:1};
 const f=fundOf({members:S.members,exp:S.exp.filter(x=>x.id!==editId)});if(!f)return null;let L=f.c===F.c?f.left:rdc(f.tw/F.x,F.c);L=Math.max(0,rdc(L,F.c));const need=rdc(F.amt-L,F.c);return need>=(CX[F.c].d?.01:1)?{left:L,need}:null}
function fsFill(q,c){const S=T(),l=S.members.map(m=>m.id).filter(i=>fsP.has(i)),k=CX[c].d?100:1;if(l.length===1){fsA={[l[0]]:q};return l}
 const auto=l.filter(i=>!fsT.has(i)),fix=l.filter(i=>fsT.has(i)).reduce((s,i)=>s+(fsA[i]||0),0);let rest=Math.max(0,Math.round((q-fix)*k));auto.forEach((i,n)=>{const v=Math.floor(rest/(auto.length-n));fsA[i]=v/k;rest-=v});return l}
// 回傳要存的墊款；有問題就回傳提示文字
function advNow(q,F){const l=fsFill(q.need,F.c);if(!l.length)return `公費還差 ${mon(q.need,F.c)}，請選是誰先墊的`;const t=l.reduce((s,i)=>s+(fsA[i]||0),0),df=rdc(q.need-t,F.c);
 return Math.abs(df)>.004?(df>0?`墊的錢加起來還差 ${mon(df,F.c)}`:`墊的錢加起來多了 ${mon(-df,F.c)}`):l.filter(i=>fsA[i]>0).map(i=>({i,a:fsA[i]}))}
function drawShort(){const b=$('fshort'),S=T(),F=formNow(),q=shortNow();if(!q){if(b.dataset.k){b.innerHTML='';b.dataset.k=''}return}
 [...fsP].forEach(i=>{if(!S.members.some(m=>m.id===i))fsP.delete(i)});const l=fsFill(q.need,F.c),W=rounds(S).flatMap(r=>r.w.map(x=>({r,x}))).slice(0,3);
 const k=[S.members.map(m=>m.id+m.name).join(),l.join(),F.c,q.old,W.map(o=>o.x.id).join()].join('|');
 if(b.dataset.k!==k){b.dataset.k=k;b.innerHTML=`<div class="fsb"><div class="hd"></div><div class="q">${q.old?'誰墊的？':'差的錢誰先墊？'}（可以選很多人）</div><div class="chips">${S.members.map(m=>`<button type="button" class="${fsP.has(m.id)?'on':''}" data-fv="${m.id}">${esc(m.name)}</button>`).join('')}</div>${l.length>1?l.map(i=>`<div class="am"><b>${esc(mName(S,i))}</b><input inputmode="decimal" maxlength="9" autocomplete="off" data-fva="${i}" aria-label="${esc(mName(S,i))}墊多少"></div>`).join(''):''}<div class="st"></div>${q.old||l.length?'':`<div class="or">沒有人墊？<div>${W.map(o=>`<button type="button" data-fg="${esc(o.r.g)}" data-fm="${o.x.by}" data-fs="paid">${esc(mName(S,o.x.by))}的 ${mon(o.r.pl.a,o.r.pl.c)} 收到了</button>`).join('')}<button type="button" data-fmore="1">大家再繳一次公費</button></div></div>`}</div>`}
 b.querySelector('.hd').textContent=q.old?`這筆公費付了 ${mon(q.left,F.c)}，另外 ${mon(q.need,F.c)} 是有人先墊的`:q.left>0?`⚠️ 公費只剩 ${mon(q.left,F.c)}，這筆還差 ${mon(q.need,F.c)}`:`⚠️ 公費沒有錢了，這筆 ${mon(q.need,F.c)} 要有人先墊`;
 b.querySelectorAll('[data-fva]').forEach(e=>{if(e!==document.activeElement)e.value=fsA[e.dataset.fva]||''});
 const a=l.length?advNow(q,F):'',st=b.querySelector('.st'),ok=Array.isArray(a);st.className='st'+(ok?' ok':'');st.textContent=!l.length?'':ok?(l.length>1?`✓ 剛好 ${mon(q.need,F.c)}`:`✓ ${mName(S,l[0])}先墊 ${mon(q.need,F.c)}，結算時會還給他`):a}
function drawFHint(){""")
rep29("script", "function calcForm(){drawFHint();", "function calcForm(){drawFHint();drawShort();")
rep29("script", "$('pb').addEventListener('change',()=>{fillRate();drawFHint()});", """$('pb').addEventListener('change',()=>{fillRate();drawFHint();drawShort()});
$('fshort').addEventListener('click',e=>{const d=e.target.dataset;if(d.fv!==undefined){fsP.has(d.fv)?fsP.delete(d.fv):fsP.add(d.fv);fsT=new Set();fsA={};drawShort()}
 else if(d.fg!==undefined)setPaid(d.fg,d.fm,d.fs);else if(d.fmore){fsBack=true;$('fundopen').click()}});
$('fshort').addEventListener('input',e=>{const i=e.target.dataset.fva;if(i===undefined)return;const v=nv(e.target.value);fsT.add(i);fsA[i]=v>0?rdc(v,curNow()):0;drawShort()});""")
rep29("script", "function clearExtra(){", "function clearExtra(){clearShort();")
rep29("script", "function loadExtra(x){clearExtra();const d=dOf(x);", "function loadExtra(x){clearExtra();const d=dOf(x),av0=advOf(T(),x);if(av0.length){fsO={amt:faceOf(x),c:curOf(x),need:rdc(sumA(av0,'a'),curOf(x))};av0.forEach(o=>{fsP.add(o.i);fsT.add(o.i);fsA[o.i]=o.a})}")
rep29("script", "function packD(){", "function packD(adv){adv=adv||[];")
rep29("script", "&&!F.sv&&!fc)return '';", "&&!F.sv&&!fc&&!adv.length)return '';")
rep29("script", "a:F.amt,m:rateM}:{}))}", "a:F.amt,m:rateM}:{},adv.length?{v:adv}:{}))}")
rep29("script", "dd=packD();", "sq=shortNow(),adv=sq?advNow(sq,F):[];\n if(!Array.isArray(adv)){msg('emsg',adv);$('fshort').scrollIntoView({behavior:'smooth',block:'center'});return}\n const dd=packD(adv);")
# 再收一次公費之後，回到剛剛沒記完的那筆
rep29("script", "個人還沒繳`:''}`,true);", "個人還沒繳`:''}`,true);if(fsBack)setTimeout(()=>$('pb').scrollIntoView({behavior:'smooth',block:'center'}),60);fsBack=false;")
rep29("script", "$('fcancel').onclick=()=>{", "$('fcancel').onclick=()=>{fsBack=false;")
rep29("script", "公費不夠了，${W.length?'先把還沒繳的收一收':'該再收一次'}", "超支的錢是誰先墊的？到下面那筆花費按「修改」就能選")
rep29("script", "'<small class=\"low\">公費快用完了</small>'", "`<small class=\"low\">${f.left<.5?'公費用完了':'公費快用完了'}</small>`")
# ---------- 清單、複製到 LINE
rep29("script", "${esc(mName(S,x.by))} ${x.by===FUND?'付':'先付'}${partsOf", "${esc(payerT(S,x))}${partsOf")
rep29("script", "${bothT(x)}（${mName(S,x.by)} 付）", "${bothT(x)}（${advOf(S,x).length?payerT(S,x):mName(S,x.by)+' 付'}）")
rep29("article", "不夠就再收一次；", "付錢時公費不夠，會問你差的錢是誰先墊的，可以選一個人，也可以很多人一起湊，結算時會還給他們；也可以再收一次公費；")
# 說明拆成兩題，比較好讀
_i = S29["article"].index("<h3>大家先繳公費（公積金）怎麼記？</h3>"); _j = S29["article"].index("<h3>油錢怎麼記？</h3>", _i)
S29["article"] = S29["article"][:_i] + """<h3>大家先繳公費（公積金）怎麼記？</h3><p>按「💰 有收公費嗎？」，填每個人要繳多少，再勾已經繳的人。之後記花費時，「誰先付的」選「💰 公費」，餘額會自動扣。沒用完的，結算時會跟個人代墊的錢一起算好，告訴你該退給誰多少。</p>
<h3>有人還沒繳公費，或公費不夠付怎麼辦？</h3><ul><li><b>還沒繳</b>：畫面會一直提醒，收到錢按「收到了」就好。</li><li><b>這次不用繳</b>：按「這次不用繳」，就不會再提醒。如果他沒參加，記那筆花費時，把他從「分給誰」取消。</li><li><b>公費不夠付</b>：會問你差的錢是誰先墊的，可以選一個人，也可以很多人一起湊；或是再收一次公費。</li></ul><p>不管有沒有繳，每個人都是用「出了多少」減「用了多少」來算，該退、該補都會列出來。</p>
""" + S29["article"][_j:]
