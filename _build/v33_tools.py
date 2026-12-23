# -*- coding: utf-8 -*-
# v33：比價第二步「會記得」——我的價格本：以商品來記、看過的最低價、先拍照記下來、特價期限、備份
# 紀錄 H 每筆新增：pid（同一個商品）、sc（種類，之後跨品牌比較用）、until（特價到哪天 YYYY-MM-DD）、dr（1＝還沒填完）、ph（1＝有大照片，存在 IndexedDB）
S33 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep33(k, a, b, n=1):
    assert S33[k].count(a) == n, (S33[k].count(a), a[:100])
    S33[k] = S33[k].replace(a, b)
CSS += """
/* ---- v33 我的價格本 ---- */
#vcmp[hidden],#vbook[hidden],.pbo[hidden],.pbo [hidden]{display:none!important}
.vt{display:grid;grid-template-columns:1fr 1fr;gap:5px;background:#f1f3f1;border-radius:14px;padding:5px;margin:0 0 16px}.vt button{background:none;color:var(--muted);font-weight:700;font-size:16px;padding:9px 4px;min-height:46px;border-radius:10px}.vt button.on{background:#fff;color:var(--ink);box-shadow:0 1px 4px rgba(0,0,0,.12)}.vt i{font-style:normal;display:inline-block;min-width:22px;background:var(--th,#e67700);color:#fff;border-radius:99px;font-size:12.5px;padding:0 6px;margin-left:3px;line-height:1.7}
.qc{display:grid;grid-template-columns:1.4fr 1fr;gap:8px;margin:0 0 6px}.qc button{min-height:54px;font-size:16px;padding:8px}.qc .cam{background:var(--th,#e67700);color:#fff}
.bk h3{font-size:16px;margin:20px 0 8px}.pc{display:flex;gap:11px;align-items:center;width:100%;text-align:left;background:#fff;color:var(--ink);border:1px solid var(--line);border-radius:15px;padding:11px 12px;margin:0 0 8px;font-weight:400;line-height:1.45;min-height:0}
.pc .im{flex:none;width:52px;height:52px;border-radius:11px;object-fit:cover;background:var(--th-soft,#fff3df);display:grid;place-items:center;font-size:24px}.pc .m{flex:1;min-width:0}.pc .m b{display:block;font-size:16.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.pc .m span{display:block;font-size:14px;color:var(--muted)}.pc .m span.lo{color:#1f6b32;font-weight:700}.pc .ar{color:#b9c0bb;font-size:20px;flex:none}.pc.dr{border-style:dashed;border-color:var(--th,#e67700)}
.tg{display:inline-block;font-size:12.5px;font-weight:700;border-radius:7px;padding:0 7px;line-height:1.7;background:#eef1ee;color:#4b555b}.tg.ex{background:#f3e6e6;color:#9b2c2c}.tg.ok{background:#e4f4e8;color:#1f6b32}
.mem{margin-top:10px;border:1px solid #b9dcc4;background:#f0faf3;border-radius:12px;padding:10px 12px;font-size:14.5px;line-height:1.55}.mem .vd{font-weight:700;font-size:16px}.mem .vd.up{color:#a84300}.mem .vd.dn{color:#1f6b32}.mem button{margin:7px 7px 0 0;min-height:40px;font-size:14.5px;padding:6px 12px}
.pbo{position:fixed;inset:0;z-index:60;background:rgba(15,25,20,.5);display:flex;align-items:flex-end;justify-content:center}.pbs{background:#fff;width:100%;max-width:580px;max-height:92vh;max-height:92dvh;overflow-y:auto;border-radius:22px 22px 0 0;padding:0 18px calc(22px + env(safe-area-inset-bottom))}@media(min-width:700px){.pbo{align-items:center}.pbs{border-radius:22px}}
.pbh{position:sticky;top:0;background:#fff;z-index:3;display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 0 8px}.pbh h2{margin:0;font-size:20px;min-width:0;overflow-wrap:anywhere}.pbh button{flex:none;background:#f1f3f5;color:var(--ink);min-width:44px;padding:0}
.pbs label{display:block;font-size:14.5px;color:var(--muted);margin:12px 0 5px}.pbs .bigp{display:block;width:100%;max-height:46vh;object-fit:contain;background:#f3f4f2;border-radius:14px}.pbs input[type=date]{min-height:50px;-webkit-appearance:none;appearance:none}.pbs .two2{display:grid;grid-template-columns:1fr 1fr;gap:8px}.pbs .two2>div{min-width:0}
.hl{background:#f0faf3;border-radius:14px;padding:12px 14px;margin:4px 0 12px;line-height:1.5}.hl b{font-size:24px;color:#1f6b32}
.rr{display:flex;gap:10px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}.rr .m{flex:1;min-width:0;font-size:14px;color:var(--muted);line-height:1.5}.rr .m b{color:var(--ink);font-size:16px}.rr img{width:44px;height:44px;border-radius:9px;object-fit:cover;flex:none}.rr button{flex:none}
.ab{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:16px}.ab button{min-height:48px;font-size:15px;padding:8px}.ab .full{grid-column:1/-1}.ab .gy{background:#f1f3f1;color:var(--ink)}
.bkf{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.bkf button{background:#f1f3f1;color:var(--ink);font-size:14.5px;min-height:42px;padding:7px 13px}
"""
# ---------- 版面：兩個分頁
_b = S33["body"]; _i = _b.index('<div class="step"><b>1</b>'); _j = _b.index('<details class="hist" id="hist">'); _k = _b.index('</details>', _j) + 10
S33["body"] = _b[:_i] + '<div class="vt" role="tablist"><button type="button" data-vt="cmp" class="on">🔍 比一比</button><button type="button" data-vt="book">📒 我的價格本<i id="hcnt" hidden></i></button></div>\n<div id="vcmp">' + _b[_i:_j] + """</div>
<div id="vbook" class="bk" hidden><p class="sub" style="margin:0 0 10px">逛街看到先記下來，下次就知道是不是真的便宜。</p>
<div class="qc"><button type="button" class="cam" id="qcam">📷 先拍下來</button><button type="button" class="ghost" id="qadd">✏️ 手動記一筆</button></div>
<div id="drafts"></div>
<div id="hqw"><input type="search" id="hq" placeholder="搜尋商品名稱或在哪買" aria-label="搜尋價格本"></div><div id="hlist"></div>
<h3>💾 備份</h3><p class="sub" style="margin:0">紀錄只存在這支手機的瀏覽器裡。太久沒打開這個網站，或清除瀏覽資料，就可能會不見，建議偶爾備份。</p><div class="bkf"><button type="button" id="bkout">下載備份</button><button type="button" id="bkin">從備份還原</button><button type="button" id="hclr">全部清除</button></div><p class="msg" id="bkmsg" role="status"></p>
<input type="file" id="qf" accept="image/*" hidden><input type="file" id="bkfile" accept=".json,application/json" hidden></div>
<div class="pbo" id="pbo" hidden><div class="pbs" role="dialog" aria-modal="true" aria-labelledby="pbt"><div class="pbh"><h2 id="pbt"></h2><button type="button" id="pbx" aria-label="關閉">✕</button></div><div id="pbb"></div></div></div>""" + _b[_k:]
S = "script"
rep33(S, "＋ 在哪買</button>", "＋ 在哪買、特價到哪天</button>")
rep33(S, "const more=x.open||!!x.st;", "const more=x.open||!!x.st||!!x.until;")
rep33(S, "aria-label=\"商品 ${L[i]} 在哪買\">", "aria-label=\"商品 ${L[i]} 在哪買\"><label style=\"margin:9px 0 4px;font-size:14px;color:var(--muted)\">⏳ 特價到哪天？（選填）</label><input type=\"date\" data-k=\"until\" value=\"${esc(x.until||'')}\" aria-label=\"商品 ${L[i]} 特價到哪天\" style=\"min-height:48px;-webkit-appearance:none;appearance:none\">")
# ---------- 存檔：最多 500 筆；載入時幫舊紀錄補上 pid
rep33(S, "if(H.length>200)H.length=200;", "if(H.length>500)H.splice(500).forEach(r=>r.ph&&phDel(r.id));")
rep33(S, "if(!Array.isArray(H))H=[];", r"""if(!Array.isArray(H))H=[];H=H.filter(r=>r&&typeof r==='object'&&r.id);
// 大照片另外放 IndexedDB，不佔紀錄的空間；不能用時就算了，至少有小圖
const pdb=()=>new Promise((ok,no)=>{try{const q=indexedDB.open('twtools-price',1);q.onupgradeneeded=()=>q.result.createObjectStore('ph');q.onsuccess=()=>ok(q.result);q.onerror=()=>no(q.error)}catch(e){no(e)}});
const phDo=(mode,f)=>pdb().then(d=>new Promise((ok,no)=>{const t=d.transaction('ph',mode),q=f(t.objectStore('ph'));t.oncomplete=()=>{d.close();ok(q.result)};t.onerror=t.onabort=()=>{d.close();no(t.error)}}));
const phPut=(id,v)=>phDo('readwrite',s=>s.put(v,id)),phGet=id=>phDo('readonly',s=>s.get(id)),phDel=id=>phDo('readwrite',s=>s.delete(id)).catch(()=>{});
const today=()=>{const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')},dayN=t=>{const a=new Date(),b=new Date(t);return Math.round((Date.UTC(a.getFullYear(),a.getMonth(),a.getDate())-Date.UTC(b.getFullYear(),b.getMonth(),b.getDate()))/864e5)},ago=t=>{const n=dayN(t);return n<=0?'今天':n===1?'昨天':n<31?n+' 天前':n<365?Math.floor(n/30)+' 個月前':Math.floor(n/365)+' 年前'};
const okR=r=>!r.dr&&r.base>0&&r.twd>=0,upR=r=>r.twd/r.base,gR=r=>UM[r.u]?UM[r.u][2]:'c',promo=r=>!!r.until||!!(r.k&&r.k!=='none'),gone=r=>!!r.until&&r.until<today(),stale=r=>gone(r)||promo(r)&&!r.until&&dayN(r.t)>14;
const tagR=r=>gone(r)?'<span class="tg ex">特價已結束</span>':r.until?`<span class="tg ok">特價到 ${+r.until.slice(5,7)}/${+r.until.slice(8)}</span>`:promo(r)?(dayN(r.t)>14?'<span class="tg ex">促銷可能已結束</span>':'<span class="tg ok">有促銷</span>'):'';
// 同一個商品：名稱一樣（不分大小寫、空白）而且都是重量／容量／個數，就自動收在一起；不一樣的由使用者按「是同一個」
const nkey=n=>String(n||'').toLowerCase().replace(/\s+/g,'');
const pidFind=(n,g,ex)=>{const k=nkey(n);if(!k)return '';const r=H.find(r=>okR(r)&&r.id!==ex&&nkey(r.n)===k&&gR(r)===g);return r?r.pid:''};
H.slice().sort((a,b)=>a.t-b.t).forEach(r=>{if(!r.pid&&!r.dr)r.pid=(H.find(o=>o!==r&&o.pid&&nkey(o.n)&&nkey(o.n)===nkey(r.n)&&gR(o)===gR(r))||{}).pid||r.id});
function perR(r){const u=r.u,g=gR(r);if(g==='m'){if(u==='jin'||u==='liang')return [600,'每台斤'];if(u==='kg')return [1000,'每公斤']}else if(g==='v'){if(u==='l')return [1000,'每公升']}else return [1,'每 1 '+(UM[u]?UM[u][1]:'件')];const o=r.base/(r.cnt||1)/pkOf(r);return o<=50?[1,g==='m'?'每 1 公克':'每 1 毫升']:[100,g==='m'?'每 100 公克':'每 100 毫升']}
// 一個商品的整理：rs 由新到舊、low 看過最低、fresh 扣掉已結束特價後的最低
function prodOf(pid,ex){const rs=H.filter(r=>r.pid===pid&&okR(r)&&r.id!==ex).sort((a,b)=>b.t-a.t);if(!rs.length)return null;const min=l=>l.length?l.reduce((m,r)=>upR(r)<upR(m)-1e-9?r:m):null,[per,pl]=perR(rs[0]),low=min(rs),fresh=min(rs.filter(r=>!stale(r)));return {pid,rs,n:rs[0].n||'（沒有名稱）',per,pl,low,fresh,img:(rs.find(r=>r.img)||{}).img||'',ic:(SC.find(s=>s.id===(rs.find(r=>r.sc)||{}).sc)||{}).e||'🛒',pr:r=>fmt(upR(r)*per,2)}}
const prods=()=>[...new Set(H.filter(okR).map(r=>r.pid))].map(p=>prodOf(p)).filter(Boolean).sort((a,b)=>b.rs[0].t-a.rs[0].t);
const where=r=>[r.st?esc(r.st):'',ago(r.t)].filter(Boolean).join('・');""")
rep33(S, "return H.filter(r=>r.id!==exId&&!inUse.has(r.id))", "return H.filter(r=>okR(r)&&r.id!==exId&&!inUse.has(r.id))")
# ---------- 自動記：不蓋掉以前的紀錄
rep33(S, "if(x.src){const s=H.find(h=>h.id===x.src);", "{const o=H.find(h=>h.id===x.id);if(o&&!o.dr){const a=nkey(o.n),b=nkey(x.n);if(a&&b&&!a.startsWith(b)&&!b.startsWith(a)||dayN(o.t)>0&&(+o.p!==p||+o.q!==q||(o.st||'')!==(x.st||'').trim()||(o.k||'none')!==x.k||(o.v||'')!==(x.v||''))){x.id=nid();if(a&&b&&!a.startsWith(b)&&!b.startsWith(a))x.pid='';save()}}}\n  if(x.src){const s=H.find(h=>h.id===x.src);")
rep33(S, "twd:r1.cost,base:r1.base,cnt:r1.cnt,t:Date.now()};", "twd:r1.cost,base:r1.base,cnt:r1.cnt,until:x.until||'',sc:S.sc||'',t:Date.now()};rec.pid=x.pid||pidFind(rec.n,r1.g,x.id)||x.id;")
rep33(S, "pkOf(o)===rec.pk&&", "pkOf(o)===rec.pk&&(o.until||'')===rec.until&&o.pid===rec.pid&&")
rep33(S, "const it={id:nid(),src:r.id,n:r.n,", "const it={id:nid(),src:r.id,pid:r.pid||'',until:r.until||'',n:r.n,")
# ---------- 填商品時：馬上說跟以前比怎麼樣
_s = S33[S]; _i = _s.index("function renderSug(i){"); _j = _s.index("function renderOsug(hs){", _i)
S33[S] = _s[:_i] + r"""function memHTML(x,i,r){const P=x.pid&&prodOf(x.pid,x.id)||prodOf(pidFind(x.n,grp(x.u),x.id)||'-',x.id);if(!P)return '';const b=P.low;let v='';
 if(r&&!r.err&&gR(b)===r.g){const c=r.cost/r.base,l=upR(b),d=(c/l-1)*100;v=d<-.5?`<div class="vd dn">🎉 比你看過的都便宜！省 ${fmt(-d,0)||1}%</div>`:d<=.5?'<div class="vd dn">👍 跟你看過的最低價一樣</div>':`<div class="vd up">比你看過的最低價貴 ${d<1?'不到 1':fmt(d,0)}%${stale(b)?'（那次是特價）':''}</div>`;
  if(d>.5&&stale(b)&&P.fresh&&P.fresh!==b){const e=(c/upR(P.fresh)-1)*100;v+=`<div>跟平常的 ${P.pr(P.fresh)} 元比：${e<-.5?`便宜 ${fmt(-e,0)||1}%`:e<=.5?'差不多':`貴 ${fmt(e,0)||1}%`}</div>`}}
 const f=P.rs[0];return `<div class="mem">${v}<div>📒 記過 ${P.rs.length} 次，最低 <b>${P.pl} ${P.pr(b)} 元</b><br>${where(b)} ${tagR(b)}</div>${!filled(x)?`<button type="button" data-fillq="${f.id}">帶入上次的 ${esc(String(f.q))} ${UM[f.u][1]}${pkOf(f)>1?' × '+pkOf(f)+' 入':''}</button>`:''}<button type="button" class="ghost" data-pd="${P.pid}">看以前的價格</button></div>`}
function renderSug(i){const box=$('items').querySelector(`[data-sb="${i}"]`);if(!box)return;const x=S.items[i];if(!x)return;const r=one(x,i),m=memHTML(x,i,r);if(m){box.innerHTML=m;return}
 const seen=new Set(),hs=findHist(x.n+' '+(x.ocr||''),x.id).filter(r=>!(x.np||[]).includes(r.pid)&&!seen.has(r.pid)&&seen.add(r.pid)).slice(0,2);
 box.innerHTML=hs.length?hs.map(h=>{const P=prodOf(h.pid,x.id);return P?`<div class="mem"><b>📒 是不是「${esc(P.n)}」？</b><div>看過最低 ${P.pl} ${P.pr(P.low)} 元・${where(P.low)}</div><button type="button" data-same="${P.pid}">是，同一個</button><button type="button" class="ghost" data-hadd="${P.low.id}">不同，但一起比</button><button type="button" class="plain" data-nos="${P.pid}">不是</button></div>`:''}).join(''):''}
const sugAll=()=>S.items.forEach((x,i)=>renderSug(i));
""" + _s[_j:]
rep33(S, "const k=e.target.dataset.k;if(k!=='n')return;const it=e.target.closest('.item');if(!it)return;const i=+it.dataset.i;clearTimeout(sT);sT=setTimeout(()=>renderSug(i),350)});", r"""const it=e.target.closest('.item');if(!it)return;const i=+it.dataset.i;if(e.target.dataset.k==='n'){S.items[i].np=[];if(S.items[i].pid&&!S.items[i].src)S.items[i].pid=''}clearTimeout(sT);sT=setTimeout(()=>renderSug(i),350)});
$('items').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;const d=t.dataset,it=t.closest('.item');if(d.dl!==undefined){setTimeout(sugAll,0);return}if(!it)return;const i=+it.dataset.i,x=S.items[i];
 if(d.fillq!==undefined){const r=H.find(h=>h.id===d.fillq);if(!r)return;x.q=String(r.q);x.pk=pkOf(r)>1?String(pkOf(r)):'';x.u=r.u;x.pid=r.pid;follow(i);draw();calc();const p=$('items').querySelector(`.item[data-i="${i}"] [data-k="p"]`);if(p&&!p.value)goField(p)}
 else if(d.same!==undefined){x.pid=d.same;const P=prodOf(d.same,x.id);if(P&&!filled(x)&&grp(P.rs[0].u)!==grp(x.u)){x.u=P.rs[0].u;follow(i);syncU()}save();renderSug(i);schedSave()}
 else if(d.nos!==undefined){x.np=[...(x.np||[]),d.nos];renderSug(i)}
 else if(d.pd!==undefined)openProd(d.pd)});""")
rep33(S, " syncU();$('additem').style.display=S.items.length>=8?'none':''}", " syncU();setTimeout(()=>sugAll(),0);$('additem').style.display=S.items.length>=8?'none':''}")
# ---------- 價格本畫面
_s = S33[S]; _i = _s.index("function drawHist(){$('hcnt')"); _j = _s.index("const _calc0=calc;", _i)
S33[S] = _s[:_i] + r"""function drawHist(){const dr=H.filter(r=>r.dr).sort((a,b)=>b.t-a.t),ps=prods(),q=$('hq').value.trim(),n=ps.length+dr.length;$('hcnt').hidden=!n;$('hcnt').textContent=n;
 $('drafts').innerHTML=dr.length?`<h3>⏳ 還沒填完（${dr.length}）</h3>`+dr.map(r=>`<button type="button" class="pc dr" data-ed="${r.id}">${r.img?`<img class="im" src="${r.img}" alt="">`:'<span class="im">📷</span>'}<span class="m"><b>${esc(r.n||'點一下補上價格')}</b><span>${[r.p?fmt(+r.p)+' '+esc(CS[r.c]||CM[r.c]&&CM[r.c][1]||'元'):'',where(r)].filter(Boolean).join('・')} ${tagR(r)}</span></span><span class="ar">›</span></button>`).join(''):'';
 const qt=toks(q),hit=P=>{const s=P.rs.map(r=>r.n+' '+(r.st||'')+' '+(r.ocr||'')).join(' ');return s.toLowerCase().includes(q.toLowerCase())||qt.size>0&&[...qt].every(w=>toks(s).has(w))},l=q?ps.filter(hit):ps;$('hqw').hidden=ps.length<4&&!q;
 $('hlist').innerHTML=(ps.length?`<h3>🏷️ 記過的商品（${ps.length}）</h3>`:'')+(l.length?l.map(P=>`<button type="button" class="pc" data-pd="${P.pid}">${P.img?`<img class="im" src="${P.img}" alt="">`:`<span class="im">${P.ic}</span>`}<span class="m"><b>${esc(P.n)}</b><span class="lo">最低 ${P.pl} ${P.pr(P.low)} 元</span><span>${where(P.low)} ${tagR(P.low)}</span></span><span class="ar">›</span></button>`).join(''):`<p class="sub">${ps.length?'找不到符合的商品。':'還沒有記過商品。在「比一比」填好名稱、價格和數量，也會自動記到這裡。'}</p>`)}
// ---------- 底部視窗
let pbLast=null;function pbOpen(t,h){if($('pbo').hidden)pbLast=document.activeElement;$('pbt').textContent=t;$('pbb').innerHTML=h;$('pbo').hidden=false;document.body.style.overflow='hidden';document.querySelector('.pbs').scrollTop=0;$('pbx').focus({preventScroll:true})}
function pbClose(){$('pbo').hidden=true;document.body.style.overflow='';QX=null;if(pbLast&&pbLast.isConnected)pbLast.focus({preventScroll:true})}
const setV=v=>{document.querySelectorAll('.vt [data-vt]').forEach(b=>{b.classList.toggle('on',b.dataset.vt===v);b.setAttribute('aria-selected',b.dataset.vt===v)});$('vcmp').hidden=v!=='cmp';$('vbook').hidden=v!=='book';if(v==='book'){recordAll();drawHist()}else sugAll()};
function openProd(pid){const P=prodOf(pid);if(!P){pbClose();return}const fr=stale(P.low)&&P.fresh&&P.fresh!==P.low;
 pbOpen(P.n,`<div class="hl">看過最低<br><b>${P.pl} ${P.pr(P.low)} 元</b><br>${where(P.low)} ${tagR(P.low)}${fr?`<br>沒特價時最低 ${P.pr(P.fresh)} 元（${where(P.fresh)}）`:''}</div>
<div class="ab" style="margin:0 0 14px"><button type="button" class="full" data-newp="${pid}">＋ 記下今天的價格</button><button type="button" class="ghost" data-cmpp="${P.low.id}">🔍 拿去比一比</button><button type="button" class="ghost" data-ren="${pid}">✏️ 改名、合併</button></div>
<b>記過 ${P.rs.length} 次</b>${P.rs.map(r=>{const d=new Date(r.t);return `<div class="rr">${r.img?`<img src="${r.img}" alt="照片" data-big="${r.id}">`:''}<div class="m"><b>${P.pr(r)} 元</b>${r===P.low?' <span class="tg ok">最低</span>':''} ${tagR(r)}<br>${d.getFullYear()}/${d.getMonth()+1}/${d.getDate()}（${ago(r.t)}）${r.st?'・'+esc(r.st):''}<br>${r.c==='TWD'?fmt(+r.p)+' 元':esc((CM[r.c]||CM.TWD)[2])+fmt(+r.p)}・${esc(String(r.q))} ${UM[r.u]?UM[r.u][1]:''}${pkOf(r)>1?' × '+pkOf(r)+' 入':''}${dealT(r)}</div><button type="button" class="plain" data-ed="${r.id}">修改</button></div>`}).join('')}`)}
function openRen(pid){const P=prodOf(pid),o=prods().filter(q=>q.pid!==pid&&gR(q.rs[0])===gR(P.rs[0]));pbOpen('改名、合併',`<label for="rnn">商品名稱</label><input id="rnn" maxlength="20" value="${esc(P.n)}"><div class="ab"><button type="button" class="full" data-rnok="${pid}">存起來</button></div>${o.length?`<label for="mgs" style="margin-top:22px">其實跟另一個是同一個商品？</label><select id="mgs">${o.map(q=>`<option value="${q.pid}">${esc(q.n)}</option>`).join('')}</select><div class="ab"><button type="button" class="full ghost" data-mgok="${pid}">合併成同一個</button></div>`:''}`)}
// ---------- 記一筆（新的、補填照片、修改都用這個）
let QX=null;
function openRec(r,o){QX=Object.assign(blank(scene()?scene().u:'g'),{until:'',nu:1},r?{...r,p:r.k==='any'?'':r.p?String(r.p):'',q:r.q?String(r.q):'',pk:pkOf(r)>1?String(pkOf(r)):'',nu:0}:{},o||{});drawRec()}
function drawRec(){const x=QX,cur=[...curList()];if(!cur.some(c=>c[0]===x.c)&&CM[x.c])cur.push(CM[x.c]);
 pbOpen(x.nu?'記一筆':x.dr?'補上價格':'修改這筆',`<div id="rph">${x.img?`<img class="bigp" src="${x.img}" alt="拍下來的照片">`:''}</div><label for="rn">商品名稱</label><input id="rn" data-r="n" maxlength="20" value="${esc(x.n)}" placeholder="例如 來一客 牛肉口味" autocomplete="off">
<label for="rp">一份的價格</label><div class="qty"><input id="rp" data-r="p" inputmode="decimal" maxlength="9" value="${x.k==='any'?'':esc(x.p)}"${x.k==='any'?' disabled placeholder="填下面的任選價"':' placeholder="例如 199"'} style="min-width:64px;flex:1"><select data-r="c" aria-label="幣別" style="width:auto;flex:0 1 auto;max-width:50%">${cur.map(c=>`<option value="${c[0]}"${x.c===c[0]?' selected':''}>${esc(CS[c[0]]||c[1])}</option>`).join('')}</select></div>
<label for="rq">一入多少？有幾入？</label><div class="qp"><input id="rq" data-r="q" data-k="q" inputmode="decimal" value="${esc(x.q)}" placeholder="例如 500"><select data-r="u" aria-label="單位">${[['m','重量'],['v','容量'],['c','個數']].map(g=>`<optgroup label="${g[1]}">${UNITS.filter(u=>u[2]===g[0]).map(u=>`<option value="${u[0]}"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}</optgroup>`).join('')}</select><i>×</i><input data-r="pk" data-k="pk" inputmode="numeric" maxlength="4" value="${esc(x.pk)}" placeholder="1" aria-label="有幾入"><i>入</i></div>
<div class="dl" id="rdl">${dealHTML(x,'q')}</div><div class="pv" id="rpv"></div>
<div class="two2"><div><label for="rs">在哪買</label><input id="rs" data-r="st" list="stlist" maxlength="20" value="${esc(x.st||'')}" placeholder="例如 全聯"></div><div><label for="ru">特價到哪天</label><input id="ru" data-r="until" type="date" value="${esc(x.until||'')}"></div></div>
<p class="sub" style="margin:10px 0 0">不用一次填完，之後再補也可以。</p><div class="ab"><button type="button" class="full" id="rok">存起來</button>${x.nu?'':'<button type="button" class="full plain" id="rdel" style="color:var(--danger)">刪除這筆</button>'}</div>`);
 recPv();if(x.ph)phGet(x.id).then(b=>{if(!b||!QX||QX.id!==x.id)return;const u=URL.createObjectURL(b),g=document.createElement('img');g.className='bigp';g.alt='拍下來的照片';g.src=u;$('rph').innerHTML='';$('rph').appendChild(g)}).catch(()=>{})}
function recPv(){const x=QX,e=$('rpv');if(!x||!e)return;const r=one(x,0);e.className='pv';if(!r||r.err){e.innerHTML='';return}const pid=x.pid&&prodOf(x.pid,x.id)?x.pid:pidFind(x.n,r.g,x.id),P=pid?prodOf(pid,x.id):null,same=P&&gR(P.rs[0])===r.g,[per,pl]=same?[P.per,P.pl]:perOf([r],r.g),c=r.cost/r.base;let h=`<b>${pl} ${fmt(c*per,2)} 元</b>`;
 if(same){const d=(c/upR(P.low)-1)*100;h+=`<br>${d<-.5?'🎉 比你看過的都便宜！':d<=.5?'👍 跟看過的最低價一樣':`比看過的最低價 ${P.pr(P.low)} 元貴 ${d<1?'不到 1':fmt(d,0)}%`}`}e.innerHTML=h}
function saveRec(){const x=QX,r=one(x,0);if(!x.n.trim()&&!x.img&&!x.p){$('rn').focus();return}const ok=r&&!r.err&&x.n.trim(),old=H.find(h=>h.id===x.id),A=anyOf(x.v);
 const rec={id:x.id,n:x.n.trim(),p:x.k==='any'?A[1]:parseFloat(x.p)||0,q:parseFloat(x.q)||0,pk:pkOf(x),u:x.u,k:x.k,v:x.v,c:x.c,f:!!x.f,st:(x.st||'').trim(),until:/^\d{4}-\d\d-\d\d$/.test(x.until)?x.until:'',img:x.img||'',ph:x.ph?1:0,ocr:x.ocr||'',sc:x.sc||guessOf(x.n)||'',t:old?old.t:Date.now()};
 if(ok){Object.assign(rec,{twd:r.cost,base:r.base,cnt:r.cnt});rec.pid=x.pid||pidFind(rec.n,r.g,x.id)||x.id}else rec.dr=1;
 H=H.filter(h=>h.id!==x.id);H.push(rec);hsave();if(ok)openProd(rec.pid);else{pbClose();$('bkmsg').textContent=''}}
""" + _s[_j:]
# ---------- 事件
_s = S33[S]; _i = _s.index(" const d=e.target.closest('[data-hdel]');"); _j = _s.index("let sT=0;$('items')", _i)
S33[S] = _s[:_i] + r"""});
$('hq').addEventListener('input',drawHist);
document.querySelector('.vt').onclick=e=>{const b=e.target.closest('[data-vt]');if(b)setV(b.dataset.vt)};
$('vbook').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.pd)openProd(b.dataset.pd);else if(b.dataset.ed)openRec(H.find(h=>h.id===b.dataset.ed))});
$('qadd').onclick=()=>openRec();$('qcam').onclick=()=>{$('qf').value='';$('qf').click()};
$('qf').addEventListener('change',async e=>{const f=e.target.files&&e.target.files[0];if(!f)return;let im;try{im=await createImageBitmap(f,{imageOrientation:'from-image'})}catch(_){try{im=await new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=URL.createObjectURL(f)})}catch(__){alert('這張照片打不開，請換一張');return}}
 const dr=m=>{const k=Math.min(1,m/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.round(im.width*k);c.height=Math.round(im.height*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);return c};
 const id=nid(),r={id,n:'',p:0,q:0,pk:1,u:scene()?scene().u:'g',k:'none',v:'',c:defCur(),f:false,st:'',until:'',img:dr(120).toDataURL('image/jpeg',.6),ph:0,ocr:'',sc:'',dr:1,t:Date.now()};
 try{const b=await new Promise(ok=>dr(1200).toBlob(ok,'image/jpeg',.75));await phPut(id,b);r.ph=1}catch(_){r.img=dr(420).toDataURL('image/jpeg',.6)}
 H.push(r);hsave();if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});openRec(r);const s=document.createElement('p');s.className='tg ok';s.style.cssText='display:block;font-size:14.5px;padding:7px 11px;margin:0 0 8px';s.textContent='✓ 已經先記下來了，趕時間可以直接關掉。';$('pbb').prepend(s)});
$('pbx').onclick=pbClose;$('pbo').addEventListener('click',e=>{if(e.target===$('pbo')){pbClose();return}const b=e.target.closest('button,[data-big]');if(!b)return;const d=b.dataset;
 if(d.dl!==undefined){const x=QX,k=d.dl,was=x.k;if(k==='more'){x.dm=1}else{x.cu=0;if(b.classList.contains('on')){x.k='none';x.v='';x.dm=0}else if(/^\d\+\d$/.test(k)){x.k='bxgy';x.v=k}else if(k==='oth'){x.k='bxgy';x.v='';x.cu=1}else{x.k=k;x.v=k==='add'?'1':''}}
  $('rdl').innerHTML=dealHTML(x,'q');if((was==='any')!==(x.k==='any')){const p=$('rp');p.disabled=x.k==='any';p.value=x.k==='any'?'':x.p;p.placeholder=x.k==='any'?'填下面的任選價':'例如 199'}const f=$('rdl').querySelector('.dli input');if(f&&!f.value)f.focus({preventScroll:true});recPv()}
 else if(b.id==='rok')saveRec();else if(b.id==='rdel'){if(!b.dataset.sure){b.dataset.sure=1;b.textContent='確定刪除？再按一次';return}const id=QX.id,pid=QX.pid;phDel(id);H=H.filter(h=>h.id!==id);hsave();if(pid&&prodOf(pid))openProd(pid);else pbClose()}
 else if(d.ed)openRec(H.find(h=>h.id===d.ed));else if(d.newp){const f=prodOf(d.newp).rs[0];openRec(null,{pid:d.newp,n:f.n,q:String(f.q),u:f.u,pk:pkOf(f)>1?String(pkOf(f)):'',c:f.c,sc:f.sc||''});goField($('rp'))}
 else if(d.cmpp){pbClose();setV('cmp');addFromHist(d.cmpp)}else if(d.ren)openRen(d.ren);
 else if(d.rnok){const n=$('rnn').value.trim();if(!n)return;H.forEach(r=>{if(r.pid===d.rnok)r.n=n});hsave();openProd(d.rnok)}else if(d.mgok){const to=$('mgs').value;H.forEach(r=>{if(r.pid===d.mgok)r.pid=to});S.items.forEach(x=>{if(x.pid===d.mgok)x.pid=to});save();hsave();openProd(to)}
 else if(d.big){const r=H.find(h=>h.id===d.big);if(r)openRec(r)}});
$('pbo').addEventListener('input',e=>{const x=QX,d=e.target.dataset;if(!x)return;if(d.r)x[d.r]=e.target.value;else if(d.dv!==undefined){const q=p=>$('rdl').querySelector(`[data-dv="${p}"]`).value.trim();x.v=x.k==='bxgy'?q('b')+'+'+q('g'):x.k==='any'?q('n')+'/'+q('m'):e.target.value.trim()}else return;
 if(d.r==='n'&&x.nu&&!x.q&&!x.pid){const s=SC.find(s=>s.id===guessOf(x.n)),l=prodOf(pidFind(x.n,'m')||pidFind(x.n,'v')||pidFind(x.n,'c')||'-');const u=l?l.rs[0].u:s&&s.u;if(u&&u!==x.u){x.u=u;$('pbb').querySelector('[data-r=u]').value=u}}
 if(d.r==='c'){if(x.c!=='TWD')loadFx();$('rdl').innerHTML=dealHTML(x,'q')}recPv()});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('pbo').hidden)pbClose()});
let hc=false;$('hclr').onclick=function(){if(!H.length)return;if(!hc){hc=true;this.textContent='再按一次確認全部清除';setTimeout(()=>{hc=false;this.textContent='全部清除'},3000);return}hc=false;this.textContent='全部清除';H.forEach(r=>r.ph&&phDel(r.id));H=[];hsave()};
$('bkout').onclick=()=>{if(!H.length){$('bkmsg').textContent='還沒有紀錄可以備份。';return}const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({tool:'twtools-price',v:1,H,lrn:S.lrn||{}})],{type:'application/json'}));a.download='比價紀錄備份-'+today()+'.json';document.body.appendChild(a);a.click();a.remove();$('bkmsg').textContent='備份檔已下載。照片只備份小圖，大照片不會放進去。'};
$('bkin').onclick=()=>{$('bkfile').value='';$('bkfile').click()};
$('bkfile').addEventListener('change',async e=>{const f=e.target.files&&e.target.files[0];if(!f)return;try{const j=JSON.parse(await f.text());if(j.tool!=='twtools-price'||!Array.isArray(j.H))throw 0;const has=new Set(H.map(r=>r.id)),s=(v,n)=>typeof v==='string'?v.slice(0,n):'',num=v=>+v>=0?+v:0;
  const add=j.H.slice(0,500).filter(r=>r&&/^[a-z0-9]{4,24}$/i.test(r.id)&&!has.has(r.id)&&+r.t>0).map(r=>({id:r.id,pid:/^[a-z0-9]{4,24}$/i.test(r.pid)?r.pid:r.id,n:s(r.n,20),p:num(r.p),q:num(r.q),pk:pkOf(r),u:UM[r.u]?r.u:'pc',k:['second','bxgy','add','any','off'].includes(r.k)?r.k:'none',v:s(r.v,20),c:CM[r.c]?r.c:'TWD',f:!!r.f,st:s(r.st,20),until:/^\d{4}-\d\d-\d\d$/.test(r.until)?r.until:'',img:/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(r.img)?r.img:'',ph:0,ocr:s(r.ocr,160),sc:SC.some(z=>z.id===r.sc)?r.sc:'',twd:num(r.twd),base:num(r.base),cnt:num(r.cnt)||1,dr:r.dr?1:0,t:+r.t}));
  H.push(...add);hsave();$('bkmsg').textContent=`還原好了，加回 ${add.length} 筆${j.H.length-add.length?`（${j.H.length-add.length} 筆本來就有）`:''}。`}catch(_){$('bkmsg').textContent='這個檔案讀不出來，請選之前下載的備份檔。'}});
""" + _s[_j:]
# 只打前幾個字也找得到
rep33(S, "function findHist(text,exId){const q=toks(text);if(q.size<1)return [];", "function findHist(text,exId){const q=toks(text),t0=nkey(text);if(q.size<1)return [];const sub=r=>{const n=nkey(r.n);return t0.length>1&&n.length>1&&(n.includes(t0)||t0.includes(n))};")
rep33(S, "return {r,s:hit/Math.min(q.size,Math.max(rt.size,1))}}", "return {r,s:sub(r)?1.5:hit/Math.min(q.size,Math.max(rt.size,1))}}")
CSS += ".pc .m span.tg{display:inline-block;font-size:12.5px;color:#4b555b}.pc .m span.tg.ex{color:#9b2c2c}.pc .m span.tg.ok{color:#1f6b32}\n"
rep33(S, "(rs.find(r=>r.sc)||{}).sc)||{}).e||'🛒'", "((rs.find(r=>r.sc)||{}).sc||guessOf(rs[0].n)))||{}).e||'🛒'")
CSS += ".sugbox[data-sb]{background:none;border:0;padding:0;margin-top:0}.sugbox[data-sb] .mem b{display:inline;margin:0}\n"
