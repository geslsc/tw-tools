# v104：名稱認得更多；範例多了「比住宿」「比冷氣」
def rep104(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
_k = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v104_kd.js"), encoding="utf-8").read()
rep104("// 一類一類收起來，點開才看得到", _k + "// 一類一類收起來，點開才看得到")
rep104("return k?(KD.find(d=>d[2].test(k))||[])[1]||'':''}", "return k?kdR(k,nk(n).trim()):''}")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v104_ui.js"), encoding="utf-8").read()
CSS += """
.dmr{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0 4px;font-size:15px}.dmr button,.qdm{min-height:44px;margin:0;padding:0 14px;border-radius:99px;background:#fff;border:1.5px dashed #c9a24a;color:#5c4300;font-size:15px;font-weight:700}.dmc .gpb+.gpb{margin-top:8px}
"""
_p104 = post36
def post36():
    _p104()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read()
    for a, b in [("<li><b>從哪裡開始</b>：按「比價格」→「出去玩，比住宿」。</li>", "<li><b>從哪裡開始</b>：按「比價格」→「出去玩，比住宿」。</li><li><b>先看長怎樣</b>：<button type=\"button\" class=\"qdm\" data-dm=\"st\">🧪 看日本住宿的範例</button></li>"),
                 ("<li><b>名稱一打完，問題就換好</b>", "<li><b>先看長怎樣</b>：<button type=\"button\" class=\"qdm\" data-dm=\"ac\">🧪 看買冷氣的範例</button></li>\n<li><b>名稱一打完，問題就換好</b>")]:
        assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
