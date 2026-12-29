import re
# v108：比住宿先問哪一趟；挑其他記過的不混進別種東西；三種分享都改成短網址
def rep108(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep108("function stGo(){const L=prods()", "function stGo0(){const L=prods()")
rep108("ot=prods().filter(q=>q.pid!==pid&&!T.K.includes(q)&&!T.A.includes(q)).length", "ot=prods().filter(q=>q.pid!==pid&&!T.K.includes(q)&&!T.A.includes(q)&&tbOk(T.k,q)).length")
rep108("ps=prods().filter(q=>q.pid!==pid&&!T.K.includes(q));pbOpen('挑幾個一起比'", "ps=prods().filter(q=>q.pid!==pid&&!T.K.includes(q)&&(T.A.includes(q)||tbOk(T.k,q)));pbOpen('挑幾個一起比'")
rep108("const openTbk=nvW(", "// 住宿只跟住宿比；其他東西也不會冒出住宿\nfunction tbOk(k,q){return k!=='住宿'&&kdOf(q)!=='住宿'}\nconst openTbk=nvW(")
rep108("esc(SHT.slice(k,k+46))}…</u>", "shUrl(SHT,k)}</u>", 3)
# 打開短網址
rep108("const m=String(t||'').slice(0,400000).match(/[#&][bsct]=([0-3])([A-Za-z0-9_-]{4,})/)", "const gg=String(t||'').match(/[#&]g([sct])=([\\w-]{16})(?![\\w-])/);if(gg)try{t='#'+gg[1]+'='+await SY.shortGet(gg[2])}catch(e){KE=e.c==='net'?'net':'x';return null}const m=String(t||'').slice(0,400000).match(/[#&][bsct]=([0-3])([A-Za-z0-9_-]{4,})/)")
rep108("if(/[#&]c=[01]/.test(t))openCmp(l);else if(/[#&][st]=[01]/.test(t)){if(/[#&]t=/.test(t))l._t=1;", "if(/[#&]g?c=/.test(t))openCmp(l);else if(/[#&]g?[st]=/.test(t)){if(/[#&]g?t=/.test(t))l._t=1;")
rep108("const kh=/[#&]k=[\\w-]{16}/.test(location.hash);if(!kh&&!/[#&][bsct]=[0-3]/.test(location.hash))return;if(kh)pbOpen('正在找回紀錄…','<p>請等一下。</p>');const ck=/[#&]c=/.test(location.hash),tt=/[#&]t=/.test(location.hash),sh=ck||tt||/[#&]s=/.test(location.hash),",
 "const kh=/[#&]k=[\\w-]{16}/.test(location.hash),gh=/[#&]g[sct]=[\\w-]{16}/.test(location.hash);if(!kh&&!gh&&!/[#&][bsct]=[0-3]/.test(location.hash))return;if(kh||gh)pbOpen(gh?'正在打開朋友的分享…':'正在找回紀錄…','<p>請等一下。</p>');const ck=/[#&]g?c=/.test(location.hash),tt=/[#&]g?t=/.test(location.hash),sh=ck||tt||/[#&]g?s=/.test(location.hash),")
rep108("else if(sh)pbOpen('朋友的分享','<p>這個連結不完整", "else if(sh&&KE==='net')pbOpen('現在連不上網路','<p>等有網路時，再點一次朋友傳的連結就好。</p>');else if(sh)pbOpen('朋友的分享','<p>這個連結不完整")
rep108("/[#&][bsct]=[0-3]/.test(e.target.value))gotT", "/[#&](?:[bsct]=[0-3]|g[sct]=[\\w-]{16})/.test(e.target.value))gotT")
rep108("/[#&][bsct]=[0-3]/.test(location.hash))return;if(kh||gh)", "/[#&][bsct]=[0-3]/.test(location.hash))return;if(kh||gh)")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v108_ui.js"), encoding="utf-8").read()
CSS += """
.pbs label.wmx{display:flex}.shp u{word-break:break-all}
.bdg h3{display:flex;justify-content:space-between;align-items:center;margin:16px 0 6px}.bdg h3 button{min-height:44px;padding:0 10px;font-size:15px;width:auto}
.bdf{position:sticky;bottom:0;padding:12px 0 4px;background:var(--card);margin-top:12px}#bdo:not(:disabled){background:var(--danger);color:#fff}#bdo:disabled{opacity:.55}#bdb{margin-top:8px}
"""
_p108 = post36
def post36():
    _p108()
    b = open(os.path.join(OUT, "b.html"), encoding="utf-8").read()
    s = b.replace("📒 我的比價備份", "🛒 幫你比好價格了").replace("我的比價備份", "朋友比好的價格").replace("點開，記過的價格和群組就會回來。", "點開看比較結果，也能加上你看到的價格。").replace("tw-tools/b\"", "tw-tools/s\"")
    assert "備份" not in s; open(os.path.join(OUT, "s.html"), "w", encoding="utf-8").write(s)
    def ed(f, rs):
        p = os.path.join(OUT, f); t = open(p, encoding="utf-8").read()
        for a, c in rs: assert t.count(a) == 1, (f, t.count(a), a[:60]); t = t.replace(a, c)
        open(p, "w", encoding="utf-8").write(t)
    ed("privacy.html", [("<h2>我的同步、比價的短網址備份</h2>", "<h2>我的同步、比價的短網址備份和分享</h2>"),
        ("或在比價筆記按「傳給自己（LINE）」之後。沒有按就不會放到雲端。", "或在比價筆記按「傳給自己（LINE）」、「分享給朋友」、「把這張表傳給朋友」、「把這次比較傳給朋友」之後。沒有按就不會放到雲端。"),
        ("都看得到同一份紀錄。</li>", "都看得到同一份紀錄；分享給朋友時，讓網址變短、比較好傳。</li>"),
        ("以及 Firebase 自動產生的匿名代號。</li>\n<li><b>誰看得到：</b>資料會先", "以及 Firebase 自動產生的匿名代號。分享給朋友時，只有你選的那幾樣，不含備註和你現在的月租。</li>\n<li><b>誰看得到：</b>資料會先"),
        ("鑰匙只在配對碼或備份連結裡", "鑰匙只在配對碼、備份連結或分享連結裡"), ("請不要傳給別人。</li>\n<li><b>存在哪裡、存多久：</b>存在 Google Firebase 雲端，伺服器可能在台灣以外的地方。「我的同步」", "配對碼和備份連結請不要傳給別人。</li>\n<li><b>存在哪裡、存多久：</b>存在 Google Firebase 雲端，伺服器可能在台灣以外的地方。「我的同步」"),
        ("短網址備份會保留到", "短網址備份和分享會保留到"), ("或傳比價備份給自己</b>", "傳比價備份給自己，或分享比價給朋友</b>")])
    ed("unit-price.html", [("<li><b>從哪裡開始</b>：按「比價格」→「出去玩，比住宿」。</li>", "<li><b>從哪裡開始</b>：按「比價格」→「出去玩，比住宿」，選要接著比哪一趟，或按「比新的一趟」。每一趟分開放，大阪的不會跟京都的混在一起。</li>"),
        ("<li><b>按錯了可以復原</b>", "<li><b>一次刪掉好幾樣</b>：在「記過的商品」最下面，或打開想買清單，按「一次刪除好幾樣」，勾起來一起刪。</li>\n<li><b>按錯了可以復原</b>")])
    pf = re.search(r"PF=\[[^\]]*\]", open(os.path.join(OUT, "unit-price.html"), encoding="utf-8").read()).group(0)
    ed("index.html", [(re.search(r"PF=\[[^\]]*\]", open(os.path.join(OUT, "index.html"), encoding="utf-8").read()).group(0), pf)])
    ed("about.html", [("用「我的同步」，或把比價備份傳給自己</b>", "用「我的同步」、把比價備份傳給自己，或分享比價給朋友</b>")])
rep108("return k==='-'?'':k||kdG(P.n)}", "return k==='-'?'':k||(P.rs&&P.rs.some(r=>r.hn)?'住宿':kdG(P.n))}")
rep108("<span class=\"e\">${wIc(i.n)}</span>", "<span class=\"e\">${wIcI(l,i)}</span>")
rep108("pbOpen(`${wIc(i.n)} ${i.n}`,", "pbOpen(`${wIcI(l,i)} ${i.n}`,")
rep108("openRec(null,{li:l.id,wi:i?i.id:'',w:wMe(l),n:i?i.n:'',...(o||{})})", "openRec(null,{li:l.id,wi:i?i.id:'',w:wMe(l),n:i?i.n:'',...(i&&itK(l,i)==='住宿'||!i&&wtS(l)?{ks:'住宿'}:{}),...(o||{})})")
rep108("sg=l.sid?[]:[...new Set(prods().map(P=>P.n))]", "sg=l.sid?[]:[...new Set((wtS(l)?stLo():prods()).map(P=>P.n))]")
