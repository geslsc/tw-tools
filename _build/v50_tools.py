# v50：旅遊分帳傳給別人時，看到的是「旅遊記帳本」；從連結進來的人看到旅程名稱
S50 = {t["slug"]: t for t in TOOLS}["split"]
def rep50(k, a, b, n=1):
    assert S50[k].count(a) == n, (S50[k].count(a), a[:80])
    S50[k] = S50[k].replace(a, b)
rep50("script", "function(){copy(location.href.split('#')[0].split('?')[0]+'#c='+S.cloud,this,", "function(){copy(`「${S.name}」一起出發 🏞️\\n路上誰先付的都記在這，盡情玩，回來再一起算！\\n`+location.href.split('#')[0].split('?')[0]+'#c='+S.cloud,this,")
rep50("script", "D.cur=t.id;save();try{history.replaceState(null", "if(!t.own)t.inv=1;D.cur=t.id;save();try{history.replaceState(null")
rep50("script", "const b=$('gocloud');b.disabled=true;", "S.own=1;const b=$('gocloud');b.disabled=true;")
rep50("script", "function drawTrips(){", """const HD0={};function headFor(){const t=T(),h=document.querySelector('.pagehead h1'),l=document.querySelector('p.lead'),g=document.querySelector('.pagehead .ptags'),c=document.querySelector('.crumb');if(!h||!l)return;if(!HD0.h){HD0.h=h.textContent;HD0.l=l.textContent;HD0.c=c?c.innerHTML:''}const v=!!(t&&t.inv&&t.cloud);
 const a=v?(t.name&&t.name!=='共編帳本'?t.name:'旅遊記帳本'):HD0.h,b=v?'這趟花了什麼，一起記在這裡。大家都看得到。':HD0.l;if(h.textContent!==a)h.textContent=a;if(l.textContent!==b)l.textContent=b;if(g)g.hidden=v;if(c)c.innerHTML=v?HD0.c.replace('旅遊分帳','旅遊記帳本'):HD0.c}
function drawTrips(){headFor();""")
CSS += ".pagehead .ptags[hidden]{display:none}.pagehead h1{overflow-wrap:anywhere}\n"
_p49 = post36
def post36():
    _p49()
    fp = os.path.join(OUT, "split.html"); s = open(fp, encoding="utf-8").read()
    s, n = _r48.subn(r'<meta property="og:title" content="[^"]*"><meta property="og:description" content="[^"]*">', '<meta property="og:title" content="旅遊記帳本"><meta property="og:description" content="出去玩花了什麼，大家一起記。點開就能用，不用下載。"><meta property="og:image" content="https://geslsc.github.io/tw-tools/og-split.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="https://geslsc.github.io/tw-tools/split.html"><meta name="twitter:card" content="summary_large_image">', s)
    assert n == 1; open(fp, "w", encoding="utf-8").write(s)
