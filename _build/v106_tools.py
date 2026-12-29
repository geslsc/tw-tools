# v106：只有一張清單也能刪；飯店選好網站後也能貼訂房網址；關於本站補齊資料什麼時候會傳出去
def rep106(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep106("(WL.length>1||l.sid?`<div class=\"ab\">", "(WL.length>1||l.sid||l.it.length||l.id!=='w0'?`<div class=\"ab\">")
rep106("if(x.st&&!x.sm&&!x.so)return `${hd('')}<div class=\"dlc\">${b(x.st)}<button type=\"button\" class=\"mo\" data-stm=\"1\">換一家</button></div>${lk}${net}</div>`;",
 "const sk=i==='q'&&!net&&isSt(x)?(x.url?`<div class=\"lk\"><a href=\"${esc(x.url)}\" target=\"_blank\" rel=\"noopener noreferrer\">🔗 打開訂房網頁</a><button type=\"button\" class=\"plain\" data-urlx=\"1\">移除網址</button></div>`:x.lk?'':'<button type=\"button\" class=\"plain lkbt\" data-lk=\"1\">🔗 貼上訂房網址，下次直接打開</button>'):'';if(x.st&&!x.sm&&!x.so)return `${hd('')}<div class=\"dlc\">${b(x.st)}<button type=\"button\" class=\"mo\" data-stm=\"1\">換一家</button></div>${lk}${net}${sk}</div>`;")
_p106 = post36
def post36():
    _p106()
    p = os.path.join(OUT, "about.html"); s = open(p, encoding="utf-8").read()
    a = "例外有兩個：你開啟旅遊分帳的「多人共編」時，那本帳會存到雲端；你送出意見回饋時，內容會寄給站長。詳細說明請看<a href=\"privacy.html\">隱私權政策</a>。</p>"
    assert s.count(a) == 1
    s = s.replace(a, "只有下面四種情況，資料才會傳出去：</p>\n<ul><li><b>旅遊分帳按「開啟多人共編」</b>：那本帳會存到雲端，朋友才看得到。</li><li><b>想買清單按「找人一起用」</b>：那張清單會存到雲端。</li><li><b>用「我的同步」，或把比價備份傳給自己</b>：紀錄會先上鎖再存到雲端，我們打不開。</li><li><b>送出意見回饋</b>：內容會寄給站長。</li></ul>\n<p>這些都由你自己決定要不要做。詳細說明請看<a href=\"privacy.html\">隱私權政策</a>。</p>")
    open(p, "w", encoding="utf-8").write(s)
S56["script"] = S56["script"].rstrip("\n") + r"""
// 訂房網站的網址，認得出是哪一家
HOST.unshift([/(^|\.)booking\.com$/,'Booking.com'],[/(^|\.)agoda\.com$/,'Agoda'],[/(^|\.)airbnb\./,'Airbnb'],[/(^|\.)trip\.com$/,'Trip.com'],[/(^|\.)hotels\.com$/,'Hotels.com'],[/(^|\.)jalan\.net$/,'Jalan'],[/travel\.rakuten\./,'樂天旅遊']);
"""
rep106("🔗 打開商品頁</a></p>", "🔗 ${r.hn?'打開訂房網頁':'打開商品頁'}</a></p>")
rep106("if(x.st&&netOf(x)){", "if(x.st&&netOf(x)&&!(i==='q'&&isSt(x))){")
