# v95：存完以後的路重排：剛剛記的、接下來想做什麼、沒名稱先問、範例搬到自己的、同步第二步說清楚
import re
def rep95(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
def reb95(a, b, n=1):
    assert S56["body"].count(a) == n, (S56["body"].count(a), a[:90]); S56["body"] = S56["body"].replace(a, b)
reb95('<div id="hi" hidden>', '<div class="syc jsy" id="jsy" hidden></div><div class="prv" id="prv" hidden><b>⚠️ 這是無痕視窗</b><p>關掉以後，這裡記的都會清空。先同步一份，之後才找得回來。</p><button type="button" data-sy="start">🔄 先同步一份</button></div><div id="hi" hidden>')
reb95('<div id="vcmp" hidden><div id="cmc"></div>', '<div class="jr" id="jr" hidden></div><div id="vcmp" hidden><div id="cmc"></div>')
# 高單價：店家換成適合的，不跟不同的東西說「有更便宜的」
rep95("const SGT={", "const zKM=new Map(),ZC={'汽車':'zcar','機車':'zcar','精品包':'zlux','精品':'zlux','珠寶':'zlux','手錶':'zlux','冷氣':'zapp','冰箱':'zapp','洗衣機':'zapp','電視':'zapp','家電':'zapp','吸塵器':'zapp'};function stK(x){const n=x.kd&&x.kd!=='-'?'='+x.kd:String(x.n||'');if(!zKM.has(n)){if(zKM.size>3000)zKM.clear();zKM.set(n,ZC[n[0]==='='?n.slice(1):kdG(n)]||'')}return zKM.get(n)}\nconst SGT={zcar:['經銷商','展示中心','中古車商','8891'],zlux:['專櫃','品牌官網','免稅店','Outlet','代購','蝦皮'],zapp:['全國電子','燦坤','好市多','家樂福','momo','PChome'],")
rep95("const sc=(i==='q'?recSc(x):S.sc)||''", "const sc=(i==='q'?stK(x)||recSc(x):S.sc)||''")
rep95("hs.filter(r=>r.sc===sc)", "hs.filter(r=>/^z(car|lux|app)$/.test(sc)?stK(r)===sc:r.sc===sc)")
rep95("...myStores(P.rs[0].sc||guessOf(P.n)).slice(0,3),...STORES0", "...myStores(stK(P.rs[0])||P.rs[0].sc||guessOf(P.n)).slice(0,3),...(SGT[stK(P.rs[0])]||STORES0)")
rep95("if(x._sc!==id){x._sc=id;", "if(x._sc!==(id||'')+stK(x)){x._sc=(id||'')+stK(x);")
rep95("R=k&&kdRank(k),o=(R?", "R=k&&!BIGK.has(k)&&kdRank(k),o=(R?")
rep95("${w?`<span class=\"lo\">最低 ", "${w&&!BIGK.has(R.k)?`<span class=\"lo\">最低 ")
# 比完、快速記一筆：回到商品頁時說清楚
rep95("NV=NV.filter(z=>z.k!=='ms');openProd(p);if(n)rvToast(", "NV=NV.filter(z=>z.k!=='ms');if(!DM)OKB=n?'比好了，都存起來了':'';openProd(p);if(DM)$('pbb').insertAdjacentHTML('afterbegin',`<div class=\"dmw\"><b>🧪 這裡是範例，不會存</b><button type=\"button\" data-dmk=\"${l.join(',')}\">記到我自己的</button></div>`);if(n)rvToast(")
rep95("r.pid=d.nowp;H.push(r);hsave();openProd(d.nowp);", "r.pid=d.nowp;H.push(r);hsave();jnSet(d.nowp);if(!DM)OKB='存好了，加了一個價格';openProd(d.nowp);")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v95_ui.js"), encoding="utf-8").read()
_p95 = post36
def post36():
    _p95()
    R = [("sheet('同步一次就好',step(1,", "sheet('同步要做兩步',step(1,"),
         ("sheet('✅ 配對碼複製好了',step(1,alone()?'打開網頁':'打開手機桌面的圖示',alone()?'從 LINE 的連結或瀏覽器打開這個工具':'還沒有圖示的話，先把這個工具加到手機桌面')+step(2,'找到「我的同步」',WH)+step(3,'按「我有配對碼，貼上」','貼上就完成，以後兩邊都會自動一樣')+full('close','知道了')", "sheet('✅ 第一步好了，還差一步','<p class=\"syw\">還沒貼到另一邊之前，那邊看不到紀錄。</p>'+step(1,'打開另一邊','例如手機桌面的圖示')+step(2,'按最上面的「🔄 同步」','再按「我已經有配對碼，直接貼上」')+step(3,'按「合在一起」','這樣才算完成，以後兩邊都會自動一樣')+full('close','知道了，去另一邊貼上')+full('line','💻 另一邊是電腦、別台手機？傳到 LINE','ghost')"),
         ("step(2,alone()?'打開網頁，貼上':'打開手機桌面的圖示，貼上','兩邊的紀錄會合在一起，不會少')", "step(2,'到另一邊貼上','手機桌面的圖示、電腦都可以。兩邊的紀錄會合在一起，不會少')"),
         ("full('paste','📋 我複製好了，貼上'))}", "full('clip','📋 我複製好了，貼上')+`<p class=\"sysm\">按鈕沒反應的話，長按下面的格子貼上：</p><textarea class=\"syp\" id=\"syp\" rows=\"2\" placeholder=\"貼在這裡\" aria-label=\"貼上配對碼\"></textarea>`)}"),
         ("${full('line','📤 把配對碼傳給自己',s.sent?'ghost':'full')}${full('more','更多','plain')}</div>`", "${full('line','📤 把配對碼傳給自己',s.sent?'ghost':'full')}${full('more','更多','plain')}</div><p class=\"syo2\">另一邊看不到這裡的紀錄？<button type=\"button\" class=\"plain\" data-sy=\"paste\">改用另一邊的配對碼</button></p>`"),
         ("step(2,'找到「我的同步」，按「開始同步」',WH+'。接著按「複製配對碼」')", "step(2,'按最上面的「🔄 同步」','再按「複製配對碼」')"),
         ("${full('how','幫我找回來')}", "${full('how','📋 貼上配對碼')}")]
    # 最上面隨時看得到同步狀態，點一下就能再同步
    R += [(" how(){sheet('把以前的紀錄拿過來'", " hub(){const s=st();if(!s){G.start();return}sheet('🔄 我的同步',`<p class=\"syh\">${S1==='ok'?`✓ 已同步（${ago()}）`:S1==='off'?'現在沒有網路':S1==='run'||!S1?'同步中…':'剛剛沒有同步成功'}</p>${full('now','🔄 現在同步一次')}<p class=\"synt\">平常不用按，打開或記東西時會自己同步。</p>${full('again','📋 複製配對碼（貼到桌面圖示）','ghost')}${full('line','💻 給另一台手機、電腦用','ghost')}<p class=\"synt\">會把配對碼傳給自己的 LINE，在另一台點開就好。</p>${full('paste','這裡少了東西？貼上另一邊的配對碼','ghost')}${full('more','更多','plain')}`)},\n how(){sheet('把以前的紀錄拿過來'"),
          ("function draw(){const e=q('syc'),s=st();", "function draw(){{const p=q('syt0'),s=st();if(p){const t=!s?'🔄 同步':S1==='ok'?'✓ 已同步':S1==='off'?'⚠️ 沒有網路':S1==='run'||!S1?'🔄 同步中…':'⚠️ 沒同步到';if(p.textContent!==t)p.textContent=t;p.className='syt0'+(s&&S1==='ok'?' ok':'')}}const e=q('syc'),s=st();")]
    for f in ("unit-price.html", "split.html", "sync.html"):
        p = os.path.join(OUT, f); s = open(p, encoding="utf-8").read()
        for a, b in R:
            assert s.count(a) == 1, (f, s.count(a), a[:60]); s = s.replace(a, b)
        if f != "sync.html":
            m = re.search(r'<div class="crumb">.*?</div>', s); s = s.replace(m.group(0), '<div class="crw">' + m.group(0) + '<button type="button" class="syt0" id="syt0" data-sy="hub">🔄 同步</button></div>', 1)
        open(p, "w", encoding="utf-8").write(s)
assert CSS.count("#upapp>*:not(#hi):not(.pbo)") == 1; CSS = CSS.replace("#upapp>*:not(#hi):not(.pbo)", "#upapp>*:not(#hi):not(#jsy):not(#prv):not(.pbo)")
CSS += """
.jr{margin:14px 0 18px}.jr[hidden]{display:none}.jrh{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:40px;margin:0 0 6px;font-size:16.5px}.jrh .plain{font-size:14.5px;padding:6px 0;min-height:40px}
.jrr{display:flex;width:100%;align-items:center;gap:11px;text-align:left;background:#fff;color:var(--ink);border:1px solid var(--line);border-radius:14px;padding:9px 12px;margin:0 0 8px;min-height:60px;font-weight:400;transition:background .6s}.jrr:hover{background:#f6faf8}.jrr .e{font-size:25px;flex:none;width:34px;text-align:center}.jrr img{width:40px;height:40px;object-fit:cover;border-radius:9px;flex:none}.jrr .m{flex:1;min-width:0}.jrr .m>b{display:block;font-size:16px;line-height:1.35;overflow-wrap:anywhere}.jrr .m>span{display:block;font-size:14.5px;color:#33443c;line-height:1.4}.jrr .m>span b{color:#0b5f45}.jrr .m i{font-style:normal;font-size:12.5px;font-weight:700;background:#0f7a5a;color:#fff;border-radius:7px;padding:2px 7px;white-space:nowrap}.jrr .ar{color:#7b8a83;font-size:20px;flex:none}.jrr.new{border:2px solid #0f7a5a;background:#eef8f3}.flash{animation:jfl 1.2s ease 2}@keyframes jfl{50%{background:#ffe9a8}}@media(prefers-reduced-motion:reduce){.flash{animation:none}}
.whr{margin:8px 0 4px;font-size:15px;color:#33443c}.nxw{margin-top:18px}.nxw .fh{margin:0 0 9px}.nxs{border:1.5px solid #bcd9ca;border-radius:16px;overflow:hidden}.pbs .nxb{display:flex;width:100%;align-items:center;gap:11px;text-align:left;background:#fff;color:var(--ink);border-radius:0;margin:0;min-height:62px;padding:9px 13px;font-weight:400}.nxb+.nxb{border-top:1px solid #dce9e2!important}.nxb>i{font-style:normal;font-size:22px;flex:none}.nxb>span{flex:1;min-width:0}.nxb b{display:block;font-size:16px;line-height:1.35}.nxb small{display:block;font-size:14px;color:#4a5852;line-height:1.35}.nxb em{font-style:normal;color:#7b8a83;font-size:20px}.nxg{margin-top:12px;position:sticky;bottom:0;background:#fff;padding:8px 0;z-index:2;box-shadow:0 60px 0 #fff}.nxg button{width:100%;min-height:54px;font-size:17.5px}
.pbs .okb button{background:#ffd76a;color:#3b2f00;min-height:44px;padding:0 16px;flex:none;margin:0}.okb{display:grid;grid-template-columns:1fr auto;align-items:center;column-gap:10px;background:#0f7a5a;color:#fff;border-radius:14px;padding:11px 14px;margin:0 0 14px}.okb b{display:block;font-size:17px}.okb button{grid-column:2;grid-row:1/3}.okb small{grid-column:1;display:block;font-size:14px;line-height:1.45}
.dmw{display:flex;align-items:center;justify-content:space-between;gap:9px;flex-wrap:wrap;background:#fff3cf;color:#5c4300;border-radius:13px;padding:8px 8px 8px 13px;margin:9px 0 12px;font-size:15px}.pbs .dmw button{background:#5c4300;color:#fff;min-height:44px;padding:0 14px;font-size:15px}
#nmq input{width:100%;margin:4px 0 12px}.jsy,.prv{margin:0 0 16px}.jsy[hidden],.prv[hidden]{display:none}.prv{background:#fff3cf;color:#5c4300;border-radius:14px;padding:12px 14px}.prv p{margin:4px 0 9px;font-size:15px}.prv button{background:#5c4300;color:#fff;min-height:44px}.jsyon #sng{display:none!important}.crw{margin:0 0 8px;display:flex;align-items:center;justify-content:space-between;gap:10px}.syt0{flex:none;background:#fff;color:#33443c;border:1px solid var(--line);border-radius:99px;min-height:44px;padding:0 14px;font-size:14.5px;font-weight:700;margin:0;box-shadow:none}.syt0.ok{background:#e3f2ea;color:#0b5f45;border-color:#bcd9ca}.syt0:hover{background:#eef6f2}.syh{font-size:17px;font-weight:700}
.syo2{margin:10px 0 0;font-size:14.5px;color:#4a5852}.syo2 button{font-size:14.5px;padding:4px;min-height:40px;text-decoration:underline}
"""
