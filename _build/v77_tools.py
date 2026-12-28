# v77：小視窗裡打字不被鍵盤擋；網購截圖也能點價格放大；照片存不進去時先放在這一頁用；沒填完的價格說清楚大家還看不到
def rep77(a, b, n=1, k="script"):
    assert S56[k].count(a) == n, (S56[k].count(a), a[:90]); S56[k] = S56[k].replace(a, b)
# ① 網購截圖：自動填好後，一樣可以點照片換價格
rep77("if(!g||!QX||!QX.ph||RR&&rrOn()&&RR.shop)return;", "if(!g||!QX||!QX.ph)return;")
rep77("on=!!(g&&x.ph&&!(rrOn()&&RR.shop))", "on=!!(g&&x.ph)")
rep77("會自動試著填，不用點。填好後", "會自動試著填；填錯了，一樣點一下照片上的價格就能換。填好後", 1, "article")
# ② 有些瀏覽器不讓網頁存照片：這次還是能用
rep77("const phPut=(id,v)=>phDo('readwrite',s=>s.put(v,id)),phGet=id=>phDo('readonly',s=>s.get(id)),", "const phM=new Map(),phPut=(id,v)=>{phM.set(id,v);if(phM.size>6)phM.delete(phM.keys().next().value);return phDo('readwrite',s=>s.put(v,id))},phGet=id=>phM.has(id)?Promise.resolve(phM.get(id)):phDo('readonly',s=>s.get(id)),")
rep77("catch(_){r.img=dr(420).toDataURL('image/jpeg',.6)}", "catch(_){r.img=dr(420).toDataURL('image/jpeg',.6);if(phM.has(id))r.ph=1}")
# ③ 鍵盤：小視窗縮到鍵盤上面，正在填的格子移到看得到的地方
S56["script"] = S56["script"].rstrip("\n") + "\n" + r"""const kbIn=()=>{const a=document.activeElement,o=document.getElementById('pbo');return o&&!o.hidden&&goInput(a)&&o.contains(a)?a:null};let kbQ=0;
function kbFit(){const o=document.getElementById('pbo');if(!o||!goVV)return;const a=kbIn(),on=!!a&&goVV.scale<1.05&&document.documentElement.clientHeight-goVV.height>150;
 if(!on){if(o.classList.contains('kbd')){o.classList.remove('kbd');o.style.top=o.style.height=o.style.bottom=''}return}
 o.classList.add('kbd');o.style.top=goVV.offsetTop+'px';o.style.height=goVV.height+'px';o.style.bottom='auto';
 const s=o.querySelector('.pbs'),r=a.getBoundingClientRect(),t=s.getBoundingClientRect(),y=r.top-t.top,h=goVV.height;if(y<54||y+r.height>h*.55)s.scrollTop+=y-Math.max(64,h*.24)}
const kbSoon=()=>{clearTimeout(kbQ);kbQ=setTimeout(kbFit,60)};
if(goVV&&matchMedia('(pointer:coarse)').matches){goVV.addEventListener('resize',kbSoon);goVV.addEventListener('scroll',()=>{const o=document.getElementById('pbo');if(o&&o.classList.contains('kbd'))o.style.top=goVV.offsetTop+'px'});document.addEventListener('focusin',()=>{kbSoon();setTimeout(kbFit,420)});document.addEventListener('focusout',()=>setTimeout(kbFit,180))}
{const gf=goField;goField=function(e,pin){if(e&&e.closest('#pbo')&&matchMedia('(pointer:coarse)').matches){goStop();e.focus({preventScroll:true});kbSoon();return}gf(e,pin)}}
"""
CSS += ".pbo.kbd .pbs{max-height:100%;padding-bottom:52vh}\n"
# ④ 共用清單：還沒填完的價格，先說清楚
rep77("wToast(`先幫你留著，還差「${e}」　現在補 ›`,", "wToast(`先幫你留著，還差「${e}」${x.li&&(WL.find(l=>l.id===x.li)||{}).sid?'，補完大家才看得到':''}　現在補 ›`,")
# ⑤ 「65g*12入」常被讀成「65g" 12A」
rep77("L2.forEach(l=>{const t=l.t;let m;const n0=out.length;", r"""L2.forEach(l=>{const t=l.t.replace(/(\d\s?(?:kg|g|ml|mL|L|公克|公斤|毫升|公升|抽|張))\s*["“”'＊✱#«»*xX×]\s*(\d{1,3})\s*[A人入](?![A-Za-z0-9])/g,'$1*$2入');let m;const n0=out.length;""")
