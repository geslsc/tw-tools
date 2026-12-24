# v49：桌面圖示第一次打開的提醒移到最上面；首頁教學先複製記過的價格
S49 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep49(k, a, b, n=1):
    assert S49[k].count(a) == n, (S49[k].count(a), a[:80])
    S49[k] = S49[k].replace(a, b)
rep49("script", "e.dataset.k=k;e.hidden=!k;", "e.dataset.k=k;e.hidden=!k;{const v=document.querySelector('.vt'),b=$('vbook');if(k==='m'){if(e.nextElementSibling!==v)v.before(e)}else if(e.nextElementSibling!==b)b.before(e)}")
rep49("script", "e.innerHTML=!k?'':`<button type=\"button\" class=\"x\"", "e.innerHTML=!k?'':k==='m'?`<b>👋 以前在這裡記過價格嗎？</b>記過的話，拿過來一次，這裡就看得到了。<br><button type=\"button\" class=\"go\" data-kt=\"go\">記過，拿過來</button> <button type=\"button\" class=\"go ghost\" data-kt=\"x\">沒記過</button>`:`<button type=\"button\" class=\"x\"")
CSS += """#tipb[data-k="m"]{margin:0 0 16px}
"""
def _cut49(a, z):
    s = S49["script"]; i = s.index(a); return s[i:s.index(z, i)]
_pk49 = _cut49("const PURL=", ",unb=") + ";\n" + _cut49("async function pack(", "\nasync function ") + "\n" + _cut49("const pkMsg=", "async function copyT") + _cut49("async function copyT", "\nconst say=")
assert "CompressionStream" in _pk49 and len(_pk49) < 4000, len(_pk49)
def _h49(a, b):
    global HJS
    assert HJS.count(a) == 1, (HJS.count(a), a[:70]); HJS = HJS.replace(a, b)
_h49("function had(k,f)", "var MSG='';(function(){var H=[];try{H=JSON.parse(localStorage.getItem('twtools:uph')||'[]')}catch(e){}if(!H.length||alone||!ios)return;\n" + _pk49 + "\nwindow._cp=copyT;pack().then(function(p){if(p.n)MSG=pkMsg(p)}).catch(function(){})})();\nfunction had(k,f)")
_h49("else if(k==='i'){h+=", "else if(k==='i'){if(same&&!alone&&had('twtools:uph',function(d){return d.some(function(r){return r.n||r.p})}))h+=li(n++,'你在「比價計算器」記過價格。先點這個按鈕複製起來，等一下要帶過去<br><button type=\"button\" data-cp=\"1\">📋 複製我記的價格</button>');h+=")
_h49("用新圖示打開「比價計算器」，畫面會教你拿過來。", "用新圖示打開「比價計算器」，點「記過，拿過來」，再點「貼上」，就會出現。")
_h49("if(b.dataset.os)draw(b.dataset.os);", "if(b.dataset.os)draw(b.dataset.os);else if(b.dataset.cp){if(!MSG){b.textContent='再點一次';return}window._cp(MSG).then(function(ok){b.textContent=ok?'✓ 複製好了，繼續下一步':'沒有複製成功，請再點一次'})}")
rep49("script", "pbClose();setV('book');$('bkmsg').textContent=impT(n,l.length);", "pbClose();setV('book');tips();$('bkmsg').textContent=impT(n,l.length);")
# 「拿過來／拿回來」統一改成「找回來」
def _w49(t):
    for a, b in (("記過的話，拿過來一次，這裡就看得到了。", "可以幫你找回來。"), ("記過，拿過來", "有，幫我找回來"), (">沒記過</button>", ">沒有</button>"),
                 ("把以前記的價格拿過來", "找回以前記的價格"), ("把紀錄拿回來", "找回以前的紀錄"), ("用「從備份檔拿回來」", "點「用備份檔找回來」"), ("從備份檔拿回來", "用備份檔找回來"),
                 ("照著做一次，就能拿過來", "照著做一次，就能找回來"), ("教我拿過來", "幫我找回來"), ("換手機也拿得回來", "換手機也找得回來"),
                 ("拿回來", "找回來"), ("等一下要帶過去", "等一下會用到"), ("還不能拿過去。已經在記的，請先繼續用現在這個網頁記。", "新圖示裡還看不到。已經在記的，請先繼續用現在這個網頁記。")):
        t = t.replace(a, b)
    return t
for _k in ("body", "script", "article"): S49[_k] = _w49(S49[_k])
HJS = _w49(HJS)
for _t in [S49["body"], S49["script"], S49["article"], HJS]:
    assert not _r48.search("拿過來|拿過去|拿回來|拿得回來|帶過去", _t)
