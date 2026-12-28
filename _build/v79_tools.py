# v79：外幣標價，選好含稅／未稅，馬上在下面寫實際付多少（不用等填完容量）
def rep79(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep79("${x.rf?`${J?'':`<div class=\"txv\">", "<p class=\"txn\" role=\"status\" hidden></p>${x.rf?`${J?'':`<div class=\"txv\">")
rep79("function recPv(){const x=QX,e=$('rpv');if(!x||!e)return;", r"""function txNow(){const x=QX,e=document.querySelector('#rfx .txn');if(!x||!e)return;const p=x.k==='any'?0:parseFloat(x.p),fx=rateOf(x.c),T=p>0?txCalc(x,p):null;if(!T||!fx){e.hidden=true;return}
 const tw=v=>fmt(v*fx*(x.f?1.015:1)),up=T.pay-p;e.hidden=false;e.innerHTML=`店裡付 <b>${cyT(x.c,T.pay)}</b>，約 <b>${tw(T.pay)} 元</b>${up>0?`<small>標價 ${cyT(x.c,p)} ＋ ${txR(x)}% 稅 ${cyT(x.c,up)}</small>`:''}${T.back?`<small>退稅後 <b>${cyT(x.c,T.pay-T.back)}</b>，約 <b>${tw(T.pay-T.back)} 元</b></small>`:''}`}
function recPv(){const x=QX,e=$('rpv');if(!x||!e)return;if(x._fc!==x.c)recFx();txNow();""")
CSS += ".txn{margin:10px 0 2px;background:#fff3df;color:#5f3d00;border-radius:11px;padding:9px 12px;font-size:15.5px;line-height:1.5}.txn[hidden]{display:none}.txn small{display:block;font-size:14px}\n"
art71("打「衛生紙」加進清單，", "打「衛生紙」，按「先加進清單」；已經看到價格，就按「直接記價格」。")
art71("選未稅會自動加 10%，食品加 8%；", "選未稅會自動加 10%，食品加 8%，下面馬上寫店裡付多少、大約多少台幣；")
