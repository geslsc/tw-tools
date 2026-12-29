# v110：住宿加「要登入才看得到嗎」和房型
def rep110(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep110("const w=Math.round(+x.hw);if(w>0)o.hw=Math.min(w,240)}", "const w=Math.round(+x.hw);if(w>0)o.hw=Math.min(w,240);if(/^[man]$/.test(x.hlg||''))o.hlg=x.hlg;const rm=String(x.hrm||'').replace(/[<>&\"]/g,'').trim().slice(0,24);if(rm)o.hrm=rm}")
rep110("'hb','hc','hw','xd','xl','xr'];", "'hb','hc','hw','xd','xl','xr','hlg','hrm'];")
rep110("'hb','hc','hw','xd','xm','xn','xl','xr'],BD", "'hb','hc','hw','xd','xm','xn','xl','xr','hlg','hrm'],BD")
rep110("'hb','hc','hw','xd','xn','ks','xl','xr']", "'hb','hc','hw','xd','xn','ks','xl','xr','hlg','hrm']")
rep110("row('早餐',r.hb==='y'", "row('這個價格',hlT(r))+row('房型',esc(r.hrm||''))+row('早餐',r.hb==='y'")
rep110("['早餐',o=>o.r.hb==='y'", "['房型',o=>o.r.hn?esc(o.r.hrm||''):''],['怎麼看到',o=>o.r.hn&&hlT(o.r)?'🔑 '+hlT(o.r):o.r.hn&&o.r.hlg==='n'?'不用登入':''],['早餐',o=>o.r.hb==='y'")
rep110("x.hn=x.hp=x.hpn=x.hb=x.hc=x.hw='';", "x.hn=x.hp=x.hpn=x.hb=x.hc=x.hw=x.hlg=x.hrm='';")
rep110("['hn','hp','hpn','hb','hc','hw','xf','xl','nt'].map", "['hn','hp','hpn','hb','hc','hw','hlg','hrm','xf','xl','nt'].map")
rep110("hw:f('hw'),st:f('st')", "hw:f('hw'),hlg:f('hlg'),st:f('st')")
rep110("hb:m.hb,hc:m.hc,hw:m.hw,", "hb:m.hb,hc:m.hc,hw:m.hw,hlg:m.hlg,")
rep110("['hb','hc','hw'].forEach(k=>{if(m[k]&&!x[k])", "['hb','hc','hw','hlg'].forEach(k=>{if(m[k]&&!x[k])")
rep110("if(h)o.push('🛏️ '+h)}", "if(h)o.push('🛏️ '+h);if(r.hrm)o.push('🚪 '+esc(r.hrm));if(hlT(r))o.push(`🔑 ${r.hlg==='m'?`要先登入${r.st?' '+esc(r.st)+' ':''}會員，才會看到這個價格`:`要用${r.st?' '+esc(r.st)+' 的':''} App 看，才有這個價格`}`)}")
rep110("const hForm=x=>`", "const hForm=x=>`${hrQ(x)}")
rep110("${where(r)} ${tagR0(r)}${uCut(r)", "${where(r)} ${tagR0(r)}${hlB(r)}${uCut(r)")
rep110("gqT.h=['🛏️','早餐、取消、離車站多遠？'", "gqT.h=['🛏️','房型、早餐、取消、離車站多遠？'")
rep110("r.hn?gqV.h(r):'',esc(pqT(r,4))", "r.hn?[esc(r.hrm||''),gqV.h(r)].filter(Boolean).join('，'):'',r.hn&&hlT(r)?'🔑 '+hlT(r):'',esc(pqT(r,4))")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v110_ui.js"), encoding="utf-8").read()
CSS += """
#hlq .sgm{display:grid;grid-template-columns:1fr 1fr;gap:8px}.tg.hlg{background:#fff3d6;color:#7a4b00}.hlp{background:#f0f6f4;border-radius:12px;padding:12px 14px;margin:14px 0 0;font-size:15.5px;line-height:1.6}
"""
_p110 = post36
def post36():
    _p110()
    p = os.path.join(OUT, "unit-price.html"); t = open(p, encoding="utf-8").read()
    a = "<li><b>房價會變</b>"; assert t.count(a) == 1
    t = t.replace(a, "<li><b>要登入才有的價格，記得選起來</b>：有些網站登入會員或用 App 看會比較便宜。選「要登入會員」，傳給別人時會寫清楚，他才不會覺得價格不對。</li>" + a)
    open(p, "w", encoding="utf-8").write(t)
rep110("x[k]=k==='xg'||k==='nt'?v", "x[k]=k==='xg'||k==='nt'||k==='hrm'?v")
