# -*- coding: utf-8 -*-
# v19：拍照視窗修正——標題列固定（關閉鈕不會被擋）、框選用原始解析度＋辨識模式調整、幣別可搜尋其他幣別並自動重新辨識、修正日文亂碼誤判日圓
CSS += r"""
.ocrhd{position:sticky;top:-14px;z-index:3;background:#fff;margin:-14px -16px 0;padding:12px 16px;border-bottom:1px solid var(--line)}
.ocrhd #ocrx{font-size:15px;font-weight:700;padding:8px 14px;min-height:40px;border:1.5px solid var(--line);border-radius:10px;background:#fff}
@media(max-width:699px){.ocrm{align-items:stretch}.ocrbox{max-height:none;height:100%;height:100dvh;border-radius:0;padding-top:14px;padding-bottom:calc(24px + env(safe-area-inset-bottom))}}
.ocrtip{background:#fff8e6;border-radius:10px;padding:8px 12px;font-size:13.5px;margin:8px 0 0}
#ocrac{margin-top:8px}
"""
U = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b, 1)
b = U["body"]
b = rep(b, '<p class="sub" id="ocrh"></p>', '<p class="sub" id="ocrh"></p>\n<p class="ocrtip">📌 拍價格標籤時<b>靠近一點</b>，讓標籤佔畫面一半以上最準。整排貨架的照片字太小，很難讀。</p>')
b = rep(b, '<select id="ocrcs" style="width:auto"></select></div>', '<select id="ocrcs" style="width:auto"></select></div>\n<div class="addcur" id="ocrac" hidden><label style="margin-top:0">要換成哪個幣別？</label><input placeholder="打國家或幣別，例如 捷克、克朗、CZK" maxlength="20" aria-label="搜尋幣別"><div class="acl"></div><p style="margin:8px 0 0"><button type="button" class="plain" data-acx>取消</button></p></div>')
U["body"] = b

sc = U["script"]
# 1) 原始解析度：顯示用 2000px，框選辨識用最大 4000px
sc = rep(sc, "const W=im.width,H=im.height,k=Math.min(1,2000/Math.max(W,H)),c=document.createElement('canvas');c.width=Math.round(W*k);c.height=Math.round(H*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);\n OC.base=c;OC.sel=null;",
 "const W=im.width,H=im.height,k=Math.min(1,2000/Math.max(W,H)),c=document.createElement('canvas');c.width=Math.round(W*k);c.height=Math.round(H*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);\n const kf=Math.min(1,4000/Math.max(W,H)),fc=document.createElement('canvas');fc.width=Math.round(W*kf);fc.height=Math.round(H*kf);fc.getContext('2d').drawImage(im,0,0,fc.width,fc.height);\n OC.base=c;OC.full=fc;OC.sel=null;")
sc = rep(sc, "const sc=sel?Math.min(4,Math.max(1,140/h)):1,", "const sc=sel?Math.min(6,Math.max(1,260/h)):1,")
sc = rep(sc, "const img=prep(OC.base,useSel?OC.sel:null);const r=await w.recognize(img,{},{blocks:true,text:true});",
 "OC.lastSel=useSel;const F=OC.full||OC.base,rk=F.width/OC.base.width,s0=OC.sel;const img=useSel&&s0?prep(F,{x:s0.x*rk,y:s0.y*rk,w:s0.w*rk,h:s0.h*rk}):prep(OC.base,null);\n  try{await w.setParameters({tessedit_pageseg_mode:useSel?'6':OC.sparse?'11':'6'})}catch(_){}const r=await w.recognize(img,{},{blocks:true,text:true});")
sc = rep(sc, "function closeOcr(){$('ocr').hidden=true;document.body.style.overflow='';OC.base=null}", "function closeOcr(){$('ocr').hidden=true;document.body.style.overflow='';OC.base=null;OC.full=null;$('ocrac').hidden=true}")
# 2) 日文／韓文辨識讀出的亂碼不能當成日本、韓國的證據
sc = rep(sc, "const scr=/[\\uac00-\\ud7af]{1,}/.test(all)&&!/[\\u3040-\\u30ff]/.test(all)?'KRW':/[\\u3040-\\u30ff]|税込|税抜|円|本体|価格/.test(all)?'JPY':'';",
 "const jl=LANGS.startsWith('jpn'),kl=LANGS.startsWith('kor');const kr=kl?/원/.test(all):/[\\uac00-\\ud7af]{2,}/.test(all)&&!/[\\u3040-\\u30ff]/.test(all);const jp=jl?/税込|税抜|円|本体価格/.test(all):/[\\u3040-\\u30ff]{2,}|税込|税抜|円|本体|価格/.test(all);const scr=kr?'KRW':jp?'JPY':'';")
# 3) 幣別選單：加「其他幣別…」，換幣別後自動用對的語言重新辨識
sc = rep(sc, "?'（'+esc(c[2].trim())+'）':''}</option>`).join('');$('ocrgo').disabled=true;",
 "?'（'+esc(c[2].trim())+'）':''}</option>`).join('')+'<option value=\"__more\">＋ 其他幣別…</option>';$('ocrac').hidden=true;OC.prevCur=$('ocrcs').value;$('ocrgo').disabled=true;")
sc = rep(sc, "$('ocrx').onclick=closeOcr;", r"""$('ocrx').onclick=closeOcr;
function setOcrCur(c){if(![...$('ocrcs').options].some(o=>o.value===c))$('ocrcs').querySelector('option[value="__more"]').insertAdjacentHTML('beforebegin',`<option value="${c}">${esc(CM[c][1])}</option>`);$('ocrcs').value=c;OC.prevCur=c;$('ocrac').hidden=true;
 const want=c==='JPY'?'jpn':c==='KRW'?'kor':'eng';if(OC.base&&(OC.cands||OC.pc)&&!LANGS.startsWith(want)&&!ocrBusy){OC.retry=1;OC.force='';omsg('換成這個幣別的辨識語言，重新讀一次…');runOcr(!!OC.lastSel)}}
$('ocrcs').addEventListener('change',e=>{const v=e.target.value;if(v==='__more'){e.target.value=OC.prevCur||'TWD';const d=$('ocrac');d.hidden=false;d.querySelector('input').value='';acList(d);d.querySelector('input').focus();return}setOcrCur(v)});
$('ocrac').querySelector('input').addEventListener('input',()=>acList($('ocrac')));
$('ocrac').addEventListener('click',e=>{const t=e.target.closest('button');if(!t)return;
 if(t.dataset.acx!==undefined){$('ocrac').hidden=true;return}
 if(t.dataset.acc){const c=t.dataset.acc;if(t.dataset.acn&&!CM[c]){CM[c]=[c,c,'',2,''];S.cc[c]=c}if(!CUR.some(b=>b[0]===c)&&!S.xc.includes(c))S.xc.push(c);save();if(!S.cc[c]&&!autoRate(c))loadFx(true);setOcrCur(c);return}
 if(t.dataset.acself){const n=$('ocrac').querySelector('input').value.trim().slice(0,12);if(!n)return;let k='X1';for(let j=1;CM[k];j++)k='X'+j;S.cc[k]=n;CM[k]=[k,n,'',2,''];S.xc.push(k);save();OC.userCur=k;setOcrCur(k)}});""")
sc = rep(sc, "if(dc&&CM[dc]){if(![...$('ocrcs').options]", "if(dc&&CM[dc]&&!OC.userCur){if(![...$('ocrcs').options]")
sc = rep(sc, "OC.retry=0;OC.force='';", "OC.retry=0;OC.force='';OC.userCur='';")
sc = rep(sc, "const c=t.dataset.acc;if(t.dataset.acn&&!CM[c])", "const c=t.dataset.acc;OC.userCur=c;if(t.dataset.acn&&!CM[c])")
sc = rep(sc, "if(v==='__more'){e.target.value=OC.prevCur||'TWD';", "if(v!=='__more')OC.userCur=v;if(v==='__more'){e.target.value=OC.prevCur||'TWD';")
sc = rep(sc, "if(/[$¥₩€£]|原價|原价|特價|特价|定價|售價|價格|税込|税抜|NT|元|円/.test(t))return false;", "if(/[$¥₩€£]|原價|原价|特價|特价|定價|售價|價格|税込|税抜|NT|元|円|Kč|Kc|AKCE|\\d[,.]\\d{2}(?!\\d)/.test(t))return false;")
sc = rep(sc, "['Kč','CZK'],['Kcv','CZK'],", "['Kč','CZK'],['Kcv','CZK'],['KcY','CZK'],['Kcy','CZK'],['Kč.','CZK'],")
sc = rep(sc, "  const pc=OC.pc,chip=", "  if(!useSel&&!cs.length&&!OC.pc.length&&!OC.sparse){OC.sparse=1;OC.force='';omsg('字比較小，換一種方式再找一次…');setTimeout(()=>runOcr(false),0);return}\n  const pc=OC.pc,chip=")
sc = rep(sc, "OC.retry=0;OC.force='';OC.userCur='';", "OC.retry=0;OC.force='';OC.userCur='';OC.sparse=0;")
U["script"] = sc
U["article"] = U["article"].replace("<li>用手指框出數字最準：", "<li>拍價格標籤時靠近一點，讓標籤佔畫面一半以上；整排貨架的照片字太小，很難讀。</li>\n<li>用手指框出數字最準：", 1)
