# -*- coding: utf-8 -*-
# v25：旅遊分帳——外幣記帳（匯率存檔後鎖住、結算台幣＋外幣對照）＋公費（公積金）
# 資料：花費的 amt 一律是台幣；外幣資訊放在 d（c 幣別、x 匯率＝1 外幣換多少台幣、a 外幣總額、m 手動匯率）
#       公費是虛擬成員 fund：繳公費＝{item:FUNDI, by:某人, to:['fund']}；公費付錢＝by:'fund'。d.g 同一次收款、d.h 保管人
# Firestore 規則不用改（只用到既有欄位）
import re as _re
_T25 = {t["slug"]: t for t in TOOLS}
S25 = _T25["split"]; _U = _T25["unit-price"]["script"]
def rep25(k, a, b, n=1):
    assert S25[k].count(a) == n, (S25[k].count(a), a[:90])
    S25[k] = S25[k].replace(a, b)
def _grab(pat):
    m = _re.search(pat, _U, _re.S); assert m, pat
    return m.group(1)
CURJS = ("const CUR=" + _grab(r"const CUR=(\[\[.*?\]\]);") + ",CS=" + _grab(r"const CS=(\{.*?\});") + ",XCUR=" + _grab(r"const XCUR=(\[\[.*?\]\]);") + ",TZMAP=" + _grab(r"const TZMAP=(\[\[.*?\]\]);") + ",FXK=" + _grab(r"FXK=('[^']*')") + ";\n")

# ---------- 畫面
_sel = lambda i: f'<select id="{i}" class="cursel" aria-label="幣別"></select>'
rep25("body", '<label for="am">金額（元）</label><input id="am" inputmode="decimal" placeholder="例如 2400">',
      '<label for="am">金額</label><div class="amw"><input id="am" inputmode="decimal" placeholder="例如 2400">' + _sel("cur") + '</div>')
rep25("body", '<div class="kbox" id="kbox"', '<div class="fxr" id="fxr" style="display:none"><span id="fxu"></span><input id="rate" inputmode="decimal" maxlength="10" autocomplete="off" aria-label="匯率"><span>台幣</span><small id="fxn"></small></div>\n<div class="kbox" id="kbox"')
rep25("body", '<p class="msg" id="mmsg"></p>', '''<p class="msg" id="mmsg"></p>
<div id="fundinfo"></div>
<button type="button" class="plain" id="fundopen" style="display:none"></button>
<div class="fundform" id="fundform" style="display:none"><b>💰 收公費</b>
 <div class="row" style="margin-top:8px"><div><label for="fam">每個人繳多少</label><div class="amw"><input id="fam" inputmode="decimal" placeholder="例如 3000">''' + _sel("fcur") + '''</div></div>
 <div><label for="fkeep">公費放在誰那裡（可不選）</label><select id="fkeep"></select></div></div>
 <div class="fxr" id="ffxr" style="display:none"><span id="ffxu"></span><input id="frate" inputmode="decimal" maxlength="10" autocomplete="off" aria-label="匯率"><span>台幣</span><small id="ffxn"></small></div>
 <label>誰繳了</label><div class="chips" id="fwho"></div>
 <div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" id="fsave">記下公費</button><button type="button" class="plain" id="fcancel">取消</button></div><p class="msg" id="fmsg"></p></div>''')
CSS += """
/* ---- v25 旅遊分帳：外幣與公費 ---- */
.amw{display:flex;gap:6px}.amw input{flex:1;min-width:0}.amw .cursel{flex:none;width:98px;padding:10px 6px 10px 10px;font-weight:700;color:var(--th);background:var(--th-soft);border-color:transparent;text-overflow:ellipsis}
.fxr{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;background:#f3f6ff;border-radius:12px;padding:10px 12px;margin:0 0 14px;font-weight:600}
.fxr input{width:104px;padding:8px 10px;text-align:center}.fxr small{flex-basis:100%;font-weight:400;font-size:13px;color:var(--muted)}
.fundbox{background:#fff8e6;border:1px solid #f0dca8;border-radius:14px;padding:12px 14px;margin:10px 0}
.fundbox .fb1{font-weight:700}.fundbox .fb1 b{font-size:20px;color:#8a5a00}.fundbox small{display:block;font-size:13px;color:var(--muted)}.fundbox .low{color:var(--danger);font-weight:700}
.fundform{background:#fff8e6;border:1px solid #f0dca8;border-radius:14px;padding:14px;margin:10px 0}
#fundopen.plain{text-decoration:underline;text-underline-offset:3px;padding-left:0}#fundopen.ghost{font-size:15px;padding:8px 14px;min-height:40px}
.exp button.plain{white-space:nowrap}.exp.fnd{padding-left:10px;border-radius:10px}
.amt small{display:block;font-weight:500;font-size:12.5px;color:var(--muted);text-align:right}
.exp.fnd{background:#fffaf0}.exp.fnd .t{color:#8a5a00}
.payc{flex-basis:100%;display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:8px}.payc span{flex-basis:100%;font-size:14px;color:var(--muted)}
.ppart select{width:auto;padding:6px 8px}.refc{font-size:13px;color:var(--muted);margin:2px 0 0}.refc select{width:auto;display:inline-block;padding:4px 8px}
"""

# ---------- 幣別、匯率、公費的共用程式
rep25("script", "const KN={meal:'餐費'", CURJS + r"""const CX={};CUR.concat(XCUR).forEach(c=>{CX[c[0]]={n:c[0]==='TWD'?'台幣':CS[c[0]]||c[1],s:c[2]||c[0]+' ',d:c[3]||0}});
const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
const rdc=(v,c)=>{const k=Math.pow(10,CX[c||'TWD'].d);return Math.round(v*k)/k};
const mon=(v,c)=>{if(!c||c==='TWD')return fmt(v)+' 元';const r=rdc(v,c);return CX[c].s+fmt(r,r%1?CX[c].d:0)};
const FUND='fund',FUNDI='💰 繳公費',isFund=x=>x.item===FUNDI&&!!x.to&&x.to[0]===FUND;
const curOf=x=>{const d=dOf(x);return d&&d.c||'TWD'},faceOf=x=>{const d=dOf(x);return d&&d.c?d.a:x.amt};
const both=x=>{const c=curOf(x);return c==='TWD'?fmt(x.amt)+' 元':mon(faceOf(x),c)+`<small>約 ${fmt(x.amt)} 元</small>`};
const bothT=x=>{const c=curOf(x);return c==='TWD'?fmt(x.amt)+' 元':mon(faceOf(x),c)+`（約 ${fmt(x.amt)} 元）`};
const byT=l=>l.slice().sort((a,b)=>(b.t||0)-(a.t||0));
// 匯率：優先用這本帳手動填過的，再來是市場匯率；公費付的花費用收公費時的匯率，餘額才會準
let FXD=null;try{FXD=JSON.parse(localStorage.getItem(FXK)||'null')}catch(_){}
let fxBusy=false;async function loadFxD(){if(fxBusy||FXD&&Date.now()-FXD.t<6*3600e3)return;fxBusy=true;
 for(const u of ['https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/twd.json','https://latest.currency-api.pages.dev/v1/currencies/twd.json']){try{const r=await fetch(u,{cache:'no-cache'});if(!r.ok)continue;const d=await r.json();if(!d.twd)continue;const o={};for(const k in d.twd)if(d.twd[k]>0)o[k.toUpperCase()]=1/d.twd[k];FXD={t:Date.now(),date:d.date,r:o};try{localStorage.setItem(FXK,JSON.stringify(FXD))}catch(_){}break}catch(_){}}
 fxBusy=false;fillRate();fillFRate()}
const rf=v=>v>=1?+v.toFixed(3):v>=.01?+v.toFixed(4):+v.toPrecision(3);
function rateFor(c,by){if(c==='TWD')return {v:1,m:0,n:''};const L=byT(T().exp).filter(x=>curOf(x)===c);
 if(by===FUND){const f=L.find(isFund);if(f)return {v:dOf(f).x,m:dOf(f).m,n:'用收公費時的匯率，公費餘額才會準'}}
 const m=L.find(x=>dOf(x).m);if(m)return {v:dOf(m).x,m:1,n:'沿用你上次填的匯率，可以改'};
 if(FXD&&FXD.r&&FXD.r[c]>0)return {v:rf(FXD.r[c]),m:0,n:`${FXD.date||''} 市場匯率，可以改成你換錢的匯率`};
 if(L.length)return {v:dOf(L[0]).x,m:0,n:'沿用上一筆的匯率，可以改'};return {v:0,m:0,n:fxBusy?'正在查匯率…':'查不到匯率，請自己填'}}
const curOpts=()=>{const o=c=>`<option value="${c[0]}">${CX[c[0]].n}</option>`;return `<optgroup label="常用">${CUR.map(o).join('')}</optgroup><optgroup label="其他">${XCUR.map(o).join('')}</optgroup>`};
let curTouched=false,rateM=0,rateTouched=false,frateM=0,frateTouched=false,fsel=new Set(),refSel='';
const curNow=()=>$('cur').value||'TWD',rateNow=()=>curNow()==='TWD'?1:nv($('rate').value);
function fillRate(){const c=curNow();$('fxr').style.display=c==='TWD'?'none':'';if(c==='TWD')return;$('fxu').textContent=`1 ${CX[c].n} ＝`;if(rateTouched)return;const r=rateFor(c,$('pb').value);$('rate').value=r.v||'';rateM=r.m;$('fxn').textContent=r.n;if(!FXD)loadFxD();calcForm()}
function setCur(c){$('cur').value=c;rateTouched=false;fillRate();calcForm()}
function defCur(){const S=T(),x=byT(S.exp).find(x=>!isPay(x));if(x)return curOf(x);let z='';try{z=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(_){}const h=TZMAP.find(t=>t[0].test(z));return h&&own(CX,h[1])?h[1]:'TWD'}
function fillFRate(){const c=$('fcur').value||'TWD';$('ffxr').style.display=c==='TWD'?'none':'';if(c==='TWD'||frateTouched)return;$('ffxu').textContent=`1 ${CX[c].n} ＝`;const r=rateFor(c,FUND);$('frate').value=r.v||'';frateM=r.m;$('ffxn').textContent=/公費/.test(r.n)?'用上次收公費的匯率，可以改':r.n;if(!FXD)loadFxD()}
// 公費狀況：只用過一種幣別就顯示那種幣別的餘額，混用就換成台幣
function fundOf(S){const c=S.exp.filter(isFund);if(!c.length)return null;const e=S.exp.filter(x=>!isPay(x)&&!isFund(x)&&x.by===FUND),out=S.exp.filter(x=>isPay(x)&&x.by===FUND),inn=S.exp.filter(x=>isPay(x)&&x.to[0]===FUND);
 const all=[...c,...e,...out,...inn],one=all.every(x=>curOf(x)===curOf(c[0]))?curOf(c[0]):'',sum=l=>l.reduce((s,x)=>s+(one?faceOf(x):x.amt),0),tw=l=>l.reduce((s,x)=>s+x.amt,0);
 const k=byT(c).map(x=>dOf(x)&&dOf(x).h).find(h=>h!==undefined&&h!==''),keep=k&&k!=='-'&&S.members.some(m=>m.id===k)?k:'';
 return {c:one||'TWD',got:sum(c)+sum(inn),used:sum(e),back:sum(out),left:sum(c)+sum(inn)-sum(e)-sum(out),tw:tw(c)+tw(inn)-tw(e)-tw(out),keep}}
// 對照幣別：這本帳用最多的外幣，匯率用最近一筆
function refOf(S){const L=byT(S.exp).filter(x=>curOf(x)!=='TWD');if(!L.length)return null;const w={};L.forEach(x=>{const c=curOf(x);w[c]=(w[c]||0)+x.amt});const cs=Object.keys(w).sort((a,b)=>w[b]-w[a]),c=cs.includes(refSel)?refSel:cs[0];return {c,x:dOf(L.find(x=>curOf(x)===c)).x,cs}}
const KN={meal:'餐費'""")

# 讀補充資料：加上幣別、匯率、公費欄位
rep25("script", "e:+r.e>0?+r.e:0,b:+r.b>0?+r.b:0,", "e:+r.e>0?+r.e:0,b:+r.b>0?+r.b:0,c:typeof r.c==='string'&&own(CX,r.c)&&r.c!=='TWD'&&+r.x>0&&+r.a>0?r.c:'',x:+r.x>0?+r.x:0,a:+r.a>0?+r.a:0,m:r.m?1:0,g:typeof r.g==='string'?r.g.slice(0,20):'',h:typeof r.h==='string'?r.h.slice(0,20):undefined,")
rep25("script", "const mName=(S,id)=>{", "const mName=(S,id)=>{if(id===FUND)return '💰 公費';")

# ---------- 結算
rep25("script", "function settle(S){const ids=S.members.map(m=>m.id),ix=", "function settle(S){const mids=S.members.map(m=>m.id),ids=[...mids,FUND],ix=")
rep25("script", "S.exp.forEach(x=>{const to=x.to.filter(id=>ix.has(id));if(!ix.has(x.by))return;", "S.exp.forEach(x=>{const to=x.to.filter(id=>ix.has(id));if(!ix.has(x.by))return;\n  if(isFund(x)){sent[ix.get(x.by)]+=x.amt;got[n-1]+=x.amt;return}")
rep25("script", "const sh=shareOf(x,ids);if(!sh)return;paid", "const sh=shareOf(x,mids);if(!sh)return;paid")
rep25("script", "const net=paid.map((p,i)=>p-owe[i]+sent[i]-got[i]);", "const net=paid.map((p,i)=>p-owe[i]+sent[i]-got[i]);const fu=fundOf(S);if(fu&&fu.keep){net[ix.get(fu.keep)]+=net[n-1];net[n-1]=0}")
rep25("script", "return {paid,owe,net,sent,got,tr:", "const cut=a=>a.slice(0,n-1);return {paid:cut(paid),owe:cut(owe),net:cut(net),sent:cut(sent),got:cut(got),P:[...S.members,{id:FUND,name:'💰 公費'}],fu,tr:")

# ---------- 清單文字
rep25("script", "'% 服務費 '+fmt(x.amt-d.b)+' 元')", "'% 服務費 '+mon(faceOf(x)-d.b,d.c))")
rep25("script", "'含加收 '+fmt(+f.fee)+' 元'", "'含加收 '+mon(+f.fee,d.c)")
rep25("script", "o.push(f.qty+' 張 × '+fmt(+f.unit)+' 元')", "o.push(f.qty+' 張 × '+mon(+f.unit,d.c))")
rep25("script", "A(f.note);return o.join('・')}", "A(f.note);if(d.c)o.push('匯率 '+d.x);return o.join('・')}")
rep25("script", "const sp=d.s.reduce((s,p)=>s+p.a,0),rest=d.b-sp;", "const sp=d.s.reduce((s,p)=>s+p.a,0),rest=d.b-sp,fm=v=>d.c?mon(v,d.c):fmt(v);")
rep25("script", "${p.n?p.n+' ':''}${fmt(p.a)}`:`${p.n||'項目'} ${fmt(p.a)}（", "${p.n?p.n+' ':''}${fm(p.a)}`:`${p.n||'項目'} ${fm(p.a)}（")
rep25("script", "`；剩下 ${fmt(rest)} 由", "`；剩下 ${fm(rest)} 由")

# ---------- 表單
rep25("script", "function formNow(){const e=Math.round(nv($('am').value)),fee=kind==='stay'?Math.max(0,Math.round(nv($('d_fee').value))):0,", "function formNow(){const c=curNow(),x=rateNow(),e=rdc(nv($('am').value),c),fee=kind==='stay'?Math.max(0,rdc(nv($('d_fee').value),c)):0,")
rep25("script", "return {e,fee,sv:v,rt,b:v==='in'?Math.round(sub*1e4/(100+rt))/100:sub,amt:v==='add'?Math.round(sub*(100+rt)/100):sub}}", "const amt=v==='add'?rdc(sub*(100+rt)/100,c):sub;return {c,x,e,fee,sv:v,rt,b:v==='in'?Math.round(sub*1e4/(100+rt))/100:sub,amt,tw:c==='TWD'?amt:Math.round(amt*x*100)/100}}")
rep25("script", "if(!Object.keys(f).length&&!s.length&&!F.sv)return '';", "const fc=F.c!=='TWD';if(!Object.keys(f).length&&!s.length&&!F.sv&&!fc)return '';")
rep25("script", "F.sv?{r:F.rt}:{}))}", "F.sv?{r:F.rt}:{},fc?{c:F.c,x:F.x,a:F.amt,m:rateM}:{}))}")
rep25("script", "服務費後是 ${fmt(a*(100+F.rt)/100)} 元`", "服務費後是 ${mon(a*(100+F.rt)/100,F.c)}`")
rep25("script", "if(!(F.amt>0)||!(s.length||F.sv||F.fee)){", "if(!(F.amt>0)||!(s.length||F.sv||F.fee||F.c!=='TWD')){")
rep25("script", "`分開算的加起來是 ${fmt(sp)} 元，比帳單的 ${fmt(F.b)} 元還多，請檢查一下。`", "`分開算的加起來是 ${mon(sp,F.c)}，比帳單的 ${mon(F.b,F.c)}還多，請檢查一下。`")
rep25("script", "這筆總共 <b>${fmt(F.amt)} 元</b>${F.sv?`（含服務費 ${fmt(F.amt-F.b)} 元）`:''}${F.fee?`（含加收 ${fmt(F.fee)} 元）`:''}${s.length?`<br>分開算 ${fmt(sp)} 元，剩下 ${fmt(Math.max(0,F.b-sp))} 元平分",
      "這筆總共 <b>${mon(F.amt,F.c)}</b>${F.c!=='TWD'?(F.x>0?`，約 <b>${fmt(F.tw)} 元</b>台幣`:'，請填匯率'):''}${F.sv?`（含服務費 ${mon(F.amt-F.b,F.c)}）`:''}${F.fee?`（含加收 ${mon(F.fee,F.c)}）`:''}${s.length?`<br>分開算 ${mon(sp,F.c)}，剩下 ${mon(Math.max(0,F.b-sp),F.c)} 平分")
rep25("script", "<b>${fmt(o[m.id])}</b></span>`", "<b>${F.c==='TWD'?fmt(o[m.id]):mon(o[m.id],F.c)}</b></span>`")
rep25("script", "parts=[];setKind('');setSv('');drawParts()}", "parts=[];curTouched=false;setCur(defCur());setKind('');setSv('');drawParts()}")
rep25("script", "function loadExtra(x){clearExtra();const d=dOf(x);if(!d){setKind(NK[x.item]||'');return}", "function loadExtra(x){clearExtra();const d=dOf(x);curTouched=true;$('pb').value=x.by;setCur(d&&d.c||'TWD');if(d&&d.c){rateTouched=true;rateM=d.m;$('rate').value=d.x;$('fxn').textContent='這筆存檔時的匯率，可以改'}if(!d){setKind(NK[x.item]||'');return}")
rep25("script", "$('am').addEventListener('input',calcForm);", r"""$('am').addEventListener('input',calcForm);
$('cur').innerHTML=$('fcur').innerHTML=curOpts();
$('cur').onchange=()=>{curTouched=true;setCur($('cur').value)};$('rate').addEventListener('input',()=>{rateTouched=true;rateM=1;$('fxn').textContent='用你填的匯率，下一筆會自動沿用';calcForm()});
$('pb').addEventListener('change',()=>fillRate());
// ---------- 公費
function drawFund(){const S=T(),f=fundOf(S),b=$('fundopen'),open=$('fundform').style.display!=='none';
 b.style.display=S.members.length>1&&!open?'':'none';b.className=f?'ghost':'plain';b.textContent=f?'＋ 再收一次公費':'💰 有收公費（公積金）嗎？';
 const done=!!f&&S.exp.some(isPay)&&!settle(S).tr.length;
 $('fundinfo').innerHTML=f?`<div class="fundbox"><div class="fb1">💰 ${done?'公費已經跟大家結清':f.left<-.5?'公費超支':'公費還剩'} <b>${done?'✓':mon(Math.abs(f.left),f.c)}</b>${f.c!=='TWD'&&!done?` <span class="sub">約 ${fmt(Math.abs(f.tw))} 元</span>`:''}</div><small>一共收了 ${mon(f.got,f.c)}，用掉 ${mon(f.used,f.c)}${f.back>0?`，退還 ${mon(f.back,f.c)}`:''}${f.keep?`・由${esc(mName(S,f.keep))}保管`:''}</small>${f.left<-.5?`<small class="low">公費不夠了，該再收一次</small>`:f.used>0&&f.back<=0&&f.left<f.got*.15?'<small class="low">公費快用完了</small>':''}</div>`:'';if(done)$('fundinfo').querySelectorAll('.low').forEach(e=>e.remove());
 [...fsel].forEach(i=>{if(!S.members.some(m=>m.id===i))fsel.delete(i)});
 $('fwho').innerHTML=S.members.map(m=>`<button type="button" class="${fsel.has(m.id)?'on':''}" data-fw="${m.id}">${esc(m.name)}</button>`).join('');
 const k=$('fkeep').value;$('fkeep').innerHTML='<option value="">先不選</option>'+S.members.map(m=>`<option value="${m.id}">${esc(m.name)}</option>`).join('');$('fkeep').value=S.members.some(m=>m.id===k)?k:''}
$('fundopen').onclick=()=>{const S=T(),f=fundOf(S),L=byT(S.exp).find(isFund);fsel=new Set(S.members.map(m=>m.id));frateTouched=false;$('fcur').value=L?curOf(L):defCur();$('fam').value='';$('fundform').style.display='';drawFund();$('fkeep').value=f?f.keep:'';fillFRate();goField($('fam'),1)};
$('fcancel').onclick=()=>{$('fundform').style.display='none';drawFund()};
$('fcur').onchange=()=>{frateTouched=false;fillFRate()};$('frate').addEventListener('input',()=>{frateTouched=true;frateM=1;$('ffxn').textContent='用你填的匯率'});
$('fwho').onclick=e=>{const i=e.target.dataset.fw;if(!i)return;fsel.has(i)?fsel.delete(i):fsel.add(i);e.target.classList.toggle('on',fsel.has(i))};
$('fsave').onclick=()=>{const S=T(),c=$('fcur').value,a=rdc(nv($('fam').value),c),x=c==='TWD'?1:nv($('frate').value);
 if(!(a>0)){msg('fmsg','請填每個人繳多少');return}if(!(x>0)){msg('fmsg','請填匯率');return}if(a*x>1e7){msg('fmsg','金額太大了，請檢查一下');return}if(!fsel.size){msg('fmsg','請選誰繳了');return}
 const g=rid(8),w=S.members.filter(m=>fsel.has(m.id)),d=JSON.stringify(Object.assign({g,h:$('fkeep').value||'-'},c==='TWD'?{}:{c,x,a,m:frateM}));
 $('fundform').style.display='none';w.forEach(m=>opSaveExp({item:FUNDI,amt:c==='TWD'?a:Math.round(a*x*100)/100,by:m.id,to:[FUND],d}));msg('mmsg',`已記下公費：${w.length} 個人各繳 ${mon(a,c)}`,true);draw()};""")
rep25("script", "$('pb').innerHTML=S.members.map(m=>`<option value=\"${m.id}\">${esc(m.name)}</option>`).join('');if(S.members.some(m=>m.id===pv))$('pb').value=pv;",
      "const hf=S.exp.some(isFund);$('pb').innerHTML=S.members.map(m=>`<option value=\"${m.id}\">${esc(m.name)}</option>`).join('')+(hf?`<option value=\"${FUND}\">💰 公費</option>`:'');if(S.members.some(m=>m.id===pv)||hf&&pv===FUND)$('pb').value=pv;drawFund();if(!curTouched&&!editId&&!$('am').value&&!kind&&!parts.length&&curNow()!==defCur())setCur(defCur());")
rep25("script", "const S=T(),F=formNow(),amt=F.e>0?F.amt:0;msg('emsg','');", "const S=T(),F=formNow(),amt=F.e>0?F.tw:0;msg('emsg','');\n if(F.e>0&&!(F.x>0)){msg('emsg','請填匯率');return}")
rep25("script", "amt:Math.round(amt),by:$('pb').value", "amt:F.c==='TWD'?Math.round(amt):amt,by:$('pb').value")
rep25("script", "`還剩 ${fmt(F.b-sp)} 元沒有人分", "`還剩 ${mon(F.b-sp,F.c)}沒有人分")

# ---------- 清單與結算畫面
rep25("script", "const ex=S.exp.filter(x=>!isPay(x)),total=", "const ex=S.exp.filter(x=>!isPay(x)&&!isFund(x)),rc=refOf(S),ap=v=>rc?`<small>約 ${mon(v/rc.x,rc.c)}</small>`:'',total=")
rep25("script", "$('list').innerHTML=S.exp.map(x=>isPay(x)?", r"""const seen=new Set(),fg=x=>{const d=dOf(x);return d&&d.g||x.id};
 $('list').innerHTML=S.exp.map(x=>{if(!isFund(x))return row(x);const g=fg(x);if(seen.has(g))return '';seen.add(g);const l=S.exp.filter(y=>isFund(y)&&fg(y)===g);
  return `<div class="exp fnd"><div><div class="t">💰 收公費</div><div class="m">${l.map(y=>esc(mName(S,y.by))).join('、')} 各繳 ${bothT(x)}${l.some(y=>y._p)&&S.cloud?'<span class="syncing">同步中…</span>':''}</div></div><div style="display:flex;align-items:center;gap:2px;flex-wrap:wrap;justify-content:flex-end"><button type="button" class="plain" data-df="${esc(g)}">刪除</button></div></div>`}).join('');
 function row(x){return isPay(x)?""")
rep25("script", "data-de=\"${x.id}\">刪除</button></div></div>`).join('');\n if(S.members.length<2", "data-de=\"${x.id}\">刪除</button></div></div>`}\n if(S.members.length<2")
rep25("script", "<span class=\"amt\">${fmt(x.amt)} 元</span><button type=\"button\" class=\"plain\" data-de=\"${x.id}\">取消", "<span class=\"amt\">${both(x)}</span><button type=\"button\" class=\"plain\" data-de=\"${x.id}\">取消")
rep25("script", "<span class=\"amt\">${fmt(x.amt)} 元</span><button type=\"button\" class=\"plain\" data-ee", "<span class=\"amt\">${both(x)}</span><button type=\"button\" class=\"plain\" data-ee")
rep25("script", "<span class=\"amt\">${fmt(x.amt)} 元</span><small>${tm(x)}", "<span class=\"amt\">${both(x)}</span><small>${tm(x)}")
rep25("script", "${esc(mName(S,x.by))} 先付${partsOf", "${esc(mName(S,x.by))} ${x.by===FUND?'付':'先付'}${partsOf")
rep25("script", "平均每人 ${fmt(total/S.members.length)} 元</div>`;", "平均每人 ${fmt(total/S.members.length)} 元${rc?`（約 ${mon(total/S.members.length/rc.x,rc.c)}）`:''}</div>${rc?`<p class=\"refc\">外幣對照：${rc.cs.length>1?`<select id=\"refcur\" aria-label=\"對照幣別\">${rc.cs.map(c=>`<option value=\"${c}\"${c===rc.c?' selected':''}>${CX[c].n}</option>`).join('')}</select>`:CX[rc.c].n}，用 1 ${CX[rc.c].n} ＝ ${rc.x} 台幣換算</p>`:''}`;\n if(r.fu&&Math.abs(r.fu.tw)>.5&&r.tr.length)h+=`<p class=\"sub\" style=\"margin:8px 0 0\">💰 公費${r.fu.left>0?`剩下的 ${mon(r.fu.left,r.fu.c)} 要退還，`:`還差 ${mon(-r.fu.left,r.fu.c)}，`}已經一起算進下面的轉帳${r.fu.keep?`（公費由${esc(mName(S,r.fu.keep))}保管）`:''}。</p>`;")
rep25("script", "const k=S.members[t[0]].id+'_'+S.members[t[1]].id;return", "const k=r.P[t[0]].id+'_'+r.P[t[1]].id;return")
rep25("script", "<b>${esc(S.members[t[0]].name)}</b><span class=\"arrow\">→ 轉給 →</span><b>${esc(S.members[t[1]].name)}</b><span class=\"amt\">${fmt(t[2])} 元</span>", "<b>${esc(r.P[t[0]].name)}</b><span class=\"arrow\">→ ${t[0]===S.members.length?'退給':'轉給'} →</span><b>${esc(r.P[t[1]].name)}</b><span class=\"amt\">${fmt(t[2])} 元${ap(t[2])}</span>")
rep25("script", "${r.pays.length?'<th>已轉出／收到</th>':''}", "${r.pays.length||r.fu?`<th>${r.fu?'繳公費／轉帳':'已轉出／收到'}</th>`:''}")
rep25("script", "<td>${fmt(r.owe[i])}</td>${r.pays.length?`<td>", "<td>${fmt(r.owe[i])}</td>${r.pays.length||r.fu?`<td>")
rep25("script", "function markPaid(k,amt){const S=T(),[a,b]=k.split('_');if(!(amt>0)||!S.members.some(m=>m.id===a)||!S.members.some(m=>m.id===b))return;\n opSaveExp({item:PAYI,amt:Math.round(amt*100)/100,by:a,to:[b]}).then(()=>msg('smsg',`已記下：${mName(S,a)} 轉給 ${mName(S,b)} ${fmt(amt)} 元。",
      "function markPaid(k,amt,c,face){const S=T(),[a,b]=k.split('_'),okm=i=>i===FUND||S.members.some(m=>m.id===i),rc=refOf(S);if(!(amt>0)||!okm(a)||!okm(b))return;const fc=c&&c!=='TWD'&&rc;\n opSaveExp(Object.assign({item:PAYI,amt:Math.round(amt*100)/100,by:a,to:[b]},fc?{d:JSON.stringify({c,x:rc.x,a:rdc(face||amt/rc.x,c)})}:{})).then(()=>msg('smsg',`已記下：${mName(S,a)} 轉給 ${mName(S,b)} ${fc?mon(face||amt/rc.x,c):fmt(amt)+' 元'}。")
rep25("script", "if(t.dataset.pay){markPaid(t.dataset.pay,+t.dataset.amt);return}", r"""if(t.dataset.payc){markPaid(t.dataset.k,+t.dataset.amt,t.dataset.payc);return}
 if(t.dataset.pay){const rc=refOf(T()),v=+t.dataset.amt,row=t.closest('.transfer');if(!rc){markPaid(t.dataset.pay,v);return}const o=row.querySelector('.payc');if(o){o.remove();return}const q=row.querySelector('.ppart');if(q)q.remove();
  row.insertAdjacentHTML('beforeend',`<span class="payc"><span>用哪一種錢還的？</span><button type="button" class="ghost" data-payc="TWD" data-k="${t.dataset.pay}" data-amt="${v}">台幣 ${fmt(v)} 元</button><button type="button" class="ghost" data-payc="${rc.c}" data-k="${t.dataset.pay}" data-amt="${v}">${CX[rc.c].n} ${mon(v/rc.x,rc.c)}</button></span>`);return}""")
rep25("script", "if(row.querySelector('.ppart'))return;const k=t.dataset.ppart;", "if(row.querySelector('.ppart'))return;const pc=row.querySelector('.payc');if(pc)pc.remove();const k=t.dataset.ppart,rc=refOf(T());")
rep25("script", "aria-label=\"這次轉了多少元\"><span>元</span>", "aria-label=\"這次轉了多少\">${rc?`<select aria-label=\"幣別\"><option value=\"TWD\">台幣</option><option value=\"${rc.c}\">${CX[rc.c].n}</option></select>`:'<span>元</span>'}")
rep25("script", "v=parseFloat(row.querySelector('.ppart input').value),full=", "sc=row.querySelector('.ppart select'),pcur=sc?sc.value:'TWD',face=parseFloat(row.querySelector('.ppart input').value),v=pcur==='TWD'?face:face*refOf(T()).x,full=")
rep25("script", "markPaid(t.dataset.pok,v);return}", "markPaid(t.dataset.pok,v,pcur,face);return}")
rep25("script", "$('out').addEventListener('click',e=>{const t=e.target;", "$('out').addEventListener('change',e=>{if(e.target.id==='refcur'){refSel=e.target.value;draw()}});\n$('out').addEventListener('click',e=>{const t=e.target;")
rep25("script", "$('list').onclick=e=>{const S=T(),d=e.target.dataset;", "$('list').onclick=e=>{const S=T(),d=e.target.dataset;\n if(d.df!==undefined){S.exp.filter(x=>isFund(x)&&((dOf(x)||{}).g||x.id)===d.df).map(x=>x.id).forEach(opDelExp);return}")

# ---------- 複製到 LINE
rep25("script", "const ex=S.exp.filter(x=>!isPay(x));if(S.members.length<2||!ex.length){msg('smsg'", "const ex=S.exp.filter(x=>!isPay(x)&&!isFund(x)),rc=refOf(S),ap=v=>rc?`（約 ${mon(v/rc.x,rc.c)}）`:'';if(S.members.length<2||!ex.length){msg('smsg'")
rep25("script", "`${S.members[x[0]].name} → ${S.members[x[1]].name}：${fmt(x[2])} 元`", "`${r.P[x[0]].name} → ${r.P[x[1]].name}：${fmt(x[2])} 元${ap(x[2])}`")
rep25("script", "${mName(S,x.to[0])}：${fmt(x.amt)} 元`).join('\\n');\n t+=", "${mName(S,x.to[0])}：${bothT(x)}`).join('\\n');\n if(r.fu)t+=`\\n\\n💰 公費：收 ${mon(r.fu.got,r.fu.c)}，用 ${mon(r.fu.used,r.fu.c)}，剩 ${mon(r.fu.left,r.fu.c)}${r.fu.keep?`（由${mName(S,r.fu.keep)}保管）`:''}`;\n t+=")
rep25("script", "`・${x.item||'花費'} ${fmt(x.amt)} 元（${mName(S,x.by)} 付）", "`・${x.item||'花費'} ${bothT(x)}（${mName(S,x.by)} 付）")

# ---------- 說明
_i = S25["article"].index("<h3>油錢怎麼記？</h3>")
S25["article"] = S25["article"][:_i] + """<h3>出國玩，花的是外幣怎麼記？</h3><p>在金額旁邊選幣別，填當地的金額就好。匯率會自動帶入，也可以改成你換錢的匯率；存檔後就固定，不會每天變。結算會同時顯示台幣和外幣，按「✓ 已轉帳」時可以選用哪一種錢還。</p>
<h3>大家先繳公費（公積金）怎麼記？</h3><p>按「💰 有收公費嗎？」，填每個人繳多少。之後記花費時，「誰先付的」選「💰 公費」，餘額會自動扣。不夠就再收一次；沒用完的，結算時會跟個人代墊的錢一起算好，告訴你該退給誰多少。</p>
""" + S25["article"][_i:]
