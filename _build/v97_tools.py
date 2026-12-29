# v97：放一起比會帶入同類、貼配對碼的按鈕統一名稱、說明改成點開才看
def rep97(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep97("const openTbl=nvW(", "var openTbl=nvW(")
rep97("const nxCmp=(P,k,n)=>!k?'':n?nxB(`data-kd=\"${esc(k)}\"`,", "const nxCmp=(P,k,n)=>!k?'':n?nxB(BIGK.has(k)?`data-tbl=\"${P.pid}\"`:`data-kd=\"${esc(k)}\"`,")
rep97("nxB('data-nxa=\"1\"','⚖️',`再記一個${esc(k)}，就能放一起比`,'價格、保固、贈品會排在一起看')", "prods().length>1?nxB(`data-tbl=\"${P.pid}\"`,'⚖️','跟其他記過的放一起比','挑幾個，價格、保固、贈品排在一起看'):nxB('data-nxa=\"1\"','⚖️',`再記一個${esc(k)}，就能放一起比`,'價格、保固、贈品會排在一起看')")
# 只打車款也認得
rep97("|volvo|福斯|audi|奧迪)", "|volvo|福斯|audi|奧迪|rav-?4|altis|corolla|yaris|camry|(^|[^a-z])[ch]r-?v|cx-?\\d|mx-?5|kicks|sentra|x-?trail|civic|tucson|elantra|(^|[^a-z])model[3syx]$|納智捷|luxgen|鈴木swift)")
rep97("|重機|偉士牌|vespa/", "|重機|偉士牌|vespa|勁戰|drg|mmbcu|nmax|smax|xmax|kymco|光陽|三陽迪爵|pgo/")
rep97("手機(?!殼|架)|iphone|平板|ipad/", "手機(?!殼|架)|iphone(?!.{0,6}(殼|貼))|平板|ipad|pixel ?\\d|galaxy|三星 ?[sa]\\d\\d|(^|[^a-z])s2\\d ?ultra|redmi|紅米|小米 ?\\d|oppo|vivo|realme|xperia|zenfone/")
# 表格：小東西大小不一樣，就用單位價標「最低」
rep97("['標價',o=>pdT(o.r)+", "['拿到',o=>uM?gtQ(o.r)||'1 份':''],['標價',o=>pdT(o.r)+")
rep97("function cTbl(L,sm){const lo=", "function cTbl(L,sm){const uM=L.some(o=>(o.r.cnt||1)*pkOf(o.r)*(+o.r.q||1)!==1),uS=uM&&L.every(o=>gR(o.r)===gR(L[0].r)),uP=uS?perR(L[0].r):0,uL=uS?Math.min(...L.map(o=>vR(o.r))):0;const lo=")
rep97("${n&&effC(o.r)<=lo*1.0005?'<i class=\"ctb\">最低</i>':n?`<small>多 ${m0(effC(o.r)-lo)}</small>`:''}`,1],", "${!n||uM?'':effC(o.r)<=lo*1.0005?'<i class=\"ctb\">最低</i>':`<small>多 ${m0(effC(o.r)-lo)}</small>`}`,1],[uP?uP[1]:'',o=>uP?`<b>${fmt(vR(o.r)*uP[0],2)} 元</b>${n&&vR(o.r)<=uL*1.0005?'<i class=\"ctb\">最划算</i>':''}`:'',1],")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v97_ui.js"), encoding="utf-8").read()
CSS += """
.tbw{margin:0 0 12px}.tbw>b{display:block;margin:0 0 8px;font-size:16px}.tbw>b small{font-weight:400;font-size:14px;color:#4a5852;margin-left:7px}.tbw .me{opacity:1;cursor:default}.pbs .ln[data-tbl] small{display:block;font-weight:400;font-size:14px;line-height:1.35}.pbs .ln[data-tbl]{height:auto;padding:9px 12px}
.syp3{margin:14px 0 6px!important;font-weight:700;font-size:15.5px}
.qah{margin:26px 0 4px!important;font-size:21px}.qas{margin:0 0 14px;color:#4a5852;font-size:15px}.qag{margin:18px 0 8px;font-size:15px;font-weight:700;color:#4a5852}
article .qa{background:#fff;border:1px solid var(--line);border-radius:14px;margin:0 0 8px;padding:0}.qa>summary{display:flex;align-items:center;gap:11px;min-height:60px;padding:9px 14px;cursor:pointer;list-style:none}.qa>summary::-webkit-details-marker{display:none}.qa>summary>i{font-style:normal;font-size:23px;flex:none;width:30px;text-align:center}.qa>summary>span{flex:1;min-width:0}article .qa>summary h2{margin:0;padding:0;border:0;font-size:16.5px;line-height:1.4;display:block;background:none}article .qa>summary h2::before,article .qa>summary h2::after{content:none!important}.qa>summary small{display:block;font-size:14px;color:#4a5852;line-height:1.4}.qa>summary::after{content:'›';font-size:21px;color:#7b8a83;transition:transform .2s;flex:none}.qa[open]>summary::after{transform:rotate(90deg)}.qa[open]{border-color:#bcd9ca}.qa[open]>summary{border-bottom:1px solid #e3ece7}.qa>div{padding:6px 15px 13px}.qa>summary:focus-visible{outline:3px solid #0f7a5a;outline-offset:-3px;border-radius:14px}
"""
QA97 = [("平常買東西，你可以這樣用", [
    ("看到先記下來，下次特價就知道是不是真的便宜", "📒", "特價是真是假，一看就知道", "看到先記下來，下次就能比"),
    ("比價格：先選要比什麼", "🔍", "全聯、家樂福、日本，一次比完", "同一種東西，看哪一家最便宜"),
    ("想買清單：想到先記，在店裡就知道便不便宜", "🛒", "列想買清單，家人朋友一起用", "傳個連結，大家都能加"),
    ("存完以後，東西在哪裡？", "🕒", "存完的東西，在這裡找", "最上面的「剛剛記的」")]),
  ("除了這些，還可以這樣用", [
    ("懶得打字，可以試試拍照", "📷", "拍標價就能記，不用打字", "網購的截圖也可以"),
    ("買汽車、家電、精品，不只看價格", "🚗", "買車、買手機，放在一起慢慢比", "贈品、保固、安裝費都看得到"),
    ("國外買比較便宜嗎？外幣自動換算", "✈️", "出國購物，直接換成台幣來比", "日本含稅、退稅也會算"),
    ("同類排行：同一類的東西，哪個牌子最划算", "🏆", "同一類的東西，自動排出最划算", "例如記過的每一種鮮奶"),
    ("把結果傳給朋友", "📤", "把比好的價格傳給朋友", "只會傳你選的那幾樣"),
    ("記價格的小技巧", "💡", "還有這些小技巧", "買 1 送 1、特價到期、按錯復原")]),
  ("讓紀錄一直都在", [
    ("網頁和手機桌面圖示，紀錄怎麼變一樣？", "🔄", "手機、電腦，看到的紀錄都一樣", "同步一次，3 個步驟"),
    ("怎麼讓紀錄不要不見？", "💾", "換手機前，先做這件事", "不然紀錄可能會不見")]),
  ("購物小知識", [
    ("台灣常見促銷，換算成「真正打幾折」", "🏷️", "第二件 6 折，其實是平均 8 折", "常見促銷換算表"),
    ("常用換算", "⚖️", "1 台斤是幾公克？", "常用單位換算表"),
    ("生活中什麼都能比", "🧺", "買菜、保養品、尿布，都能這樣比", "看看哪些東西適合"),
    ("常見問題", "❓", "大容量一定比較便宜嗎？", "還有保健食品怎麼比")])]
_p97 = post36
def post36():
    _p97()
    def ed(f, R):
        p = os.path.join(OUT, f); s = open(p, encoding="utf-8").read()
        for a, b in R:
            assert a in s, (f, a[:70]); s = s.replace(a, b)
        open(p, "w", encoding="utf-8").write(s)
    NM = "📋 貼上另一邊的配對碼"
    js = [("full('paste','我已經有配對碼，直接貼上','ghost')", f"full('paste','{NM}','ghost')"),
          ("full('paste','我有配對碼，貼上','ghost')", f"full('paste','{NM}','ghost')"),
          ("${full('paste','這裡少了東西？貼上另一邊的配對碼','ghost')}", "<p class=\"syp3\">兩邊的紀錄不一樣？</p>${full('paste','" + NM + "','ghost')}"),
          ("另一邊看不到這裡的紀錄？<button type=\"button\" class=\"plain\" data-sy=\"paste\">改用另一邊的配對碼</button>", "兩邊的紀錄不一樣？<button type=\"button\" class=\"plain\" data-sy=\"paste\">" + NM + "</button>"),
          ("${full('again','📋 複製配對碼','ghost')}${full('more','更多','plain')}</div>`:s?", "${full('again','📋 複製配對碼','ghost')}</div><p class=\"syp3\">兩邊的紀錄不一樣？</p><div class=\"syb\">${full('paste','" + NM + "','ghost')}${full('more','更多','plain')}</div>`:s?"),
          ("再按「我已經有配對碼，直接貼上」", "再按「貼上另一邊的配對碼」"),
          ("<p>先在另一邊按「開始同步」，複製配對碼，再回來這裡。</p>", "<p>先到有紀錄的那一邊，按最上面的「同步」→「複製配對碼」，再回來這裡貼上。</p>"),
          ("到另一邊按「我有配對碼，貼上」", "到另一邊按最上面的「同步」→「貼上另一邊的配對碼」"),
          ("第一次用，按「開始同步」。已經在別的地方複製了配對碼，就按「貼上」。", "第一次用，按「開始同步」。已經在另一邊複製好了，就按「貼上另一邊的配對碼」。")]
    for f in ("unit-price.html", "split.html", "sync.html"): ed(f, js)
    ed("unit-price.html", [("按最上面的「🔄 同步」→「我已經有配對碼，直接貼上」，再按「合在一起」。", "按最上面的「🔄 同步」→「貼上另一邊的配對碼」，再按「合在一起」。"),
        ("🔄 我有配對碼，找回以前的紀錄", "🔄 貼上另一邊的配對碼"), ("<h2>怎麼讓紀錄不要不見？</h2>", "<h2>怎麼讓紀錄不要不見？</h2>"),
        ("<li><b>放在一起比</b>：同一類的東西記了兩個以上，價格、保固、贈品、備註會並排給你看。</li>", "<li><b>放在一起比</b>：打開一個商品，按「放一起比」，同一類的會自動帶進來，價格、保固、贈品、備註並排給你看。不想比的點一下拿掉，沒帶到的按「挑其他記過的」。</li>")])
    p = os.path.join(OUT, "split.html"); s = open(p, encoding="utf-8").read()
    s, n = re.subn(r"往下滑到「我的同步」，按「開始同步」複製配對碼，.{0,60}?以後兩邊都會自動一樣，", "在有帳本的那一邊，按最上面的「🔄 同步」→「複製配對碼」；再到另一邊按最上面的「🔄 同步」→「貼上另一邊的配對碼」，最後按「合在一起」。做完這步，以後兩邊都會自動一樣，", s); assert n >= 1; open(p, "w", encoding="utf-8").write(s)
    ed("sync.html", [("<li><b>在有紀錄的那一邊</b>，按「開始同步」，再按「複製配對碼」。</li>", "<li><b>打開有紀錄的那一邊</b>（比價或旅遊分帳），按最上面的「🔄 同步」，再按「複製配對碼」。</li>"),
        ("到「我的同步」按「更多」→「停止同步」。", "按最上面的「✓ 已同步」→「更多」→「停止同步」。"),
        ("<h3>多久會更新一次？</h3>", "<h3>怎麼知道有沒有同步好？</h3><p>看工具最上面的按鈕：寫「✓ 已同步」就是好了；寫「🔄 同步」代表這裡還沒開始。想馬上更新，點「✓ 已同步」→「現在同步一次」。</p>\n<h3>兩邊都寫「已同步」，紀錄卻不一樣？</h3><p>代表兩邊各自開了一組配對碼。在其中一邊按「複製配對碼」，到另一邊點「✓ 已同步」→「貼上另一邊的配對碼」，再按「合在一起」就好，兩邊的紀錄都會留著。</p>\n<h3>多久會更新一次？</h3>")])
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read()
    i = s.index("<article"); i = s.index(">", i) + 1; j = s.index("</article>"); art = s[i:j]; P = re.split(r"(?=<h2>)", art); sec = {}
    for x in P:
        m = re.match(r"<h2>(.*?)</h2>(.*)", x, re.S)
        if m: sec[m.group(1)] = m.group(2).strip()
        else: assert not x.strip(), x[:80]
    out = '<h2 class="qah">比價筆記，可以幫你做這些事</h2><p class="qas">點一個，看看怎麼做。</p>'
    for g, L in QA97:
        out += f'<p class="qag">{g}</p>'
        for t, ic, q, h in L: out += f'<details class="qa" name="qa"><summary><i>{ic}</i><span><h2>{q}</h2><small>{h}</small></span></summary><div>{sec.pop(t)}</div></details>\n'
    assert not sec, sec.keys()
    open(p, "w", encoding="utf-8").write(s[:i] + "\n" + out + s[j:])

