# -*- coding: utf-8 -*-
# v28：公費——記得誰還沒繳、誰這次不用繳；人名按鈕按了馬上變色
# 還沒繳／不用繳也是一筆「💰 繳公費」紀錄，但 amt＝0，d.w＝'wait'／'skip'，d.p 應繳金額、d.pc 幣別、d.px 匯率、d.pm 手動匯率
# 算錢完全不看這些紀錄：每個人還是「繳了多少 − 用了多少」
S28 = {t["slug"]: t for t in TOOLS}["split"]
def rep28(k, a, b, n=1):
    assert S28[k].count(a) == n, (S28[k].count(a), a[:90])
    S28[k] = S28[k].replace(a, b)
# ---------- 全站：手機沒有滑鼠，按完按鈕不要停在「滑過去」的顏色
def _hov(a, b):
    global CSS
    assert CSS.count(a) == 1, (CSS.count(a), a); CSS = CSS.replace(a, b)
_H = "border-color:var(--accent);color:var(--accent);background:var(--accent-soft)"
_hov(".chips button:hover,.chips button.on{" + _H + "}", ".chips button.on{" + _H + "}@media(hover:hover){.chips button:hover{" + _H + "}}")
_H2 = "border-color:var(--accent);background:var(--accent-soft);color:var(--accent-2)"
_hov(".scen button.on,.scen button:hover{" + _H2 + "}", ".scen button.on{" + _H2 + "}@media(hover:hover){.scen button:hover{" + _H2 + "}}")
_hov(".scenes button.on,.scenes button:hover{" + _H2 + "}", ".scenes button.on{" + _H2 + "}@media(hover:hover){.scenes button:hover{" + _H2 + "}}")
_hov("button:hover{background:var(--accent-2)}", "@media(hover:hover){button:hover{background:var(--accent-2)}}")
CSS += """
/* ---- v28 公費：誰還沒繳 ---- */
#fwho button::before,#sharers [data-sh]::before,#parts [data-pt]::before{content:"○";display:inline-block;width:1.25em;color:#a9b3ad;font-weight:700}
#fwho button.on::before,#sharers [data-sh].on::before,#parts [data-pt].on::before{content:"✓";color:inherit}
#fwho button.on,#sharers [data-sh].on,#parts [data-pt].on{font-weight:700}
.fq{display:flex;gap:14px;margin:-4px 0 8px}.fq button{background:none;color:var(--accent);padding:4px 0;min-height:36px;font-size:14.5px;text-decoration:underline;text-underline-offset:3px;font-weight:600}
.fwn{font-size:14px;color:#7a5200;margin:-4px 0 12px}
.fwt{border-top:1px dashed #e2c988;margin-top:10px;padding-top:8px}.fwt .hd{font-weight:700;color:#8a3b00;font-size:15px}
.fwr{display:flex;align-items:center;flex-wrap:wrap;gap:6px 8px;padding:7px 0}.fwr .w{flex:1 1 80px;min-width:0;font-size:15px;line-height:1.4}.fwr .w small{display:block}.fwr button{min-height:42px;padding:7px 11px;font-size:15px}.fwr button.sk{background:#fff;color:#5c4400;border:1.5px solid #e2c988}
.exp .m .wt{color:#a84300;font-weight:700}
.fed{flex-basis:100%;border-top:1px dashed #e2c988;margin-top:8px;padding-top:6px}.fed .r{display:flex;align-items:center;gap:8px;padding:5px 0}.fed .r b{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}
.fed .sg{display:grid;grid-template-columns:repeat(3,auto);gap:4px}.fed .sg button{background:#fff;color:var(--ink);border:1.5px solid var(--line);font-size:14px;font-weight:600;padding:6px 9px;min-height:40px}.fed .sg button.on{background:#8a5a00;border-color:#8a5a00;color:#fff}
.exp.fnd{flex-wrap:wrap;padding-right:10px}
.fhint{background:#fff8e6;border:1px solid #f0dca8;border-radius:12px;padding:10px 12px;margin:0 0 14px;font-size:14.5px;color:#5c4400}.fhint button{display:block;margin-top:8px;background:#fff;color:#5c4400;border:1.5px solid #e2c988;min-height:42px;padding:7px 13px;font-size:15px}
"""
# ---------- 畫面
rep28("body", '<label>誰繳了</label><div class="chips" id="fwho"></div>', '<label>誰已經繳了？</label><div class="fq"><button type="button" data-fall="1">全部都繳了</button><button type="button" data-fall="0">大家都還沒繳</button></div><div class="chips" id="fwho"></div><p class="fwn" id="fwn"></p>')
_m = __import__("re").search(r'<div class="chips"[^>]*id="sharers"[^>]*></div>|<div id="sharers"[^>]*></div>', S28["body"]); assert _m
S28["body"] = S28["body"].replace(_m.group(0), _m.group(0) + '<div id="fhint"></div>')
# ---------- 資料
rep28("script", "g:typeof r.g==='string'?r.g.slice(0,20):'',", "g:typeof r.g==='string'?r.g.slice(0,20):'',w:r.w==='wait'||r.w==='skip'?r.w:'',p:+r.p>0?+r.p:0,pc:typeof r.pc==='string'&&own(CX,r.pc)?r.pc:'TWD',px:+r.px>0?+r.px:1,pm:r.pm?1:0,")
rep28("script", "isFund=x=>x.item===FUNDI&&!!x.to&&x.to[0]===FUND;", """isFA=x=>x.item===FUNDI&&!!x.to&&x.to[0]===FUND,wOf=x=>{const d=dOf(x);return d&&d.w||''},isFund=x=>isFA(x)&&!wOf(x);
const fgOf=x=>{const d=dOf(x);return d&&d.g||x.id},fplan=x=>{const d=dOf(x)||{};return d.w?{a:d.p,c:d.pc,x:d.px,m:d.pm,h:d.h}:{a:d.c?d.a:x.amt,c:d.c||'TWD',x:d.c?d.x:1,m:d.m||0,h:d.h}};
// 每一次收公費：照時間排，w＝還沒繳、s＝不用繳、y＝已繳
function rounds(S){const G=new Map();S.exp.filter(isFA).forEach(x=>{const g=fgOf(x);if(!G.has(g))G.set(g,{g,t:x.t||0,l:[]});const o=G.get(g);o.t=Math.min(o.t,x.t||0);if(S.members.some(m=>m.id===x.by))o.l.push(x)});const R=[...G.values()].filter(r=>r.l.length).sort((a,b)=>a.t-b.t);R.forEach((r,i)=>{r.no=R.length>1?`第 ${i+1} 次`:'';r.pl=fplan(r.l[0]);r.y=r.l.filter(x=>!wOf(x));r.w=r.l.filter(x=>wOf(x)==='wait');r.s=r.l.filter(x=>wOf(x)==='skip')});return R}
const fdata=(g,pl,st)=>JSON.stringify(Object.assign({g,h:pl.h===undefined?'-':pl.h},st==='paid'?(pl.c==='TWD'?{}:{c:pl.c,x:pl.x,a:pl.a,m:pl.m}):{w:st,p:pl.a,pc:pl.c,px:pl.x,pm:pl.m}));
const famt=(pl,st)=>st!=='paid'?0:pl.c==='TWD'?pl.a:Math.round(pl.a*pl.x*100)/100;
function setPaid(g,id,st){const S=T(),r=rounds(S).find(r=>r.g===g);if(!r||!S.members.some(m=>m.id===id)||!['paid','wait','skip'].includes(st))return;const x=r.l.find(x=>x.by===id),o={item:FUNDI,amt:famt(r.pl,st),by:id,to:[FUND],d:fdata(g,r.pl,st)};if(x){o.id=x.id;o.t=x.t}opSaveExp(o);
 msg('mmsg',st==='paid'?`已收到${mName(S,id)}的公費 ${mon(r.pl.a,r.pl.c)}`:st==='skip'?`${mName(S,id)}${r.no||'這次'}不用繳，不會再提醒`:`${mName(S,id)}改成還沒繳`,true)}
let fundEdit='';""")
rep28("script", "!isPay(x)&&!isFund(x)", "!isPay(x)&&!isFA(x)", 4) if S28["script"].count("!isPay(x)&&!isFund(x)") == 4 else rep28("script", "!isPay(x)&&!isFund(x)", "!isPay(x)&&!isFA(x)", 3)
rep28("script", "const c=S.exp.filter(isFund);if(!c.length)return null;", "const A=S.exp.filter(isFA),c=A.filter(isFund);if(!A.length)return null;const c0=fplan(A[0]).c,same=A.every(x=>fplan(x).c===c0);")
rep28("script", "const all=[...c,...e,...out,...inn],one=all.every(x=>curOf(x)===curOf(c[0]))?curOf(c[0]):''", "const all=[...c,...e,...out,...inn],one=same&&all.every(x=>curOf(x)===c0)?c0:''")
rep28("script", "const k=byT(c).map(", "const k=byT(A).map(")
rep28("script", "if(f)return {v:dOf(f).x,m:dOf(f).m,n:'用收公費時的匯率，公費餘額才會準'}}", "if(f)return {v:dOf(f).x,m:dOf(f).m,n:'用收公費時的匯率，公費餘額才會準'};const w=byT(T().exp).find(x=>wOf(x)&&fplan(x).c===c);if(w)return {v:fplan(w).x,m:fplan(w).m,n:'用收公費時的匯率，公費餘額才會準'}}")
rep28("script", "  if(isFund(x)){sent", "  if(isFA(x)&&wOf(x))return;\n  if(isFund(x)){sent")
rep28("script", "const hf=S.exp.some(isFund);", "const hf=S.exp.some(isFA);")
rep28("script", "t.exp.filter(x=>!isCfg(x)).length", "t.exp.filter(x=>!isCfg(x)&&!(isFA(x)&&wOf(x))).length")
rep28("script", "S.exp.filter(x=>isFund(x)&&((dOf(x)||{}).g||x.id)===d.df)", "S.exp.filter(x=>isFA(x)&&fgOf(x)===d.df)")
rep28("script", " if(d.df!==undefined){", " if(d.fe!==undefined){fundEdit=fundEdit===d.fe?'':d.fe;draw();return}if(d.fg!==undefined){setPaid(d.fg,d.fm,d.fs);return}\n if(d.df!==undefined){")
# ---------- 公費的框：誰還沒繳
rep28("script", "`<small class=\"low\">公費不夠了，該再收一次</small>`", "`<small class=\"low\">公費不夠了，${W.length?'先把還沒繳的收一收':'該再收一次'}</small>`")
rep28("script", "'<small class=\"low\">公費快用完了</small>':''}</div>`:'';", """'<small class="low">公費快用完了</small>':''}${W.length?`<div class="fwt"><div class="hd">⏳ 還有 ${new Set(W.map(o=>o.x.by)).size} 個人沒繳</div>${W.map(o=>`<div class="fwr"><span class="w"><b>${esc(mName(S,o.x.by))}</b> ${mon(o.r.pl.a,o.r.pl.c)}${o.r.no?`<small>${o.r.no}公費</small>`:''}</span><button type="button" data-fg="${esc(o.r.g)}" data-fm="${o.x.by}" data-fs="paid">收到了</button><button type="button" class="sk" data-fg="${esc(o.r.g)}" data-fm="${o.x.by}" data-fs="skip">這次不用繳</button></div>`).join('')}</div>`:''}</div>`:'';""")
rep28("script", " const done=!!f&&S.exp.some(isPay)&&!settle(S).tr.length;", " const done=!!f&&S.exp.some(isPay)&&!settle(S).tr.length,W=done?[]:rounds(S).flatMap(r=>r.w.map(x=>({r,x})));")
rep28("script", "$('fundopen').onclick=()=>{", """$('fundinfo').onclick=e=>{const d=e.target.dataset;if(d.fg!==undefined)setPaid(d.fg,d.fm,d.fs)};
function fwDraw(){const S=T(),n=S.members.length,y=fsel.size;document.querySelectorAll('#fwho [data-fw]').forEach(b=>{const on=fsel.has(b.dataset.fw);b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
 $('fwn').textContent=y===n?'':`沒打勾的 ${n-y} 個人會先記成「還沒繳」，收到錢再按「收到了」就好。`}
document.querySelector('.fq').onclick=e=>{const v=e.target.dataset.fall;if(v===undefined)return;fsel=new Set(v==='1'?T().members.map(m=>m.id):[]);fwDraw()};
$('fundopen').onclick=()=>{""")
rep28("script", "fsel.has(i)?fsel.delete(i):fsel.add(i);e.target.classList.toggle('on',fsel.has(i))};", "fsel.has(i)?fsel.delete(i):fsel.add(i);fwDraw()};")
rep28("script", "data-fw=\"${m.id}\">${esc(m.name)}</button>`).join('');", "data-fw=\"${m.id}\">${esc(m.name)}</button>`).join('');fwDraw();")
rep28("script", "if(!fsel.size){msg('fmsg','請選誰繳了');return}", "")
_i = S28["script"].index(" const g=rid(8),w=S.members.filter("); _j = S28["script"].index("draw()};", _i)
S28["script"] = S28["script"][:_i] + """ const g=rid(8),pl={a,c,x,m:frateM,h:$('fkeep').value||'-'},y=S.members.filter(m=>fsel.has(m.id)).length,no=S.members.length-y;
 $('fundform').style.display='none';S.members.slice().sort((p,q)=>fsel.has(q.id)-fsel.has(p.id)).forEach(m=>{const st=fsel.has(m.id)?'paid':'wait';opSaveExp({item:FUNDI,amt:famt(pl,st),by:m.id,to:[FUND],d:fdata(g,pl,st)})});msg('mmsg',`已記下公費，每人 ${mon(a,c)}：${y} 個人已繳${no?`，${no} 個人還沒繳`:''}`,true);""" + S28["script"][_j:]
# ---------- 清單：收公費那一列
_i = S28["script"].index("if(!isFund(x))return row(x);const g=fg(x);"); _j = S28["script"].index("}).join('');\n function row(x)", _i)
S28["script"] = S28["script"][:_i] + """if(!isFA(x))return row(x);const g=fg(x);if(seen.has(g))return '';seen.add(g);const r=RS.find(r=>r.g===g);if(!r)return '';const nm=l=>l.map(y=>esc(mName(S,y.by))).join('、'),ed=fundEdit===g;
  return `<div class="exp fnd"><div><div class="t">💰 收公費${r.no?`（${r.no}）`:''}</div><div class="m">每人 ${r.y.length?bothT(r.y[0]):mon(r.pl.a,r.pl.c)}${r.y.length?`<br>✓ 已繳：${nm(r.y)}`:''}${r.w.length?`<br><span class="wt">⏳ 還沒繳：${nm(r.w)}</span>`:''}${r.s.length?`<br>－ 不用繳：${nm(r.s)}`:''}${r.l.some(y=>y._p)&&S.cloud?'<span class="syncing">同步中…</span>':''}</div></div><div style="display:flex;align-items:center;gap:2px;flex-wrap:wrap;justify-content:flex-end"><button type="button" class="plain" data-fe="${esc(g)}">${ed?'收起來':'修改'}</button><button type="button" class="plain" data-df="${esc(g)}">刪除</button></div>${ed?`<div class="fed">${S.members.map(m=>{const x=r.l.find(y=>y.by===m.id),st=x?wOf(x)||'paid':'';return `<div class="r"><b>${esc(m.name)}</b><span class="sg">${[['paid','已繳'],['wait','還沒繳'],['skip','不用繳']].map(o=>`<button type="button" class="${st===o[0]?'on':''}" data-fg="${esc(g)}" data-fm="${m.id}" data-fs="${o[0]}">${o[1]}</button>`).join('')}</span></div>`}).join('')}</div>`:''}</div>`""" + S28["script"][_j:]
rep28("script", "const seen=new Set(),fg=x=>", "const RS=rounds(S),seen=new Set(),fg=x=>")
# ---------- 用公費付錢時：這次不用繳的人有沒有用到
rep28("script", "function calcForm(){const S=T(),", """function drawFHint(){const S=T(),R=rounds(S),r=R[R.length-1],l=$('pb').value===FUND&&r?r.s.map(x=>x.by).filter(i=>sel.has(i)):[],n=l.map(i=>mName(S,i)).join('、'),k=l.join()+n;const b=$('fhint');if(b.dataset.k===k)return;b.dataset.k=k;
 b.innerHTML=l.length?`<div class="fhint">💡 <b>${esc(n)}</b>這次沒繳公費，這筆${l.length>1?'他們':'他'}有用到嗎？有用到就不用改，結算時會請${l.length>1?'他們':'他'}補錢。<button type="button" data-fno="${l.join()}">沒用到，不分給${esc(n)}</button></div>`:''}
function calcForm(){drawFHint();const S=T(),""")
rep28("script", "$('pb').addEventListener('change',()=>fillRate());", "$('pb').addEventListener('change',()=>{fillRate();drawFHint()});\n$('fhint').onclick=e=>{const v=e.target.dataset.fno;if(!v)return;const l=v.split(',');if(l.length>=sel.size){msg('emsg','至少要留一個人分這筆');return}l.forEach(i=>sel.delete(i));drawMembers()};")
# ---------- 結算與複製到 LINE
rep28("script", "已經一起算進下面的轉帳", "已經一起算進下面的轉帳${RS.some(r=>r.w.length)?'。有人還沒繳公費也沒關係，他該補多少都算好了':''}")
rep28("script", "（由${mName(S,r.fu.keep)}保管）`:''}`;", "（由${mName(S,r.fu.keep)}保管）`:''}`;\n if(r.fu&&r.tr.length)rounds(S).filter(o=>o.w.length).forEach(o=>{t+=`\\n⏳ ${o.no}公費還沒繳：${o.w.map(x=>mName(S,x.by)).join('、')}，每人 ${mon(o.pl.a,o.pl.c)}`});")
# ---------- 說明
rep28("article", "不夠就再收一次；", "有人還沒繳，畫面會一直提醒，收到錢按「收到了」；這次不用繳的人，按「這次不用繳」。不管有沒有繳，結算都是用「繳了多少」減「用了多少」來算，不會算錯。不夠就再收一次；")
# 只有「還沒繳／不用繳」紀錄的人，可以直接移除
rep28("script", "n=S.exp.filter(x=>touches(x,id)).length;", "n=S.exp.filter(x=>touches(x,id)&&!(isFA(x)&&wOf(x))).length;")
