# v43：「是同一個」會帶入當時的資料；補字不再多記一筆；群組、分享同一家只用最新的價格
S43 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep43(k, a, b, n=1):
    assert S43[k].count(a) == n, (S43[k].count(a), a[:80])
    S43[k] = S43[k].replace(a, b)
CSS += """.rk .pv0{display:block;color:#7a868d}.usd{color:#1f6b32;font-size:14.5px;margin:7px 0 2px;font-weight:600}.mem .use{background:#1f6b32;color:#fff}
"""
# 補字、改短都算同一個商品（不只前面一樣）
rep43("script", "!a.startsWith(b)&&!b.startsWith(a)", "!a.includes(b)&&!b.includes(a)", 2)
# 以前多記的那種（同一天、數字全一樣、名稱只差幾個字、沒寫在哪看到）收掉
rep43("script", "const prods=()=>", r"""const strayOf=l=>new Set(l.filter(a=>okR(a)&&!a.fr&&!a.gp&&!a.st&&!a.sp&&!a.url&&!a.img&&nkey(a.n).length>1&&!S.items.some(x=>x.id===a.id||x.src===a.id)&&l.some(b=>b!==a&&okR(b)&&!b.fr&&nkey(b.n)!==nkey(a.n)&&nkey(b.n).includes(nkey(a.n))&&dayN(a.t)===dayN(b.t)&&+a.p===+b.p&&+a.q===+b.q&&a.u===b.u&&pkOf(a)===pkOf(b)&&(a.k||'none')===(b.k||'none')&&(a.v||'')===(b.v||'')&&a.c===b.c)).map(a=>a.id));
const prods=()=>""")
rep43("script", "draw();calc();if(usedCur().length||TZC)loadFx();\nfromHash();", "{const z=strayOf(H);if(z.size){H=H.filter(r=>!z.has(r.id));hsave()}}\ndraw();calc();if(usedCur().length||TZC)loadFx();\nfromHash();")
# ---------- 帶入當時的資料
rep43("script", "function putHTML(P,i){", r"""const lastOf=P=>P.rs.find(r=>!stale(r))||P.rs[0],useT=r=>`${esc(prT(r))}${one1(r)?'':'・'+gdT(r)}${stT(r)?'・'+esc(stT(r)):''}`;
function useRec(i,pid){const x=S.items[i],P=prodOf(pid,x.id);if(!P)return;const r=lastOf(P);if(x.p){x.pid=pid;if(P.n.length>x.n.length)x.n=P.n;if(!String(x.q||'').trim()){x.q=String(r.q);x.pk=pkOf(r)>1?String(pkOf(r)):'';x.u=r.u}follow(i);draw();calc();return}
 addFromHist(r.id,undefined,i);S.items[i].us=1;save();msg('');renderSug(i)}
function putHTML(P,i){""")
rep43("script", "function addFromHist(id,from){", "function addFromHist(id,from,at){")
rep43("script", ":putAt(from);\n const it=", ":putAt(from);if(at!==undefined)i=at;\n const it=")
rep43("script", " if(x.src){set(box,'');return}", " if(x.src){const s=x.us&&H.find(h=>h.id===x.src);set(box,s?`<div class=\"usd\">✓ 已帶入 ${ago(s.t)}記的價格，價格有變就直接改</div>`:'');return}\n const useB=P=>x.p?'':`<button type=\"button\" class=\"use\" data-use=\"${P.pid}\">帶入上次的 ${useT(lastOf(P))}</button>`;")
rep43("script", "${tagR(P.low)}</div>${k}${b}<button type=\"button\" class=\"ghost\" data-pd=", "${tagR(P.low)}</div>${k}${useB(P)}${x.p?b:b.replace('class=\"put\"','class=\"ghost\"')}<button type=\"button\" class=\"ghost\" data-pd=")
rep43("script", "${tagR(P.low)}</div>${k}${b}${filled(x)&&", "${tagR(P.low)}</div>${k}${x.p?b:useB(P).replace('帶入上次的','是同一個，帶入')+b.replace('class=\"put\"','class=\"ghost\"')}${!x.p?'':filled(x)&&")
rep43("script", " if(d.put!==undefined){", " if(d.use!==undefined){useRec(i,d.use);return}\n if(d.put!==undefined){")
rep43("script", "else if(d.same!==undefined){x.pid=d.same;", "else if(d.same!==undefined){if(!String(x.q||'').trim()){useRec(i,d.same);return}x.pid=d.same;")
# ---------- 群組：一家只放一個，用最新的；沒寫在哪看到的舊價格，有更新的就不排
a = S43["script"].index("it.forEach(P=>{const st={};"); z = S43["script"].index("l.forEach(x=>(by[gR(x.r)]", a)
S43["script"] = S43["script"][:a] + r"""it.forEach(P=>{const st={};P.rs.forEach(r=>{const s=nkey(stT(r));(st[s]=st[s]||[]).push(r)});const nm=Object.keys(st).filter(s=>s);Object.entries(st).forEach(([s,rs])=>{if(!s&&nm.length&&rs[0]!==P.rs[0])return;const r=rs.find(r=>!stale(r))||rs[0],o=P.rs.find(q=>q!==r&&q.t<r.t&&(nkey(stT(q))===s||!stT(q))&&gR(q)===gR(r)&&Math.abs(upR(q)/upR(r)-1)>.004);l.push({P,r,o})})});""" + S43["script"][z:]
rep43("script", "${o===2?'':each(r)}</div>", "${o===2?'':each(r)}${x.o?`<span class=\"pv0\">之前 ${esc(prT(x.o))}（${ago(x.o.t)}），${upR(r)>upR(x.o)?'現在變貴':'現在變便宜'}</span>`:''}</div>")
# 清潔、保養用品先判斷：「綠茶洗面乳」「牛奶沐浴乳」不是飲料
_a = S43["script"].index(" ['🧺','洗衣精',"); _z = S43["script"].index("\n", _a); _b = S43["script"][_a:_z]
assert _b.endswith(",") and "葉黃素" in _b
S43["script"] = S43["script"][:_a] + S43["script"][_z + 1:]
rep43("script", "const KD=[", "const KD=[" + _b.strip() + "\n ")
