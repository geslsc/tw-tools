# -*- coding: utf-8 -*-
# v30：旅遊分帳的市場匯率——手機裡存的超過 6 小時就重抓（以前抓過一次就一直用舊的）；抓失敗隔 1 分鐘才再試
S30 = {t["slug"]: t for t in TOOLS}["split"]
def rep30(a, b, n=1):
    assert S30["script"].count(a) == n, (S30["script"].count(a), a[:80])
    S30["script"] = S30["script"].replace(a, b)
rep30("let fxBusy=false;async function loadFxD(){if(fxBusy||FXD&&Date.now()-FXD.t<6*3600e3)return;fxBusy=true;", "let fxBusy=false,fxTry=0;async function loadFxD(){if(fxBusy||FXD&&Date.now()-FXD.t<6*3600e3||Date.now()-fxTry<6e4)return;fxBusy=true;fxTry=Date.now();")
rep30("if(!FXD)loadFxD()", "loadFxD()", 2)
rep30("if(c!=='TWD'&&!FXD)loadFxD()", "if(c!=='TWD')loadFxD()")
