# v38：單位不同（包、抽、捲…）不能直接比：擋下來並幫忙換算；加到主畫面教學分 iPhone／安卓
S38 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep38(a, b, n=1):
    assert S38["script"].count(a) == n, (S38["script"].count(a), a[:80])
    S38["script"] = S38["script"].replace(a, b)
CSS += """.um{background:#fff3cd;border:1.5px solid #e9c766;border-radius:14px;padding:13px 14px;color:#4d3800;font-size:15.5px;line-height:1.55}.um>b{display:block;font-size:18px;margin-bottom:5px}.um .ul{display:flex;align-items:center;gap:9px;margin:6px 0}.um .uq{background:#fff;border-radius:12px;padding:10px 12px;margin-top:10px}.um .ur{display:flex;align-items:center;gap:8px;margin-top:7px}.um input{width:96px;min-height:46px;margin:0;text-align:center;flex:none}.um .ur button{min-height:46px;margin:0;flex:1}.mk.q{background:#fff3cd;color:#6b4a00}
.os{display:flex;gap:7px;margin:12px 0 0}.os button{flex:1;min-height:44px;margin:0;background:#eef1f3;color:var(--ink)}.os button.on{background:#1f6b32;color:#fff}
"""
# 能不能直接比：重量、容量各自一類；個數要看單位，「個、顆、件、支、條」算同一類，其他（包、抽、捲、片、盒…）各自一類
rep38("function filled", "function filled") if "function filled" in S38["script"] else None
rep38("const grp=u=>", "const ckey=u=>{const g=UM[u]?UM[u][2]:'c';return g!=='c'?g:'c:'+(['pc','ball','jian','stick','bar'].includes(u)?'one':UM[u]?u:'one')};\nconst grp=u=>")
rep38("return {n:nm,g:u[2],unit:u,", "return {n:nm,g:ckey(x.u),unit:u,")
rep38("r.g!=='c'?`・平均每", "r.g[0]!=='c'?`・平均每")
rep38("gR=r=>UM[r.u]?UM[r.u][2]:'c',", "gR=r=>ckey(r.u),")
rep38("nkey(r.n)===k&&gR(r)===g)", "nkey(r.n)===k&&(gR(r)===g||g==='c'&&gR(r)[0]==='c'))")
rep38("pidFind(x.n,grp(x.u),x.id)", "pidFind(x.n,ckey(x.u),x.id)")
# 單位不同就不要收進同一個商品，最低價才不會亂掉
rep38("rec.pid=x.pid||pidFind(rec.n,r1.g,x.id)||x.id;", "rec.pid=pidOk(x.pid,r1.g,x.id)||pidFind(rec.n,r1.g,x.id)||x.id;")
rep38("rec.pid=x.pid||pidFind(rec.n,r.g,x.id)||x.id}", "rec.pid=pidOk(x.pid,r.g,x.id)||pidFind(rec.n,r.g,x.id)||(H.some(h=>h.pid===x.id&&h.id!==x.id)?nid():x.id)}")
rep38("function prodFor(x){", "function pidOk(pid,g,ex){if(!pid)return '';const o=H.find(h=>h.pid===pid&&h.id!==ex&&okR(h));return !o||gR(o)===g?pid:''}\nfunction prodFor(x){")
rep38('<button type="button" class="ghost" data-same="${P.pid}">是同一個</button>', "${filled(x)&&gR(P.low)!==ckey(x.u)?'':`<button type=\"button\" class=\"ghost\" data-same=\"${P.pid}\">是同一個</button>`}")
# 換「用什麼來比」時，帶進來的舊紀錄（或朋友分享的）保持原本的單位，不要把 100 抽變成 100 公克
rep38("if(grp(x.u)!==g){if(filled(x))ch++;x.u=t}", "if(grp(x.u)!==g){if(filled(x)){if(x.src)return;ch++}x.u=t}")
rep38("curG=()=>grp((S.items.find(filled)||S.items[0]).u)", "curG=()=>grp((S.items.find(x=>filled(x)&&!x.src)||(S.ug?S.items.find(x=>!x.src&&!filled(x)):0)||S.items.find(filled)||S.items[0]).u)")
a = S38["script"].index(" if(gs.length>1){show("); z = S38["script"].index("\n its.forEach(x=>{x.up=", a)
S38["script"] = S38["script"][:a] + r""" if(gs.length>1){unitAsk(its);return}
 const g=gs[0],[per,pl]=perOf(its,g);""" + S38["script"][z:]
rep38("let MK={};function mark(){", r"""// 單位不同：說清楚哪裡不同，能換算就問一句
const BOX=['pack','box','bottle','can','roll'];
function unitAsk(its){const it=x=>S.items[x.i],un=x=>x.unit[1],base=its.find(x=>!BOX.includes(x.unit[0])&&it(x).src)||its.find(x=>!BOX.includes(x.unit[0]))||its.find(x=>it(x).src)||its[0],no=its.filter(x=>x.g!==base.g);
 its.forEach(x=>{MK[it(x).id]={w:false,q:1,t:'⚠ 單位不同'}});
 const ask=x=>{const n=qv(it(x))*pkOf(it(x)),ok=BOX.includes(x.unit[0])&&n%1===0&&n<1e4;return ok?`<div class="uq">商品 ${L[x.i]} 的 <b>1 ${un(x)}有幾${un(base)}？</b>（通常包裝上有寫）<div class="ur"><input inputmode="decimal" maxlength="7" autocomplete="off" data-uc="${x.i}" data-uu="${base.unit[0]}" aria-label="1 ${un(x)}有幾${un(base)}" placeholder="${base.unit[0]==='sheet'?'例如 100':''}"> ${un(base)}<button type="button" data-ug2="${x.i}">換算來比</button></div></div>`:`<div class="uq">商品 ${L[x.i]} 請改填有幾<b>${un(base)}</b>，才能跟商品 ${L[base.i]} 比。</div>`};
 show(`<div class="um"><b>⚠ 單位不一樣，還不能比</b>${its.map(x=>`<div class="ul"><i class="lb">${L[x.i]}</i><span>${esc(x.n)}：${x.qtxt}</span></div>`).join('')}${no.map(ask).join('')}</div>`)}
function unitDo(i){const e=$('out').querySelector(`[data-uc="${i}"]`),v=e&&parseFloat(e.value),x=S.items[i];if(!(v>0)){if(e)e.focus();return}const n=qv(x)*pkOf(x);x.q=String(v);x.pk=n>1?String(n):'';x.u=e.dataset.uu;S.ug=1;draw();calc();$('out').scrollIntoView({block:'center'})}
$('out').addEventListener('click',e=>{const b=e.target.closest('[data-ug2]');if(b)unitDo(+b.dataset.ug2)});
$('out').addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.dataset.uc!==undefined){e.preventDefault();unitDo(+e.target.dataset.uc)}});
let MK={};function mark(){""")
rep38("`<span class=\"mk${m.w?' w':''}\">", "`<span class=\"mk${m.w?' w':m.q?' q':''}\">")
# 都算「一個一個」但單位名稱不同，給一句提醒
rep38("const pr=its.filter(x=>x.cnt>1);", "const u2=[...new Set(its.map(x=>x.unit[1]))];if(g[0]==='c'&&u2.length>1)h+=`<p class=\"sub\">⚠ 這裡把「${u2.join('」和「')}」當成一樣大來比，請確認是同樣的東西。</p>`;\n const pr=its.filter(x=>x.cnt>1);")
# ---------- 加到主畫面：iPhone／安卓
a = S38["script"].index("function openHome(){"); z = S38["script"].index("// 提醒：一次只出現一個", a)
S38["script"] = S38["script"][:a] + r"""PIC.dots='<svg width="210" height="54" viewBox="0 0 210 54" aria-hidden="true"><rect x="1" y="1" width="208" height="52" rx="14" fill="#fff" stroke="#cfd6db"/><rect x="14" y="14" width="146" height="26" rx="13" fill="#edf0f2"/><rect x="172" y="8" width="30" height="38" rx="9" fill="none" stroke="#e67700" stroke-width="2.500" stroke-dasharray="5 4"/><circle cx="187" cy="18" r="2.800" fill="#222"/><circle cx="187" cy="27" r="2.800" fill="#222"/><circle cx="187" cy="36" r="2.800" fill="#222"/></svg>';
PIC.adda='<svg width="230" height="54" viewBox="0 0 230 54" aria-hidden="true"><rect x="1" y="1" width="228" height="52" rx="12" fill="#fff" stroke="#e67700" stroke-width="2.500" stroke-dasharray="5 4"/><rect x="18" y="13" width="17" height="28" rx="4" fill="none" stroke="#222" stroke-width="2.200"/><path d="M26.500 22v10M21.500 27h10" stroke="#222" stroke-width="2"/><text x="50" y="33" font-size="17" fill="#222">加到主畫面</text></svg>';
function openHome(os){const my=isIOS?'i':/Android/.test(UA)?'a':'',k=os||my||'i',same=!my||k===my,li=(n,t,p)=>`<li><i>${n}</i><div class="tx">${t}</div>${p?`<div class="pic">${p}</div>`:''}</li>`,top='<p style="margin:0">把這個網站變成手機桌面上的圖示，以後點一下就打開，紀錄也比較不會不見。</p>'+`<div class="os" role="group" aria-label="手機種類"><button type="button" data-os="i" class="${k==='i'?'on':''}" aria-pressed="${k==='i'}">iPhone</button><button type="button" data-os="a" class="${k==='a'?'on':''}" aria-pressed="${k==='a'}">安卓</button></div>`,end='<p class="msg gmsg" role="status"></p>',BR=k==='i'?'Safari':'Chrome';let n=1;
 if(inApp&&same){pbOpen('加到主畫面',top+`<ol class="gd">${li(1,inApp==='LINE'?`你現在是在 LINE 裡面看，要先換到 ${BR}。<br><button type="button" data-kex="1">用 ${BR} 打開</button>`:`你現在是在別的 App 裡面看。請從選單選「用 ${BR} 開啟」。`)}${li(2,`到 ${BR} 之後，再按一次「加到主畫面」`)}</ol>`+end);return}
 if(k==='i'){const has=same&&H.some(r=>r.n||r.p);pbOpen('加到主畫面',top+`<ol class="gd">${has?li(n++,'先複製你記過的紀錄<br><button type="button" data-kc="1">📋 複製我的紀錄</button>'):''}${li(n++,'按瀏覽器的<b>「分享」</b>。找不到的話，先按「⋯」',PIC.share)}${li(n++,'往下滑，按<b>「加入主畫面」</b>，再按「加入」',PIC.add)}${li(n++,'以後都點桌面的這個圖示打開'+(has?'。第一次打開時按<b>「貼上」</b>，紀錄就搬過去了':''),PIC.home)}</ol>`+end);return}
 const one=DIP&&same;pbOpen('加到主畫面',top+`<ol class="gd">${one?li(n++,'按下面的按鈕，再按「安裝」<br><button type="button" data-kd="1">加到主畫面</button>'):li(n++,'用 Chrome 打開，按右上角的<b>「⋮」</b>',PIC.dots)+li(n++,'按<b>「加到主畫面」</b>。有的手機會寫「安裝應用程式」',PIC.adda)}${li(n++,'以後點桌面的這個圖示打開。用同一個瀏覽器加的話，紀錄會自動帶過去',PIC.home)}</ol>`+end)}
$('pbb').addEventListener('click',e=>{const b=e.target.closest('[data-os]');if(b)openHome(b.dataset.os)});
""" + S38["script"][z:]
rep38("$('khome').onclick=openHome;", "$('khome').onclick=()=>openHome();")
# 衛生紙用「每 100 抽」，不然每抽 0.08 元看不出差別
rep38(" const us=[...new Set(its.map(x=>x.unit[1]))];return [1,'每'+", " if(its.every(x=>x.unit[0]==='sheet'))return [100,'每 100 抽'];const us=[...new Set(its.map(x=>x.unit[1]))];return [1,'每'+")
rep38("}else return [1,'每 1 '+(UM[u]?UM[u][1]:'件')];const o=", "}else return u==='sheet'?[100,'每 100 抽']:[1,'每 1 '+(UM[u]?UM[u][1]:'件')];const o=")
rep38("if(g!=='c'){const small=", "if(r.u==='sheet'){per=100;pl='每 100 抽'}if(g!=='c'){const small=")
rep38("大約省 <b>${fmt((w.up-b.up)/per*w.base)} 元</b>", "大約省 <b>${(v=>v<1?'不到 1':fmt(v))((w.up-b.up)/per*w.base)} 元</b>")
