# v52：旅遊分帳—頁面開著時點別本連結會切過去；移除前說清楚影響範圍；同時開兩個分頁不會互相蓋掉帳本清單
rep50("script", "const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(D))}catch(_){}};", r"""// 同時開好幾個分頁時，先合併別的分頁改過的帳本，才不會用舊清單蓋掉新的
let B0=new Map(D.trips.map(t=>[t.id,JSON.stringify(t)])),liveId=null;
function pull(){let o=null;try{o=JSON.parse(localStorage.getItem(KEY)||'null')}catch(_){}if(!o||!Array.isArray(o.trips)||!o.trips.length)return false;
 let ch=false;const st=new Set(o.trips.map(t=>t.id)),keep=D.trips.filter(t=>{if(st.has(t.id)||!B0.has(t.id)||JSON.stringify(t)!==B0.get(t.id))return true;ch=true;return false});
 o.trips.forEach(t=>{const j=JSON.stringify(t),m=keep.find(x=>x.id===t.id);if(!m){if(!B0.has(t.id)){keep.push(migrate(t));B0.set(t.id,j);ch=true}return}
  const mj=JSON.stringify(m);if(mj===j||mj!==B0.get(t.id)||m.id===liveId)return;Object.keys(m).forEach(k=>delete m[k]);Object.assign(m,migrate(t));B0.set(t.id,j);ch=true});
 if(!keep.length)keep.push(newTrip('我的第一趟旅程'));D.trips=keep;return ch}
const save=()=>{const c=D.cur;pull();if(!D.trips.some(t=>t.id===D.cur))D.cur=D.trips[0].id;B0=new Map(D.trips.map(t=>[t.id,JSON.stringify(t)]));try{localStorage.setItem(KEY,JSON.stringify(D))}catch(_){}if(c!==D.cur)setTimeout(reopen,0)};
function reopen(){closeSet();askDel(0);resetForm();sel=new Set();draw();startSync()}
function peek(){const c=D.cur;if(!pull())return;if(D.trips.some(t=>t.id===c)){draw();return}D.cur=D.trips[0].id;reopen()}
addEventListener('storage',e=>{if(e.key===KEY)peek()});document.addEventListener('visibilitychange',()=>{if(!document.hidden)peek()});""")
rep50("script", "function startSync(){stopSync();const S=T();if(!S.cloud)return;", "function startSync(){stopSync();const S=T();liveId=S.cloud?S.id:null;if(!S.cloud)return;")
rep50("script", "function joinLink(){const m=", "function joinLink(){pull();const m=")
rep50("script", "let t=D.trips.find(x=>x.cloud===tid);if(!t){", "let t=D.trips.find(x=>x.cloud===tid);const had=!!t;if(!t){")
rep50("script", "msg('smsg','已加入朋友的共編帳本，大家記的帳會即時同步',true)", "msg('smsg',had?'已切換到「'+t.name+'」':'已加入朋友的共編帳本，大家記的帳會即時同步',true)")
rep50("script", "joinLink();checkImport();draw();startSync();", "joinLink();checkImport();draw();startSync();\n// 頁面已經開著時，再點別本帳本的連結也要切過去\naddEventListener('hashchange',()=>{if(/^#trip=/.test(location.hash)){checkImport();return}if(joinLink()){reopen();scrollTo(0,0)}});")
s = S50["script"]; a = s.index("let delArm=false;$('deltrip').onclick"); b = s.index("function okName()")
S50["script"] = s[:a] + r"""function askDel(on){const S=T(),b=$('delbox');if(!on){b.hidden=true;b.innerHTML='';return}const n=esc(S.name),id=S.id;b.hidden=false;
 b.innerHTML=S.cloud?`<b>把「${n}」從這支手機拿掉？</b><ul><li>朋友那邊還是看得到</li><li>你的其他帳本不受影響</li></ul><p>以後想再看，要用這本的連結打開。<br>建議先複製，傳給自己留著。</p><button type="button" class="plain" id="delcp">🔗 複製這本的連結</button>`
  :`<b>刪除「${n}」？</b><ul><li>這本只存在這支手機，<strong>刪了就找不回來</strong></li><li>你的其他帳本不受影響</li></ul>`;
 b.innerHTML+=`<div class="db"><button type="button" id="delok">${S.cloud?'從這支手機拿掉':'刪除這本'}</button><button type="button" class="plain" id="delno">先不要</button></div>`;
 const c=$('delcp');if(c)c.onclick=function(){copy(location.href.split('#')[0].split('?')[0]+'#c='+S.cloud,this,'已複製，貼給自己留著 ✓')};
 $('delno').onclick=()=>askDel(0);
 $('delok').onclick=()=>{askDel(0);closeSet();stopSync();D.trips=D.trips.filter(t=>t.id!==id);if(!D.trips.length)D.trips.push(newTrip('我的第一趟旅程'));if(!D.trips.some(t=>t.id===D.cur))D.cur=D.trips[0].id;resetForm();sel=new Set();save();startSync();draw();msg('smsg','已拿掉，現在看到的是「'+T().name+'」',true)};}
$('deltrip').onclick=()=>{closeSet();askDel($('delbox').hidden)};
""" + s[b:]
rep50("script", "$('trip').onchange=()=>{closeSet();", "$('trip').onchange=()=>{closeSet();askDel(0);")
rep50("script", "$('newtrip').onclick=()=>{const", "$('newtrip').onclick=()=>{askDel(0);const")
rep50("script", "if($('renbox').style.display==='none')openSet()", "askDel(0);if($('renbox').style.display==='none')openSet()")
rep50("body", '<div id="renbox"', '<div id="delbox" class="delbox" hidden></div>\n<div id="renbox"')
CSS += ".delbox{background:var(--warm-soft);border:1px solid var(--warm);border-radius:14px;padding:14px;margin:0 0 14px}.delbox[hidden]{display:none}.delbox>b{font-size:17px;overflow-wrap:anywhere}.delbox ul{margin:8px 0;padding-left:20px}.delbox p{margin:0 0 10px;font-size:15px}.delbox .db{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}\n"
# 帳本分享用綠色 LINE 按鈕；頁尾的分享改成不顯眼的「推薦工具」，避免按錯
rep50("script", """<h3>☁ 多人共編中</h3><p class="sub" style="margin:0 0 10px">把連結貼到 LINE 群組，大家都能一起記帳，畫面會即時同步。拿到連結的人都能編輯，只傳給一起出遊的人就好。</p><button type="button" class="blue" id="copycl">複製共編連結</button><input id="cllink" readonly style="margin-top:10px;font-size:14px" value="${esc(location.href.split('#')[0].split('?')[0]+'#c='+S.cloud)}" onclick="this.select()" aria-label="共編連結">`""",
 """<h3>☁ 找大家一起記「${esc(S.name)}」</h3><p class="sub" style="margin:0 0 10px">把這本帳傳給一起出遊的人，點開就能一起記。拿到的人都能修改，不要傳給不認識的人。</p><div class="clb">${/Android|iPhone|iPad|iPod/.test(navigator.userAgent)||navigator.maxTouchPoints>1?`<a class="ln" id="linecl" target="_blank" rel="noopener" href="https://line.me/R/share?text=${encodeURIComponent(invTxt(S))}">用 LINE 傳這本帳</a>`:''}<button type="button" class="blue" id="copycl">複製這本帳的連結</button></div>`""")
rep50("script", "copy(`「${S.name}」一起出發 🏞️\\n路上誰先付的都記在這，盡情玩，回來再一起算！\\n`+location.href.split('#')[0].split('?')[0]+'#c='+S.cloud,this,", "copy(invTxt(S),this,")
rep50("script", "function drawCloud(){", "const invTxt=S=>`「${S.name}」一起出發 🏞️\\n路上誰先付的都記在這，盡情玩，回來再一起算！\\n`+location.href.split('#')[0].split('?')[0]+'#c='+S.cloud;\nfunction drawCloud(){")
S50["script"] = S50["script"].replace("已開啟多人共編！複製連結貼到 LINE 群組就好", "已開啟多人共編！把這本帳傳給朋友就好")
CSS += ".clb{display:flex;flex-direction:column;gap:10px}.clb .ln{display:flex;align-items:center;justify-content:center;min-height:50px;border-radius:12px;background:#06c755;color:#fff;font-weight:700;text-decoration:none}.clb .blue{margin:0;width:100%}.rectool{margin:18px 2px;color:var(--muted);font-size:15px;text-align:center}.rectool button{background:none;color:var(--accent);border:0;padding:10px;min-height:44px;font-size:15px;font-weight:700;text-decoration:underline;box-shadow:none}.rectool small{display:block}\n"
_p51 = post36
def post36():
    _p51()
    import re
    fp = os.path.join(OUT, "split.html"); s = open(fp, encoding="utf-8").read()
    s, n = re.subn(r'<div class="share"><a class="line".*?</button></div>', '', s, flags=re.S); assert n == 1, n
    a = '<h2>其他好用工具</h2>'; assert s.count(a) == 1
    s = s.replace(a, '''<div class="rectool"><b>身邊有愛揪出去玩的朋友嗎？</b><button type="button" id="rect">🧳 推薦給他用</button><small>只會傳這個工具，不會傳你的帳本</small></div>\n''' + a)
    open(fp, "w", encoding="utf-8").write(s)
CSS += "#delcp{background:#fff;border:1px solid var(--warm);color:var(--ink);font-weight:700}\n"

rep50("script", "function drawCloud(){", """$('rect').onclick=function(){const t='下次出去玩用這個 🧳\\n誰先付的記一下，回來自動算好誰該給誰，不用再翻對話紀錄。\\n點開就能用，不用下載。\\n'+new URL('trip.html',location.href.split('#')[0]).href.split('?')[0];
 if(navigator.share&&(navigator.maxTouchPoints>1||/Mobi/.test(navigator.userAgent)))navigator.share({text:t}).catch(()=>{});else copy(t,this,'已複製，去 LINE 貼上 ✓')};
function drawCloud(){""")
import re as _r52
CSS = _r52.sub(r"\.rectool\{.*?\.rectool small\{display:block\}", ".rectool{margin:22px 0;padding:18px 16px;border-radius:16px;background:#fdf1df;text-align:center}.rectool b{display:block;font-size:17px}.rectool button{width:100%;max-width:340px;min-height:50px;margin:12px auto 8px;display:block;background:#d9743c;color:#fff;border:0;border-radius:12px;font-size:17px;font-weight:700}.rectool button:hover{background:#c26230}.rectool small{display:block;color:#6b5343}", CSS)
_p52 = post36
def post36():
    _p52()
    # 推薦專用網址：預覽圖跟邀請朋友記帳的不一樣，點開直接到分帳工具
    U = "https://geslsc.github.io/tw-tools/"; ti = "出去玩，誰先付的？一起記，回來自動算好"; de = "大家一起記花費，自動算出誰該給誰。點開就能用，不用下載。"
    open(os.path.join(OUT, "trip.html"), "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{ti}</title><meta name="description" content="{de}"><meta name="robots" content="noindex"><link rel="canonical" href="{U}split.html"><meta property="og:type" content="website"><meta property="og:title" content="{ti}"><meta property="og:description" content="{de}"><meta property="og:image" content="{U}og-trip.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{U}trip.html"><meta name="twitter:card" content="summary_large_image"><script>location.replace("split.html")</script></head><body><p><a href="split.html">打開旅遊分帳</a></p></body></html>''')
