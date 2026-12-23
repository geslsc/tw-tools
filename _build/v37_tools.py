# v37：分享給朋友（只傳選的那幾個，朋友打開先看、再決定要不要存）
S37 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep37(k, a, b, n=1):
    assert S37[k].count(a) == n, (S37[k].count(a), a[:80])
    S37[k] = S37[k].replace(a, b)
CSS += """.shb{width:100%;min-height:46px;margin:4px 0 10px}.pc.pk{position:relative;padding-left:50px}.pc.pk:before{content:'';position:absolute;left:13px;top:50%;width:25px;height:25px;margin-top:-14px;border:2px solid #9aa6ae;border-radius:8px;background:#fff;color:#fff;font-weight:900;font-size:17px;line-height:25px;text-align:center}.pc.pk.on{border-color:#1f6b32;background:#f0faf3}.pc.pk.on:before{content:'✓';background:#1f6b32;border-color:#1f6b32}.pc.pk .ar{display:none}
.sbar{position:sticky;bottom:10px;z-index:5;display:flex;gap:8px;background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:9px;box-shadow:0 6px 22px rgba(0,0,0,.17);margin:10px 0}.sbar button{min-height:48px;margin:0}.sbar .g{flex:1}
.shp{white-space:pre-wrap;overflow-wrap:anywhere;background:#eaf6e6;border-radius:16px 16px 4px 16px;padding:12px 14px;font-size:15.5px;line-height:1.6}.shp u{color:#1a5fb4}
.fr{border:1.5px solid var(--line);border-radius:14px;padding:12px 13px;margin:10px 0;line-height:1.5}.fr b.n{font-size:18px;display:block;overflow-wrap:anywhere}.fr .pu{font-weight:800;color:#1f6b32;font-size:17px}.fr .vs{margin-top:6px;border-radius:10px;padding:7px 10px;font-weight:700;background:#f4f6f8}.fr .vs.dn{background:#e6f4ea;color:#1f6b32}.fr .vs.up{background:#fff1e3;color:#a84300}.fr button{margin-top:9px;min-height:44px}
.tg.fm{background:#e8f0fd;color:#1a4f9c}.pc .m span.tg.fm{color:#1a4f9c}
"""
rep37("body", '<div id="hlist"></div>', '<button type="button" class="ghost shb" id="shb" hidden>📤 分享給朋友</button><div id="hlist"></div><div class="sbar" id="sbar" hidden><button type="button" class="g" id="sgo">分享</button><button type="button" class="ghost" id="sno">取消</button></div>')
# 朋友分享的紀錄做記號
rep37("script", "const tagR=r=>", "const tagR=r=>(r.fr?'<span class=\"tg fm\">朋友分享的</span> ':'')+tagR0(r);\nconst tagR0=r=>")
rep37("script", "'dr','t'];", "'dr','t','fr'];")
rep37("script", "k==='f'||k==='dr'?", "k==='f'||k==='dr'||k==='fr'?")
rep37("script", "dr:r.dr?1:0,t:+r.t})", "dr:r.dr?1:0,fr:r.fr?1:0,t:+r.t})")
rep37("script", "t:old?old.t:Date.now()};", "fr:old&&old.fr?1:0,t:old?old.t:Date.now()};")
rep37("script", "async function pack(){const l=H.filter(r=>r.n||r.p).map(", "async function pack(L0,key){const l=(L0||H.filter(r=>r.n||r.p)).map(")
rep37("script", "return {n:l.length,url:PURL+c}}", "return {n:l.length,url:(key?PURL.replace('#b=','#'+key+'='):PURL)+c}}")
rep37("script", "match(/[#&]b=([01])", "match(/[#&][bs]=([01])")
rep37("script", "if(!l){say('這段文字裡找不到紀錄，請把整則訊息都複製起來再貼一次。');return}askIn(l)}", "if(!l){say('這段文字裡找不到紀錄，請把整則訊息都複製起來再貼一次。');return}if(/[#&]s=[01]/.test(t))openFr(l);else askIn(l)}")
rep37("script", "&&/[#&]b=[01]/.test(e.target.value)", "&&/[#&][bs]=[01]/.test(e.target.value)")
rep37("script", "if(!/[#&]b=[01]/.test(location.hash))return;const l=await unpack(location.hash);", "if(!/[#&][bs]=[01]/.test(location.hash))return;const sh=/[#&]s=/.test(location.hash),l=await unpack(location.hash);")
rep37("script", "if(l)askIn(l);else pbOpen(", "if(l&&sh)openFr(l);else if(l)askIn(l);else if(sh)pbOpen('朋友的分享','<p>這個連結不完整，讀不出價格。請朋友再傳一次。</p>');else pbOpen(")
rep37("script", 'data-ren="${pid}">✏️ 改名、合併</button>', 'data-ren="${pid}">✏️ 改名、合併</button><button type="button" class="full ghost" data-shp="${pid}">📤 分享給朋友</button>')
a = "const _dh=drawHist;"
rep37("script", a, r"""// ---------- 分享給朋友
let SEL=null;const best=P=>P.fresh||P.low,gdT=r=>`${esc(String(r.q))} ${UM[r.u]?UM[r.u][1]:''}${pkOf(r)>1?` × ${pkOf(r)} 入`:''}`,prT=r=>r.c==='TWD'?fmt(+r.p)+' 元':(CM[r.c]||CM.TWD)[2]+fmt(+r.p,(CM[r.c]||CM.TWD)[3])+((CM[r.c]||CM.TWD)[2]?'':' '+(CM[r.c]||CM.TWD)[1]);
const puT=r=>{const [per,pl]=perR(r);return `${pl} ${fmt(upR(r)*per,2)} 元`},one1=r=>dq(r)&&+r.q===1&&pkOf(r)===1,unT=t=>{const d=document.createElement('textarea');d.innerHTML=t;return d.value};
const lineT=r=>{const md=s=>`${+s.slice(5,7)}/${+s.slice(8)}`,d=dealT(r).replace(/^・/,'');return [stT(r),[one1(r)?'':gdT(r),r.k==='any'?'':prT(r)].filter(Boolean).join(' '),d&&(r.k==='any'?d+'共 '+prT(r):d),shOf(r)?'運費 '+fmt(shOf(r))+' 元':''].filter(Boolean).join('，')+(one1(r)&&r.cnt<2&&!shOf(r)&&r.k==='none'?'':'\n'+puT(r))+(gone(r)?'（特價已結束）':r.until?`（特價到 ${md(r.until)}）`:'')};
function shText(l,u){const a=l.length===1;return unT((a?`${esc(l[0].n)}\n${lineT(l[0])}`:`這 ${l.length} 樣價格分享給你：\n`+l.map((r,i)=>`\n${i+1}. ${esc(r.n)}\n${lineT(r)}`).join('\n')))+`\n\n👉 點開可以跟你看到的價格比：\n${u}`}
let SHT='';async function openShare(l){l=l.filter(Boolean).slice(0,10);if(!l.length)return;const p=await pack(l.map(r=>({...r,pid:r.id,fr:0})),'s');SHT=shText(l,p.url);const k=SHT.indexOf('https://geslsc');
 pbOpen('分享給朋友',`<p class="sub" style="margin:0 0 8px">朋友會收到這段文字，只有這 ${l.length} 樣，看不到你其他的紀錄。</p><div class="shp">${esc(SHT.slice(0,k))}<u>${esc(SHT.slice(k,k+46))}…</u></div><div class="ab" style="margin-top:14px"><button type="button" class="full" data-sgo="1">📤 傳給朋友</button><button type="button" class="full ghost" data-scp="1">📋 複製文字</button></div><p class="msg gmsg" role="status"></p>`)}
function selDraw(){const n=SEL?SEL.size:0;$('shb').hidden=!!SEL||!prods().length;$('sbar').hidden=!SEL;$('sgo').disabled=!n;$('sgo').textContent=n?`分享這 ${n} 樣`:'點上面要分享的商品';$('hlist').querySelectorAll('[data-pd]').forEach(b=>{b.classList.toggle('pk',!!SEL);const on=!!SEL&&SEL.has(b.dataset.pd);b.classList.toggle('on',on);if(SEL)b.setAttribute('aria-pressed',on);else b.removeAttribute('aria-pressed')})}
$('shb').onclick=()=>{SEL=new Set();selDraw()};$('sno').onclick=()=>{SEL=null;selDraw()};$('sgo').onclick=async()=>{const l=[...(SEL||[])].map(p=>prodOf(p)).filter(Boolean).map(best);SEL=null;selDraw();await openShare(l)};
$('hlist').addEventListener('click',e=>{const b=SEL&&e.target.closest('[data-pd]');if(!b)return;e.stopPropagation();const k=b.dataset.pd;if(SEL.has(k))SEL.delete(k);else if(SEL.size<10)SEL.add(k);selDraw();if(SEL.size>=10)$('sgo').textContent='分享這 10 樣（一次最多 10 樣）'},true);
// 朋友收到
function frL(l){const m=l.map(r=>({...r,dr:0,fr:1,pid:r.id})),keep=H;H=[];let o;try{o=impList(m)}finally{H=keep}return o.filter(r=>r.n&&okR(r)).slice(0,10)}
function openFr(l){const L1=frL(l);if(!L1.length){pbOpen('朋友的分享','<p>裡面沒有讀得到的價格，請朋友再傳一次。</p>');return}window._fr=L1;const mine=r=>H.some(h=>h.id===r.id&&!h.fr),al=L1.every(mine);
 pbOpen(L1.length>1?`朋友分享了 ${L1.length} 個價格`:'朋友分享了一個價格',L1.map((r,i)=>{const pid=pidFind(r.n,gR(r),r.id),P=pid&&prodOf(pid,r.id);let v='';if(P&&!mine(r)){const d=(upR(r)/upR(P.low)-1)*100;v=`<div class="vs ${d<-.5?'dn':d>.5?'up':''}">${d<-.5?`🎉 比你看過的都便宜 ${fmt(-d,0)||1}%`:d<=.5?'👍 跟你看過的最低價一樣':`你看過更便宜的：${where(P.low)}，${P.pl} ${P.pr(P.low)} 元`}</div>`}
  return `<div class="fr"><b class="n">${esc(r.n)}</b><div>${esc(stT(r))}${stT(r)?'・':''}${one1(r)?'':gdT(r)+' '}${esc(prT(r))}${dealT(r)}${shOf(r)?'・運費 '+fmt(shOf(r)):''}</div><div class="pu">${puT(r)}</div><div>${ago(r.t)}看到 ${tagR0(r)}</div>${r.url?`<a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">🔗 打開商品頁</a>`:''}${v}<button type="button" class="${L1.length>1?'ghost':''}" data-frc="${i}">🔍 拿來比一比</button></div>`}).join('')+(al?'<p class="sub">這些本來就在你的價格本裡。</p>':`<div class="ab"><button type="button" class="full ${L1.length>1?'':'ghost'}" data-frs="1">📒 ${L1.length>1?'全部':''}存到我的價格本</button></div><p class="sub" style="margin:9px 0 0">會標上「朋友分享的」。按「拿來比一比」也會一起存。</p>`))}
function frSave(l){H=H.filter(h=>!(h.fr&&l.some(r=>r.id===h.id)));return impH(l)}
$('pbb').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
 if(d.shp){const P=prodOf(d.shp);if(P)openShare([best(P)])}
 else if(d.sgo){if(navigator.share){try{await navigator.share({text:SHT});say('傳出去了 ✓');return}catch(x){if(x.name==='AbortError')return}}say(await copyT(SHT)?'已經幫你複製好了，打開 LINE 貼給朋友就好。':'這支手機不能自動複製，請截圖或手動輸入。')}
 else if(d.scp){if(await copyT(SHT))b.textContent='✓ 複製好了，去貼給朋友吧'}
 else if(d.frs){const n=frSave(window._fr);pbClose();setV('book');$('bkmsg').textContent='';if(window._fr.length===1){const h=H.find(h=>h.id===window._fr[0].id);if(h)openProd(h.pid)}else $('hlist').scrollIntoView({block:'start'})}
 else if(d.frc!==undefined){const r=window._fr[+d.frc];if(!H.some(h=>h.id===r.id&&!h.fr))frSave([r]);pbClose();setV('cmp');if(!S.items.some(x=>x.src===r.id))addFromHist(r.id);const i=S.items.findIndex(x=>x.src===r.id),el=$('items').querySelector(`.item[data-i="${i}"]`);if(el)el.scrollIntoView({block:'center'})}});
""" + a)
rep37("script", "drawHist=function(){_dh();keepSt();pkPrep()}", "drawHist=function(){_dh();keepSt();pkPrep();selDraw()}")
rep37("script", "keepSt();pkPrep();tips();", "keepSt();pkPrep();selDraw();tips();")
