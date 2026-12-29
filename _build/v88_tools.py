# v88：文字改直白、第一次的清單可以取名和再開一張、範例清單
def rep88(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
def reb88(a, b, n=1):
    assert S56["body"].count(a) == n, (S56["body"].count(a), a[:90]); S56["body"] = S56["body"].replace(a, b)
# 文字
rep88("再多說一點，才知道是不是真的便宜<small>不知道就跳過，之後也能補</small>", "想比得更準？再填這幾項<small>都可以不填，之後再補也行</small>")
rep88("st:['🏪','在哪看到？','下次就知道去哪買']", "st:['🏪','在哪一家看到的？','例如 全聯、7-11']")
rep88("k:['🏷️','有沒有優惠？','例如買 1 送 1，幫你算平均一份多少']", "k:['🏷️','有優惠嗎？','例如 買 1 送 1，會幫你算平均多少錢']")
rep88("d:['📅','哪天看到的？','以前看到的、特價到哪天，都能記']", "d:['📅','什麼時候看到的？','也可以記特價到哪一天']")
i88 = S56["script"].index("const gqQ=x=>"); j88 = S56["script"].index("\n", i88)
S56["script"] = S56["script"][:i88] + "const gqQ=x=>{const g=ugrp(x),n=UM[x.u][1];return dq(x)?['買幾'+n+'？','只買 1 '+n+'就不用填']:[`${g==='v'?'一瓶':n==='包'?'一組':'一包'}幾${n}？`,g==='v'?'瓶身上有寫，大瓶小瓶才能比':'包裝上有寫，大包小包才能比']};" + S56["script"][j88:]
rep88("$('pbt').textContent=i?`${i.n}：記價格`:'記一筆，放進「'+l.n+'」';", "$('pbt').textContent=i?`${i.n}：記價格`:'記價格';$('pbb').insertAdjacentHTML('afterbegin',`<p class=\"wto2\">會放進：${wLc(l.n)} ${esc(l.n)}</p>`);")
rep88("$('rpw').appendChild($('rpv'));recPv()};", "$('rpw').appendChild($('rpv'));recPv()};\nconst gqPk=()=>{const e=$('rqp');if(e&&e.closest('.gqb')&&!$('rpkh'))e.insertAdjacentHTML('afterend','<p class=\"sub\" id=\"rpkh\">後面的「× 入」是一組有幾包：3 包裝就填 3，單買不用填。</p>')};")
rep88("mv('k',['#rdl']);", "gqPk();mv('k',['#rdl']);")
# 範例不存檔
rep88("if(H.length>2000)H.splice(2000)", "if(DM){drawHist();return}if(H.length>2000)H.splice(2000)")
rep88("const wsv=()=>{try{", "const wsv=()=>{if(DM)return;try{")
rep88("function fresh(){", "function fresh(){if(DM)return false;")
rep88("const HK='twtools:uph';", "const HK='twtools:uph';var DM=null;")
rep88("SY.init({", "SY.init({dm:()=>!!DM,")
# 第一次的清單：先取名，也看得到可以再開一張
rep88("${wNbx(l,keep)}<div class=\"wadd\">", "${wNbx(l,keep)}${wNmH(l)}<div class=\"wadd\">")
rep88("function openWl(id,keep){", """const wNmH=l=>l.sid||BK.wn||DM||l.n!=='想買的東西'?'':`<div class="wnm"><b>這張清單要買什麼的？<small>取個名字比較好找，之後都能改</small></b><div class="dlc">${['日用品','零食、飲料','日本要買的'].map(n=>`<button type="button" data-w="nmq:${n}">${n}</button>`).join('')}<button type="button" class="mo" data-w="nmq:-">✏️ 自己取</button><button type="button" class="mo" data-w="nmq:">先不用</button></div></div>`;
const wMoreH=l=>WL.length<2&&!DM&&l.it.length?'<button type="button" class="full ln wmr" data-w="new">＋ 再開一張清單<small>例如 日本要買的，跟這張分開放</small></button>':'';
function openWl(id,keep){""")
rep88("<div class=\"ab\" style=\"margin-top:20px\">${l.sid?'<button type=\"button\" class=\"full ghost\" data-w=\"inv\">", "${wMoreH(l)}<div class=\"ab\" style=\"margin-top:20px\">${l.sid?'<button type=\"button\" class=\"full ghost\" data-w=\"inv\">") if S56["script"].count("data-w=\"inv\">📤 再邀請別人") else rep88("<div class=\"ab\" style=\"margin-top:20px\">", "${wMoreH(l)}<div class=\"ab\" style=\"margin-top:20px\">")
rep88("if(c==='nm'){$('wav').value=a;return}", "if(c==='nm'){$('wav').value=a;return}if(c==='nmq'){const l=wL(wCur[0]);BK.wn=1;bks();if(a==='-'){openWl(l.id);const r=$('pbb').querySelector('[data-w=\"ren\"]');if(r)r.click();return}if(a){l.n=a;wsv();wlDraw()}openWl(l.id);return}")
rep88("""<button type="button" class="ghost gpn" data-w="new">＋ 新清單</button>`;if(e._h""", """${dmCard()}<button type="button" class="ghost gpn" data-w="new">＋ 再開一張清單${WL.length<3?'<small>例如 日本要買的、露營要帶的</small>':''}</button>`;if(e._h""")
reb88('<div id="pbb"', '<div id="dmb"><span>🧪 這是範例，隨便按，不會存</span><button type="button" data-dm="out">結束範例</button></div><div id="pbb"')
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v88_ui.js"), encoding="utf-8").read()
CSS += """
#dmb{display:none}.dm #dmb{display:flex;align-items:center;justify-content:space-between;gap:8px;background:#fff3cf;color:#5c4300;border-radius:13px;padding:6px 6px 6px 13px;margin:0 0 12px;font-size:15px;font-weight:600}.dm #dmb button{background:#5c4300;color:#fff;min-height:42px;font-size:15px;padding:0 13px;flex:none}
.dmc{margin:0 0 9px}.dmc .gpb{border-style:dashed!important;margin-bottom:0!important}.dmc .tg{font-style:normal}.dmc .plain{font-size:14.5px;min-height:40px;padding:2px 6px;color:var(--muted);text-decoration:underline}#hdm .dmc{margin-top:16px}
.wnm{background:#fdf6e3;border-radius:16px;padding:12px 13px;margin:12px 0}.wnm small{display:block;font-weight:400;font-size:14.5px;color:#4a5852;margin-bottom:8px}.gpn small,.wmr small{display:block;font-weight:400;font-size:14px;line-height:1.4}.pbs .wmr{padding:9px 12px;height:auto;margin-top:16px}.gdx .sgo{box-shadow:0 60px 0 #fff}.wto2{margin:0 0 10px;color:#33443c;font-size:15.5px}
"""
reb88('<button type="button" class="plain hl" data-hi="b">', '<div id="hdm"></div><button type="button" class="plain hl" data-hi="b">')
rep88("""`<p class="nqp">不知道可以先跳過${l.length?'，或點一個：':'。'}</p>${""", """`${l.length?'<p class="nqp">點一個就好：</p>':''}${""")
# 最下面只留兩顆：拍標價、輸入；選截圖放在「輸入」打開後的最上面
reb88('id="snadd">✏️ 打字</button>', 'id="snadd">✏️ 輸入</button>')
rep88('手邊沒有標價，按右邊的「打字」', '沒有標價、或要用截圖，按右邊的「輸入」')
# 打名稱就看得到會排進哪一類
rep88("""]:[`${g==='v'?'一瓶'""", """]:n==='台斤'||n==='公斤'||n==='兩'?[`買幾${n}？`,'秤重的，看標籤上寫多少']:[`${g==='v'?'一瓶'""")
CSS += """
.snap #snpic{display:none!important}.snap .cam,.snap #snadd{flex:1!important;font-size:17.5px}
#rkd{margin:7px 0 0;font-size:15px;color:#0b5f45;line-height:1.5}#rkd:empty{display:none}
"""
