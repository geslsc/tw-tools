# v83：第一次用的人先問想做什麼；記一筆只要名稱和價格；存好再問容量、在哪看到
def rep83(k, a, b, n=1):
    assert S56[k].count(a) == n, (S56[k].count(a), a[:90]); S56[k] = S56[k].replace(a, b)
rep83("body", '<div class="vt" role="tablist">', '''<div id="hi" hidden><p class="hq">你現在想做什麼？</p>
<button type="button" class="hb o" data-hi="p"><em>📷</em><span><b>看到一個價格</b><small>先記下來，下次特價就知道有沒有比較便宜</small></span></button>
<button type="button" class="hb" data-hi="w"><em>🛒</em><span><b>有東西要買</b><small>列成清單，邊逛邊記價格</small></span></button>
<button type="button" class="hb" data-hi="c"><em>⚖️</em><span><b>兩個不知道買哪個</b><small>大包裝、小包裝，馬上算給你看</small></span></button>
<p class="hs">不用註冊，點了就能用</p></div>
<div class="vt" role="tablist">''')
rep83("script", "$('pbt').textContent=t;$('pbb').innerHTML=h;", "$('pbb').className='';$('pbt').textContent=t;$('pbb').innerHTML=h;")
S56["script"] = S56["script"].rstrip("\n") + r"""
// ---------- 第一次用：先問想做什麼。記過東西、有清單的人不會看到
let hiOff=0;const hiNew=()=>!hiOff&&!H.some(r=>r.gp!==2)&&!WL.some(l=>l.sid||l.it.length)&&!S.items.some(x=>x.p||x.n);
function hiDraw(){const on=hiNew();$('hi').hidden=!on;document.body.classList.toggle('first',on)}
{const d=drawHist;drawHist=function(){d();hiDraw()};const h=pbClose;pbClose=function(){h();hiDraw()};$('pbx').onclick=()=>recOut()}
$('hi').addEventListener('click',e=>{const b=e.target.closest('[data-hi]');if(!b)return;const k=b.dataset.hi;if(k==='p')openRec();else if(k==='w'){tbGo('w');openWl(WL[0].id)}else{hiOff=1;hiDraw();setV('cmp');scrollTo(0,0)}});
// ---------- 記一筆：先只問名稱和價格，其他收起來
function smpOn(){const x=QX,b=$('pbb');if(!x||!(x.nu||x.dr)||x.nqe||x.k!=='none'||x.kd)return;b.className='smp';const L=(s,t)=>{const e=b.querySelector(s);if(e)e.textContent=t};L('label[for=rn]','這是什麼？');L('label[for=rp]','多少錢？');$('rn').placeholder='例如 可樂、洗衣精';$('rp').placeholder='例如 25';
 if(x.dr&&x.ph)$('pbt').textContent='看一下，對了就存';
 const ok=$('rok');if(!ok||$('rmo'))return;$('rfx').insertAdjacentHTML('afterend','<div class="sgo"><button type="button" class="full" id="rok2">存起來</button><button type="button" class="full plain" id="rmo">＋ 容量、優惠、店家，一次填完</button></div>')}
{const o=openRec;openRec=function(r,p){o(r,p);smpOn()}}
document.addEventListener('click',e=>{if(e.target.id==='rok2'){const x=QX;if(!x)return;if(!String(x.n||'').trim()){$('rn').focus();recMs('先打這是什麼');return}if(!(parseFloat(x.p)>0)){$('rp').focus();recMs('再打多少錢就好');return}saveRec()}
 else if(e.target.id==='rmo'){$('pbb').className='';recPv();$('rql').scrollIntoView({block:'center',behavior:'smooth'})}});
const recMs=t=>{let m=$('rms');if(!m){$('rok2').insertAdjacentHTML('beforebegin','<p class="msg" id="rms" role="alert" style="margin:0"></p>');m=$('rms')}m.textContent=t};
// ---------- 存好了，再問容量、在哪看到；不知道就不用點
{const s=saveRec;saveRec=function(){const x=QX,sm=$('pbb').className==='smp',id=x&&x.id;s();const r=H.find(h=>h.id===id);if(sm&&r&&!r.dr)openFin(id)}}
var FN=null;function openFin(id){const r=H.find(h=>h.id===id);if(!r)return;const q=r.u==='nq',s=!stT(r);if(!q&&!s&&!FN)return;FN={id,q:FN&&FN.id===id?FN.q:q,s:FN&&FN.id===id?FN.s:s,x:0};if(!q&&!s)return;finDraw()}
const finX=r=>({...r,q:'',u:r.u==='nq'?(uFor(guessOf(r.n),r.n)||'g'):r.u,pk:'',nu:1,t:r.t});
function finDraw(){const r=H.find(h=>h.id===FN.id);if(!r)return;const x=finX(r),P=prodOf(r.pid),v=P?wVd(P):'',vs=/下次看到就能比/.test(v)?'':v,L=volL(x),U=UNITS.filter(u=>['g','kg','ml','l','sheet','pc','pack'].includes(u[0])),st=(typeof SGT!=='undefined'&&SGT[recSc(x)]||STORES0).slice(0,6),on=(q,u,pk)=>r.u!=='nq'&&+r.q===+q&&r.u===u&&pkOf(r)===(pk||1),cus=r.u!=='nq'&&!L.some(l=>on(l.q,l.u,l.pk));
 const y=document.querySelector('.pbs').scrollTop;pbOpen('記好了 👍',`<div class="cw">✓ ${esc(r.n)}　${esc(prT(r))}</div>${vs}<h3 class="fh">想比得更準，再點一下</h3><p class="sub" style="margin:0">不知道就不用點，之後也能補。</p>
${FN.q?`<div class="fl">${grp(x.u)==='v'?'🥤 容量多少？':grp(x.u)==='m'?'⚖️ 多重？':'📦 裡面有多少？'}</div><div class="dlc">${L.map((l,i)=>`<button type="button" class="${on(l.q,l.u,l.pk)?'on':''}" data-fq="${i}">${on(l.q,l.u,l.pk)?'✓ ':''}${l.t?'上次 ':''}${l.q} ${UM[l.u][1]}${l.pk>1?` × ${l.pk}`:''}</button>`).join('')}<button type="button" class="mo${cus?' on':''}" data-fq="x">${cus?`✓ ${esc(String(r.q))} ${UM[r.u][1]}`:'自己打'}</button></div>${FN.x?`<div class="fqx"><input id="fqv" inputmode="decimal" maxlength="7" placeholder="例如 ${grp(x.u)==='c'?'10':'500'}" aria-label="數字"><select id="fqu" aria-label="單位">${U.map(u=>`<option value="${u[0]}"${u[0]===x.u?' selected':''}>${u[1]}</option>`).join('')}</select><button type="button" data-fq="ok">好</button></div>`:''}`:''}
${FN.s?`<div class="fl">🏪 在哪看到？</div><div class="dlc">${[...new Set([...(r.st&&!st.includes(r.st)?[r.st]:[]),...st])].map(s=>`<button type="button" class="${r.st===s?'on':''}" data-fs="${esc(s)}">${r.st===s?'✓ ':''}${esc(s)}</button>`).join('')}<button type="button" class="mo" data-fs="">其他</button></div>`:''}
<div class="sgo" style="display:grid;gap:4px;margin-top:22px"><button type="button" id="fok" style="min-height:56px;font-size:18px">好了</button><button type="button" class="plain" id="fmo">🏷️ 有優惠、特價期限，再填一點 ›</button></div>`);document.querySelector('.pbs').scrollTop=FN.x?1e4:y;$('pbb').classList.add('fin')}
const STORES0=['全聯','家樂福','7-11','全家','好市多','蝦皮'];
function finUp(o){const r=H.find(h=>h.id===FN.id);if(!r)return;Object.assign(r,o);const y=one({...r,p:String(r.p),q:String(r.q),pk:String(pkOf(r)),sh:r.sh||''},0);if(y&&!y.err){Object.assign(r,{twd:y.cost,base:y.base,cnt:y.cnt});if(o.u){const al=H.some(h=>h.pid===r.pid&&h.id!==r.id&&gR(h)!==y.g),p=pidFind(r.n,y.g,r.id);if(p)r.pid=p;else if(al)r.pid=nid()}}hsave();finDraw()}
$('pbb').addEventListener('click',e=>{const b=e.target.closest('button');if(!b||!FN)return;const r=H.find(h=>h.id===FN.id),d=b.dataset;if(!r)return;
 if(d.fq==='x'){FN.x=!FN.x;finDraw();if(FN.x)goField($('fqv'))}else if(d.fq==='ok'){const v=parseFloat($('fqv').value);if(!(v>0)){$('fqv').focus();return}FN.x=0;finUp({q:v,u:$('fqu').value,pk:1})}
 else if(d.fq!==undefined){const l=volL(finX(r))[+d.fq];if(l){FN.x=0;finUp(r.u!=='nq'&&+r.q===+l.q&&r.u===l.u?{q:1,u:'nq',pk:1}:{q:+l.q,u:l.u,pk:l.pk})}}
 else if(d.fs!==undefined){if(d.fs)finUp({st:r.st===d.fs?'':d.fs});else{FN=null;openRec(r);const s=$('pbb').querySelector('.sto');if(s)s.scrollIntoView({block:'center'})}}
 else if(b.id==='fmo'){FN=null;openRec(r)}
 else if(b.id==='fok'){FN=null;if(r.li&&wL(r.li)){openWl(r.li);return}pbClose();if(prods().length<2)wToast(`👍 下次看到「${r.n}」，再記一次就知道有沒有比較便宜`,0,6500);const el=$('tb3');if(el)el.scrollIntoView({block:'center'})}});
hiDraw();
"""
CSS += """.hq{font-size:20px;font-weight:700;margin:2px 0 14px}.hb{display:flex;align-items:center;gap:15px;width:100%;text-align:left;background:#fff;color:var(--ink);border:1.5px solid var(--line);border-radius:18px;padding:18px 16px;margin:0 0 12px;min-height:88px;font-weight:400}.hb em{font-style:normal;font-size:34px;flex:none}.hb b{display:block;font-size:19.5px}.hb small{display:block;font-size:15px;line-height:1.45;color:var(--muted);margin-top:3px}.hb.o{background:#c25a0a;border-color:#c25a0a;color:#fff}.hb.o small{color:#fff}.hs{text-align:center;color:var(--muted);font-size:14.5px;margin:6px 0 0}
body.first #upapp>*:not(#hi):not(.pbo):not(.ocrm){display:none!important}body.first .ptags,body.first .lead,body.first .snap,body.first .snt,body.first #wto,body.first .rec,body.first .rec+.share,body.first .card>p{display:none!important}
.smp #rgs,.smp #rsc,.smp #rql,.smp #rqp,.smp #rvq,.smp #rdl,.smp #rpv,.smp .sto,.smp .two2,.smp #rev,.smp label[for=rev],.smp .btl,.smp>p.sub,.smp>.ab{display:none!important}.smp label[for=rn],.smp label[for=rp]{font-size:17px;font-weight:700;color:var(--ink)}.smp input{font-size:18px}.sgo{display:none}.smp .sgo{display:grid;gap:4px;margin-top:20px}.smp .sgo #rok2{min-height:56px;font-size:18px}
.fin .cw{font-size:18px}.fh{font-size:18.5px;margin:20px 0 2px}.fl{font-size:16.5px;font-weight:700;margin:18px 0 8px}.fin .dlc{margin:0}.fin .dlc button{min-height:46px;font-size:16px}.fin .dlc .on{background:var(--accent);color:#fff;border-color:var(--accent);border-style:solid}.fqx{display:grid;grid-template-columns:1fr 1fr auto;gap:8px;margin-top:9px}
"""
rep83("body", '<p class="hs">不用註冊，點了就能用</p>', '<button type="button" class="plain hl" data-hi="b">以前用過，或朋友有傳清單給你？</button>')
rep83("script", "else{hiOff=1;hiDraw();setV('cmp');scrollTo(0,0)}", "else if(k==='b')pbOpen('接著用',`<div class=\"ab\" style=\"margin-top:4px\">${typeof wPaste==='function'?'<button type=\"button\" class=\"full\" data-w=\"pst\">🛒 貼上朋友傳的清單連結</button>':''}<button type=\"button\" class=\"full ghost\" id=\"hsy\">🔄 我有配對碼，找回以前的紀錄</button></div><p class=\"sub\" style=\"margin:14px 0 0\">有傳過備份給自己的 LINE，直接點那則訊息裡的連結就會回來。</p>`);else{hiOff=1;hiDraw();setV('cmp');scrollTo(0,0)}")
S56["script"] += "\ndocument.addEventListener('click',e=>{if(e.target.id==='hsy'){pbClose();SY.paste()}});\n"
CSS += ".hl{display:block;width:100%;min-height:46px;margin:2px 0 0;font-size:15px;color:var(--muted)}\n"
if not SH76:   # 正式版還沒有找人一起用
    rep83("body", "以前用過，或朋友有傳清單給你？", "以前用過？找回紀錄")
    rep83("script", "${typeof wPaste==='function'?'<button type=\"button\" class=\"full\" data-w=\"pst\">🛒 貼上朋友傳的清單連結</button>':''}", "")
art71("還沒填完也能先存", "只要名稱和價格就能存")
rep83("script", "<button type=\"button\" class=\"plain\" id=\"fmo\">", "${!r.li&&P?'<button type=\"button\" class=\"ghost\" id=\"fpt\">🛒 放進想買清單、比價群組</button>':''}<button type=\"button\" class=\"plain\" id=\"fmo\">")
rep83("script", "else if(b.id==='fmo'){", "else if(b.id==='fpt'){FN=null;wAsk2(r.pid)}else if(b.id==='fmo'){")
art71("會告訴你還差什麼，之後在「還沒填完」補上就好。", "存好後會問容量和在哪看到，不知道就跳過。沒填容量的先比一份多少錢，另外排，之後補上就會一起比。")
art71("再<b>點一下照片上你要的價格</b>，就會幫你填好，", "再<b>點一下照片上你要的價格</b>，就會幫你填好；包裝上的重量、容量也可以點，")
