# v100：分享文字跟著種類、整張比較表傳給朋友；現在的月租不外流；沒算月租的不標最便宜
def rep100(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep100("if(isSt(x)&&+x.hn>=1){", "if(+x.hn>=1){")
rep100("if(!on){if(old){old.remove();", "if(!on){x.hn=x.hp=x.hpn=x.hb=x.hc=x.hw='';if(old){old.remove();")
rep100("'hb','hc','hw','xd','xm']", "'hb','hc','hw','xd']")
rep100("'fr','gp','nt','xn'].forEach(k=>delete o[k])", "'fr','gp','nt','xn','xm'].forEach(k=>delete o[k])"); rep100("...(o.xn?{xn:o.xn}:{})", "...(o.xn?{xn:o.xn}:{}),...(o.xm?{xm:o.xm}:{})")
rep100("/[#&][bsc]=([0-3])", "/[#&][bsct]=([0-3])"); rep100("/[#&][bsc]=[0-3]/.test", "/[#&][bsct]=[0-3]/.test", 2)
rep100("sh=ck||/[#&]s=/.test(location.hash)", "tt=/[#&]t=/.test(location.hash),sh=ck||tt||/[#&]s=/.test(location.hash)"); rep100("else if(l&&sh)openFr(l);", "else if(l&&sh){if(tt)l._t=1;openFr(l)}")
rep100("else if(/[#&]s=[01]/.test(t))openFr(l);", "else if(/[#&][st]=[01]/.test(t)){if(/[#&]t=/.test(t))l._t=1;openFr(l)}")
rep100("const lineT=r=>", "let lineT=r=>"); rep100("function openFr(l){", "var openFr=function(l){") 
rep100("const p=await pack(l.map(r=>({...r,pid:r.id,fr:0,kd:''})),'s');SHT=shText(l,p.url);", "if(l.length>1&&l.some(shR)){openShT(l);return}const p=await pack(l.map(shC),'s');SHT=shText(l,p.url);")
rep100("看不到你其他的紀錄。${hu?", "看不到你其他的紀錄，備註也不會傳。${hu?")
# 月租還沒算進去的，不拿來當最便宜
rep100("function prdL(P){const L=[...P.rs],lo=Math.min(...(P.fresh?P.rs.filter(r=>!stale(r)):P.rs).map(vR)),win=r=>", "function prdL(P){const L=[...P.rs],F0=P.fresh?P.rs.filter(r=>!stale(r)):P.rs,F1=F0.filter(r=>!pqN(r)),lo=Math.min(...(F1.length?F1:F0).map(vR)),win=r=>!(pqN(r)&&P.rs.length>1)&&")
rep100(":one1P?'':` <i class=\"pm\">", ":one1P?'':pqN(r)?' <i class=\"pt o\">月租還沒算</i>':` <i class=\"pm\">")
rep100("${!n||uM||SA?'':effC(o.r)<=lo*1.0005?", "${!n||uM||SA||L.some(z=>pqN(z.r))?'':effC(o.r)<=lo*1.0005?")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v100_ui.js"), encoding="utf-8").read()
CSS += """
.frx{line-height:1.6;font-size:15.5px}.frl{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:99px;background:#e3f2ea;color:#0b5f45;text-decoration:none;font-weight:700;font-size:15px}.ct thead button:disabled{opacity:1;color:var(--ink);cursor:default}
"""
_p100 = post36
def post36():
    _p100()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read()
    a = "朋友在 LINE 裡就看得到誰最便宜，點開還能加上他看到的價格一起比。</li>"; assert s.count(a) == 1
    s = s.replace(a, a + "\n<li>飯店、手機、車子這種要比很多項的：打開「放一起比」，按「把這張表傳給朋友」，朋友點開就看得到同一張比較表，也能存下來加上自己看到的。備註和你現在的月租不會傳出去。</li>")
    open(p, "w", encoding="utf-8").write(s)
