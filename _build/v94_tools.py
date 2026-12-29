# v94：備註、並排看（高單價）、贈品回饋保固一起算、更多種類
def rep94(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
def in94(st, en, f):
    s = S56["script"]; i = s.index(st); j = s.index(en, i + len(st)); S56["script"] = s[:i] + f(s[i:j]) + s[j:]
rep94("const okR=r=>", "const BIGK=new Set(['汽車','機車','精品包','精品','珠寶','手錶','冷氣','冰箱','洗衣機','電視','家電','電腦、螢幕','手機、平板','相機','家具','吸塵器']);\nfunction effC(r){return Math.max(0,r.twd+(+r.xf||0)-(+r.xb||0)-(+r.xq||0))}function vR(r){return effC(r)/r.base}\nfunction exF(x){const o={},n=v=>{const a=parseFloat(v);return a>0?Math.min(a,1e8):0};['xf','xb','xq'].forEach(k=>{const v=n(x[k]);if(v&&(k!=='xq'||String(x.xg||'').trim()))o[k]=v});['xg','nt'].forEach(k=>{const v=String(x[k]||'').trim().slice(0,k==='nt'?60:20);if(v)o[k]=v});if(/^(0\\.5|[1-57]|10|99)$/.test(String(x.xw||'')))o.xw=String(x.xw);return o}\nconst okR=r=>")
rep94("...txF(x,r)};", "...txF(x,r),...exF(x)};", 2)
rep94("gp:r.gp===1||r.gp===2?r.gp:0", "gp:r.gp===1||r.gp===2?r.gp:0,...exF(r)")
# 一起用的清單：備註只留在自己這裡
rep94("['pid','li','kd','img','ph','ocr','dr','fr','gp'].forEach(k=>delete o[k])", "['pid','li','kd','img','ph','ocr','dr','fr','gp','nt'].forEach(k=>delete o[k])")
rep94("{img:o.img,ph:o.ph,ocr:o.ocr,kd:o.kd}", "{img:o.img,ph:o.ph,ocr:o.ocr,kd:o.kd,...(o.nt?{nt:o.nt}:{})}")
rep94("'tx','rf','rv'].map(k=>x[k]||'')", "'tx','rf','rv','xf','xb','xg','xq','xw','nt'].map(k=>x[k]||'')")
# 排名：有另外要付、會拿回的錢，就用「算完大約」來排；判斷特價真假還是看標價
in94("function kdRank(", "function kdList(", lambda s: s.replace("[...m].sort((a,b)=>upR(a.r)-upR(b.r))", "[...m].sort((a,b)=>vR(a.r)-vR(b.r))"))
in94("function openKd(k)", "function openKdn(", lambda s: s.replace("lo=R.on[0]&&upR(R.on[0].r)", "lo=R.on[0]&&vR(R.on[0].r)").replace("upR(x.r)", "vR(x.r)").replace("upR(R.on[1].r)", "vR(R.on[1].r)").replace("d=lo?(upR(r)/lo-1)", "d=lo?(vR(r)/lo-1)").replace("fmt(upR(r)*R.per,2)", "fmt(vR(r)*R.per,2)").replace("${o===2?'':each(r)}", "${o===2?'':each(r)}${exT(r)?`<br>${exT(r)}`:''}${r.nt?`<br>📝 ${esc(r.nt)}`:''}"))
in94("function prdL(P)", "sumH=function", lambda s: s.replace("lo=upR(P.fresh||P.low)", "lo=Math.min(...(P.fresh?P.rs.filter(r=>!stale(r)):P.rs).map(vR))").replace("upR(r)", "vR(r)").replace("a.twd-b.twd:upR(a)-upR(b)):upR(a)-upR(b)", "effC(a)-effC(b):vR(a)-vR(b)):vR(a)-vR(b)")
     .replace("gtQ(r),r.u==='nq'", "BIGK.has(kdOf(P))&&(r.cnt||1)*pkOf(r)*(r.q||1)===1?'':gtQ(r),r.u==='nq'").replace("<small>${b}</small>", "${b?`<small>${b}</small>`:''}${effC(r)!==r.twd?`<small class=\"exl\">算完大約 <b>${m0(effC(r))} 元</b>（${exT(r)}）</small>`:exT(r)?`<small>${exT(r)}</small>`:''}${r.xw?`<small>🛡️ 保固 ${xwT(r.xw)}</small>`:''}${r.nt?`<small class=\"ntl\">📝 ${esc(r.nt)}</small>`:''}"))
rep94("<div id=\"prl\">${prdL(P)}</div>", "<div id=\"prl\">${prdL(P)}</div>${P.rs.length>1&&(BIGK.has(kdOf(P))||P.rs.some(r=>hasX(r)||r.nt))?`<button type=\"button\" class=\"full ln\" data-tbl=\"${pid}\">📋 並排看</button>`:''}")
rep94("換成台幣約 ${D(v)} 元</span>`:''}", "換成台幣約 ${D(v)} 元</span>`:''}${P.rs.some(hasX)?'<span>這裡只比標價，贈品和回饋沒算</span>':''}")
in94("function msCal()", "const msU=", lambda s: s.replace("up:r&&upR(r)", "up:r&&vR(r)").replace("up:upR(r)", "up:vR(r)"))
rep94("function kdDraw(){", "const nte=r=>r&&r.nt?`<span class=\"ntl\">📝 ${esc(r.nt)}</span>`:'';\nfunction kdDraw(){")
# 詳細
rep94("${row('拿到',r.u==='nq'?", "${row('另外要付',+r.xf?`＋${m0(+r.xf)} 元`:'')}${row('會拿回',+r.xb?`－${m0(+r.xb)} 元`:'')}${row('送的東西',r.xg?`${esc(r.xg)}${+r.xq?`（算 ${m0(+r.xq)} 元）`:''}`:'')}${effC(r)!==r.twd?row('算完大約',`${m0(effC(r))} 元`):''}${row('保固',r.xw?xwT(r.xw):'')}${row('備註',esc(r.nt||''))}${BIGK.has(kdOf(P))&&(r.cnt||1)*pkOf(r)*(r.q||1)===1?'':row('拿到',r.u==='nq'?")
rep94("${r.u==='nq'?`<p class=\"sub\">還沒填容量", "${r.u==='nq'&&!BIGK.has(kdOf(P))?`<p class=\"sub\">還沒填容量")
# 表單多兩題
rep94("gqMk(['st','q','k','d'],1)", "gqMk(['st','q','k','d','x','n'],1)")
rep94("$('rfx').insertAdjacentHTML('afterend',gqMk(", "exdX();$('rfx').insertAdjacentHTML('afterend',gqMk(")
rep94("c.insertAdjacentHTML('beforeend',gqMk(", "exdX();c.insertAdjacentHTML('beforeend',gqMk(")
rep94("gqMk(['k','q','d'])", "gqMk(['k','q','d','x','n'])")
rep94(":`<b>${pl} ${fmt(c*per,2)} 元</b>`);", ":r.cnt*r.pk===1&&r.base===1?'':`<b>${pl} ${fmt(c*per,2)} 元</b>`);")
# 種類
A94 = "const KD=[["
rep94(A94, """const KD=[['🧰','汽機車用品',/安全帽|輪胎|機油|行車紀錄器|雨刷|安全座椅|車用|洗車|車蠟|電瓶|胎壓|機車手套/],['🛵','機車',/機車(?!票|鞋|外套|靴)|gogoro|重機|偉士牌|vespa/],['🚗','汽車',/(?<!玩具|遙控|模型|樂高.{0,4})(汽車(?!模型|玩具|旅館|票)|轎車|休旅車|電動車|中古車|toyota|豐田|honda|本田|mazda|馬自達|nissan|lexus|bmw|賓士|benz|tesla|特斯拉|hyundai|volvo|福斯|audi|奧迪)/],
 ['👜','精品包',/精品包|名牌包|(^lv|路易威登|gucci|chanel|香奈兒|herm[eè]s|愛馬仕|prada|dior|迪奧|celine|fendi|ysl|burberry|coach|loewe|巴黎世家).*(包|托特)/],['💎','珠寶',/鑽戒|鑽石|珠寶|婚戒|對戒|翡翠|玉鐲|金飾|金條|金塊|黃金(戒|項鍊|手鍊|手鐲)/],
 ['❄️','冷氣',/(冷氣|空調)(?!濾|清|遙控|罩|衣)/],['🧊','冰箱',/冰箱(?!除|收|貼)/],['🫧','洗衣機',/洗衣機(?!槽|清|架|罩)/],['📺','電視',/電視(?!架|櫃|盒|棒|遊)/],[""")
rep94("['📺','家電',/電視|冷氣|冰箱|洗衣機|", "['🔌','家電',/")
rep94("const KG=[[", "const KG=[['🚗','汽車、機車',['汽車','機車','汽機車用品']],['📺','大家電',['冷氣','冰箱','洗衣機','電視','家電','吸塵器']],[")
rep94("'滑鼠、鍵盤','家電','吹風機','吸塵器'", "'滑鼠、鍵盤','吹風機'"); rep94("['📱','3C、家電',", "['📱','3C',")
rep94("['精品','手錶','飾品','眼鏡']", "['精品包','精品','珠寶','手錶','飾品','眼鏡']")
S56["script"] = S56["script"].replace("const kdG=n=>{const k=nk(n)", "var kdG=n=>{const k=nk(n)", 1).replace(",kdSet=pid=>(H.find", ";const kdSet=pid=>(H.find", 1)
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v94_ui.js"), encoding="utf-8").read()
CSS += """
.gq[hidden]{display:none!important}.gqs{display:flex;flex-direction:column}.gqs.big .gq[data-g=st]{order:1}.gqs.big .gq[data-g=x]{order:2}.gqs.big .gq[data-g=k]{order:3}.gqs.big .gq[data-g=q]{order:4}.gqs.big .gq[data-g=d]{order:5}.gqs.big .gq[data-g=n]{order:6}
.xr{padding:10px 0 0}.xr+.xr{margin-top:12px;border-top:1px dashed #dce9e2}.xr label{display:block;margin:0 0 6px;font-weight:700;font-size:15.5px;line-height:1.4}.xr label small{display:block;font-weight:400;font-size:14px;color:#4a5852}#xqb{margin-top:10px;background:#fdf6e3;border-radius:12px;padding:10px 12px}.xi{display:flex;align-items:center;gap:8px}.xi input{flex:1;min-width:0}#xnt{width:100%;font:inherit;border:1px solid var(--line);border-radius:12px;padding:10px 12px;resize:vertical}.xo{font-size:15px;padding:10px 0 0!important;text-decoration:underline}
.xsum{margin-top:6px;font-size:16px}.xsum b{font-size:20px}.xsum small{display:block;font-size:14px;line-height:1.5}
.prr small.exl{color:#0b5f45}.prr small.exl b{font-size:15px}.prr .ntl,.ntl{color:#6b4a00}
.ctq{margin:0 0 10px;font-size:15.5px;color:#33443c}.ctw{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--line);border-radius:14px;margin:0 0 8px}.ct{border-collapse:separate;border-spacing:0;margin:0;width:max-content;min-width:100%;font-size:15px;background:#fff}.ct th,.ct td{padding:10px;text-align:left;vertical-align:top;border:0;border-bottom:1px solid #e6eeea;line-height:1.4}.ct td,.ct thead th+th{width:128px;min-width:128px;max-width:160px;border-left:1px solid #eef3f0;overflow-wrap:anywhere}.ct th:first-child{position:sticky;left:0;background:#f3f8f5;z-index:1;width:84px;min-width:84px;font-size:14px;color:#33443c;font-weight:700}.pbs .ct thead button{background:none;color:var(--ink);padding:0;min-height:44px;font-size:15.5px;font-weight:700;text-align:left;line-height:1.35;display:block;width:100%;border-radius:0}.ct img{width:52px;height:52px;object-fit:cover;border-radius:9px;display:block;margin-bottom:5px}.ct small{display:block;color:#4a5852;font-size:13.5px}.ct tr:last-child>*{border-bottom:0}.ct .sm td{background:#eaf6f0}.ct .sm th:first-child{background:#d9eee4}.ct .sm b{font-size:16.5px}.ct .ctb{display:table;font-style:normal;font-weight:700;font-size:13px;line-height:1.3;background:#0f7a5a;color:#fff;border-radius:7px;padding:2px 8px;margin-top:4px}.ct thead th{border-bottom:2px solid #d5e4dc}.ct .no{color:#8a968f}.ctp{margin:0 0 8px}
"""
_p94 = post36
def post36():
    _p94()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read(); a = ".ocrm,.fb,.addcur'"; assert s.count(a) == 1
    open(p, "w", encoding="utf-8").write(s.replace(a, ".ocrm,.fb,.addcur,.xr'"))
# 備份連結也要帶到（分享給朋友的那種不帶備註）
rep94("'dr','t','fr','kd','gp','ev','bt','tx','tr','rf','rv','ru','py']", "'dr','t','fr','kd','gp','ev','bt','tx','tr','rf','rv','ru','py','xf','xb','xg','xq','xw']")
rep94("'li','wi','tx','tr','rf','rv','ru','py','w'],BD=", "'li','wi','tx','tr','rf','rv','ru','py','w','xf','xb','xg','xq','xw','nt'],BD=")
