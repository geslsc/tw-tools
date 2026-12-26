# v64：分帳「已經給了」先跳確認畫面，順便記用轉帳還是現金；取消也先問
rep64 = rep50
rep64("script", "w:r.w==='wait'||r.w==='skip'?r.w:'',", "w:r.w==='wait'||r.w==='skip'?r.w:'',y:r.y==='b'||r.y==='c'?r.y:'',")
rep64("script", "const curOf=x=>{", "const YN={b:'🏦 轉帳',c:'💵 現金'},yOf=x=>{const d=dOf(x);return d&&YN[d.y]||''};\nconst curOf=x=>{")
# 紀錄列表
rep64("script", "已轉帳給 ${esc(mName(S,x.to[0]))}</div><div class=\"m\">結清紀錄・${tm(x)}", "給了 ${esc(mName(S,x.to[0]))}</div><div class=\"m\">${yOf(x)||'結清紀錄'}・${tm(x)}")
rep64("script", "'還沒結清的轉帳':'要這樣轉帳就結清了'", "'還沒給的錢':'這樣給就結清了'")
rep64("script", "轉完帳按「✓ 已轉帳」，大家就知道這筆結清了${S.cloud?'（共編的朋友也會同步看到）':''}。", "給完錢按「✓ 已經給了」，轉帳、現金都可以記${S.cloud?'，一起記的朋友也看得到':''}。")
rep64("script", "'退給':'轉給'} →", "'退給':'要給'} →")
rep64("script", ">✓ 已轉帳</button><button type=\"button\" class=\"plain\" data-ppart=\"${k}\">只轉一部分</button>", ">✓ 已經給了</button><button type=\"button\" class=\"plain\" data-ppart=\"${k}\">只給一部分</button>")
rep64("script", ">已經轉帳的</h3>", ">已經給的錢</h3>")
rep64("script", """<div class="paid">✅ <b>${esc(mName(S,x.by))}</b> → <b>${esc(mName(S,x.to[0]))}</b><span class="amt">${both(x)}</span><small>${tm(x)}</small><button""", """<div class="paid"><span class="pw">✅ <b>${esc(mName(S,x.by))}</b> → <b>${esc(mName(S,x.to[0]))}</b> <span class="amt">${both(x)}</span><small>${yOf(x)?yOf(x)+'・':''}${tm(x)}</small></span><button""")
rep64("script", "'繳公費／轉帳':'已轉出／收到'", "'繳公費／給的錢':'已經給／收'")
rep64("script", "'轉出 '+fmt(r.sent[i])", "'給 '+fmt(r.sent[i])")
rep64("script", "'收到 '+fmt(r.got[i])", "'收 '+fmt(r.got[i])")
rep64("script", "「還差」是正的代表別人還要轉給他，負的代表他還要轉出去。", "「還差」有 ＋ 是別人還要給他，有 － 是他還要給別人。")
rep64("script", "'大家打平，不用轉帳'", "'大家打平，不用給錢'")
rep64("script", "'\\n\\n已轉帳：\\n'+r.pays.map(x=>`✅ ${mName(S,x.by)} → ${mName(S,x.to[0])}：${bothT(x)}`)", "'\\n\\n已經給的：\\n'+r.pays.map(x=>`✅ ${mName(S,x.by)} → ${mName(S,x.to[0])}：${bothT(x)}${yOf(x)?`（${yOf(x).slice(3)}）`:''}`)")
# 記下
rep64("script", "function markPaid(k,amt,c,face){", """// 給錢的確認畫面：看清楚誰給誰多少，再選轉帳或現金；取消也先問一次
function payBox(h,wire){const o=$('odd');$('oddb').innerHTML=h;o.hidden=false;const close=()=>{o.hidden=true;document.onkeydown=null};document.onkeydown=e=>{if(e.key==='Escape')close()};o.onclick=e=>{if(e.target===o)close()};wire($('oddb'),close);const f=$('oddb').querySelector('h3');f.tabIndex=-1;f.focus()}
function askPay(k,full,raw,part){const S=T(),[a,b]=k.split('_'),rc=refOf(S);let c='TWD';
 const F=()=>c==='TWD'?full:raw/rc.x,ft=v=>c==='TWD'?fmt(v)+' 元':mon(v,c);
 payBox(`<h3 id="oddt">${part?'這次給了多少？':'這筆錢已經給了嗎？'}</h3><div class="oddl pyl"><span>${esc(mName(S,a))} → ${esc(mName(S,b))}</span><b id="pya"></b></div>${rc?`<p>用哪一種錢？</p><div class="pyc"><button type="button" data-c="TWD">台幣</button><button type="button" data-c="${rc.c}">${CX[rc.c].n}</button></div>`:''}${part?`<div class="pyi"><input id="pyv" inputmode="decimal" autocomplete="off" placeholder="例如 500" aria-label="這次給了多少"><span id="pyu"></span></div><p class="sub" id="pyr"></p>`:''}<p>${part?'怎麼給的？點一個就記下':'已經給了，點一個就記下'}</p><div class="pyw"><button type="button" data-y="b"><i>🏦</i>用轉帳</button><button type="button" data-y="c"><i>💵</i>給現金</button></div><button type="button" class="plain pyx" data-x="1">${part?'先不要記':'還沒給，先不要記'}</button>`,(w,close)=>{
  const inp=w.querySelector('#pyv'),val=()=>inp?parseFloat(inp.value.replace(/,/g,'')):F(),up=()=>{w.querySelector('#pya').textContent=(inp?'還要給 ':'')+ft(F());w.querySelectorAll('[data-c]').forEach(e=>{e.classList.toggle('on',e.dataset.c===c);e.setAttribute('aria-pressed',e.dataset.c===c)});if(inp){w.querySelector('#pyu').textContent=c==='TWD'?'元':CX[c].n;const v=val(),d=F()-v,tol=c==='TWD'?.5:.01;w.querySelector('#pyr').textContent=!(v>0)?'':d>tol?`記下之後，還剩 ${ft(d)}`:d<-tol?`⚠️ 比要給的多 ${ft(-d)}，看一下有沒有打錯`:'這樣就全部給完了'}};up();
  if(inp){inp.oninput=up;goField(inp)}
  w.onclick=e=>{const t=e.target.closest('button');if(!t)return;if(t.dataset.x){close();return}if(t.dataset.c){c=t.dataset.c;up();return}if(!t.dataset.y)return;
   const v=val();if(!(v>0)){w.querySelector('#pyr').textContent='先填這次給了多少';inp.focus();return}
   close();if(!settle(T()).tr.some(z=>{const P=settle(T()).P;return P[z[0]].id+'_'+P[z[1]].id===k})){msg('smsg','這筆剛剛已經有人記過了，所以沒有再記一次。');draw();return}
   if(!inp)markPaid(k,c==='TWD'?full:raw,c,undefined,t.dataset.y);else markPaid(k,c==='TWD'?v:v*rc.x,c,v,t.dataset.y)}})}
function askUnpay(id){const S=T(),x=S.exp.find(e=>e.id===id);if(!x)return;payBox(`<h3 id="oddt">要拿掉這筆紀錄嗎？</h3><div class="oddl pyl"><span>${esc(mName(S,x.by))} → ${esc(mName(S,x.to[0]))}${yOf(x)?'<br><small>'+yOf(x)+'</small>':''}</span><b>${bothT(x)}</b></div><p>拿掉後，這筆會變回「還沒給」。</p><div class="oddx"><button type="button" class="plain" data-r="1">拿掉</button><button type="button" data-x="1">留著</button></div>`,(w,close)=>{w.onclick=e=>{const t=e.target.closest('button');if(!t)return;close();if(t.dataset.r){opDelExp(id);msg('smsg','已拿掉，這筆變回還沒給。',true)}}})}
function markPaid(k,amt,c,face,y){""")
rep64("script", "fc?{d:JSON.stringify({c,x:rc.x,a:rdc(face||amt/rc.x,c)})}:{}))", "fc||y?{d:JSON.stringify(Object.assign(fc?{c,x:rc.x,a:rdc(face||amt/rc.x,c)}:{},y?{y}:{}))}:{}))")
rep64("script", "`已記下：${mName(S,a)} 轉給 ${mName(S,b)} ${fc?mon(face||amt/rc.x,c):fmt(amt)+' 元'}。按「取消」可以改回來。`", "`已記下：${mName(S,a)} 給了 ${mName(S,b)} ${fc?mon(face||amt/rc.x,c):fmt(amt)+' 元'}${y?`（${YN[y].slice(3)}）`:''}。`,true")
_s = S50["script"]; _a = _s.index(" if(t.dataset.payc){markPaid("); _b = _s.index(" if(t.dataset.pcx!==undefined)"); _e = _s.index("\n", _b)
S50["script"] = _s[:_a] + """ if(t.dataset.unpay){askUnpay(t.dataset.unpay);return}
 const pk=t.dataset.pay||t.dataset.ppart;if(pk){const p=t.closest('.transfer').querySelector('[data-pay]'),v=+p.dataset.amt;askPay(pk,v,+p.dataset.raw||v,!t.dataset.pay)}});""" + _s[_e:]
rep64("script", "if(d.de!==undefined){", "if(d.de!==undefined){const px=S.exp.find(x=>x.id===d.de);if(px&&isPay(px)){askUnpay(d.de);return}")
# 文章
rep64("article", "<h2>轉完帳記得按「✓ 已轉帳」</h2><p>結算出來的每一筆轉帳，轉完之後按「✓ 已轉帳」就會記下來，還沒轉的會留在「還沒結清」。只先轉一部分也可以按「只轉一部分」填金額。多人共編時，朋友那邊也會同步看到誰已經轉了；按錯了按「取消」就能改回來。</p>",
 "<h2>給完錢，記得按「✓ 已經給了」</h2><p>按下去會先跳出畫面，讓你看清楚是誰給誰、給多少，再選「用轉帳」或「給現金」就記好了，不怕誤按。只先給一部分，按「只給一部分」填金額，剩下的會留在「還沒給的錢」。一起記帳的朋友也看得到；記錯了按「取消」，確認後就會變回還沒給。</p>")
rep64("article", "按「✓ 已轉帳」時可以選用哪一種錢還", "按「✓ 已經給了」時可以選用哪一種錢給")
CSS += """.paid{flex-wrap:nowrap}.paid .pw{flex:1;min-width:0;overflow-wrap:anywhere;line-height:1.6}.paid .pw>small{display:block}.paid button{margin-left:0;flex:none;min-height:44px}.transfer .pbtn button{min-height:44px;font-size:14.5px;padding:8px 13px}
.oddb h3:focus{outline:0}.oddb .pyl{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:17px;font-weight:700}.pyl small{font-weight:400;color:var(--muted)}.pyl b{font-size:20px;white-space:nowrap}.pyw,.pyc{display:grid;grid-template-columns:1fr 1fr;gap:10px}.oddb .pyw button{display:flex;flex-direction:column;align-items:center;gap:2px;min-height:78px;font-size:17px;padding:10px 6px;background:var(--accent-soft);color:var(--accent-2);border:1.5px solid var(--accent)}.pyw i{font-style:normal;font-size:26px;line-height:1.2}.oddb .pyc button{min-height:44px;background:#f1f3f2;color:var(--ink);border:1.5px solid transparent}.oddb .pyc .on{background:var(--accent-soft);border-color:var(--accent);color:var(--accent-2);font-weight:700}.oddb .pyx{display:block;width:100%;min-height:46px;margin-top:8px}.pyi{display:flex;align-items:center;gap:10px;margin-top:12px}.pyi input{flex:1;min-width:0;font-size:20px}
#out details table{font-size:14px}#out details th,#out details td{padding:8px 5px}#out details td:first-child{white-space:nowrap;max-width:76px;overflow:hidden;text-overflow:ellipsis}#out details td{white-space:nowrap}@media(max-width:374px){#out details table{font-size:12.5px}#out details th,#out details td{padding:7px 2px}#out details td:first-child{max-width:52px}#out details{padding-left:9px;padding-right:9px}}
"""
rep64("script", "大家都轉完帳了", "大家都給完錢了")
