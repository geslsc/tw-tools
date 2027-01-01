# v119：意見回饋打開後畫面變寬（隱藏的單選鈕被撐成 100%）；每個工具頁尾統一推薦卡片，顏色跟著工具
CSS += ".fbk label{position:relative}.fb .fbk input{left:0;top:0;width:1px;height:1px;min-height:0;padding:0;margin:0}\n"
CSS += ".rectool{background:var(--rb,#fdf1df)}.rectool button{background:var(--rc,#d9743c)}.rectool button:hover{background:var(--rc,#c26230);filter:brightness(.92)}.rectool small{color:#55504c}\n"
# 工具：(標題, 按鈕, 小字, 傳出去的話, 按鈕色, 底色)
REC = {
 "leave-2027": ("想約誰一起放長假？", "🏖️ 快推薦給他用", "不會傳你排的假", "過年、連假要請哪幾天，這個幫你排好 🏖️\n少請幾天，多休幾天，連請假訊息都寫好了。", "#c4410c", "#fff0e6"),
 "red-envelope": ("誰每年都在問紅包包多少？", "🧧 快推薦給他用", "不會傳你的清單", "紅包要包多少，看這個就知道 🧧\n選包給誰就有建議金額，還會算總共要準備多少。", "#c0262d", "#fdecec"),
 "split": ("身邊有愛揪出去玩的朋友嗎？", None, None, None, "#c92f63", "#fdebf1"),
 "unit-price": ("身邊有愛撿便宜的朋友嗎？", None, None, None, "#a85800", "#fff3df"),
 "overtime": ("同事的加班費，有領對嗎？", "⏱️ 快推薦給他用", "不會傳你的薪水", "加班費有沒有少領，算一下就知道 ⏱️\n填月薪和加班時數，馬上看到該領多少。", "#1c64d6", "#e7f0fd"),
 "annual-leave": ("同事知道自己還剩幾天特休嗎？", "📆 快推薦給他用", "不會傳你填的資料", "你的特休還剩幾天？📆\n填到職日就知道，沒休完能換多少錢也會算。", "#0b7285", "#e3f6f8"),
 "severance": ("有朋友也遇到這件事嗎？", "🤝 快推薦給他用", "不會傳你填的資料", "這個先給你參考 🤝\n資遣費、失業給付可以領多少，接下來要辦什麼，裡面都有列。", "#7048e8", "#efeafd"),
 "electricity": ("家裡誰最愛開冷氣？", "💡 快推薦給他用", "不會傳你家的用電", "冷氣開一個月要多少錢？💡\n這個可以算，電費單怎麼來的也看得懂。", "#8a6400", "#fff8db"),
 "mortgage": ("有朋友正在看房子嗎？", "🏠 快推薦給他用", "不會傳你填的數字", "看房子先算一下 🏠\n每個月要繳多少、利息總共多少，填一下就知道。", "#0f7a5a", "#e3f2ea"),
 "installment": ("朋友說「0 利率很划算」？", "💳 快推薦給他用", "不會傳你填的數字", "分期先別急著刷 💳\n手續費算進去，真正的利率是多少，這個看得出來。", "#5f3dc4", "#eeebfb"),
 "savings": ("想找誰一起存錢？", "🐷 快推薦給他用", "不會傳你填的金額", "一起來存錢 🐷\n填目標金額，就知道每個月要存多少、多久存得到。", "#2b7a3e", "#e6f5e9"),
 "gas": ("下次出門，誰負責開車？", "⛽ 快推薦給他用", "不會傳你填的數字", "這趟油錢怎麼分？⛽\n填里程或加油金額，每個人出多少馬上算好。", "#1864ab", "#e6f1fb"),
}
_p119 = post36
def post36():
    _p119(); import re as _r, json as _j
    for k, (ti, bt, sm, tx, c, bg) in REC.items():
        fp = os.path.join(OUT, k + ".html"); s = open(fp, encoding="utf-8").read()
        if bt:
            n0 = s.count('<div class="share">'); assert n0 == 1, (k, n0)
            s, n = _r.subn(r'<div class="hshare"><b>.*?</small></div>\n', '', s, flags=_r.S)
            if not n: s, n = _r.subn(r'<div class="share"><a class="line".*?</button></div>', '', s, flags=_r.S)
            assert n == 1, k
            a = '<h2>其他好用工具</h2>'; assert s.count(a) == 1, k
            t = _j.dumps(tx + "\n點開就能用，不用下載。\n" + SITE_URL.rstrip("/") + f"/{k}.html", ensure_ascii=False)
            js = "document.getElementById('recb').onclick=function(){var t=%s,b=this,m=/Android|iPhone|iPad|iPod/.test(navigator.userAgent)||/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1;if(navigator.share&&m){navigator.share({text:t}).catch(function(){});return}if(b.dataset.o)return;b.dataset.o=b.textContent;var d=function(){b.textContent='已複製，去 LINE 貼上 ✓';setTimeout(function(){b.textContent=b.dataset.o;b.dataset.o=''},2500)},e=function(){b.dataset.o='';prompt('複製以下內容：',t)};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(d,e);else e()};" % t
            s = s.replace(a, f'<div class="rectool"><b>{ti}</b><button type="button" id="recb">{bt}</button><small>只會傳這個工具，{sm}</small></div>\n<script>{js}</script>\n' + a)
        assert s.count('<div class="rectool"') == 1, k
        if k == 'split': assert s.count('🧳 推薦給他用') == 1; s = s.replace('🧳 推薦給他用', '🧳 快推薦給他用')
        s = s.replace('<div class="rectool"', f'<div class="rectool" style="--rc:{c};--rb:{bg}"')
        open(fp, "w", encoding="utf-8").write(s)
# 工具頁的「NEW」提示條：首頁看過也照樣出現一次；沒有帳本可判斷的工具，第一次來也看得到；最新一則超過 30 天就不再提示
_p119b = post36
def post36():
    _p119b(); import datetime as _d
    now = _d.date.today() + _d.timedelta(2); last = {}
    for d, s, t, x in NEWS: last.setdefault(s, d)
    for s, d in last.items():
        if s == "home": continue
        m, k = map(int, d.split("/")); y = now.year - (_d.date(now.year, m, k) > now)
        end = (_d.date(y, m, k) + _d.timedelta(30)).isoformat()
        p = os.path.join(OUT, s + ".html"); h = open(p, encoding="utf-8").read()
        a = f"seen=o===V||g('twtools:news')==='{NEWS_ID}';"; assert h.count(a) == 1, s
        h = h.replace(a, f"seen=o===V||new Date()>new Date('{end}T23:59:59');")
        a = "if(!seen&&!old){if(D)w(K,V);seen=true}"; assert h.count(a) == 1, s
        h = h.replace(a, "if(!seen&&!old&&D){w(K,V);seen=true}"); open(p, "w", encoding="utf-8").write(h)
