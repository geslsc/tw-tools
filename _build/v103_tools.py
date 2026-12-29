# v103：重量、容量本來就可以不填，提醒不要再說「還差有多重」；飯店、手機、車子也不寫「還沒填容量」
def rep103(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep103("function recErr(x,r){", "// 提醒只說真的一定要填的：名稱、價錢。重量、容量不填也能存\nfunction recNoM(x){const q=recQw(x);return recNo(x).filter(t=>t!==q).map(t=>t==='商品名稱'&&isSt(x)?'飯店名稱':t)}\nfunction noQ(r){return !!r&&r.u==='nq'&&!!(r.hn||BIGK.has(shK(r)))}\nfunction recEr2(x,r){const y=nqOk(x)?one({...x,u:'nq',q:'1'},0):r;return recErr(x,y||r)}\nfunction recErr(x,r){")
rep103("const a=recNo(x),e=recErr(x,r);{const y=nqOk(x)", "const a=recNoM(x),e=recEr2(x,r);{const y=nqOk(x)")
rep103("${needT(x)}<span class=\"gtw nqt\">想跟不同大小的比？再填${recQw(x)}就好。</span>", "${needT(x)}${isSt(x)||BIGK.has(kX(x))?'':`<span class=\"gtw nqt\">想跟不同大小的比？再填${recQw(x)}就好。</span>`}")
rep103("${a.join('、')}${a.length<2&&a[0]===recQw(x)?'？看包裝':''}</span>`:e", "${a.join('、')}</span>`:e")
rep103("function recKeep(x,r){const a=recNo(x),e=a.length?a.join('、'):recErr(x,r).", "function recKeep(x,r){const a=recNoM(x),e=a.length?a.join('、'):recEr2(x,r).")
rep103("if(!x.n.trim())h+='<span class=\"gtm\">👉 還差一格：商品名稱</span>'", "if(!x.n.trim())h+=`<span class=\"gtm\">👉 還差一格：${isSt(x)?'飯店名稱':'商品名稱'}</span>`")
rep103("${r.u==='nq'?`<button type=\"button\" class=\"nqb\"", "${r.u==='nq'&&!noQ(r)?`<button type=\"button\" class=\"nqb\"")
rep103("${r.u==='nq'?'・還沒填容量':", "${r.u==='nq'?noQ(r)?'':'・還沒填容量':")
_n = S56["script"].count("one1(r)?'':"); assert _n >= 6, _n
S56["script"] = S56["script"].replace("one1(r)?'':", "one1(r)||noQ(r)?'':")
rep103("const nqH=l=>l.every(r=>r.u==='nq')?", "const nqH=l=>l.every(noQ)?'':l.every(r=>r.u==='nq')?")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v103_ui.js"), encoding="utf-8").read()
CSS += """
.swb{background:#fff6df;border:1.5px solid #f0d79a;border-radius:14px;padding:12px 14px;margin:10px 0 12px}.swb b{display:block;font-size:16.5px}.swb span{display:block;font-size:15px;line-height:1.5;margin:3px 0 10px}.swb button{width:100%;min-height:48px;border-radius:12px;font-size:16px;font-weight:700;background:#0f7a5a;color:#fff}.item.swp .pq>div:nth-child(2),.item.swp .mdb,.item.swp .dl{display:none!important}
"""
