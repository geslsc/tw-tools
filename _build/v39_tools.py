# v39：分享文字附商品頁連結；比完可以把「這次比較」傳給朋友；推薦網站的按鈕寫清楚
S39 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep39(k, a, b, n=1):
    assert S39[k].count(a) == n, (S39[k].count(a), a[:80])
    S39[k] = S39[k].replace(a, b)
CSS += """.shc{width:100%;min-height:54px;font-size:17px;margin:12px 0 0}.rec{margin:20px 0 0;font-size:14.5px;color:var(--muted)}.rec+.share{margin-top:7px}.rec+.share a,.rec+.share button{font-size:14px;background:#f1f4f3;color:var(--ink);padding:8px 13px}.rec+.share .line svg{color:#06c755}
.cw{border-radius:13px;background:#1f6b32;color:#fff;padding:11px 14px;font-weight:700;font-size:17px;margin:4px 0 10px}
"""
rep39("body", '至少填兩個商品的價格和數量。</span></div>', '至少填兩個商品的價格和數量。</span></div>\n<button type="button" class="shc" id="shc" hidden>📤 把這次比較傳給朋友</button>')
rep39("script", "function unitAsk(its){", r"""function cleanU(u){try{const x=new URL(u);[...x.searchParams.keys()].forEach(k=>{if(/^(utm_|fbclid|gclid|_gl|igsh|sp_atk|xptdk|uls_trackid)/i.test(k))x.searchParams.delete(k)});return x.href}catch(_){return ''}}
function unitAsk(its){""")
# 分享文字：有貼商品網址就直接附上
rep39("script", "return unT((a?`${esc(l[0].n)}\\n${lineT(l[0])}`", "const lk=r=>urlOf(r.url)?'\\n🛒 '+esc(cleanU(r.url)):'';return unT((a?`${esc(l[0].n)}\\n${lineT(l[0])}${lk(l[0])}`")
rep39("script", "${i+1}. ${esc(r.n)}\\n${lineT(r)}`)", "${i+1}. ${esc(r.n)}\\n${lineT(r)}${lk(r)}`)")
rep39("script", "const k=SHT.indexOf('https://geslsc');", "const k=SHT.lastIndexOf('https://geslsc'),hu=l.filter(r=>urlOf(r.url)).length;")
rep39("script", "看不到你其他的紀錄。</p>", "看不到你其他的紀錄。${hu?'你貼的商品網址也會附上，朋友可以直接點。':''}</p>")
rep39("script", "r.url=", "r.url=") if S39["script"].count("r.url=") == 1 else None
# 比較結果
rep39("script", "function calc1(){save();drawPv();const its=[];msg('');", "let CMP=null;function calc1(){CMP=null;save();drawPv();const its=[];msg('');")
rep39("script", "function calc(){MK={};calc1();mark()}", "function calc(){MK={};calc1();mark();$('shc').hidden=!CMP}")
rep39("script", " let h=tie?`<div class=\"wn\">", " CMP={pl,l:its.map(x=>({i:x.i,up:x.up,top:top.includes(x),d:pc(x),old:old(x)})),tie};\n let h=tie?`<div class=\"wn\">")
rep39("script", "async function gotT(t){", r"""const cmpRec=c=>{const x=S.items[c.i],r1=one(x,c.i),s=x.src&&H.find(h=>h.id===x.src),A=anyOf(x.v);return {id:s?s.id:x.id,pid:'',n:x.n.trim()||'商品 '+L[c.i],p:x.k==='any'?A[1]:parseFloat(x.p),q:qv(x),pk:pkOf(x),u:x.u,k:x.k,v:x.v,c:x.c,f:!!x.f,st:(x.st||'').trim(),sp:(x.sp||'').trim(),sh:shOf(x)?String(shOf(x)):'',url:cleanU(urlOf(x.url)),until:x.until||'',sc:S.sc||'',twd:r1.cost,base:r1.base,cnt:r1.cnt,dr:0,fr:0,t:s?s.t:Date.now()}};
async function shareCmp(){if(!CMP)return;const C=CMP,l=C.l.map(cmpRec),p=await pack(l,'c'),b=C.l.filter(c=>c.top),nm=(r,c)=>esc(r.n)+(stT(r)?`（${esc(stT(r))}）`:''),buy=r=>[one1(r)&&r.k==='none'?'':gdT(r),r.k==='any'?'':prT(r),dealT(r).replace(/^・/,'')+(r.k==='any'?'共 '+prT(r):''),shOf(r)?'運費 '+fmt(shOf(r))+' 元':''].filter(Boolean).join('，');
 SHT=unT(`我比了這 ${l.length} 個，${C.tie?`${b.length} 個一樣便宜`:'單價最低的是'}：\n`+C.l.map((c,i)=>{const r=l[i];return `\n${c.top?'🏆':i+1+'.'} ${nm(r,c)}\n${esc(C.pl)} ${fmt(c.up,2)} 元${c.top?'':'，'+c.d}\n${buy(r)}${c.old?'（特價可能已結束）':''}${r.url?'\n🛒 '+esc(r.url):''}`}).join('\n'))+`\n\n👉 點開看比較結果，也能加上你看到的價格：\n${p.url}`;
 const k=SHT.lastIndexOf('https://geslsc');pbOpen('把這次比較傳給朋友',`<p class="sub" style="margin:0 0 8px">朋友會收到這段文字，只有這次比的 ${l.length} 個。</p><div class="shp">${esc(SHT.slice(0,k))}<u>${esc(SHT.slice(k,k+46))}…</u></div><div class="ab" style="margin-top:14px"><button type="button" class="full" data-sgo="1">📤 傳給朋友</button><button type="button" class="full ghost" data-scp="1">📋 複製文字</button></div><p class="msg gmsg" role="status"></p>`)}
$('shc').onclick=shareCmp;
// 朋友打開比較結果
function openCmp(l){const L1=frL(l);if(L1.length<2){openFr(l);return}window._fr=L1;const same=new Set(L1.map(gR)).size===1,s=[...L1].sort((a,b)=>upR(a)-upR(b)),lo=upR(s[0]),busy=S.items.filter(x=>x.n||x.p||filled(x)).length,tie=same&&s.filter(r=>upR(r)<=lo*1.0005).length>1;
 pbOpen('朋友比給你看',(same&&!tie?`<div class="cw">🏆 單價最低：${esc(s[0].n)}${stT(s[0])?`（${esc(stT(s[0]))}）`:''}</div>`:'')+s.map((r,i)=>`<div class="fr"><b class="n">${same&&upR(r)<=lo*1.0005?'🏆 ':''}${esc(r.n)}</b><div>${esc(stT(r))}${stT(r)?'・':''}${one1(r)?'':gdT(r)+' '}${esc(prT(r))}${dealT(r)}${shOf(r)?'・運費 '+fmt(shOf(r)):''}</div><div class="pu">${puT(r)}${same&&upR(r)>lo*1.0005?`<span style="color:#a84300">・${(d=>d<1?'貴不到 1':'貴 '+fmt(d,0))((upR(r)/lo-1)*100)}%</span>`:''}</div><div>${ago(r.t)}看到 ${tagR0(r)}</div>${r.url?`<a href="${esc(r.url)}" target="_blank" rel="noopener noreferrer">🔗 打開商品頁</a>`:''}</div>`).join('')+`<div class="ab"><button type="button" class="full" data-cop="1">🔍 打開來，加上我看到的價格</button></div><p class="sub" style="margin:9px 0 0">${busy?`你現在填的 ${busy} 個會換成這些，有寫名稱和價格的都已經記在價格本裡。`:''}這些會存到你的價格本，標上「朋友分享的」。</p>`)}
function cmpGo(){const l=window._fr||[];recordAll();const own=l.filter(r=>H.some(h=>h.id===r.id&&!h.fr));frSave(l.filter(r=>!own.includes(r)));const u=l[0].u;S.items=[blank(u),blank(u)];S.sc=l[0].sc||guessOf(l[0].n)||null;S.ug=1;S.daily='';l.forEach(r=>{if(H.some(h=>h.id===r.id))addFromHist(r.id)});if(S.items.length<8)S.items.push(blank(u));pbClose();setV('cmp');draw();calc();msg('');$('out').scrollIntoView({block:'center'})}
$('pbb').addEventListener('click',e=>{if(e.target.closest('[data-cop]'))cmpGo()});
async function gotT(t){""")
rep39("script", "if(/[#&]s=[01]/.test(t))openFr(l);else askIn(l)}", "if(/[#&]c=[01]/.test(t))openCmp(l);else if(/[#&]s=[01]/.test(t))openFr(l);else askIn(l)}")
S39["script"] = S39["script"].replace("[#&][bs]=", "[#&][bsc]=")
rep39("script", "const sh=/[#&]s=/.test(location.hash),", "const ck=/[#&]c=/.test(location.hash),sh=ck||/[#&]s=/.test(location.hash),")
rep39("script", "if(l&&sh)openFr(l);", "if(l&&ck)openCmp(l);else if(l&&sh)openFr(l);")
_p38 = post36
def post36():
    _p38()
    p = os.path.join(OUT, "unit-price.html"); h = open(p, encoding="utf-8").read()
    for a, b in (('<div class="share">', '<p class="rec">覺得好用嗎？把這個網站推薦給朋友：</p><div class="share">'), ('</svg>用 LINE 分享給朋友</a>', '</svg>用 LINE 推薦</a>'), ('<span>複製連結</span>', '<span>複製網站連結</span>'), ("t.textContent='複製連結'", "t.textContent='複製網站連結'")):
        assert h.count(a) == 1, (h.count(a), a); h = h.replace(a, b)
    open(p, "w", encoding="utf-8").write(h)
# 第一次畫面改到所有程式都載入後才畫（以前太早畫，帶入舊紀錄後重新整理會中斷）
rep39("script", "\ndraw();calc();if(usedCur().length||TZC)loadFx();", "\n")
S39["script"] = S39["script"].replace("fromHash();addEventListener('hashchange',fromHash);", "draw();calc();if(usedCur().length||TZC)loadFx();\nfromHash();addEventListener('hashchange',fromHash);")
assert S39["script"].count("draw();calc();if(usedCur().length||TZC)loadFx();\nfromHash();") == 1
