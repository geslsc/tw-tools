# v76：同一支手機開了舊畫面（往回滑、兩個分頁），先換成最新紀錄再動，不會用舊的蓋掉新的
def rep76(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep76("const HK='twtools:uph';let H=[];", "const sN={},sP=(k,s)=>{localStorage.setItem(k,s);sN[k]=s};const HK='twtools:uph';let H=[];")
rep76("localStorage.setItem(HK,JSON.stringify(H))", "sP(HK,JSON.stringify(H))", 2)
rep76("localStorage.setItem(BKK,JSON.stringify(BK))", "sP(BKK,JSON.stringify(BK))")
rep76("localStorage.setItem(WK,JSON.stringify(WL))", "sP(WK,JSON.stringify(WL))")
SH76 = "async function wOnce(" in S56["script"]   # 有沒有「找人一起用」
if SH76: _a = S56["script"].index("addEventListener('storage',e=>{if(e.key!==WK||!e.newValue)return;"); _b = S56["script"].index("\n", _a)
else: _a = _b = S56["script"].index("\nfunction wlIn("); S56["script"] = S56["script"][:_a] + "\n" + S56["script"][_a:]; _a = _b = _a + 1
S56["script"] = S56["script"][:_a] + r"""function fresh(){const g=k=>{try{return localStorage.getItem(k)}catch(_){return sN[k]}},ch=[HK,BKK,WK].filter(k=>g(k)!==sN[k]);if(!ch.length)return false;
 ch.forEach(k=>{const s=g(k);let d;try{d=JSON.parse(s||'null')}catch(_){return}sN[k]=s;if(k===HK)H=(Array.isArray(d)?d:[]).filter(r=>r&&typeof r==='object'&&r.id);else if(k===BKK)BK=d&&typeof d==='object'?d:{};else WL=Array.isArray(d)&&d.length?d:[{id:'w0',n:'想買的東西',it:[]}]});
 drawHist();wlDraw();if(!$('pbo').hidden&&!QX&&wCur){const l=wL(wCur[0]);if(!l||wCur[1]&&!wI(l,wCur[1]))pbClose();else if(wCur.length<3&&!$('pbb').querySelector('input:focus')){if(wCur[1])openWi(...wCur);else openWl(l.id,1)}}return true}
[HK,BKK,WK].forEach(k=>{try{sN[k]=localStorage.getItem(k)}catch(_){}});
addEventListener('storage',e=>{if(!e.key||e.key in sN)fresh()});addEventListener('pageshow',e=>{if(e.persisted)fresh()},true);addEventListener('visibilitychange',()=>{if(!document.hidden)fresh()},true);['focus','pointerdown','click'].forEach(n=>addEventListener(n,()=>fresh(),true));""" + S56["script"][_b:]
# 傳到雲端前，也先確定拿的是最新的
if SH76: rep76("async function wOnce(s,g){", "async function wOnce(s,g0){const g=()=>{fresh();return g0()};")
# 名字被別的舊畫面弄不見時，自己補回來（自己按退出的除外）
if "function wApply(" in S56["script"]:
    rep76("return wCn(l.n,l.m||[l.me],", "return wCn(l.n,wMm(l,l.m,l.ls),")
    rep76("Object.assign(l,{n:d.n,m:d.m,", "Object.assign(l,{n:d.n,m:wMm(l,d.m,d.ls),")
    S56["script"] = S56["script"].replace("function wApply(", "function wMm(l,m,ls){m=m||[];const o=(ls||[]).filter(e=>e.w===l.me&&(e.x==='離開了'||e.x==='加入了')).sort((a,b)=>b.t-a.t)[0];return l.me&&!m.includes(l.me)&&!(o&&o.x==='離開了')?[...m,l.me].sort():m}\nfunction wApply(", 1)
if SH76: rep76("if(h){openWl(h.id);return}", "if(h){openWl(h.id);wSync(s);return}")
rep76("SY.init({clean,", "SY.init({clean,fresh,")
S56["script"] = S56["script"].replace("🔔 你不在時，大家更新了", "🔔 大家更新了")
rep76("busy=true;clearTimeout(tm);tm=0;", "busy=true;if(TOOL.fresh)TOOL.fresh();clearTimeout(tm);tm=0;")
