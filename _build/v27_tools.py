# -*- coding: utf-8 -*-
# v27：外幣對照改用四捨五入前的金額換算（以前先把台幣取整數再換回外幣，會差 1 元左右）
S27 = {t["slug"]: t for t in TOOLS}["split"]
def rep27(a, b, n=1):
    assert S27["script"].count(a) == n, (S27["script"].count(a), a[:80])
    S27["script"] = S27["script"].replace(a, b)
rep27("cr[b][0],Math.round(x)]);", "cr[b][0],Math.round(x),x]);")
rep27("${fmt(t[2])} 元${ap(t[2])}</span>", "${fmt(t[2])} 元${ap(t[3])}</span>")
rep27('data-amt="${t[2]}">✓ 已轉帳', 'data-amt="${t[2]}" data-raw="${t[3]}">✓ 已轉帳')
rep27("${fmt(x[2])} 元${ap(x[2])}`", "${fmt(x[2])} 元${ap(x[3])}`")
# 用外幣還：記下精確的台幣值，外幣就會是整數 ¥7,000
rep27("const rc=refOf(T()),v=+t.dataset.amt,row=", "const rc=refOf(T()),v=+t.dataset.amt,raw=+t.dataset.raw||v,row=")
rep27('data-payc="${rc.c}" data-k="${t.dataset.pay}" data-amt="${v}">${CX[rc.c].n} ${mon(v/rc.x,rc.c)}', 'data-payc="${rc.c}" data-k="${t.dataset.pay}" data-amt="${raw}">${CX[rc.c].n} ${mon(raw/rc.x,rc.c)}')
