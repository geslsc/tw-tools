# v107：想買清單也能並排比；飯店在清單裡看每人每晚；分享時記過的價格可以一起放進去
def rep107(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
_s = S56["script"]; _i = _s.index("function wRank(l,i){"); _j = _s.index("const wLow=", _i); _j = _s.index("\n", _j)
_a = _s[_i:_j].replace("upR(", "vR(")
_a = _a.replace("return {per,pl,one:!m.length?per===1:m.every(one1)&&per===1,", "const hs=m.length&&m.every(r=>r.hn),nb=m.length&&m.every(noQ);return {per,pl:hs?'每人每晚':pl,one:hs?false:nb?true:!m.length?per===1:m.every(one1)&&per===1,")
_a = _a.replace("<span>${esc(r.n)}${r.u==='nq'", "<span>${r.hn?`${nkey(r.n)===nkey(i.n)?'':esc(r.n)+'・'}${stT2(r)}，全部約 ${m0(effC(r))} 元`:esc(r.n)}${r.u==='nq'")
assert "每人每晚" in _a and "stT2(r)" in _a
S56["script"] = _s[:_i] + _a + _s[_j:]
_s = S56["script"]; _i = _s.index("function openWi(id,iid,rec){"); _j = _s.index("從清單拿掉", _i)
S56["script"] = _s[:_i] + _s[_i:_j].replace("upR(", "vR(").replace("esc(prT(r))", "(r.hn?stT2(r)+'，全部約 '+m0(effC(r))+' 元':esc(prT(r)))") + _s[_j:]
rep107("${R.pl} ${R.f(upR(r))} 元）", "${R.pl} ${R.f(vR(r))} 元）")
rep107("const wMsg=l=>`🛒 ${l.n}\\n要買的都記在這裡，看到便宜的也一起記：\\n${wUrl(l)}`;", "const wMsg=l=>wtS(l)?`🏨 ${l.n}\\n想住的都放在這裡，點開就能放在一起比，也可以加你找到的：\\n${wUrl(l)}`:`🛒 ${l.n}\\n要買的都記在這裡，看到便宜的也一起記：\\n${wUrl(l)}`;")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v107_ui.js"), encoding="utf-8").read()
CSS += """
.wtc{display:flex;align-items:center;gap:12px;width:100%;text-align:left;margin:16px 0 4px;padding:13px 14px;border-radius:16px;background:#e6f5ee;border:2px solid #0f7a5a;color:#17352a}.wtc i{font-style:normal;font-size:28px}.wtc span{flex:1;min-width:0}.wtc b{display:block;font-size:17.5px;color:#0b5f45}.wtc small{display:block;font-size:14.5px;line-height:1.5;color:#33443c;font-weight:400}.wtc em{font-style:normal;font-size:24px;color:#0f7a5a}
.wmx{display:flex;gap:11px;align-items:flex-start;background:#f1f7f4;border-radius:13px;padding:12px 13px;margin:12px 0}.wmx input{width:24px;height:24px;flex:none;margin:1px 0 0}.wmx b{display:block;font-size:16px;color:#22332c}.wmx small{display:block;font-size:14.5px;line-height:1.5}
"""
_p107 = post36
def post36():
    _p107()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read()
    a = "<li><b>同一間要截好幾張也可以</b>"; assert s.count(a) == 1
    s = s.replace(a, "<li><b>想跟另一半一起挑</b>：把想住的都放進一張想買清單，上面就會出現「放一起比」。再按「找人一起用」傳給對方，看到的是同一張比較表，兩個人都能加。</li>\n" + a)
    open(p, "w", encoding="utf-8").write(s)
