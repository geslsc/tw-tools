# v53：首頁和每個工具的分享縮圖（og:image）＋分享文字；說明裡的按鈕名稱跟著更新
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "share_txt.py"), encoding="utf-8").read())
import re as _r53, html as _h53
rep50("article", "再按「複製共編連結」貼到 LINE 群組", "再按「用 LINE 傳這本帳」傳到群組")
# 手機才用 LINE App 的分享；有觸控螢幕的 Windows 電腦不算
rep50("script", "/Android|iPhone|iPad|iPod/.test(navigator.userAgent)||navigator.maxTouchPoints>1?", "/Android|iPhone|iPad|iPod/.test(navigator.userAgent)||/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1?")
OGT = {"home": "生活常要算的，這裡幫你算", "price": "大包裝，真的比較便宜？", "leave": "2027 春節請 2 天，休 11 天", "redenv": "紅包要包多少？", "annual": "特休還有幾天，你算過嗎？", "overtime": "加班費，公司有算對嗎？", "severance": "被資遣了，可以拿多少？", "electric": "冷氣開一整晚，電費多少？", "mortgage": "房貸 1,000 萬，每月要還多少？", "install": "0 利率分期，真的沒多付？", "savings": "一年存 10 萬，每月要存多少？", "gas": "一起開車出去玩，油錢怎麼分？"}
CSS += ".hshare{margin:30px 0 8px;padding:20px 16px;border-radius:16px;background:var(--accent-soft);text-align:center}.hshare b{display:block;font-size:18px}.hshare .share{justify-content:center;margin-top:12px}.hshare .share .copy{background:#fff}\n"
_LN = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3C6.5 3 2 6.6 2 11c0 3.9 3.5 7.2 8.3 7.9.3.1.8.2.9.5.1.3.1.7 0 .9l-.1.9c0 .3-.2 1 .9.5 1.1-.5 5.8-3.4 7.9-5.8C21.4 14.3 22 12.7 22 11c0-4.4-4.5-8-10-8z"/></svg>'
_p52b = post36
def post36():
    _p52b()
    U = "https://geslsc.github.io/tw-tools/"
    for slug, v in PWA47.items():
        k = v[0]
        if k == "split": continue
        fp = os.path.join(OUT, slug + ".html"); s = open(fp, encoding="utf-8").read()
        u = U if slug == "index" else U + slug + ".html"; _, a, b = TXT[k]
        s, n = _r53.subn(r'<meta property="og:title" content="[^"]*"><meta property="og:description" content="[^"]*">', f'<meta property="og:title" content="{OGT[k]}"><meta property="og:description" content="{b}點開就能用，不用下載。"><meta property="og:image" content="{U}og-{k}.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{u}"><meta name="twitter:card" content="summary_large_image">', s); assert n == 1, slug
        t = urllib.parse.quote(f"{a}\n{b}\n點開就能用，不用下載。\n{u}", safe="")
        # 手機：LINE 帶文字；電腦：維持原本的 LINE 網頁分享
        go = f"""onclick="if(/Android|iPhone|iPad|iPod/.test(navigator.userAgent)||/Mac/.test(navigator.platform)&amp;&amp;navigator.maxTouchPoints>1)this.href='https://line.me/R/share?text={t}'" """
        if slug == "index":
            i = s.rindex("</section>") + len("</section>")
            cp = f"""onclick="var t=this;function d(){{t.textContent='已複製連結 ✓';setTimeout(function(){{t.textContent='複製連結'}},2000)}}if(navigator.clipboard)navigator.clipboard.writeText('{u}').then(d,function(){{prompt('複製這個連結：','{u}')}});else prompt('複製這個連結：','{u}')" """
            s = s[:i] + f'<div class="hshare"><b>覺得好用？傳給家人朋友</b><div class="share"><a class="line" {go}href="https://social-plugins.line.me/lineit/share?url={urllib.parse.quote(u, safe="")}" target="_blank" rel="noopener">{_LN}用 LINE 分享</a><button type="button" class="copy" {cp}>複製連結</button></div></div>' + s[i:]
        else:
            assert s.count('<a class="line" href=') == 1, slug
            s = s.replace('<a class="line" href=', f'<a class="line" {go}href=')
        open(fp, "w", encoding="utf-8").write(s)
