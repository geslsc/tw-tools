# v84：第一次打開直接看「它幫你做什麼」，從第一次就按下面三顆；記完提醒下次也按這裡
def rep84(k, a, b, n=1):
    assert S56[k].count(a) == n, (S56[k].count(a), a[:90]); S56[k] = S56[k].replace(a, b)
_b = S56["body"]; _i = _b.index('<div id="hi" hidden>'); _j = _b.index('<div class="vt" role="tablist">', _i)
_old = "以前用過？找回紀錄" if not SH76 else "以前用過，或朋友有傳清單給你？"
S56["body"] = _b[:_i] + f'''<div id="hi" hidden><h2 class="hq">這個「特價」，<br>真的有比較便宜嗎？</h2>
<div class="hxd" role="img" aria-label="範例：上次看到洗衣精 199 元，今天特價 219 元，其實比上次貴 20 元">
<div class="hr"><span class="hw">上次<br>看到</span><span class="pgt"><small>洗衣精</small><b>199<i>元</i></b></span><span class="hn">📷 拍下來，<br>幫你記住</span></div>
<div class="hr"><span class="hw">今天<br>看到</span><span class="pgt sp"><small>洗衣精<em>特價</em></small><b>219<i>元</i></b></span><span class="hn">📷 再拍一次，<br>馬上比給你看</span></div>
<div class="ho">🙅 先別買！比上次<b>貴 20 元</b></div></div>
<div class="hk" id="hik"><button type="button" class="cam" data-hi="p">✏️ 換我記一個</button></div>
<p class="hs">還可以</p><div class="h2b"><button type="button" class="ghost" data-hi="w">🛒 列想買清單</button><button type="button" class="ghost" data-hi="c">⚖️ 兩個比一比</button></div>
<button type="button" class="plain hl" data-hi="b">{_old}</button></div>
''' + _b[_j:]
rep84("body", '<button type="button" class="cam" id="sncam">📷 拍照記價</button>', '<div class="sng" id="sng" role="status" hidden><span></span><button type="button" id="sngx" aria-label="關掉">✕</button></div><button type="button" class="cam" id="sncam">📷 拍標價</button>')
rep84("script", "if(prods().length<2)wToast(`👍 下次看到「${r.n}」，再記一次就知道有沒有比較便宜`,0,6500);", "")
S56["script"] = S56["script"].replace("document.body.classList.toggle('first',on)}", "document.body.classList.toggle('first',on);sngDraw()}", 1).rstrip("\n") + r"""
// 下面三顆的提醒：第一次就從這裡開始；前幾次記完再提醒一次，之後不吵
function sngDraw(){const e=$('sng');if(!e)return;let k=0;try{k=+localStorage.getItem('twtools:upg')||0}catch(_){}const f=document.body.classList.contains('first'),n=H.filter(okR).length,on=!$('snap').hidden&&(f||k<9&&n>0&&n<=3&&n!==k&&!$('vbook').hidden);
 e.hidden=!on;e.classList.toggle('go',f);$('snap').classList.toggle('pl',on);if(on)e.querySelector('span').innerHTML=f?'<b>換你試試</b>　看到價格，就按這裡<small>手邊沒有標價，按右邊的「打字」</small>':n===1?'👍 記好了！<b>下次看到價格，一樣按這裡</b>':'看到價格，按這裡記';$('sngx').hidden=f}
$('sngx').onclick=()=>{try{localStorage.setItem('twtools:upg',$('sng').textContent.includes('記好了')?1:9)}catch(_){}sngDraw()};

document.querySelectorAll('.vt [data-vt]').forEach(b=>b.addEventListener('click',()=>setTimeout(sngDraw,0)));
$('hik').hidden=!$('snap').hidden;sngDraw();
"""
CSS += """.snt{display:none!important}body.first .snap:not([hidden]){display:flex!important}body.first.kb .snap{display:none!important}
#hi h2.hq{font-size:23px;line-height:1.4;margin:0 0 14px;border:0;padding:0}.hxd{background:var(--accent-soft);border-radius:18px;padding:14px 12px 12px}.hr{display:grid;grid-template-columns:44px 124px 1fr;gap:11px;align-items:center;margin-bottom:11px}.hw{font-size:14.5px;font-weight:700;line-height:1.35;color:var(--accent);text-align:center}.hn{font-size:15px;line-height:1.45}
.pgt{background:#fffbe6;border:2px solid #e3c65a;border-radius:9px;padding:6px 10px 7px;color:#3b2f00;box-shadow:0 2px 5px rgba(0,0,0,.09)}.pgt small{display:flex;justify-content:space-between;font-size:13.5px}.pgt b{font-size:28px;line-height:1.1}.pgt i{font-style:normal;font-size:14px;margin-left:3px}.pgt em{font-style:normal;background:#c62828;color:#fff;border-radius:5px;padding:0 6px;font-weight:700}.pgt.sp{border-color:#d64545}.pgt.sp b{color:#b71c1c}
.ho{background:#22332c;color:#fff;border-radius:13px;padding:12px 14px;font-size:18px;font-weight:700;text-align:center}.ho b{color:#ffd76a}.hs{margin:15px 0 7px}.h2b{display:grid;grid-template-columns:1fr 1fr;gap:9px}.h2b button{min-height:48px;font-size:16px;padding:8px 4px;margin:0}.hk[hidden]{display:none}.hk{margin-top:14px}.hk button{width:100%;min-height:54px}
.sng[hidden]{display:none}.sng{position:absolute;left:14px;right:14px;bottom:calc(100% + 9px);display:flex;align-items:center;background:#22332c;color:#fff;border-radius:14px;padding:4px 4px 4px 15px;min-height:50px;font-size:16.5px;box-shadow:0 6px 18px rgba(0,0,0,.22)}.sng span{flex:1}.sng b{color:#ffd76a}.sng::after{content:'';position:absolute;left:21%;top:100%;border:10px solid transparent;border-top-color:#22332c}.snap .sng button{flex:none;width:44px;min-height:44px;background:none;color:#fff;font-size:16px}
.snap.pl .cam{animation:cpl 1.5s ease-in-out 4}@keyframes cpl{50%{box-shadow:0 0 0 6px rgba(217,102,10,.32)}}@media(prefers-reduced-motion:reduce){.snap.pl .cam{animation:none}}body:has(#wto:not([hidden])) .sng:not(.go){display:none}body.first.snapon{padding-bottom:165px}.sng small{display:block;font-size:14px;color:#cfdcd5}.sng.go{padding:8px 15px}body.first .pagehead{padding:7px 14px;margin-bottom:10px}body.first .pagehead .ico{width:36px;height:36px;border-radius:11px}body.first .pagehead .ico svg{width:20px;height:20px}body.first .pagehead h1{font-size:21px;margin:0}@media(max-width:359px){.hr{grid-template-columns:44px 1fr}.hn{display:none}}
"""
rep84("script", "return fmt(v,v>=100&&Math.abs(v-Math.round(v))<.005?0:2)", "return fmt(v,(v>=100||r.u==='nq')&&Math.abs(v-Math.round(v))<.005?0:2)")
