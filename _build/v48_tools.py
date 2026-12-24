# v48：首頁「放到手機桌面」教學；比價的教學提醒可以改加首頁
import re as _r48
S48 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep48(k, a, b, n=1):
    assert S48[k].count(a) == n, (S48[k].count(a), a[:80])
    S48[k] = S48[k].replace(a, b)
_i = S48["script"].index("function openHome(os){"); _z = S48["script"].index("$('pbb').addEventListener('click',e=>{const b=e.target.closest('[data-os]')", _i)
S48["script"] = S48["script"][:_i] + r"""function openHome(os){const T='📱 在手機桌面放一個圖示',my=isIOS?'i':/Android/.test(UA)?'a':'',k=os||my||'i',same=!my||k===my,BR=k==='i'?'Safari':'Chrome',li=(n,t,p)=>`<li><i>${n}</i><div class="tx">${t}</div>${p?`<div class="pic">${p}</div>`:''}</li>`,top='<p style="margin:0">做一次就好。以後像開 App 一樣，點一下就能用，不用下載。</p>'+(k==='i'?'<p class="htip"><b>💡 也會用旅遊分帳、請假這些工具嗎？</b><br>那就不用一個一個放。放一個「生活工具」圖示，全部都在裡面。<br><a href="index.html#add">改放「生活工具」›</a></p>':'')+`<div class="os" role="group" aria-label="你的手機是哪一種"><button type="button" data-os="i" class="${k==='i'?'on':''}" aria-pressed="${k==='i'}">iPhone</button><button type="button" data-os="a" class="${k==='a'?'on':''}" aria-pressed="${k==='a'}">安卓手機</button></div>`,end='<p class="msg gmsg" role="status"></p>';let n=1;
 if(inApp&&same){pbOpen(T,top+`<ol class="gd">${inApp==='LINE'?li(1,`你現在是從 LINE 點進來的，這裡不能放圖示。先點這個按鈕換個地方開：<br><button type="button" data-kex="1">用 ${BR} 打開</button>`):li(1,`你現在是從別的 App 點進來的，這裡不能放圖示。請點畫面上的「⋯」，選「用 ${BR} 打開」`)}${li(2,'打開後，再點一次「在手機桌面放圖示」')}</ol>`+end);return}
 if(k==='i'){const has=same&&H.some(r=>r.n||r.p);pbOpen(T,top+`<ol class="gd">${has?li(n++,'先點這個按鈕，把你記過的價格複製起來，等一下要帶過去<br><button type="button" data-kc="1">📋 複製我記的價格</button>'):''}${li(n++,'在螢幕下面找這個符號，點下去。<br>沒看到的話，先點「⋯」',PIC.share)}${li(n++,'手指往上滑，找到這一行，點下去',PIC.add)}${li(n++,'點右上角的<b>「加入」</b>')}${li(n++,'完成！手機桌面會多這個圖示'+(has?'。<br>第一次打開時，照畫面點<b>「貼上」</b>，記過的價格就會出現':''),PIC.home)}</ol>`+end);return}
 const one=DIP&&same;pbOpen(T,top+`<ol class="gd">${one?li(n++,'點這個按鈕，手機問你的時候，點「安裝」<br><button type="button" data-kd="1">放到手機桌面</button>'):li(n++,'點右上角的三個點',PIC.dots)+li(n++,'找到這一行，點下去。<br>有的手機寫的是「安裝應用程式」',PIC.adda)+li(n++,'手機問你的時候，點「新增」或「安裝」')}${li(n++,'完成！手機桌面會多這個圖示。記過的價格都還在',PIC.home)}</ol>`+end)}
""" + S48["script"][_z:]
rep48("body", "📱 加到主畫面，比較不會不見", "📱 在手機桌面放圖示")
rep48("article", "<b>加到主畫面</b>：在「幫我記價」最下面按「加到主畫面」，照著圖做一次，以後點桌面圖示就能打開。", "<b>在手機桌面放圖示</b>：到「幫我記價」最下面，點「在手機桌面放圖示」，照著圖做一次，以後點圖示就能打開。")
rep48("script", "<b>📱 不想讓紀錄不見？</b>把比價計算器加到手機主畫面，像 App 一樣點一下就開。只要做一次。", "<b>📱 下次想看這些價格，怎麼找回來？</b>在手機桌面放一個圖示，像 App 一樣點一下就開。做一次就好。")
rep48("script", "<b>👋 第一次用桌面圖示打開</b>以前在 Safari 記過的價格，要搬過來一次才看得到。", "<b>👋 以前記過價格嗎？</b>那些價格還在，沒有不見，只是這裡還看不到。照著做一次，就能拿過來。")
rep48("script", 'data-kt="go">搬過來</button>', 'data-kt="go">教我拿過來</button>')
rep48("script", "我沒有記過，不用搬", "我以前沒記過")
rep48("script", "<b>已經按過「複製我的紀錄」？</b>直接按這個：", "<b>剛才點過「複製我記的價格」了嗎？</b>點過的話，直接按這個：")
rep48("script", "📋 貼上我的紀錄</button>", "📋 貼上我記的價格</button>")
rep48("script", "<b>還沒複製？</b>照這 3 步做：", "<b>還沒點過？</b>照這 3 步做：")
rep48("script", "回到 <b>Safari</b>，打開比價計算器", "打開 <b>Safari</b>（藍色指南針的圖示），到你以前記價格的那個網頁")
rep48("script", "按「幫我記價」，滑到最下面按<b>「加到主畫面」</b>，再按<b>「複製我的紀錄」</b>", "點「幫我記價」，滑到最下面，點<b>「在手機桌面放圖示」</b>，再點<b>「複製我記的價格」</b>")
rep48("script", "回到這裡，按上面的<b>「貼上我的紀錄」</b>", "回到這裡，點上面的<b>「貼上我記的價格」</b>")
rep48("script", "pbOpen('把 Safari 的紀錄搬過來'", "pbOpen('把以前記的價格拿過來'")
CSS += """.htip{margin:12px 0 0;padding:11px 13px;border-radius:12px;background:#fff6dc;color:#5c4300;font-size:15px;line-height:1.55}.htip b{color:inherit}.htip a{display:inline-block;padding:4px 0;margin-left:4px;color:#0b5e41;font-weight:700}
.hadd{display:flex;align-items:center;gap:13px;width:100%;min-height:66px;margin:18px 0 6px;padding:11px 14px;border:1.5px solid #cfe3d9;border-radius:16px;background:#f3faf6;color:#1f2d27;font-size:16px;font-weight:700;line-height:1.4;text-align:left}.hadd[hidden]{display:none}.hadd img{width:44px;height:44px;border-radius:11px;flex:none}.hadd span{flex:1}.hadd small{display:block;font-size:14px;font-weight:400;color:#51605a}.hadd i{font-style:normal;color:#0f7a55;font-size:20px}
#hwrap[hidden]{display:none}#hwrap .gd img{width:58px;height:58px;border-radius:14px;display:block}#hwrap .os{margin-top:12px}#hwrap p{font-size:16px;line-height:1.6}
"""
_pic = {}
for _k, _p in (("share", r"share:'(<svg.*?</svg>)'"), ("add", r"\n add:'(<svg.*?</svg>)'"), ("dots", r"PIC\.dots='(<svg.*?</svg>)'"), ("adda", r"PIC\.adda='(<svg.*?</svg>)'")):
    _pic[_k] = _r48.search(_p, S48["script"], _r48.S)[1]
HADD = '<button type="button" class="hadd" id="hadd" hidden><img src="home-180.png" alt="" width="44" height="44" loading="lazy"><span>下次怎麼找到這個網站？<small>在手機桌面放一個圖示，像 App 一樣點一下就開</small></span><i aria-hidden="true">›</i></button>'
HWRAP = '<div class="nwrap" id="hwrap" hidden><div class="nsheet" role="dialog" aria-modal="true" aria-labelledby="hh"><div class="nhd"><h2 id="hh">📱 在手機桌面放一個圖示</h2><button type="button" id="hx" aria-label="關閉">✕</button></div><div id="hbody"></div></div></div>'
HJS = r"""<script>(function(){var $=function(i){return document.getElementById(i)},UA=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(UA)||/Macintosh/.test(UA)&&navigator.maxTouchPoints>1,and=/Android/.test(UA),line=/\bLine\//i.test(UA),app=line||/FBAN|FBAV|Instagram/.test(UA),alone=navigator.standalone===true||matchMedia('(display-mode: standalone)').matches,dip=null,last=null;
var P=__PIC__,IC='<img src="home-180.png" alt="生活工具的圖示">';
addEventListener('beforeinstallprompt',function(e){e.preventDefault();dip=e});
function had(k,f){try{var d=JSON.parse(localStorage.getItem(k)||'null');return !!d&&f(d)}catch(e){return false}}
function li(n,t,p){return '<li><i>'+n+'</i><div class="tx">'+t+'</div>'+(p?'<div class="pic">'+p+'</div>':'')+'</li>'}
function draw(os){var my=ios?'i':and?'a':'',k=os||my||'i',same=!my||k===my,n=1,br=k==='i'?'Safari':'Chrome',h='<p style="margin:0">做一次就好。以後像開 App 一樣，點一下就能用，不用下載。</p><div class="os" role="group" aria-label="你的手機是哪一種"><button type="button" data-os="i" class="'+(k==='i'?'on':'')+'" aria-pressed="'+(k==='i')+'">iPhone</button><button type="button" data-os="a" class="'+(k==='a'?'on':'')+'" aria-pressed="'+(k==='a')+'">安卓手機</button></div><ol class="gd">';
 if(app&&same){h+=li(1,line?'你現在是從 LINE 點進來的，這裡不能放圖示。先點這個按鈕換個地方開：<br><button type="button" data-ex="1">用 '+br+' 打開</button>':'你現在是從別的 App 點進來的，這裡不能放圖示。請點畫面上的「⋯」，選「用 '+br+' 打開」')+li(2,'打開後，照著畫面做就好')+'</ol>'}
 else if(k==='i'){h+=li(n++,'在螢幕下面找這個符號，點下去。<br>沒看到的話，先點「⋯」',P.share)+li(n++,'手指往上滑，找到這一行，點下去',P.add)+li(n++,'點右上角的<b>「加入」</b>')+li(n++,'完成！手機桌面會多這個圖示，名字是「生活工具」。所有工具都在裡面',IC)+'</ol>';
  if(!alone){var a=had('twtools:uph',function(d){return d.length>0}),b=had('twtools:trips',function(d){return d.trips&&d.trips.some(function(t){return t.exp&&t.exp.length||t.members&&t.members.length})});
   if(a||b)h+='<p class="htip"><b>💡 你以前記的東西都還在，不會不見</b><br>只是新圖示第一次打開時，會看不到，這是正常的。'+(a?'<br><br><b>比價記的價格：</b>用新圖示打開「比價計算器」，畫面會教你拿過來。':'')+(b?'<br><br><b>旅遊分帳的帳：</b>還不能拿過去。已經在記的，請先繼續用現在這個網頁記。':'')+'</p>'}}
 else h+=(dip&&same?li(n++,'點這個按鈕，手機問你的時候，點「安裝」<br><button type="button" data-ins="1">放到手機桌面</button>'):li(n++,'點右上角的三個點',P.dots)+li(n++,'找到這一行，點下去。<br>有的手機寫的是「安裝應用程式」',P.adda)+li(n++,'手機問你的時候，點「新增」或「安裝」'))+li(n++,'完成！手機桌面會多這個圖示，名字是「生活工具」。以前填過的都還在',IC)+'</ol>';
 $('hbody').innerHTML=h}
function open(){last=document.activeElement;draw();$('hwrap').hidden=false;document.body.style.overflow='hidden';$('hx').focus()}
function close(){$('hwrap').hidden=true;document.body.style.overflow='';if(location.hash==='#add')history.replaceState(null,'',location.pathname+location.search);if(last&&last.offsetParent)last.focus()}
$('hadd').hidden=alone||!(ios||and);$('hadd').onclick=open;$('hx').onclick=close;$('hwrap').onclick=function(e){if(e.target===this)close()};
$('hbody').onclick=function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.os)draw(b.dataset.os);else if(b.dataset.ex)location.href='https://geslsc.github.io/tw-tools/index.html?openExternalBrowser=1#add';else if(b.dataset.ins&&dip){dip.prompt();dip=null;close()}};
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!$('hwrap').hidden)close()});
if(location.hash==='#add'&&!alone)open()})()</script>"""
_p47 = post36
def post36():
    _p47()
    fp = os.path.join(OUT, "index.html"); s = open(fp, encoding="utf-8").read()
    a = "<h2>為什麼做這個網站？</h2>"; assert s.count(a) == 1
    s = s.replace(a, HADD + a)
    assert s.count("\n</body>") == 1
    s = s.replace("\n</body>", HWRAP + HJS.replace("__PIC__", _j47.dumps(_pic, ensure_ascii=False)) + "\n</body>")
    open(fp, "w", encoding="utf-8").write(s)
