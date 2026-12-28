# v86：沒填完的照片也同步（上鎖放雲端，填完就清掉）；最上面提醒還有幾張沒填完
def rep86(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
def reb86(a, b, n=1):
    assert S56["body"].count(a) == n, (S56["body"].count(a), a[:90]); S56["body"] = S56["body"].replace(a, b)
CSS += """
.drh{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}.drs{font-size:14px;color:var(--muted);margin:2px 0 10px;line-height:1.6}.drs button{font:inherit;font-weight:600;color:var(--accent);background:none;border:0;padding:6px 0;text-decoration:underline;cursor:pointer}
#drafts{margin-bottom:18px}#drafts:empty{display:none}#drafts .im{object-fit:cover}
"""
# 移到最上面
reb86('<div id="drafts"></div>', ''); reb86('<div id="ask"></div>', '<div id="drafts"></div><div id="ask"></div>')
i86 = S56["script"].index(" $('drafts').innerHTML="); j86 = S56["script"].index(" const qt=toks(q)", i86)
S56["script"] = S56["script"][:i86] + r""" {const on=SY.on(),ph=dr.some(r=>r.ph||r.g||r.img),A=drAll||q?dr:dr.slice(0,3);$('drafts').innerHTML=dr.length&&!q?`<h3>${ph?'📷':'⏳'} 還有 ${dr.length} ${ph&&dr.every(r=>r.ph||r.g||r.img)?'張':'筆'}沒填完</h3><p class="drs">${on?'點一下接著填，開了同步的手機、電腦都看得到。':'點一下接著填。這些只在這裡看得到，<button type="button" data-sy="start">開同步，別的地方也能填</button>'}</p>`+A.map(r=>`<button type="button" class="pc dr" data-ed="${r.id}">${r.img?`<img class="im" src="${r.img}" alt="">`:`<span class="im" data-dph="${r.ph||r.g?r.id:''}">${r.ph||r.g?'📷':'✏️'}</span>`}<span class="m"><b>${esc(r.n||(r.p?'還沒填名稱':'點一下補上價格'))}</b><span>${[r.p?fmt(+r.p)+' '+esc(CS[r.c]||CM[r.c]&&CM[r.c][1]||'元'):'',where(r),r.g&&!r.ph?'照片下載中…':''].filter(Boolean).join('・')} ${tagR(r)}</span></span><span class="ar">›</span></button>`).join('')+(dr.length>A.length?`<button type="button" class="full plain" data-dra="1">看全部 ${dr.length} 筆</button>`:''):'';drTh()}
""" + S56["script"][j86:]
rep86("function drawHist(){", r"""// 草稿的小圖：直接用拍下來的照片
let drAll=0;const drU=new Map();document.addEventListener('click',e=>{if(e.target.closest('[data-dra]')){drAll=1;drawHist()}});
function drTh(){document.querySelectorAll('#drafts [data-dph]').forEach(e=>{const id=e.dataset.dph;if(!id)return;const f=u=>{if(!e.isConnected)return;const g=document.createElement('img');g.className='im';g.alt='';g.src=u;e.replaceWith(g)};if(drU.has(id)){f(drU.get(id));return}phGet(id).then(b=>{if(b){const u=URL.createObjectURL(b);drU.set(id,u);f(u)}}).catch(()=>{})})}
function drawHist(){""")
rep86(" apply(M){const c=new Set(", r""" // 別的地方拍的、還沒填完的：加進來；在別的地方填好或刪掉的：這裡也拿掉（已經填好的絕不動）
 applyD(M,L){const m=new Map(M.map(r=>[r.id,r])),op=QX&&!$('pbo').hidden?QX.id:'';H=H.filter(r=>!r.dr||!L.has(r.id)||m.has(r.id)||r.id===op);const h=new Map(H.map(r=>[r.id,r]));m.forEach((r,id)=>{const o=h.get(id);if(!o)H.push({...clean([r])[0],img:'',ph:0,ocr:'',dr:1,...(r.g?{g:1}:{})});else if(o.dr&&id!==op)Object.assign(o,clean([r])[0],{img:o.img,ph:o.ph,ocr:o.ocr,dr:1},r.g?{g:1}:{})});hsave()},
 phH:id=>phGet(id).then(b=>!!b).catch(()=>false),
 // 放雲端用小一點的就夠看、也夠讀價格
 async phS(id){const b=await phGet(id).catch(()=>0),im=b&&await imgOf(b).catch(()=>0);if(!im)return null;for(const [m,q] of [[1400,.74],[1200,.66],[900,.6]]){const k=Math.min(1,m/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.round(im.width*k);c.height=Math.round(im.height*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);const o=await new Promise(r=>c.toBlob(r,'image/jpeg',q));if(o&&o.size<44e4)return o}return null},
 async phG(id,b){await phPut(id,b).catch(()=>{});const r=H.find(x=>x.id===id);if(r&&!r.ph){r.ph=1;hsave()}},
 apply(M){const c=new Set(""")
# 填好存檔後不用再留雲端記號；沒開同步的人，拍完先提醒一次
rep86("還差「${e}」${x.li&&", "還差「${e}」${SY.on()?'':'，只有這裡看得到'}${x.li&&")

_a86, _b86 = "照片只在你的手機或電腦上辨識，不會上傳。", "讀照片上的字，只在你的手機或電腦上做，不會傳出去。"
reb86(_a86, _b86)
art71("照片只在你的手機或電腦上辨識，不會上傳到任何地方。", "讀照片上的字，只在你的手機或電腦上做，第一次要先準備大約 20 MB，建議連 Wi-Fi，之後就不用等。開了「我的同步」時，還沒填完的照片會先上鎖、暫時放到雲端，方便在別的地方接著填，填完就清掉。")
_p86 = post36
def post36():
    _p86(); f = os.path.join(OUT, "privacy.html"); s = open(f, encoding="utf-8").read(); a = "比價筆記拍的照片只在你的裝置上辨識，不會傳出去。"; assert s.count(a) == 1
    open(f, "w", encoding="utf-8").write(s.replace(a, "比價筆記讀照片上的字，也只在你的裝置上做。只有開了「我的同步」，還沒填完的照片才會上鎖、暫時放到雲端，下面有說明。"))

art71("弄丟了，我們也沒辦法幫你找回來。照片不會同步。", "弄丟了，我們也沒辦法幫你找回來。還沒填完的照片也會同步，填好的照片只留在原本的手機。")
art71("日文名稱讀不準，打你自己看得懂的就好，例如「口罩」。", "日文名稱看得清楚會列出來，按一下就填好；也可以打你自己看得懂的，例如「口罩」。")
