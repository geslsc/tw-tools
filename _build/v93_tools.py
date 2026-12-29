# v93：比價筆記的問答下面也放推薦卡片（跟旅遊分帳一樣）
_p93 = post36
def post36():
    _p93()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read(); a = "</article>\n"; assert s.count(a) == 1
    js = """var t='看到特價，先用這個比一下 🛒\\n記下看過的價格，下次一比就知道是不是真的便宜。\\n點開就能用，不用下載。\\n__U__',b=this,m=/Android|iPhone|iPad|iPod/.test(navigator.userAgent)||/Mac/.test(navigator.platform)&&navigator.maxTouchPoints>1;if(navigator.share&&m)navigator.share({text:t}).catch(function(){});else{var o=b.textContent,d=function(){b.textContent='已複製，去 LINE 貼上 ✓';setTimeout(function(){b.textContent=o},2500)};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(d,function(){prompt('複製以下內容：',t)});else prompt('複製以下內容：',t)}""".replace("__U__", SITE_URL.rstrip("/") + "/unit-price.html").replace("&", "&amp;")
    s = s.replace(a, a + f'<div class="rectool" id="recp"><b>身邊有愛撿便宜的朋友嗎？</b><button type="button" onclick="{js}">🛒 快推薦給他用</button><small>只會傳這個工具，不會傳你記的價格</small></div>\n')
    open(p, "w", encoding="utf-8").write(s)
