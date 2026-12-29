# v67：我的同步（比價＋旅遊分帳）與短網址備份
import json as _j67
_d67 = os.path.dirname(os.path.abspath(__file__))
_cfg67 = _j67.load(open(os.path.join(_d67, "firebase_config.json"), encoding="utf-8"))
_js67 = open(os.path.join(_d67, "v67_sync.js"), encoding="utf-8").read().replace("@CFG@", _j67.dumps({k: _cfg67[k] for k in ("apiKey", "projectId")}))
rep67 = rep58
# 可以同步的工具：以後多一個，加在這裡，首頁小卡就會跟著多一個
SYNC_TOOLS = ["🧳 旅遊分帳", "📒 比價"]
_SHEET = '<div id="syo" hidden><div id="sys" role="dialog" aria-modal="true" aria-labelledby="syt"></div></div>'
_CARD = '<div class="syc" id="syc"></div>'
def _tag(me): return _js67.replace("@ME@", me) + "\n"
# ---- 比價
S56["script"] = _tag("price") + S56["script"]
rep67("body", '<h3>💾 先存一份，以後都叫得回來</h3>', _CARD + '<h3 class="bk0">💾 先存一份，以後都叫得回來</h3>')
rep67("body", '<p class="sub" style="margin:0">你記的價格', '<p class="sub bk0" style="margin:0">你記的價格')
rep67("body", '<p class="sub" style="margin:8px 0 0">傳一份到自己的 LINE', '<p class="sub bk0" style="margin:8px 0 0">傳一份到自己的 LINE')
rep67("body", '你記的價格只放在這支手機裡，我們這邊沒有。<b>', '沒有開同步的話，價格只放在這支手機裡。<b>')
rep67("body", '之後點開那則訊息，價格就會全部回來，可以接著比。</p>', '之後點開那則訊息，價格就會全部回來，可以接著比。備份會先在手機上鎖再放到雲端，只有那個連結打得開。</p>')
S56["body"] += _SHEET
rep67("script", "async function unpack(t){", """let KE='';async function unpack(t){KE='';const kk=String(t||'').match(/[#&]k=([\\w-]{16})(?![\\w-])/);if(kk)try{t='#b='+await SY.shortGet(kk[1])}catch(e){KE=e.c==='net'?'net':'x';return null}
""")
rep67("script", "async function fromHash(){if(!/[#&][bsc]=[0-3]/.test(location.hash))return;", "async function fromHash(){const kh=/[#&]k=[\\w-]{16}/.test(location.hash);if(!kh&&!/[#&][bsc]=[0-3]/.test(location.hash))return;if(kh)pbOpen('正在找回紀錄…','<p>請等一下。</p>');")
rep67("script", "else pbOpen('找回以前的紀錄','<p>這個連結不完整", "else if(KE==='net')pbOpen('現在連不上網路','<p>紀錄還在，等有網路時，再點一次那個連結就好。</p>');else pbOpen('找回以前的紀錄','<p>這個連結不完整")
rep67("script", "async function gotT(t){const l=await unpack(t);if(!l){say(", "async function gotT(t){if(SY.codeIn(t)){pbClose();SY.gotCode(t);return}const l=await unpack(t);if(!l){say(KE==='net'?'現在連不上網路，等一下再貼一次。':")
rep67("script", "async function sendMe(){if(!H.some(r=>r.n||r.p)){say('還沒有紀錄可以傳。');return}const p=PK||await packB();", """// 短網址：備份先上鎖放雲端；沒網路就用原本的長網址
async function shortP(p){if(p.sh)return p;const c=p.url.split('#b=')[1];let h=5381;for(let i=0;i<c.length;i++)h=h*33^c.charCodeAt(i);h=(h>>>0).toString(36)+c.length.toString(36);let s=BK.sh&&BK.sh.h===h?BK.sh.s:'';if(!s)try{s=await Promise.race([SY.shortPut(c),new Promise((_,n)=>setTimeout(()=>n(0),8000))]);BK.sh={h,s};bks()}catch(_){return p}return {...p,sh:1,url:BURL.replace('#b=','#k=')+s}}
async function sendMe(){if(!H.some(r=>r.n||r.p)){say('還沒有紀錄可以傳。');return}let p=PK||await packB();if(SY.on())p={...p,url:SY.link(),me:1};else if(!p.sh){say('正在準備…');p=await shortP(p);PK=p}""")
rep67("script", "👇 點這裡，價格和群組都會回來（照片不會）\\n${p.url}`", "👇 點這裡，價格和群組都會回來（照片不會）\\n${p.url}${p.me?'\\n\\n⚠️ 這是我自己的鑰匙，不要轉傳給別人':''}`")
rep67("script", "if(navigator.share){try{await navigator.share({text:t});bkDone();say('傳好了！換手機時，點那個連結就能找回來。');return}catch(e){if(e.name==='AbortError')return}}", "if(navigator.share){try{await navigator.share({text:t});bkDone();SY.sent();say('傳好了！換手機時，點那個連結就能找回來。');return}catch(e){if(e.name==='AbortError')return;if(e.name==='NotAllowedError'&&!sendMe.n){sendMe.n=1;pbOpen('準備好了',`<p>按下面的按鈕，傳到自己的 LINE。</p><div class=\"ab\"><button type=\"button\" class=\"full\" id=\"ksg\">📤 傳給自己（LINE）</button></div><p class=\"msg gmsg\" role=\"status\"></p>`);$('ksg').onclick=async()=>{await sendMe();sendMe.n=0};return}}}")
rep67("script", "const newN=()=>", "const newN=()=>SY.on()?0:")
rep67("script", "e.textContent=!H.length?'還沒有紀錄。':BK.t?", "e.textContent=!H.length?'還沒有紀錄。':SY.on()?'✓ 已經開了同步，不用另外備份（照片除外）':BK.t?")
rep67("script", "e.className='kst '+(!H.length?'':", "e.className='kst '+(!H.length?'':SY.on()?'ok':")
rep67("script", "if(alone()&&!H.length&&isIOS&&!BK.m)return 'm';", "if(alone()&&!H.length&&isIOS&&!BK.m&&!SY.on())return 'm';")
rep67("script", "存一份比較安心</b>價格只放在這支手機，太久沒打開可能會不見。傳到自己的 LINE，以後點開就全部回來。<br><button type=\"button\" class=\"go\" data-kt=\"go\">📤 傳給自己</button>", "只存在這支手機</b>這些價格不會傳給我們，換手機或清除瀏覽紀錄就可能不見。開了同步，換手機、點桌面圖示都看得到。<br><button type=\"button\" class=\"go\" data-kt=\"sy\">🔄 開始同步</button> <button type=\"button\" class=\"go ghost\" data-kt=\"go\">先傳一份給自己</button>")
rep67("script", "const k=$('tipb').dataset.k;if(b.dataset.kt==='x')", "const k=$('tipb').dataset.k;if(b.dataset.kt==='sy'){SY.start();return}if(b.dataset.kt==='x')")
i = S56["script"].index("function openMove(){"); j = S56["script"].index("\n", i)
S56["script"] = S56["script"][:i] + "function openMove(){SY.paste()}" + S56["script"][j:]
rep67("script", "先點這個按鈕，把你記過的價格複製起來，等一下會用到<br><button type=\"button\" data-kc=\"1\">📋 複製我記的價格</button>", "先點這個按鈕複製配對碼，等一下用它把記過的價格帶過去<br><button type=\"button\" data-kc=\"1\">📋 複製配對碼</button>")
rep67("script", "第一次打開時，照畫面點<b>「貼上」</b>，記過的價格就會出現", "第一次打開時，按<b>「有，幫我找回來」</b>再貼上，記過的價格就會出現，以後兩邊也會自動一樣")
i = S56["script"].index("else if(d.kc){"); j = S56["script"].index("\n", i)
print("v67 kc:", S56["script"][i:j][:60])
S56["script"] = S56["script"][:i] + "else if(d.kc){b.disabled=true;b.textContent='正在準備…';const o=await SY.copyHome();b.disabled=false;b.textContent=o?'✓ 複製好了，繼續下一步':'📋 沒有成功，再按一次'}" + S56["script"][j:]
rep67("script", "this.textContent='再按一次確認全部清除'", "this.textContent=SY.on()?'兩邊都會清掉，再按一次確認':'再按一次確認全部清除'")
_s = S56["script"]; k = len(_s)
S56["script"] = _s[:k] + r"""
// ---- 我的同步：比價怎麼整理、怎麼放回來
{const noP=l=>l.map(r=>{delete r.img;delete r.ph;delete r.ocr;return r}),clean=l=>{const h=H;H=[];try{return noP(impList(l))}finally{H=h}};window.syDraw=on=>{document.body.classList.toggle('syon',on);keepSt();if($('tipb').dataset.k==='c'&&SY.on())tips()};
SY.init({clean,
 // 第一次合在一起：同一筆只留一份，同名的商品併成同一個
 first(L,R){const kk=r=>r.gp?'g|'+r.n:Math.round(r.t/1000)+'|'+r.n+'|'+r.p,ids=new Set(R.map(r=>r.id)),by=new Map(L.filter(r=>!ids.has(r.id)).map(r=>[kk(r),r])),ph=new Set(H.filter(r=>r.ph||r.img).map(r=>r.id)),dl=new Set(),R2=[];R.forEach(r=>{const o=L.some(x=>x.id===r.id)?null:by.get(kk(r));if(o&&ph.has(o.id))return;if(o)dl.add(o.id);R2.push(r)});const L2=L.filter(r=>!dl.has(r.id)),nm={},to={};L2.forEach(r=>{if(r.n&&!r.gp)nm[nkey(r.n)+'|'+gR(r)]=r.pid});R2.forEach(r=>{const p=!r.gp&&r.n&&nm[nkey(r.n)+'|'+gR(r)];if(p&&p!==r.pid&&!to[r.pid])to[r.pid]=p});return {L:L2,R:R2.map(r=>to[r.pid]?{...r,pid:to[r.pid]}:r)}},
 apply(M){const c=new Set(clean(H.filter(r=>!r.dr)).map(r=>r.id)),old=new Map(H.map(r=>[r.id,r])),m=new Set(M.map(r=>r.id)),keep=H.filter(r=>!c.has(r.id)&&!m.has(r.id));H.forEach(r=>{if(c.has(r.id)&&!m.has(r.id)&&r.ph)phDel(r.id)});M.forEach(r=>{const o=old.get(r.id);keep.push(o?{...o,...r}:{...r,img:'',ph:0,ocr:''})});H=keep;hsave();keepSt();tips()}})}
""" + _s[k:]
# ---- 旅遊分帳
S50["script"] = _tag("split") + S50["script"]
rep50("body", '<div id="importbox"></div>', '<div class="syc" id="syn" hidden></div><div id="importbox"></div>')
rep50("body", '<p class="msg" id="smsg"></p>', '<p class="msg" id="smsg"></p>' + _CARD)
S50["body"] += _SHEET
rep50("script", '<span class="dot"></span>只存在這支手機</span>', """<span class="dot"></span>'+(SY.on()?'已同步':'只存在這支手機')+'</span>""")
rep50("script", "<li>這本只存在這支手機，<strong>刪了就找不回來</strong></li>", "<li>${SY.on()?'同步的另一邊也會一起刪掉，':'這本只存在這支手機，'}<strong>刪了就找不回來</strong></li>")
_s = S50["script"]; k = _s.rindex("joinLink();checkImport();draw();startSync();") + len("joinLink();checkImport();draw();startSync();")
S50["script"] = _s[:k] + r"""
// ---- 我的同步：分帳怎麼放回來（共編帳本只記是哪一本，內容還是從共編那邊拿）
window.syDraw=()=>{const S=T();if(S&&!S.cloud)setTag()};
SY.init({apply(M){const c=D.cur,cl=T(),old=new Map(D.trips.map(t=>[t.id,t])),was=cl&&cl.cloud,out=[];M.forEach(t=>{const o=old.get(t.id);if(!o){out.push(migrate(JSON.parse(JSON.stringify(t))));return}if(t.cloud){if(!o.cloud){o.cloud=t.cloud;if(t.own)o.own=1}}else if(!o.cloud){Object.assign(o,JSON.parse(JSON.stringify(t)))}out.push(o)});
 const idx=new Map(D.trips.map((t,i)=>[t.id,i]));out.sort((a,b)=>(idx.has(a.id)?idx.get(a.id):-1)-(idx.has(b.id)?idx.get(b.id):-1)||(b.t||0)-(a.t||0));D.trips.forEach(t=>{if(!t.cloud&&!t.members.length&&!t.exp.length&&(t.name!=='我的第一趟旅程'||!out.length))out.unshift(t)});if(!out.length)out.push(newTrip('我的第一趟旅程'));
 D.trips=out;if(!out.some(t=>t.id===c)){const a=was&&out.find(t=>t.cloud===was);D.cur=(a||out[0]).id}B0=new Map(D.trips.map(t=>[t.id,JSON.stringify(t)]));try{localStorage.setItem(KEY,JSON.stringify(D))}catch(_){}
 if(D.cur!==c||T().cloud!==was)reopen();else{if(editId&&!T().exp.some(x=>x.id===editId))resetForm();draw()}}});
""" + _s[k:]
CSS += """.tile.th-sync{--th:#2563b8;--th-soft:#e8f0fb;display:block;text-align:left;min-height:0;padding:13px 16px;margin:16px 0 6px;background:linear-gradient(135deg,#eaf2fd,#fff 75%)}.tile.th-sync .hd{display:flex;align-items:center;gap:12px}.tile.th-sync .ico{font-size:22px;flex:none;margin:0;background:#fff}.tile.th-sync .tx{flex:1;min-width:0}.tile.th-sync .tx small{display:block;margin:0;font-size:15px;color:#2458a0;font-weight:700}.tile.th-sync .tx b{display:block;margin:0;font-size:18px;line-height:1.4}.tile.th-sync .ds{display:block;margin:7px 0 0;font-size:16px;line-height:1.65;color:#33423b}.tile.th-sync .ds b{display:inline;font-size:inherit;margin:0}.tile.th-sync .ft{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;margin-top:9px;font-size:15px}.tile.th-sync .ft span{background:#fff;border-radius:99px;padding:3px 10px;color:#33423b}.tile.th-sync .ft em{margin-left:auto;font-style:normal;font-weight:700;color:#fff;background:#2563b8;border-radius:12px;padding:9px 15px}.tile.th-sync.has{--th:#c96a00;background:linear-gradient(135deg,#fff3e0,#fff 75%)}.tile.th-sync.has .tx small{color:#8a4a00}.tile.th-sync.on .ds,.tile.th-sync.on .ft{display:none}.tile.th-sync.on .tx b{font-size:17px}.th-sync{--th:#2563b8;--th-soft:#e8f0fb}
.sywhy{background:#e8f0fb;border-radius:16px;padding:14px 16px;margin:0 0 16px}.sywhy b{font-size:18px}.sywhy p{margin:8px 0 0}.syq{float:right;font-size:15.5px;padding:4px 0 4px 10px}.sygo{display:grid;gap:10px;margin:12px 0}.sygo a,.sylk a{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:52px;padding:10px 16px;border-radius:14px;background:#e3f2ea;color:#0b5f45;font-weight:700;text-decoration:none}.sylk{display:grid;gap:10px}.sylk small{font-weight:400;color:#4d5a54;font-size:15px}
.sypic{display:block;width:100%;max-width:460px;height:auto;margin:10px auto}.sytb{width:100%;border-collapse:collapse}.sytb td,.sytb th{border-top:1px solid #dde5e0;padding:10px 6px;text-align:left;vertical-align:top}.sytb tr:first-child th{border-top:0}
.syon .bk0,.syon #ksend{display:none}#syo{position:fixed;inset:0;background:rgba(10,20,15,.55);z-index:70;display:flex;align-items:flex-end;justify-content:center}#syo[hidden],.syc[hidden]{display:none}
#sys{background:#fff;color:#1b2b25;width:100%;max-width:520px;border-radius:24px 24px 0 0;padding:16px 18px calc(26px + env(safe-area-inset-bottom,0px));max-height:88vh;overflow-y:auto;font-size:17px;line-height:1.65}@media(min-width:620px){#syo{align-items:center}#sys{border-radius:24px}}
.syh{display:flex;align-items:flex-start;gap:10px;margin-bottom:6px}.syh h2{flex:1;font-size:21px;line-height:1.4;margin:0;padding:6px 0 0;border:0}.syh button{flex:none;width:44px;height:44px;padding:0;background:#eef1ef;color:#1b2b25;font-size:17px;border-radius:12px}#sys p{margin:10px 0}#sys p:empty{display:none}
#sys .full,#sys .ghost,#sys .plain{display:block;width:100%;min-height:50px;margin:10px 0 0;font-size:17px}.syc{background:#eef6f1;border-radius:16px;padding:14px 16px;margin:18px 0;font-size:16px;line-height:1.6}.syc>b{font-size:18px}.syc p{margin:6px 0 10px}.syb{display:flex;flex-wrap:wrap;gap:8px}.syb button{min-height:46px}.syc .sys.ok{color:#1b6b3a;font-weight:700}.syc .sys.no{color:#9a4a00;font-weight:700}.syc .syw,#sys .syw{color:#8a4a00}
.syt{display:flex;gap:11px;margin:13px 0}.syt i{font-style:normal;flex:none;width:30px;height:30px;border-radius:50%;background:#1f6b45;color:#fff;font-weight:700;display:grid;place-items:center}.syt b{display:block;padding-top:1px}.syt span{color:#4d5a54;font-size:16px}#sys .synt{background:#f3f5f3;border-radius:14px;padding:11px 14px;font-size:15.5px;margin-top:16px}#sys .sysm{font-size:15.5px;color:#4d5a54;margin-top:16px}.syp{width:100%;font-size:16px;padding:10px;border:1px solid #b9c6bf;border-radius:12px;word-break:break-all}#sys .symsg{font-weight:700;color:#8a4a00}
.syd{display:flex;justify-content:space-between;gap:10px;border-top:1px solid #dde5e0;padding:10px 2px}.syg{display:grid;grid-template-columns:1fr auto 1fr;gap:8px;align-items:center;text-align:center;margin:14px 0}.syg div{border:1px solid #cfdad4;border-radius:15px;padding:11px 6px;font-size:16px}.syg b{display:block}
"""
_HUB = open(os.path.join(_d67, 'v67_hub.html'), encoding='utf-8').read()
_p66 = post36
def post36():
    _p66()
    U = SITE_URL.rstrip("/") + "/"; ti = "🔄 我的紀錄（台灣生活小工具）"; de = "點開，記過的帳和價格就會回來。這是你自己的鑰匙，不要傳給別人。"
    open(os.path.join(OUT, "my.html"), "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{ti}</title><meta name="description" content="{de}"><meta name="robots" content="noindex"><meta property="og:type" content="website"><meta property="og:title" content="{ti}"><meta property="og:description" content="{de}"><meta property="og:image" content="{U}og-home.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{U}my"><meta name="twitter:card" content="summary_large_image"><script>location.replace("sync.html"+location.hash)</script></head><body><p><a href="sync.html" onclick="this.href+=location.hash">打開我的紀錄</a></p></body></html>''')
    h = page("我的同步｜換手機、桌面圖示，紀錄都一樣", "旅遊分帳和比價記過的東西，在網頁、手機桌面圖示和新手機上都看得到同一份。配對一次就好，不用註冊。", "sync.html", _HUB.replace("@SHEET@", _SHEET))
    h = h.replace("<!-- ADSENSE_HEAD -->", f'<meta property="og:image" content="{U}og-home.png"><!-- ADSENSE_HEAD -->', 1); i = h.rindex("</body>"); h = h[:i] + "<script>" + _js67.replace("@ME@", "hub") + "\nSY.init({});</script>" + h[i:]
    open(os.path.join(OUT, "sync.html"), "w", encoding="utf-8").write(h)
    f = os.path.join(OUT, "index.html"); s = open(f, encoding="utf-8").read(); i = s.index('<section class="group">')
    s = s[:i] + '<a class="tile th-sync" id="tsync" href="sync.html"><span class="hd"><span class="ico">🔄</span><span class="tx"><small>我的同步</small><b id="tsb">換手機，記過的東西都還在</b></span></span><span class="ds" id="tsd">你記的東西只存在手機裡，不會傳給我們。開了同步，換到哪裡都看得到。目前可同步：</span><span class="ft">' + "".join(f"<span>{x}</span>" for x in SYNC_TOOLS) + '<em id="tsg">看怎麼用 ›</em></span></a>' + s[i:]
    i = s.rindex("</body>"); s = s[:i] + """<script>(function(){function g(k){try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}}var $=function(i){return document.getElementById(i)},c=$('tsync');if(!c)return;if(g('twtools:sy')){c.classList.add('on');$('tsb').textContent='✓ 已開啟，紀錄會自動一樣 ›';return}
var h=g('twtools:uph'),t=g('twtools:trips'),p={},n=0,m=0;if(Array.isArray(h))h.forEach(function(r){if(r&&!r.gp&&!r.dr&&(r.n||r.p)&&!p[r.pid||r.id]){p[r.pid||r.id]=1;n++}});if(t&&Array.isArray(t.trips))t.trips.forEach(function(x){if(x&&!x.cloud&&x.exp&&x.exp.length)m++});if(n+m){c.classList.add('has');$('tsb').textContent='你記了 '+[m?m+' 本帳':'',n?n+' 種商品':''].filter(Boolean).join('、')+'，只存在這裡';$('tsd').innerHTML='換手機或清除瀏覽紀錄，就可能不見。開了同步，換到哪裡都看得到。目前可同步：';$('tsg').textContent='開始同步 ›'}})()</script>""" + s[i:]
    open(f, "w", encoding="utf-8").write(s)
    f = os.path.join(OUT, "sitemap.xml"); s = open(f, encoding="utf-8").read(); k = f"  <url><loc>{U}about.html</loc>"; assert s.count(k) == 1
    open(f, "w", encoding="utf-8").write(s.replace(k, f"  <url><loc>{U}sync.html</loc><lastmod>{TODAY}</lastmod></url>\n" + k))
    f = os.path.join(OUT, "privacy.html"); s = open(f, encoding="utf-8").read()
    def r(a, b):
        nonlocal s
        assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    r("只有下面兩種情況", "只有下面四種情況"); r("<b>開啟旅遊分帳的多人共編</b>、<b>送出意見回饋</b>", "<b>開啟旅遊分帳的多人共編</b>、<b>找人一起用想買清單</b>、<b>使用「我的同步」或傳比價備份給自己</b>、<b>送出意見回饋</b>"); r("這兩件事都由你自己決定", "這些都由你自己決定")
    r("<h2>意見回饋</h2>", """<h2>我的同步、比價的短網址備份</h2><ul>
<li><b>什麼時候：</b>你按下「開始同步」複製配對碼，或在比價筆記按「傳給自己（LINE）」之後。沒有按就不會放到雲端。</li>
<li><b>目的：</b>讓你在網頁、手機桌面圖示和新手機上，都看得到同一份紀錄。</li>
<li><b>放了哪些資料：</b>旅遊分帳的帳本（名字、花費、備註）和比價記過的商品、價格、店家、網址和想買清單。開了「我的同步」時，比價拍了但<b>還沒填完</b>的照片也會上鎖、暫時放上去，方便你在別的地方接著填；填完、刪掉，或放超過 30 天後，下次打開比價時就會清掉。已經填好的照片不會放上去。另外會有更新時間，以及 Firebase 自動產生的匿名代號。</li>
<li><b>誰看得到：</b>資料會先在你的手機上鎖（加密）才送出，鑰匙只在配對碼或備份連結裡，不會傳給我們，所以站長也打不開。拿到配對碼或連結的人就能看到，請不要傳給別人。</li>
<li><b>存在哪裡、存多久：</b>存在 Google Firebase 雲端，伺服器可能在台灣以外的地方。「我的同步」可以自己到「更多」→「停止同步」，選「全部停止，並刪掉雲端的紀錄」；短網址備份會保留到你要求刪除，或本服務結束為止。</li>
<li><b>不使用會怎樣：</b>一樣可以記帳和比價，紀錄只存在你的裝置裡。</li></ul>
<h2>找人一起用想買清單</h2><ul>
<li><b>什麼時候：</b>你在想買清單按「找人一起用」做好連結，或點了別人的連結按「加入」之後。</li>
<li><b>目的：</b>讓一起用的人看到同一張清單。</li>
<li><b>放了哪些資料：</b>那一張清單的名稱、要買的東西、放進清單的價格和店家、買了什麼，以及你填的名字和最近的更新。照片、其他清單和其他價格都不會放上去。另外會有更新時間，以及 Firebase 自動產生的匿名代號。</li>
<li><b>誰看得到：</b>有連結的人都能看和修改。內容會先上鎖（加密）才送出，鑰匙只在連結裡，站長也打不開。</li>
<li><b>存在哪裡、存多久：</b>存在 Google Firebase 雲端，伺服器可能在台灣以外的地方。做連結的人可以隨時按「停止一起用」，雲端的內容會清空，連結也會失效；已經加入的人，手機裡會留著自己的一份。自己不想用了，可以按「退出這張清單」。</li>
<li><b>不使用會怎樣：</b>清單一樣可以自己用，只存在你的裝置裡。</li></ul>
<h2>意見回饋</h2>""")
    r("使用旅遊分帳的多人共編時使用。", "使用旅遊分帳的多人共編、我的同步、一起用的想買清單，或比價的短網址備份時使用。")
    r("並附上共編連結，或說明是哪一則回饋", "並附上共編連結、清單連結、備份連結，或說明是哪一則回饋")
    open(f, "w", encoding="utf-8").write(s)

rep67("article", "<h2>懶得打字，可以試試拍照</h2>", "<h2>網頁和手機桌面圖示，紀錄怎麼變一樣？</h2><p>從 LINE 連結打開的網頁，和手機桌面圖示打開的，紀錄是分開的。用「我的同步」配對一次，以後在哪邊記都會自動一樣，旅遊分帳也會一起同步。</p><ul><li><b>第 1 步</b>：在有紀錄的那一邊，到「記價格」往下滑，按「開始同步」，再按「複製配對碼」。</li><li><b>第 2 步</b>：打開另一邊，按「我有配對碼，貼上」，再按「合在一起」。兩邊的都會留著，不會少。</li><li><b>第 3 步</b>：把配對碼傳給自己的 LINE。以後換手機，點那則訊息的連結就會全部回來。</li><li>配對碼就是鑰匙：紀錄會先在手機上鎖再放到雲端，我們也打不開。不要傳給別人；弄丟了，我們也沒辦法幫你找回來。照片不會同步。</li></ul><h2>懶得打字，可以試試拍照</h2>")
rep50("article", "<h2>怎麼用最快？</h2>", "<h2>網頁和手機桌面圖示，帳本怎麼變一樣？</h2><p>從 LINE 連結打開的網頁，和手機桌面圖示打開的，帳本是分開的。往下滑到「我的同步」，按「開始同步」複製配對碼，再到另一邊按「我有配對碼，貼上」，以後兩邊都會自動一樣，比價記的價格也會一起同步。配對碼是你自己的鑰匙，不要傳給別人；要跟朋友一起記帳，請用「多人共編」的連結。</p><h2>怎麼用最快？</h2>")
# 舊文字補上同步和備份，隱私說法要一致
rep67("article", "紀錄只存在你的手機或電腦裡，不會傳到本站。太久沒打開", "沒有開同步或傳備份的話，紀錄只存在你的手機或電腦裡，不會傳給我們。太久沒打開")
rep67("article", "資料就在那個連結裡，不要傳給別人。", "備份會先上鎖再放到雲端，有那個連結的人才打得開，不要傳給別人。沒有網路時，資料會直接放在連結裡。")
rep50("article", "還沒開共編的帳本存在你這支手機的瀏覽器裡，換手機、清除瀏覽器資料，或很久沒打開，都可能會不見。", "還沒開共編的帳本存在你這支手機的瀏覽器裡，換手機、清除瀏覽器資料，或很久沒打開，都可能會不見。開「我的同步」，換手機也找得回來。")
_p67 = post36
def post36():
    _p67()
    for fn, a, b in (("index.html", "只有你開啟旅遊分帳的「多人共編」，或送出意見回饋時，那些內容才會傳到雲端。", "只有你開啟旅遊分帳的「多人共編」、用「我的同步」或傳備份給自己，或送出意見回饋時，內容才會傳出去。「我的同步」和備份會先上鎖，我們打不開。"),
                     ("unit-price.html", "下次打開也會記得你填的數字（只存在", "下次打開也會記得你填的數字（沒開同步或傳備份時，只存在")):
        f = os.path.join(OUT, fn); s = open(f, encoding="utf-8").read(); assert s.count(a) == 1, (fn, s.count(a)); open(f, "w", encoding="utf-8").write(s.replace(a, b))
rep67("article", '拍標價；網購的按「選截圖」，再<b>點一下照片上你要的價格</b>，就會幫你填好，標籤上的名稱看得清楚也會一起填。', '拍標價，再<b>點一下照片上你要的價格</b>，就會幫你填好，標籤上的名稱看得清楚也會一起填。網購的按「選截圖」，會自動試著填，不用點。')
