# v40：拍照前先看範例；說明文章、簡介跟上新功能
S40 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep40(k, a, b, n=1):
    assert S40[k].count(a) == n, (S40[k].count(a), a[:80])
    S40[k] = S40[k].replace(a, b)
CSS += """.ph4{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}.ph4 div{border:2px solid #1f6b32;border-radius:14px;padding:8px;background:#f3faf4;font-size:14.5px;line-height:1.4;text-align:center}.ph4 div.no{border-color:#c0392b;background:#fdf3f1}.ph4 svg{display:block;width:100%;height:auto;border-radius:9px;margin-bottom:6px}.ph4 b{display:block;color:#1f6b32}.ph4 .no b{color:#b03020}
"""
_tag = lambda x, y, s, r=0: f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><rect width="100" height="62" rx="5" fill="#fff" stroke="#c9cfd4"/><rect width="100" height="14" rx="4" fill="#d9480f"/><text x="50" y="43" text-anchor="middle" font-size="27" font-weight="900" fill="#c92a2a">$25</text><text x="50" y="56" text-anchor="middle" font-size="9" fill="#333">綠茶 600 毫升</text></g>'
_sv = lambda b, bg: f'<svg viewBox="0 0 150 104" aria-hidden="true"><rect width="150" height="104" fill="{bg}"/>{b}</svg>'
_shelf = "".join(f'<rect x="{8+i*17}" y="{12+j*46}" width="12" height="24" rx="3" fill="{c}"/>' + _tag(7 + i * 17, 38 + j * 46, .14) for j in range(2) for i, c in enumerate("#5aa671 #e0a06a #7aa7d9 #c98bb9 #5aa671 #e0a06a #7aa7d9 #c98bb9".split()))
PH4 = ('<div class="ph4"><div>' + _sv(_tag(12, 13, 1.26), "#dfe6ea") + '<b>✓ 靠近價格標籤</b>標籤佔畫面一半以上</div><div>'
  + _sv('<rect x="22" y="-10" width="106" height="124" rx="16" fill="#5aa671"/><rect x="32" y="26" width="86" height="54" rx="5" fill="#fff"/><text x="75" y="46" text-anchor="middle" font-size="14" fill="#333">內容量</text><text x="75" y="69" text-anchor="middle" font-size="17" font-weight="900" fill="#222">600 毫升</text>', "#dfe6ea") + '<b>✓ 包裝上的容量</b>對準寫公克、毫升那一行</div><div class="no">'
  + _sv(_shelf, "#eceff1") + '<b>✕ 整排貨架</b>太遠，字太小讀不到</div><div class="no">'
  + _sv(_tag(38, 8, 1.02, 17) + '<ellipse cx="74" cy="54" rx="40" ry="23" fill="#fff" opacity=".88"/><rect width="150" height="104" fill="#000" opacity=".28"/>', "#8d979e") + '<b>✕ 反光、太暗、歪歪的</b>換個角度再拍</div></div>')
rep40("script", "// ---------- 分享給朋友\n", "const PH4=" + repr(PH4) + r""";
// 第一次按拍照，先看範例；之後直接拍，想再看可以在照片畫面打開
let phI=null;$('items').addEventListener('click',e=>{const b=e.target.closest('[data-cam]');if(!b||BK.p||phI)return;e.stopImmediatePropagation();e.preventDefault();const i=b.dataset.ci;pbOpen('怎麼拍，讀得最準？',PH4+`<p class="sub" style="margin:0">拍完可以用手指框出數字，讀出來的價格和容量再看一眼對不對。照片只在你的手機上讀，不會上傳。</p><div class="ab" style="margin-top:14px"><button type="button" class="full" data-pgo="${i}">📷 知道了，開始拍</button></div>`)},true);
$('pbb').addEventListener('click',e=>{const b=e.target.closest('[data-pgo]');if(!b)return;const i=+b.dataset.pgo;BK.p=1;bks();pbClose();OC.i=i;OC.mode='both';$('ocrf').value='';$('ocrf').click();getWorker().catch(()=>{})});
$('phd').innerHTML='<summary>看怎麼拍比較準</summary>'+PH4;
// ---------- 分享給朋友
""")
rep40("body", '<div class="ocrc"><canvas', '<details class="sub" id="phd"></details><div class="ocrc"><canvas')
# 說明文章
a = S40["article"].index("<h2>比價紀錄："); z = S40["article"].index("<h2>國外買比較便宜嗎", a)
S40["article"] = S40["article"][:a] + """<h2>逛街先記下來，下次就知道是不是真的便宜</h2>
<ul><li><b>自動記到「我的價格本」</b>：填好商品名稱、價格和數量就會記，只填一個商品也會記。</li>
<li><b>下次打名稱就跳出來</b>：打「來一客」，會問是不是以前記過的那個，並告訴你比看過的最低價貴還是便宜。</li>
<li><b>趕時間先拍下來</b>：在價格本按「先拍下來」，回家再補價格。</li>
<li><b>特價會過期</b>：可以填特價到哪一天，過期了會標出來，不會拿舊特價誤導你。</li></ul>
<h2>把結果傳給朋友</h2>
<ul><li>比完按「把這次比較傳給朋友」，朋友在 LINE 裡就看得到誰最便宜，點開還能加上他看到的價格一起比。</li>
<li>在價格本裡可以挑幾樣商品分享。只會傳你選的那幾樣，朋友看不到其他紀錄。</li>
<li>有貼網購的商品網址，朋友可以直接點過去。</li></ul>
<h2>怎麼讓紀錄不要不見？</h2>
<p>紀錄只存在你的手機或電腦裡，不會傳到本站。iPhone 用 Safari 太久沒打開，或清除瀏覽資料，紀錄可能會不見，可以這樣做：</p>
<ul><li><b>加到主畫面</b>：在價格本最下面按「加到主畫面」，照著圖做一次，以後點桌面圖示就能打開。</li>
<li><b>傳給自己</b>：按「傳給自己（LINE）」，換手機時點那則訊息就能拿回來。資料就在那個連結裡，不要傳給別人。</li></ul>
""" + S40["article"][z:]
rep40("article", "拍近一點、避開反光效果更好。", "第一次拍照會先給你看範例圖。")
rep40("article", "<li><b>促銷</b>：第二件 6 折、買二送一、全部打折都會算進去。</li></ul>", "<li><b>書、3C</b>：不用填數量，直接比每一本、每一件；網購的運費也會算進去。</li>\n<li><b>促銷、多入裝</b>：買三送一、第二件 6 折、加 1 元多 1 件、任選 3 件，或一組 6 入，按一下就算好。</li>\n<li><b>單位不一樣</b>：一個填「包」、一個填「抽」，會先提醒你，問你一包有幾抽再換算，不會亂比。</li></ul>")
_o = "連第二件 6 折、買二送一都算進去，還能算出每天、每個月花多少。"; _n = "買三送一、多入裝、運費都算進去，直接標出誰最便宜，還會記住每個商品看過的最低價，結果能一鍵傳給朋友。"
_h = [k for k in S40 if isinstance(S40[k], str) and _o in S40[k]]; assert _h, "desc"
for k in _h: S40[k] = S40[k].replace(_o, _n)
# 該藏的要藏好
CSS += ".vt i[hidden],.sbar[hidden]{display:none}\n"
# 同一批收進來的同名商品也要收在一起
rep40("script", "const add=impList(l),mine=new Set(H.map(r=>r.pid)),to={};", "const add=impList(l),mine=new Set(H.map(r=>r.pid)),to={},nm={};add.forEach(r=>{const k=nkey(r.n)&&!r.dr?nkey(r.n)+'|'+gR(r):'';if(k){if(nm[k]&&!mine.has(r.pid))r.pid=nm[k];else nm[k]=nm[k]||r.pid}});")
# 第一次用桌面圖示打開：說明寫清楚，還沒複製的人一步一步教
rep40("script", "`<b>👋 以前在 Safari 記過價格嗎？</b>把剛剛複製的紀錄貼過來就好。<br><button type=\"button\" class=\"go\" data-kt=\"go\">📋 貼上我的紀錄</button>`", "`<b>👋 第一次用桌面圖示打開</b>以前在 Safari 記過的價格，要搬過來一次才看得到。<br><button type=\"button\" class=\"go\" data-kt=\"go\">搬過來</button> <button type=\"button\" class=\"go ghost\" data-kt=\"x\">我沒有記過，不用搬</button>`")
rep40("script", "else openBack()};", "else openMove()};")
rep40("script", "function openBack(){", r"""function openMove(){pbOpen('把 Safari 的紀錄搬過來',`<p style="margin:0"><b>已經按過「複製我的紀錄」？</b>直接按這個：</p><div class="ab" style="margin:9px 0 4px"><button type="button" class="full" data-kp="1">📋 貼上我的紀錄</button></div><p class="msg gmsg" role="status"></p><p style="margin:14px 0 0"><b>還沒複製？</b>照這 3 步做：</p><ol class="gd"><li><i>1</i><div class="tx">回到 <b>Safari</b>，打開比價計算器</div></li><li><i>2</i><div class="tx">按「我的價格本」，滑到最下面按<b>「加到主畫面」</b>，再按<b>「複製我的紀錄」</b></div></li><li><i>3</i><div class="tx">回到這裡，按上面的<b>「貼上我的紀錄」</b></div></li></ol><p class="sub" style="margin:14px 0 5px">按鈕沒反應的話，長按下面的格子貼上：</p><textarea class="pt" id="kpt" data-mv="1" placeholder="貼在這裡" aria-label="貼上複製的紀錄"></textarea>`)}
function openBack(){""")
rep40("script", "if(!l){say('這段文字裡找不到紀錄，請把整則訊息都複製起來再貼一次。');return}", "if(!l){say($('kpt')&&$('kpt').dataset.mv?'還沒有複製到紀錄，請照下面的步驟回 Safari 複製。':'這段文字裡找不到紀錄，請把整則訊息都複製起來再貼一次。');return}")
