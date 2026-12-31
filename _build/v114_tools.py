# v114（範例，還沒上線）：看到想買的先放著，第二個放進來就自動排好給你比
def rep114(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
# 咖啡機自己一類，問咖啡機會在意的事
rep114("['🔌','家電',/", "['☕','咖啡機',/咖啡機|義式機|磨豆機|delonghi|迪朗奇|nespresso|gaggia|breville/],['🔌','家電',/")
rep114("['冷氣','冰箱','洗衣機','電視','家電','吸塵器']],", "['冷氣','冰箱','洗衣機','電視','咖啡機','家電','吸塵器']],")
rep114("'電視','家電','電腦、螢幕'", "'電視','咖啡機','家電','電腦、螢幕'")
rep114("ZC={'住宿':'zstay',", "ZC={'住宿':'zstay','咖啡機':'zapp',")
rep114("const PQF={", "const PQF={cty:{t:'哪一種？',o:[['a','全自動'],['s','半自動'],['c','膠囊'],['d','美式']],l:'種類'},grd:{t:'有沒有磨豆？',o:[['y','有'],['n','沒有']],l:'磨豆'},mlk:{t:'打奶泡？',o:[['a','自動'],['w','蒸氣棒'],['n','沒有']],l:'奶泡'},")
rep114("'吸塵器':{i:'🧹',h:", "'咖啡機':{i:'☕',h:'全自動還是半自動？能不能打奶泡？',s:'價差最大的就是這幾項',a:'比咖啡機，這幾項差最多',f:['cty','grd','mlk','cond'],z:'zapp'},'吸塵器':{i:'🧹',h:")
rep114("['冷氣','冰箱','洗衣機','電視','家電','吸塵器'].forEach(k=>Object.assign(PQK[k],{x:", "['冷氣','冰箱','洗衣機','電視','咖啡機','家電','吸塵器'].forEach(k=>Object.assign(PQK[k],{x:")
rep114("A=['冷氣','冰箱','洗衣機','電視','家電','吸塵器'].includes(c)", "A=['冷氣','冰箱','洗衣機','電視','咖啡機','家電','吸塵器'].includes(c)")
rep114("return ['冷氣','冰箱','洗衣機','電視'].includes(k)", "return ['冷氣','冰箱','洗衣機','電視','咖啡機'].includes(k)")
rep114("l=[...jrG().map(p=>by.get(p)).filter(Boolean),...ps].filter((P,i,a)=>a.indexOf(P)===i).slice(0,3)","l=[...jrG().map(p=>by.get(p)).filter(Boolean),...ps].filter((P,i,a)=>a.indexOf(P)===i&&!(typeof LKS!=='undefined'&&LKS&&LKS.has(P.pid))).slice(0,DM?3:1)")
# 選好種類就照種類問，不用等名稱；包包、鞋子這種一次看一個的，不問幾公克、買幾個，也能並排比
rep114("function autoU(){", "const kU2=x=>typeof KU2!=='undefined'&&KU2[kX(x)]||'';\nfunction autoU(){")
rep114("const recSc=x=>x.scm&&x.sc||guessOf(x.n)||x.sc||'';", "const uNm=x=>x.ks&&x.ks!=='-'&&(!String(x.n||'').trim()||kdG(x.n)!==x.ks)?x.ks:x.n;const recSc=x=>x.scm&&x.sc||guessOf(uNm(x))||x.sc||'';")
rep114("(l?l.rs[0].u:id?uFor(id,x.n):'')" if "(l?l.rs[0].u:id?uFor(id,x.n):'')" in S56["script"] else "l?l.rs[0].u:id?uFor(id,x.n):''", "l?l.rs[0].u:kU2(x)||(id?uFor(id,uNm(x)):'')")
rep114("SGL.has(x.n&&guessOf(x.n)||S.sc)", "SGL.has(uNm(x)&&guessOf(uNm(x))||S.sc)")
rep114("sc:x.sc||guessOf(x.n)||'',fr:", "sc:x.sc||guessOf(uNm(x))||'',fr:", 2)
rep114("BIGK=new Set([", "DUR=new Set(['包包、背包','皮夾、錢包','行李箱','外套','上衣','褲子、裙子','帽子、配件','鞋子','耳機','吹風機','眼鏡','飾品','遊戲機、遊戲','寢具','保溫瓶、杯子','鍋具、餐具','滑鼠、鍵盤','樂高、積木']),BIGK=new Set([...DUR,")
rep114("bg=c=>BIGK.has(c)&&", "bg=c=>BIGK.has(c)&&!DUR.has(c)&&")
rep114("function bigX(x){return BIGK.has(kX(x))}", "function bigX(x){const k=kX(x);return BIGK.has(k)&&!DUR.has(k)}")
rep114("if(q)q.hidden=big&&!gqV.q(x)", "if(q)q.hidden=(big||DUR.has(kX(x)))&&!(gqV.q(x)&&!x.qa)")
rep114("if(s)s.textContent=big?'例如 門市、經銷商、網路商店':'例如 全聯、7-11'", "if(s)s.textContent=big?'例如 門市、經銷商、網路商店':'例如 '+(DUR.has(kX(x))&&SGT[stK(x)]||['全聯','7-11']).slice(0,3).join('、')")
rep114("q.st||(big?'例如 門市、經銷商、網路商店'", "q.st||(DUR.has(kX(x))?'例如 '+(SGT[stK(x)]||['蝦皮','momo','百貨公司']).slice(0,3).join('、'):big?'例如 門市、經銷商、網路商店'")
# 鍵盤：記住這支手機的鍵盤多高，一點欄位就先排好，不等鍵盤跳完再跳一次；看得到的欄位就不動
_a = S56["script"].index("function kbFit(){const o=document.getElementById('pbo');"); _z = S56["script"].index("const kbSoon=()=>", _a)
S56["script"] = S56["script"][:_a] + r"""let KBH=0,kbP=0;const kbK=()=>'twtools:kbh'+(innerWidth>innerHeight?'l':'');try{KBH=+localStorage.getItem(kbK())||0}catch(_){}
function kbFit(pre){const o=document.getElementById('pbo');if(!o||!goVV)return;const a=kbIn(),C=document.documentElement.clientHeight,real=C-goVV.height,has=real>150&&goVV.scale<1.05;
 if(has&&a){kbP=0;if(Math.abs(KBH-real)>2){KBH=real;try{localStorage.setItem(kbK(),String(Math.round(real)))}catch(_){}}}
 if(pre===1&&a&&KBH>150&&KBH<C*.7&&!/^(date|time)$/.test(a.type))kbP=Date.now()+1100;
 const on=!!a&&goVV.scale<1.05&&(has||kbP>Date.now());
 if(!on){kbP=0;if(o.classList.contains('kbd')){o.classList.remove('kbd');o.classList.add('kbt');o.style.top=o.style.height=o.style.bottom=o.style.paddingTop=''}return}
 const h=has?goVV.height:C-KBH,tp=(has?goVV.offsetTop:0)+'px',s=o.querySelector('.pbs'),y0=o.classList.contains('kbd')?null:a.getBoundingClientRect().top;if(y0!==null){const g=Math.round(C*.08);o.style.paddingTop=h-g>=380&&s.getBoundingClientRect().top>=g-2?g+'px':''}const gp=parseFloat(o.style.paddingTop)||0;
 o.classList.add('kbd');if(o.style.top!==tp)o.style.top=tp;if(Math.abs(parseFloat(o.style.height)-h)>2||!o.style.height)o.style.height=h+'px';o.style.bottom='auto';
 // 視窗從下面貼到上面時，先把內容捲到讓欄位留在原來的高度，手指下面的東西不會跑掉
 const T=()=>s.getBoundingClientRect().top;if(y0!==null)s.scrollTop+=a.getBoundingClientRect().top-y0;
 const r=a.getBoundingClientRect(),y=r.top-T(),k=s.querySelector('.sgo'),b=h-gp-(k&&getComputedStyle(k).position==='sticky'?k.offsetHeight+14:16);
 if(y<58||y+r.height>b)s.scrollTo({top:s.scrollTop+y-(y<58?96:Math.max(96,b-r.height-64)),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
""" + S56["script"][_z:]
rep114("document.addEventListener('focusin',()=>{kbSoon();setTimeout(kbFit,420)});document.addEventListener('focusout',()=>setTimeout(kbFit,180))", "document.addEventListener('focusin',e=>{if(goInput(e.target))kbFit(1);setTimeout(kbFit,1150)});document.addEventListener('focusout',()=>setTimeout(kbFit,180));{const p=pbClose,q=pbOpen;pbClose=function(){$('pbo').classList.remove('kbt');p()};pbOpen=function(t,h){$('pbo').classList.remove('kbt');q(t,h)}}")
rep114("goStop();e.focus({preventScroll:true});kbSoon();return}gf(e,pin)", "goStop();e.focus({preventScroll:true});return}gf(e,pin)")
# 分頁：你在看的＋同類排行合成一個
rep114("b('w','🛒 想買清單',w,c!=='w'&&WL.some(l=>wNews(l).length))+b('g','🏆 同類排行',G)", "b('g','👀 你在看的',typeof lkCnt==='function'?lkCnt():G)+b('w','🛒 想買清單',w,c!=='w'&&WL.some(l=>wNews(l).length))")
rep114("return TB||(W?'w':G?'g':'p')}", "return TB||(G||typeof lkAny==='function'&&lkAny()?'g':W?'w':'p')}")
rep114("l=off?[]:kdList(),sh=", "l=off?[]:kdList().filter(R=>!BIGK.has(R.k)||R.me),sh=")
rep114("const h=`<p class=\"sub\">同一類的東西，看哪個最划算。</p>${sh", "const h=`${sh.length?'<h3 class=\"lkh3\">🏆 常買的，哪個最划算</h3>':''}${sh")
rep114('class="ghost gpn" data-kdn="1"', 'class="plain gpn" data-kdn="1"')
# 店家、容量都填了，也一樣要看得到「幫你排好了」
rep114("if(!q&&!s&&!FN)return;", "const bg=!r.li&&BIGK.has(shK(r));if(!q&&!s&&!FN&&!bg)return;")
rep114("if(!q&&!s)return;finDraw()", "if(!q&&!s&&!bg)return;finDraw()")
# 優惠：直接折多少錢
rep114("else if(x.k==='off')f=`打 ", "else if(x.k==='cut')f=`直接少 ${inp('v',esc(x.v),'500','少多少錢')} ${esc(CS[x.c]||CM[x.c][1])}`;\n else if(x.k==='off')f=`打 ")
rep114("${bk?b('off','打折',x.k==='off'):''}", "${bk?b('off','打折',x.k==='off')+b('cut','直接減價',x.k==='cut'):''}")
rep114("${b('second','第 2 件打折',x.k==='second')}", "${b('second','第 2 件打折',x.k==='second')}${bk?'':b('cut','直接減價',x.k==='cut')}")
rep114(" else if(x.k==='off'){if(!x.v)return bad('還沒填打幾折')", " else if(x.k==='cut'){const a=parseFloat(x.v);if(!(a>0))return bad('還沒填少多少錢');if(a>=p)return bad('減的錢比價格還多，看一下有沒有打錯');cost=p-a;txt=`減 ${fmt(a)}`}\n else if(x.k==='off'){if(!x.v)return bad('還沒填打幾折')")
rep114(":r.k==='add'?`・加 ${v} 元多 1 件`", ":r.k==='cut'?`・現省 ${r.c&&r.c!=='TWD'?cyT(r.c,+r.v):fmt(+r.v)+' 元'}`:r.k==='add'?`・加 ${v} 元多 1 件`")
rep114("k:['second','bxgy','add','any','off'].includes(r.k)", "k:['second','bxgy','add','any','off','cut'].includes(r.k)")
rep114("r.pk>1||x.k==='off'||r.sh", "r.pk>1||x.k==='off'||x.k==='cut'||r.sh", 2)
# 高單價：分期 0 利率、指定銀行、多久拿得到、能不能退
rep114(",open:{t:'有拆過嗎？'", ",iz:{t:'可以分期 0 利率嗎？',o:[['n','沒有'],['3','3 期'],['6','6 期'],['12','12 期'],['18','18 期'],['24','24 期'],['30','30 期'],['36','36 期']],l:'0 利率分期'},bank:{t:'要用哪家銀行的卡？',x:'不限、國泰、玉山',l:'分期銀行'},dlv:{t:'多久拿得到？',x:'現貨、7 天',l:'多久拿到'},rtn:{t:'不滿意可以退嗎？',x:'7 天內可以退',l:'能不能退'},open:{t:'有拆過嗎？'")
rep114("const pqOn=(o,k)=>k==='mo'", "const IK=['iz','bank','dlv','rtn'],ikO=x=>{const o=pqG(x),n={};IK.forEach(k=>{if(o[k])n[k]=o[k]});return n},ikJ=o=>Object.keys(o).length?JSON.stringify(o):'';PQK._i={f:IK};\nconst pqOn=(o,k)=>k==='bank'?!!o.iz&&o.iz!=='n':k==='mo'")
rep114("gqV.p=x=>pqT(x,2);", "const noI=x=>{const o={...pqG(x)};IK.forEach(k=>delete o[k]);return {...x,xd:ikJ(o)}};gqV.p=x=>pqT(noI(x),2);gqT.i=['💳','可以分期嗎？多久拿得到？','0 利率幾期、指定哪家銀行'];gqV.i=x=>{const o=pqG(x);return [o.iz?o.iz==='n'?'沒有分期':`${o.iz} 期 0 利率`:'',o.bank&&pqOn(o,'bank')?o.bank:'',!o.iz?o.dlv||o.rtn||'':''].filter(Boolean).slice(0,2).join('・')};")
rep114("const o=pqG(x),n={};c.f.forEach(f=>{if(o[f])n[f]=o[f]});", "const o=pqG(x),n=ikO(x);c.f.forEach(f=>{if(o[f])n[f]=o[f]});")
rep114("if(!isSt(x)){x.xd='';x._pk=''}", "if(!isSt(x)){x.xd=ikJ(ikO(x));x._pk=''}")
rep114("g.innerHTML=pqForm(x,x._pk)", "g.innerHTML=pqForm(x,g.dataset.pk||x._pk)")
rep114("d[k]&&pqOn(d,k)?esc(pqV(k,d[k])):''}])", "d[k]&&pqOn(d,k)?esc(pqV(k,d[k]))+(k==='iz'&&+d.iz>0?`<small>每期約 ${m0(o.r.twd/+d.iz)} 元</small>`:''):''}])")
rep114("`看起來是「${SN[id]||s.n}」", "`看起來是「${SN[id]||(s?s.n:kX(x))}」")
rep114("if(!t)return '';const a=recNoM(x)", "if(!t)return '';if(x.k==='cut'&&+x.p>0&&parseFloat(x.v)>=+x.p)return '<span class=\"gtm\">👉 <b>減的錢比價格還多</b>，看一下有沒有打錯</span>';const a=recNoM(x)")
# 第一次打開：先問最近在看什麼
_b = S56["body"]; _i = _b.index('<div id="hi" hidden>'); _j = _b.index('<div class="vt" role="tablist">', _i)
S56["body"] = _b[:_i] + '''<div id="hi" hidden><h2 class="hq">最近在看什麼？</h2><p class="lk0">還沒要買也沒關係，看到先放進來。<br>再看到別的，自動排在一起給你比。</p>
<div class="lki"><input id="lkn" maxlength="40" placeholder="例如 迪朗奇咖啡機" autocomplete="off" enterkeyhint="go" aria-label="最近在看什麼"><button type="button" id="lkg">放進來</button></div>
<div class="lkc"><button type="button" data-lkv="咖啡機">☕ 咖啡機</button><button type="button" data-lkv="住宿">🏨 飯店</button><button type="button" data-lkv="手機、平板">📱 手機</button><button type="button" data-lkv="冷氣">❄️ 冷氣</button><button type="button" data-lkv="包包、背包">👜 包包</button></div>
<div class="lkd" role="img" aria-label="範例：這週看到一台咖啡機 12,900 元，下週看到另一台 15,900 元，兩台自動排在一起比"><div class="l"><span><small>這週看到</small>☕ A 牌<b>12,900</b></span><i>＋</i><span><small>下週看到</small>☕ B 牌<b>15,900</b></span></div><p>✨ 自動排好給你看</p><table><tr><th></th><th>A 牌</th><th>B 牌</th></tr><tr><td>價格</td><td><b>便宜 3,000</b></td><td>15,900</td></tr><tr><td>奶泡</td><td>沒有</td><td><b>自動</b></td></tr><tr><td>保固</td><td>1 年</td><td><b>2 年</b></td></tr></table></div>
<div id="hik" hidden></div><details class="lkm"><summary>還可以做這些</summary><div class="h2b"><button type="button" class="ghost" data-hi="p">🏷️ 記特價</button><button type="button" class="ghost" data-hi="w">🛒 列想買清單</button><button type="button" class="ghost" data-hi="c">⚖️ 兩個比一比</button></div><p class="hs">先逛逛範例</p><div id="hdm"></div></details>
<button type="button" class="plain hl" data-hi="b">以前用過，或朋友有傳清單給你？</button></div>
''' + _b[_j:].replace('<div class="kds wl" id="wl" hidden></div>', '<div class="lkw" id="lkw" hidden></div><div class="kds wl" id="wl" hidden></div>', 1)
assert 'id="lkw"' in S56["body"]
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v114_ui.js"), encoding="utf-8").read().replace("// ---------- 說明：「換我記一個」", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v114_kinds.js"), encoding="utf-8").read() + "// ---------- 說明：「換我記一個」", 1)
CSS += """
.lk0{margin:-6px 0 14px;font-size:16.5px;line-height:1.6;color:#33443c}.lki{display:flex;gap:8px}.lki input{flex:1;min-width:0;min-height:54px;font-size:17px;margin:0}.lki button{flex:none;min-height:54px;font-size:17px;margin:0;padding:8px 16px}
.lkc{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 18px}.lkc button{background:#fff;color:var(--ink);border:1.5px solid #bcd9ca;border-radius:22px;min-height:44px;padding:6px 14px;font-size:16px;font-weight:600;margin:0}
.lkd{background:var(--accent-soft);border-radius:18px;padding:14px 12px 12px}.lkd .l{display:grid;grid-template-columns:1fr 22px 1fr;align-items:center;gap:4px}.lkd .l span{background:#fff;border-radius:12px;padding:8px 10px;font-size:15px}.lkd .l small{display:block;font-size:13.5px;color:var(--muted)}.lkd .l b{display:block;font-size:19px}.lkd .l i{font-style:normal;text-align:center;font-weight:700;color:var(--accent)}.lkd p{margin:9px 0 7px;text-align:center;font-weight:700;color:var(--accent);font-size:16px}.lkd table{width:100%;border-collapse:collapse;background:#fff;border-radius:12px;overflow:hidden;font-size:15px;margin:0}.lkd td,.lkd th{padding:6px 10px;border:0;border-top:1px solid #e3ece7;text-align:left;background:none;color:var(--ink)}.lkd tr:first-child th{border:0;font-weight:700}.lkd td:first-child{color:var(--muted);width:56px}.lkd td b{color:var(--accent)}
.lkm{margin-top:14px;border:1px solid var(--line);border-radius:14px;padding:0 14px}.lkm summary{min-height:48px;display:flex;align-items:center;font-size:16px;font-weight:600;cursor:pointer}.lkm summary::after{content:'＋';margin-left:auto;color:var(--accent)}.lkm[open] summary::after{content:'－'}.lkm[open]{padding-bottom:14px}
.pbo.kbt .pbs{min-height:92vh;min-height:92dvh}.pbo.kbd .pbs{min-height:100%;max-height:100%;border-radius:0}.smp #rkd,.smp #rkd:empty{display:flex;min-height:52px}.smp #rkd:empty::before{content:'打了名稱，會自動換成適合的問題';color:#4a5852;font-size:14.5px}.lkh3{font-size:16.5px;margin:18px 0 8px;border:0;padding:0}
body.first #sng,body.lkmid #sng{display:none}
body.lkmid .vt,body.lkmid #tb3,body.lkmid #wl,body.lkmid #kds,body.lkmid #prow,body.lkall #tp{display:none!important}.lkw h3+.lki{margin-top:0}.lkx{margin:18px 0 0}.lkx .lki{margin-bottom:12px}.lkf{display:flex;align-items:center;gap:10px;background:#fff6dd;border-radius:14px;padding:11px 14px;margin:0 0 14px;font-size:15.5px;line-height:1.5}.lkf span{flex:1}.lkf button{flex:none;margin:0;min-height:44px}
.lkw{margin:14px 0 18px}.lkw[hidden]{display:none}.lkw h3{font-size:17px;margin:0 0 8px;border:0;padding:0}.lkr{display:flex;align-items:stretch;border:1.5px solid #bcd9ca;border-radius:16px;background:#fff;margin:0 0 9px;overflow:hidden}.lkr button{margin:0;background:none;color:var(--ink);border-radius:0;font-weight:400;text-align:left}.lkr .o{flex:1;min-width:0;display:flex;align-items:center;gap:11px;padding:10px 12px;min-height:66px}.lkr .o>i{font-style:normal;font-size:26px;flex:none}.lkr .o span{min-width:0}.lkr .o b{display:block;font-size:16.5px}.lkr .o small{display:block;font-size:14.5px;line-height:1.45;color:#33443c}.lkr .a{flex:none;width:78px;border-left:1.5px solid #dce9e2;color:var(--accent);font-weight:700;font-size:14.5px;text-align:center;padding:4px;line-height:1.35}.lkr .a em{display:block;font-style:normal;font-size:21px;line-height:1.1}
.lkh{background:var(--accent-soft);border-radius:14px;padding:12px 14px;margin:0 0 12px;font-size:16px;line-height:1.6}.lkh b{color:var(--accent)}.lkh .t{display:block;font-size:18px;color:var(--ink)}.lkr{transition:background .6s}.lkr.flash{background:#fff3c9}.fin .ctw{margin-bottom:6px}
"""

# ---------- 說明重寫：用平常的畫面示範，一步只講一個動作
# ("s", 圖, 字)＝有圖的步驟　("t", 字)＝提醒　("w", 字)＝要小心　("h", html)＝表格
HS = [("☕", "「有點想買，但還沒要買」", "先記著，之後自己跳出比較", "滑手機看到一台咖啡機，喜歡，但想再看看。這時候先記下來就好，不用急著決定。過幾天又看到另一台，也記下來，網站就直接告訴你：<b>便宜 3,000 元，不過不能打奶泡</b>。", [
   ("s", "b1", "又看到一台？在「你在看的」按<b>「＋」</b>記下來。"), ("s", "b2", "兩台自動排在一起，差在哪，最上面直接寫給你看。")],
   ["打「咖啡機」會問能不能打奶泡，打「手機」會問空機還是綁約。<b>不用自己想要比什麼</b>。", "冷氣、包包、車子、腳踏車，連健身房、搬家的報價，都能這樣比。", "分期 0 利率可以分幾期、要哪家銀行的卡，也能記下來一起比。", "拿不定主意？把比較表傳給家人，請他幫你選。"], ("☕ 記一個想買的", "a")),
 ("🏨", "「訂飯店，看到眼花」", "每個網站的價格，換成每人每晚", "要去大阪，分頁開了一堆。這間寫每晚的錢，那間寫全部的錢，清潔費還要另外加，根本不知道哪間划算。記進來，全部換成<b>每人每晚多少錢</b>，排在同一張表。", [
   ("s", "f1", "按最下面的「輸入」，打飯店名稱和網站上的價格。"), ("s", "f2", "選網站寫的是<b>全部的錢</b>還是<b>每晚的錢</b>，再選幾晚、幾個人。"), ("s", "f3", "再記一間，就排好了。早餐、離車站多遠也一起看。")],
   ["懶得打字，把飯店頁面截圖，一次選好幾張，會試著幫你填。", "傳給另一半，兩個人看同一張表，一起挑。", "登入會員才有的價格可以標出來，他才不會說「我看到的不是這個價錢」。", "稅金、清潔費填進去，會一起算。"], ("🏨 記一間飯店", "c")),
 ("🏷️", "「寫著特價，是真的便宜嗎？」", "跟你上次看到的價格比", "洗衣精貼著特價 219 元，好像很划算。可是上次看到多少，早就忘了。只要記過一次，下次填今天的價格，馬上告訴你<b>比上次貴 20 元</b>。", [
   ("s", "c1", "在「剛剛記的」點上次記過的東西。沒看到就按<b>「看全部」</b>。"), ("s", "c2", "在黃色框填今天的價格，馬上知道貴還是便宜。")],
   ["全聯、家樂福、好市多各賣多少，都記在同一個東西裡，最便宜的排最前面。", "大包和小包，會換算成一樣的份量再比。", "特價到哪一天也能記，過期會標出來。", "比的是你自己記過的價格，不會自動上網查。所以平常看到，就順手記一下。"], None),
 ("🎁", "「買一送一，還是直接減 50 比較好？」", "店家的活動，直接幫你算", "旁邊寫買一送一，另一家寫現省 50 元，站在貨架前算半天。點一下活動，<b>平均一份多少錢</b>就出來了。", [
   ("s", "e1", "填好價格，點<b>「有優惠嗎？」</b>，選店家的活動。"), ("s", "e2", "平均一份多少錢，下面直接算好。")],
   ["買幾送幾、第二件打折、打幾折、直接減多少錢、任選幾件，都能算。", "價格填標籤上寫的就好，不用自己先除。"], None),
 ("🛒", "「家裡還缺什麼？」", "一張清單，全家都能加", "出門買東西前在群組問一圈，訊息一下就被洗掉，回家才發現買了兩包一樣的。列成一張清單，<b>大家用自己的手機加，誰買了也看得到</b>。", [
   ("s", "h1", "按<b>「想買清單」</b>，點開一張清單。"), ("s", "h2", "打要買的東西，按<b>「先加進清單」</b>。"), ("s", "h3", "按<b>「找人一起用」</b>，用 LINE 把連結傳給家人。")],
   ["看到價格就記在清單上，會標出哪裡最便宜。", "買好了按「我買了」，別人就不會重複買。", "可以分好幾張，例如「家裡常買的」「日本要買的」「露營要帶的」。", "家人只看得到這張清單，看不到你其他的紀錄。"], ("🛒 打開我的清單", "d")),
 ("✈️", "「在日本逛藥妝，這樣是多少台幣？」", "匯率、含稅、退稅一起算", "標價 5,980 日圓，要換匯率、還要想含不含稅，後面的人又在排隊。選好日圓，<b>大約多少台幣直接寫出來</b>。", [
   ("s", "g1", "填價格時，把旁邊的「元」換成<b>「日圓」</b>。"), ("s", "g2", "選標價是含稅還是未稅，下面就是大約的台幣。")],
   ["會退稅的，勾「這個會退稅」；刷卡的，勾「海外刷卡」，手續費也算進去。", "跟台灣記過的同一個東西比，就知道值不值得搬回來。", "韓元、美元、泰銖也可以，匯率每天更新。", "能不能退稅、退多少，還是以店家和退稅單為準。"], None)]
HW = [("📷", "不想打字，用拍的", "拍價格標籤，或選截圖", [
   ("s", "d1", "按最下面的<b>「📷 拍標價」</b>，靠近一點拍。"), ("s", "d2", "<b>點一下照片上的價格</b>，就幫你填好。看一下對不對，再存起來。"), ("s", "d3", "網購的先截圖，再按「輸入」→<b>「選截圖」</b>。"),
   ("t", "第一次要先下載大約 20 MB，建議連 Wi-Fi。字太小、反光、手寫的常常讀不到，直接打比較快。")], None),
 ("🔄", "換手機、用電腦，紀錄還在嗎？", "做一次，以後兩邊都一樣", [
   ("p", "紀錄只放在你現在這支手機。清除瀏覽紀錄、換手機就會不見，所以建議做一次同步。"),
   ("s", "i1", "在有紀錄的這支手機，按最上面的<b>「🔄 同步」</b>。"), ("s", "i2", "按<b>「複製配對碼」</b>，用 LINE 傳給自己。"), ("s", "i3", "到另一支手機或電腦打開這個網站，一樣按「🔄 同步」，再按<b>「貼上另一邊的配對碼」</b>。"),
   ("w", "配對碼就像家裡的鑰匙，不要傳給別人。弄丟了，我們也沒辦法幫你找回來。"), ("t", "從 LINE 打開的網頁，和手機桌面的圖示，紀錄是分開的，也要這樣做一次。")], ("🔄 現在同步", "s")),
 ("✏️", "記錯了，想改或刪掉", "剛按錯也能復原", [
   ("s", "j1", "點那個東西，再點要改的那個價格。"), ("s", "j2", "按<b>「修改」</b>重新填，或按「刪除」。"), ("t", "分錯類了？點那個東西，在最上面按「換分類」。"), ("t", "剛存好、剛刪掉的，畫面上會出現「復原」，馬上按就會回來。")], None),
 ("🧮", "第二件 6 折，其實是平均 8 折", "買東西常用的換算", [
   ("h", "<table><tr><th>店家寫的</th><th>平均一件</th></tr><tr><td>買一送一</td><td>5 折</td></tr><tr><td>買二送一</td><td>約 67 折</td></tr><tr><td>買三送一</td><td>75 折</td></tr><tr><td>第二件半價</td><td>75 折</td></tr><tr><td>第二件 6 折</td><td>8 折</td></tr></table><table><tr><th>重量、容量</th><th>等於</th></tr><tr><td>1 台斤</td><td>600 公克（16 兩）</td></tr><tr><td>1 兩</td><td>37.5 公克</td></tr><tr><td>1 公斤</td><td>約 1.67 台斤</td></tr><tr><td>1 公升</td><td>1,000 毫升</td></tr></table>"),
   ("t", "大包裝不一定比較便宜，小包裝特價時常常更划算。用不完、放到過期，也是浪費。")], None)]
HW1 = [("s", "a1", "按最下面的<b>「✏️ 輸入」</b>。用電腦的話，按「手動記一筆」。"), ("s", "a2", "只要填兩格：<b>這是什麼、多少錢</b>。再按「存起來」。其他問題都可以先跳過。"), ("s", "a3", "存好了。回到首頁，就在這裡。")]
_p114 = post36
def post36():
    import shutil, json
    _p114()
    src = os.path.join(os.path.dirname(os.path.abspath(globals().get("__file__", "s6/x"))), "guide"); dst = os.path.join(OUT, "guide"); os.makedirs(dst, exist_ok=True)
    GS114 = json.load(open(os.path.join(src, "size.json")))
    def steps(L):
        o = ""; n = 0; N = sum(x[0] == "s" for x in L)
        for x in L:
            if x[0] == "s":
                n += 1; f = x[1] + ".webp"; q = os.path.join(src, f); im = ""
                if os.path.exists(q):
                    z = GS114[x[1]]; shutil.copy(q, dst); im = f'<img src="guide/{f}" width="{z[0]//2}" height="{z[1]//2}" loading="lazy" alt="{re.sub("<.*?>", "", x[2])}">'
                o += f'<div class="hs1"><p class="hsp">{f"<i>{n}</i>" if N > 1 else ""}<span>{x[2]}</span></p>{im}</div>'
            elif x[0] == "p": o += f'<p class="hsl">{x[1]}</p>'
            elif x[0] == "h": o += f'<div class="hsh">{x[1]}</div>'
            else: o += f'<p class="{"hsw" if x[0] == "w" else "hst"}"><i>{"⚠️" if x[0] == "w" else "💡"}</i><span>{x[1]}</span></p>'
        return o
    go = lambda b: f'<button type="button" class="full gdb" data-gdg="{b[1]}">{b[0]}</button>' if b else ""
    dt = lambda ic, t, h, bd, op="": f'<details class="qa hwq"{op}><summary><i>{ic}</i><span><h2>{t}</h2><small>{h}</small></span></summary><div>{bd}</div></details>\n'
    o = '<h2 class="qah">什麼時候會用到比價筆記？</h2><p class="qas">你可能也遇過這些時候。點開看看，它可以怎麼幫你。</p>'
    for ic, t, h, ld, L, M, b in HS: o += dt(ic, t, h, f'<p class="hsl">{ld}</p><p class="hsk">怎麼用</p>{steps(L)}<p class="hsk">還可以這樣</p><div class="hsm">' + "".join(f"<p><i>✓</i><span>{m}</span></p>" for m in M) + "</div>" + go(b))
    o += f'<h2 class="qah">怎麼開始？先記一個就會了</h2><p class="qas">不用註冊、不用下載。打開就能記。</p><section class="gd">{steps(HW1)}{go(("✏️ 換我記一個", "a"))}</section><h2 class="qah">常遇到的問題</h2>'
    for ic, t, h, L, b in HW: o += dt(ic, t, h, steps(L) + go(b))
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read(); i = s.index('<h2 class="qah">'); j = s.index("</article>", i)
    open(p, "w", encoding="utf-8").write(s[:i] + o + s[j:])
CSS += """
.gq[data-g=i]{order:0}.gqs.big .gq[data-g=i]{order:3}
.gd{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 16px;margin:0 0 20px}article .gdh{display:block;margin:0 0 16px;padding:0;border:0;font-size:19.5px;line-height:1.45}article .gdh::before{display:none}
.hs1{margin:0 0 26px}article .hsp{display:flex;gap:11px;align-items:flex-start;margin:0 0 11px;font-size:17px;line-height:1.6;color:var(--ink)}.hsp i{flex:none;width:30px;height:30px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:16px;margin-top:-1px}.hsp span,.hst span,.hsw span{flex:1;min-width:0}.hsp b{color:#0b5f45}.hs1 img{display:block;width:100%;max-width:330px;height:auto;margin:0 auto;border:6px solid #22332c;border-radius:22px}
article .hsl{margin:2px 0 18px;font-size:16.5px;line-height:1.65}article .hsl b{color:#0b5f45}article .hsk{display:inline-block;margin:0 0 14px;padding:4px 13px;border-radius:99px;background:#e3f2ea;color:#0b5f45;font-weight:700;font-size:15.5px}.hsm{margin:0 0 14px}article .hsm p{display:flex;gap:10px;align-items:flex-start;margin:0 0 11px;font-size:16.5px;line-height:1.6;color:var(--ink)}.hsm i{flex:none;font-style:normal;color:var(--accent);font-weight:700}.hsm span{flex:1;min-width:0}.gd+.qah{margin-top:26px!important}article .hst,article .hsw{display:flex;gap:9px;align-items:flex-start;margin:0 0 10px;padding:12px 13px;border-radius:13px;background:#f3f8f5;font-size:16px;line-height:1.6;color:var(--ink)}.hst i,.hsw i{flex:none;font-style:normal}article .hsw{background:#fff3cf}.hsh table{width:100%;margin:0 0 16px;font-size:16px}
.gdb{min-height:54px;font-size:17px;margin:8px 0 4px}article .qa.hwq>div{padding:16px 15px}@media(min-width:700px){.hs1{display:grid;grid-template-columns:1fr 330px;gap:20px;align-items:start}}
"""
