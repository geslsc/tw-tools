# v36：把紀錄留好（A 加到主畫面、B 傳給自己、C 自動提醒備份），全部不經過伺服器
import shutil as _sh
S36 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep36(k, a, b, n=1):
    assert S36[k].count(a) == n, (S36[k].count(a), a[:80])
    S36[k] = S36[k].replace(a, b)
CSS += """.tip3{position:relative;background:#eef6ff;border:1.5px solid #b9d4f0;border-radius:14px;padding:12px 44px 13px 14px;margin:14px 0;font-size:15px;line-height:1.55;color:#17324d}.tip3:empty{display:none}.tip3 b{display:block;font-size:16.5px}.tip3 .x{position:absolute;top:4px;right:4px;width:40px;height:40px;min-height:40px;padding:0;background:none;color:#4b6075;font-size:17px;border:0}.tip3 .go{margin-top:9px;min-height:44px}
.keep{display:grid;gap:9px;margin-top:10px}.keep button{width:100%;min-height:50px;margin:0}.kst{font-size:14.5px;border-radius:11px;padding:8px 12px;background:#f4f6f8;margin:8px 0 0}.kst.ok{background:#e6f4ea;color:#1f6b32}.kst.no{background:#fff3cd;color:#6b4a00}.kmore{margin-top:12px}
.gd{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:11px}.gd li{display:grid;grid-template-columns:34px 1fr;gap:4px 11px;background:#f7f9fa;border-radius:14px;padding:12px}.gd li>i{width:34px;height:34px;border-radius:50%;background:#1f6b32;color:#fff;font-style:normal;font-weight:800;display:grid;place-items:center;font-size:17px}.gd .tx{align-self:center;font-size:16px;line-height:1.5}.gd .pic{grid-column:2;margin-top:3px}.gd button{margin-top:7px;min-height:44px}.gd svg{display:block;max-width:100%;height:auto}.pt{width:100%;min-height:92px;border:1.5px solid var(--line);border-radius:12px;padding:10px;font:inherit;font-size:16px;box-sizing:border-box}
"""
a = S36["body"].index("<h3>💾 備份</h3>"); z = S36["body"].index('<p class="msg" id="bkmsg"', a)
S36["body"] = S36["body"][:a] + """<h3>💾 把紀錄留好</h3><p class="sub" style="margin:0">紀錄會自動記在這支手機裡，不會傳到我們這邊。</p><p class="kst" id="kst"></p><div class="keep"><button type="button" id="ksend">📤 傳給自己（LINE）</button><button type="button" class="ghost" id="kback">📥 把紀錄拿回來</button><button type="button" class="ghost" id="khome">📱 加到主畫面，比較不會不見</button></div>
<details class="kmore"><summary>其他方法：用檔案備份、全部清除</summary><div class="bkf"><button type="button" id="bkout">下載備份檔</button><button type="button" id="bkin">從備份檔拿回來</button><button type="button" id="hclr">全部清除</button></div></details>""" + S36["body"][z:]
rep36("body", '<div id="vbook" class="bk" hidden>', '<div class="tip3" id="tipb" hidden></div><div id="vbook" class="bk" hidden>')
# 還原：抽成共用，補上賣場、運費、網址
s = S36["script"]; a = s.index("const j=JSON.parse(await f.text());"); b = s.index("}catch(_){$('bkmsg').textContent='這個檔案讀不出來", a)
m0 = s.index(".map(r=>({id:r.id,pid:", a); m1 = s.index("}));", m0) + 2; mp = s[m0:m1]
for x, y in (("n:s(r.n,20)", "n:s(r.n,40)"), ("st:s(r.st,20),", "st:s(r.st,20),sp:s(r.sp,24),sh:+r.sh>0?String(+r.sh):'',url:urlOf(r.url),")):
    assert mp.count(x) == 1, x; mp = mp.replace(x, y)
mp = mp.replace("num(", "bnum(")
s = s[:a] + "const j=JSON.parse(await f.text());if(j.tool!=='twtools-price'||!Array.isArray(j.H))throw 0;const n=impH(j.H);$('bkmsg').textContent=impT(n,j.H.length)" + s[b:]
h = s.index("$('bkfile').addEventListener('change'")
s = s[:h] + r"""const bnum=v=>+v>=0?+v:0;
function impList(l){const has=new Set(H.map(r=>r.id)),seen=new Set(),s=(v,n)=>typeof v==='string'?v.slice(0,n):'';return l.slice(0,500).filter(r=>r&&/^[a-z0-9]{4,24}$/i.test(r.id)&&!has.has(r.id)&&!seen.has(r.id)&&seen.add(r.id)&&+r.t>0)""" + mp + r""")}
function impH(l){const add=impList(l),mine=new Set(H.map(r=>r.pid)),to={};add.forEach(r=>{if(!r.dr&&!mine.has(r.pid)&&!(r.pid in to))to[r.pid]=pidFind(r.n,gR(r),r.id)||r.pid});add.forEach(r=>{if(to[r.pid])r.pid=to[r.pid]});H.push(...add);hsave();return add.length}
const impT=(n,all)=>n?`拿回來了，加了 ${n} 筆${all>n?`（${all-n} 筆本來就有）`:''}。`:'這些紀錄本來就都有了。';
""" + s[h:]
S36["script"] = s
rep36("script", "document.body.appendChild(a);a.click();a.remove();$('bkmsg')", "document.body.appendChild(a);a.click();a.remove();bkDone();$('bkmsg')")
S36["script"] += r"""
// ---------- 把紀錄留好：A 加到主畫面、B 傳給自己、C 提醒
const BKK='twtools:upk';let BK={};try{BK=JSON.parse(localStorage.getItem(BKK)||'{}')||{}}catch(_){}
const bks=()=>{try{localStorage.setItem(BKK,JSON.stringify(BK))}catch(_){}};
const UA=navigator.userAgent,isIOS=/iPhone|iPad|iPod/.test(UA)||/Macintosh/.test(UA)&&navigator.maxTouchPoints>1,inApp=/\bLine\//i.test(UA)?'LINE':/FBAN|FBAV|Instagram/.test(UA)?'這個 App':'',alone=()=>navigator.standalone===true||matchMedia('(display-mode: standalone)').matches;
const newN=()=>H.filter(r=>okR(r)&&r.t>(BK.t||0)).length;
function bkDone(){BK.t=Date.now();BK.c=0;bks();keepSt();tips()}
function keepSt(){const e=$('kst'),n=newN(),d=BK.t?new Date(BK.t):0;e.className='kst '+(!H.length?'':n>=20||!BK.t&&n?'no':'ok');e.textContent=!H.length?'還沒有紀錄。':BK.t?`上次備份：${d.getMonth()+1}/${d.getDate()}${n?`，之後又記了 ${n} 筆`:'，都備份好了 ✓'}`:`還沒備份過，現在有 ${H.length} 筆。`;$('khome').hidden=alone()}
// 打包成連結：資料就在連結裡，不會上傳
const PURL='https://geslsc.github.io/tw-tools/unit-price.html?openExternalBrowser=1#b=',PF=['id','pid','n','p','q','pk','u','k','v','c','f','st','sp','sh','url','until','sc','twd','base','cnt','dr','t'];
const b64=u=>{let s='';for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode.apply(null,u.subarray(i,i+8192));return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')},unb=t=>Uint8Array.from(atob(t.replace(/-/g,'+').replace(/_/g,'/')),c=>c.charCodeAt(0));
async function pack(){const l=H.filter(r=>r.n||r.p).map(r=>PF.map(k=>k==='t'?Math.round(r.t/1000):k==='f'||k==='dr'?r[k]?1:0:k==='pid'&&r.pid===r.id?'':k==='twd'||k==='base'?+(+r[k]||0).toFixed(3):r[k]??'')),u=new TextEncoder().encode(JSON.stringify(l));let c='0'+b64(u);
 try{if(window.CompressionStream){const z=new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer());c='1'+b64(z)}}catch(_){}return {n:l.length,url:PURL+c}}
async function unpack(t){const m=String(t||'').slice(0,400000).match(/[#&]b=([01])([A-Za-z0-9_-]{4,})/);if(!m)return null;try{let u=unb(m[2]);if(m[1]==='1'){const rd=new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(),ps=[];let n=0;for(;;){const {done,value}=await rd.read();if(done)break;n+=value.length;if(n>3e6)throw 0;ps.push(value)}u=new Uint8Array(n);n=0;ps.forEach(p=>{u.set(p,n);n+=p.length})}
 const l=JSON.parse(new TextDecoder().decode(u));if(!Array.isArray(l))return null;return l.filter(Array.isArray).map(a=>{const r={};PF.forEach((k,i)=>r[k]=a[i]);r.t=+r.t*1000;r.pid=r.pid||r.id;r.sh=r.sh?String(r.sh):'';return r})}catch(_){return null}}
let PK=null,pkT=0;const pkPrep=()=>{PK=null;clearTimeout(pkT);pkT=setTimeout(()=>pack().then(p=>PK=p).catch(()=>{}),400)};
const pkMsg=p=>{const d=new Date();return `我的比價紀錄（${d.getMonth()+1}/${d.getDate()}，${p.n} 筆）\n要拿回來時，點下面的連結：\n${p.url}`};
async function copyT(t){try{await navigator.clipboard.writeText(t);return true}catch(_){const a=document.createElement('textarea');a.value=t;a.style.cssText='position:fixed;top:0;opacity:0';document.body.appendChild(a);a.select();let ok=false;try{ok=document.execCommand('copy')}catch(__){}a.remove();return ok}}
const say=t=>{$('bkmsg').textContent=t;const e=$('pbo').hidden?null:$('pbb').querySelector('.gmsg');if(e)e.textContent=t};
async function sendMe(){if(!H.some(r=>r.n||r.p)){say('還沒有紀錄可以傳。');return}const p=PK||await pack();if(p.url.length>7000){const f=new File([JSON.stringify({tool:'twtools-price',v:1,H,lrn:S.lrn||{}})],'比價紀錄備份-'+today()+'.json',{type:'application/json'});
  if(navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]});bkDone();say('紀錄比較多，這次用檔案傳。要拿回來時，用「從備份檔拿回來」。')}catch(e){if(e.name!=='AbortError')$('bkout').click()}}else $('bkout').click();return}
 const t=pkMsg(p);if(navigator.share){try{await navigator.share({text:t});bkDone();say('傳好了！換手機時，點那個連結就能拿回來。');return}catch(e){if(e.name==='AbortError')return}}
 if(await copyT(t)){bkDone();say('已經幫你複製好了。打開 LINE，貼到跟自己的聊天室就完成。')}else openShow(t)}
function openShow(t){pbOpen('複製這段文字',`<p class="sub">長按下面的文字，全選後複製，再貼到 LINE 傳給自己。</p><textarea class="pt" readonly rows="6">${esc(t)}</textarea>`)}
function openBack(){pbOpen('把紀錄拿回來',`<ol class="gd"><li><i>1</i><div class="tx">到 LINE 找到你傳給自己的那則訊息，<b>長按 → 複製</b></div></li><li><i>2</i><div class="tx">回到這裡，按「貼上」<br><button type="button" data-kp="1">📋 貼上</button></div></li></ol><p class="sub" style="margin:12px 0 5px">按鈕沒反應的話，長按下面的格子貼上：</p><textarea class="pt" id="kpt" placeholder="貼在這裡" aria-label="貼上備份的文字"></textarea><p class="msg gmsg" role="status"></p><button type="button" class="plain" data-kf="1">我是用檔案備份的</button>`)}
async function gotT(t){const l=await unpack(t);if(!l){say('這段文字裡找不到紀錄，請把整則訊息都複製起來再貼一次。');return}askIn(l)}
function askIn(l){const add=impList(l),nm=[...new Set(add.map(r=>r.n).filter(Boolean))];if(!add.length){pbOpen('把紀錄拿回來',`<p>${l.length?'這些紀錄你都有了，不用再放一次。':'裡面沒有紀錄。'}</p><div class="ab"><button type="button" class="full" data-kx="1">知道了</button></div>`);return}
 window._in=l;pbOpen(`要放進 ${add.length} 筆紀錄嗎？`,`<p>${nm.slice(0,6).map(esc).join('、')}${nm.length>6?`…等 ${nm.length} 種商品`:''}</p><p class="sub">這支手機原本的紀錄不會被刪掉。</p><div class="ab"><button type="button" class="full" data-kin="1">放進來</button><button type="button" class="full ghost" data-kx="1">不用了</button></div>`)}
const ICO='<rect width="54" height="54" rx="13" fill="#1f6b32"/><text x="27" y="27" text-anchor="middle" font-size="19" font-weight="900" fill="#fff">比價</text><rect x="13" y="37" width="7" height="8" rx="2" fill="#ffe27a"/><rect x="23.500" y="33" width="7" height="12" rx="2" fill="#8fc7a0"/><rect x="34" y="36" width="7" height="9" rx="2" fill="#5aa671" transform="translate(0 -5) scale(1 1.12)"/>';
const PIC={share:'<svg width="210" height="54" viewBox="0 0 210 54" aria-hidden="true"><rect x="1" y="1" width="208" height="52" rx="14" fill="#fff" stroke="#e67700" stroke-width="2.500" stroke-dasharray="5 4"/><path d="M91 23h-6v20h40V23h-6M105 34V9M97 16l8-8 8 8" fill="none" stroke="#1677ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 add:'<svg width="230" height="54" viewBox="0 0 230 54" aria-hidden="true"><rect x="1" y="1" width="228" height="52" rx="12" fill="#fff" stroke="#e67700" stroke-width="2.500" stroke-dasharray="5 4"/><text x="16" y="33" font-size="17" fill="#222">加入主畫面</text><rect x="188" y="15" width="24" height="24" rx="6" fill="none" stroke="#222" stroke-width="2.200"/><path d="M200 21v12M194 27h12" stroke="#222" stroke-width="2.200" stroke-linecap="round"/></svg>',
 home:`<svg width="230" height="84" viewBox="0 0 230 84" aria-hidden="true"><rect width="230" height="84" rx="14" fill="#dfe8f2"/><g transform="translate(14 9)"><rect width="54" height="54" rx="13" fill="#b9c6d3"/></g><g transform="translate(88 9)">${ICO}</g><g transform="translate(162 9)"><rect width="54" height="54" rx="13" fill="#b9c6d3"/></g><text x="115" y="78" text-anchor="middle" font-size="12" fill="#222">比價</text></svg>`};
let DIP=null;addEventListener('beforeinstallprompt',e=>{e.preventDefault();DIP=e});
function openHome(){const li=(n,t,p)=>`<li><i>${n}</i><div class="tx">${t}</div>${p?`<div class="pic">${p}</div>`:''}</li>`,top='<p style="margin:0">把這個網站變成手機桌面上的圖示，以後點一下就打開，紀錄也比較不會不見。</p>',end='<p class="msg gmsg" role="status"></p>';
 const BR=isIOS?'Safari':'Chrome';if(inApp){pbOpen('加到主畫面',top+`<ol class="gd">${li(1,inApp==='LINE'?`你現在是在 LINE 裡面看，要先換到 ${BR}。<br><button type="button" data-kex="1">用 ${BR} 打開</button>`:`你現在是在別的 App 裡面看。請從選單選「用 ${BR} 開啟」。`)}${li(2,`到 ${BR} 之後，再按一次「加到主畫面」`)}</ol>`+end);return}
 if(isIOS||!/Android/.test(UA)&&window._demo){const has=H.some(r=>r.n||r.p);let n=1;pbOpen('加到主畫面',top+`<ol class="gd">${has?li(n++,'先複製你記過的紀錄<br><button type="button" data-kc="1">📋 複製我的紀錄</button>'):''}${li(n++,'按瀏覽器的<b>「分享」</b>。找不到的話，先按「⋯」',PIC.share)}${li(n++,'往下滑，按<b>「加入主畫面」</b>，再按「加入」',PIC.add)}${li(n++,'以後都點桌面的這個圖示打開'+(has?'。第一次打開時按<b>「貼上」</b>，紀錄就搬過去了':''),PIC.home)}</ol>`+end);return}
 pbOpen('加到主畫面',top+`<ol class="gd">${DIP?li(1,'按下面的按鈕，再按「安裝」<br><button type="button" data-kd="1">加到主畫面</button>'):li(1,'按瀏覽器右上角的<b>「⋮」</b>')+li(2,'按<b>「加到主畫面」</b>或「安裝應用程式」')}${li(DIP?2:3,'以後點桌面的這個圖示打開，紀錄會自動帶過去',PIC.home)}</ol>`+end)}
// 提醒：一次只出現一個，只在打開網頁或換頁時出現，打字打到一半不會跳出來
function tipOf(){if(alone()&&!H.length&&isIOS&&!BK.m)return 'm';const co=matchMedia('(pointer:coarse)').matches;if(co&&!alone()&&!BK.a&&prods().length>=3)return 'a';const n=newN();return n>=20&&n>=(BK.c||0)+(BK.c?20:0)?'c':''}
function tips(f){const k=f||tipOf(),e=$('tipb');e.dataset.k=k;e.hidden=!k;e.innerHTML=!k?'':`<button type="button" class="x" data-kt="x" aria-label="關掉提醒">✕</button>`+(k==='a'?`<b>📱 不想讓紀錄不見？</b>把比價計算器加到手機主畫面，像 App 一樣點一下就開。只要做一次。<br><button type="button" class="go" data-kt="go">教我怎麼加</button>`:k==='c'?`<b>💾 你已經記了 ${Math.max(newN(),f?20:0)} 筆，還沒備份</b>按一下傳到自己的 LINE，換手機也拿得回來。<br><button type="button" class="go" data-kt="go">📤 傳給自己</button>`:`<b>👋 以前在 Safari 記過價格嗎？</b>把剛剛複製的紀錄貼過來就好。<br><button type="button" class="go" data-kt="go">📋 貼上我的紀錄</button>`)}
$('tipb').onclick=e=>{const b=e.target.closest('[data-kt]');if(!b)return;const k=$('tipb').dataset.k;if(b.dataset.kt==='x'){if(k==='c')BK.c=newN();else BK[k]=1;bks();$('tipb').hidden=true;return}if(k==='a'){BK.a=1;bks();$('tipb').hidden=true;openHome()}else if(k==='c')sendMe().then(()=>{const t=$('bkmsg').textContent;if(t&&!BK.c&&BK.t>Date.now()-9e3){$('tipb').hidden=false;$('tipb').dataset.k='';$('tipb').innerHTML='<b>✓ 備份好了</b>'+esc(t)}});else openBack()};
$('ksend').onclick=sendMe;$('kback').onclick=openBack;$('khome').onclick=openHome;
$('pbb').addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;if(d.kx)pbClose();
 else if(d.kin){const l=window._in||[],n=impH(l);window._in=null;pbClose();setV('book');$('bkmsg').textContent=impT(n,l.length);$('hlist').scrollIntoView({block:'center'})}
 else if(d.kp){try{const t=await navigator.clipboard.readText();await gotT(t)}catch(_){say('請長按下面的格子，選「貼上」。');const a=$('kpt');if(a)a.focus()}}
 else if(d.kf){pbClose();$('bkin').click()}
 else if(d.kc){const p=PK||await pack();if(p.url.length>120000){say('紀錄太多了，請改用「下載備份檔」。');return}if(await copyT(pkMsg(p)))b.textContent='✓ 複製好了，繼續下一步';else openShow(pkMsg(p))}
 else if(d.kex){const p=PK||await pack();location.href=p.n&&p.url.length<=7000?p.url:PURL.replace('#b=','')}
 else if(d.kd&&DIP){DIP.prompt();DIP=null;pbClose()}});
$('pbb').addEventListener('input',e=>{if(e.target.id==='kpt'&&/[#&]b=[01]/.test(e.target.value))gotT(e.target.value)});
const _dh=drawHist;drawHist=function(){_dh();keepSt();pkPrep()};const _sv=setV;
document.querySelector('.vt').addEventListener('click',()=>tips());
keepSt();pkPrep();tips();if(alone()&&navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{});
async function fromHash(){if(!/[#&]b=[01]/.test(location.hash))return;const l=await unpack(location.hash);history.replaceState(null,'',location.pathname+location.search.replace(/[?&]openExternalBrowser=1/,''));if(l)askIn(l);else pbOpen('把紀錄拿回來','<p>這個連結不完整，讀不出紀錄。請回到 LINE，長按那則訊息複製整段，再用「把紀錄拿回來」貼上。</p>')}
fromHash();addEventListener('hashchange',fromHash);
"""
# 主畫面圖示要用的檔案
_pwa = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pwa")
def post36():
    for f in sorted(os.listdir(_pwa)): _sh.copy(os.path.join(_pwa, f), os.path.join(OUT, f))
    p = os.path.join(OUT, "unit-price.html"); h = open(p, encoding="utf-8").read(); assert h.count("</head>") == 1
    open(p, "w", encoding="utf-8").write(h.replace("</head>", '<link rel="manifest" href="price.webmanifest"><link rel="apple-touch-icon" href="price-180.png"><meta name="apple-mobile-web-app-title" content="比價"><meta name="apple-mobile-web-app-capable" content="yes"></head>'))
