# v99：每一類有自己的問題（手機綁約、車子里程、冷氣坪數…），沒猜到也能自己選種類
def rep99(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
_d99 = os.path.dirname(os.path.abspath(__file__)); _rd99 = lambda f: open(os.path.join(_d99, f), encoding="utf-8").read()
rep99("function effC(r){", _rd99("v99_cfg.js") + "function effC(r){")
rep99("-(+r.xb||0)-(+r.xq||0))}", "-(+r.xb||0)-(+r.xq||0)+(+r.xm||0))}")
rep99(".test(String(x.xw||'')))o.xw=String(x.xw);return o}", ".test(String(x.xw||'')))o.xw=String(x.xw);{const d=pqG(x);if(Object.keys(d).length)o.xd=JSON.stringify(d);const m=pqM(x);if(m)o.xm=m;if(+x.xn>0&&d.fee)o.xn=Math.min(1e5,+x.xn)}return o}")
rep99("'hb','hc','hw'].map(k=>x[k]||'')", "'hb','hc','hw','xd','xn','ks'].map(k=>x[k]||'')")
rep99("'xw','hn','hp','hpn','hb','hc','hw']", "'xw','hn','hp','hpn','hb','hc','hw','xd','xm']"); rep99("'nt','hn','hp','hpn','hb','hc','hw'],BD=", "'nt','hn','hp','hpn','hb','hc','hw','xd','xm','xn'],BD=")
rep99("'fr','gp','nt'].forEach(k=>delete o[k])", "'fr','gp','nt','xn'].forEach(k=>delete o[k])"); rep99("...(o.nt?{nt:o.nt}:{})", "...(o.nt?{nt:o.nt}:{}),...(o.xn?{xn:o.xn}:{})")
# 店家跟著種類
rep99("function stK(x){if(x.ks==='住宿')return 'zstay';", "['手機、平板','機車','家具'].forEach((k,i)=>ZC[k]=['zphone','zmoto','zfurn'][i]);function stK(x){if(x.ks)return ZC[x.ks]||'';")
rep99("/^z(car|lux|app|stay)$/", "/^z(car|lux|app|stay|phone|moto|furn)$/")
rep99("const SGT={", "const SGT={zphone:['中華電信','台灣大哥大','遠傳電信','Apple','傑昇通信','地標網通','燦坤','全國電子','momo','PChome','蝦皮'],zmoto:['車行','Gogoro 門市','光陽','三陽','山葉','中古車行','8891'],zfurn:['IKEA','宜得利','特力屋','家具行','momo','蝦皮'],")
rep99("|dormy|^apa", "|dormy|^apa") 
rep99("x.k!=='none'||x.kd)return;b.className='smp gdx'", "x.k!=='none')return;b.className='smp gdx'")
rep99("function rkdUp(){", "var rkdUp=function(){")
rep99("+r.xq?` －${m0(+r.xq)}`:''}`:''].filter(Boolean).join('・')}", "+r.xq?` －${m0(+r.xq)}`:''}`:'',+r.xm?`月租${r.xm>0?'多付 ＋':'少付 －'}${m0(Math.abs(r.xm))}`:''].filter(Boolean).join('・')}\nfunction pqN(r){const o=pqG(r);return o.mo&&o.fee&&pqOn(o,'fee')&&!+r.xm?`綁約 ${o.mo} 個月，月租共 ${m0(o.mo*o.fee)} 元，沒有算進去`:''}")
rep99("if(!x||!e||!hasX(x))return;", "if(!x||!e||!(hasX(x)||pqG(x).fee))return;")
rep99("return t||r.xw?`<div class=\"xsum\">", "const nq=pqN(r);return t||r.xw||nq?`<div class=\"xsum\">"); rep99("・🛡️ 保固 ${xwT(r.xw)}`:''}</small></div>`:''}", "・🛡️ 保固 ${xwT(r.xw)}`:''}</small>${nq?`<small>⚠️ ${nq}。填「現在每個月付多少」就會算</small>`:''}</div>`:''}")
# 列表、詳細、表格
rep99("${r.xw?`<small>🛡️ 保固 ${xwT(r.xw)}</small>`:''}", "${pqT(r,4)?`<small>${esc(pqT(r,4))}</small>`:''}${r.xw?`<small>🛡️ 保固 ${xwT(r.xw)}</small>`:''}")
rep99("${row('保固',r.xw?xwT(r.xw):'')}", "${(o=>Object.keys(PQF).filter(k=>o[k]&&pqOn(o,k)).map(k=>row(PQF[k].l||'怎麼買',esc(pqV(k,o[k])))).join(''))(pqG(r))}${+r.xm?row(r.xm>0?'月租多付':'月租少付',`${m0(Math.abs(r.xm))} 元`):''}${row('保固',r.xw?xwT(r.xw):'')}")
rep99("['優惠',o=>o.r.k&&", "...Object.keys(PQF).map(k=>[PQF[k].l||'怎麼買',o=>{const d=pqG(o.r);return d[k]&&pqOn(d,k)?esc(pqV(k,d[k])):''}]),['優惠',o=>o.r.k&&")
rep99("['算完大約',o=>", "['月租多付',o=>+o.r.xm?`${o.r.xm>0?'＋':'－'}${m0(Math.abs(o.r.xm))}`:pqN(o.r)?'<small>還沒算</small>':''],['算完大約',o=>")
rep99(":!hasX(r)&&!r.nt)?", ":!hasX(r)&&!r.nt&&!r.xd)?")
rep99("'補上早餐、取消、離車站':'補上店家、保固、贈品、備註'", "'補上早餐、取消、離車站':pqK(k)?PQK[pqK(k)].h:'補上店家、保固、贈品、備註'")
rep99("hb:f.hb||'',hw:f.hw||''}:{})}}", "hb:f.hb||'',hw:f.hw||''}:{}),...(f.xd?{xd:JSON.stringify((({buy,mo,fee,...o})=>o)(pqG(f)))}:{})}}")
S56["script"] = S56["script"].rstrip("\n") + "\n" + _rd99("v99_ui.js")
CSS += """
#rkd{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}#rkd:empty{display:none}#rkd>span{flex:1;min-width:150px}.pbs .rks{position:relative;display:inline-flex;align-items:center;min-height:40px;margin:0;padding:0 13px;border-radius:99px;background:#e3f2ea;color:#0b5f45;font-size:14.5px;font-weight:700;flex:none}.rks select{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer;font-size:16px}.rks:focus-within{outline:3px solid #0f7a5a;outline-offset:2px}
.pqo{display:flex;flex-wrap:wrap;gap:7px}.pbs .pqo button{min-height:46px;margin:0;padding:6px 15px;background:#fff;color:#22332c;border:1.5px solid #c3d3cb;border-radius:12px;font-size:15.5px;font-weight:700}.pbs .pqo button.on{background:#0f7a5a;border-color:#0f7a5a;color:#fff}.gqs.big .gq[data-g=p]{order:1}.gqs.big .gq[data-g=st]{order:2}.gqs .gq[data-g=p]{order:0}.gqs>.gqp{order:-1}.gq.pop{animation:pqp .9s ease}@keyframes pqp{0%{background:#ffe9a8}100%{background:#fff}}.gq.pop .gqh{background:none}@media(prefers-reduced-motion:reduce){.gq.pop{animation:none}}
"""
_p99 = post36
def post36():
    _p99()
    def ed(f, R):
        p = os.path.join(OUT, f); s = open(p, encoding="utf-8").read()
        for a, b in R:
            assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
        open(p, "w", encoding="utf-8").write(s)
    ed("unit-price.html", [("<li><b>算完再比</b>：安裝費、", "<li><b>名稱一打完，問題就換好</b>：打「iPhone」會問空機還是綁約、打「冷氣」會問適合幾坪、打「RAV4」會問新車還是中古。沒猜到的，按「選種類」自己選。</li>\n<li><b>手機續約也能跟空機比</b>：填綁約多久、每個月付多少，再填你現在每個月付多少，會把多付的月租加進去。只填月租、沒填現在的，就不會算進去，畫面會提醒你。</li>\n<li><b>算完再比</b>：安裝費、")])
    ed("privacy.html", [("備註、贈品、保固和想買清單", "備註、贈品、保固、規格、手機月租等你填的補充資料，和想買清單"), ("贈品和保固、", "贈品、保固和規格（你現在的月租和備註不會放上去）、")])
# 高單價：不同款就是不同東西，不要問「是不是這個」
rep99("k&&kdOf(P)===k?3:9;return [s,P]", "k&&!BIGK.has(k)&&kdOf(P)===k?3:9;return [s,P]")
