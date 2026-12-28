# v81：照片上點重量、容量也會填；清單連結重開時點名字就好，無痕瀏覽先提醒
def rep81(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep81("if(OC.tk===K)R=await tapPrice(w,F,fx*F.width,fy*F.height,K);", "let Q0=null;if(OC.tk===K)Q0=await tapQty(w,F,fx*F.width,fy*F.height,K,0);if(!Q0&&OC.tk===K)R=await tapPrice(w,F,fx*F.width,fy*F.height,K);if(!R||!R.l.length)for(const dx of [0,.03,-.03]){if(Q0||OC.tk!==K)break;Q0=await tapQty(w,F,fx*F.width+dx*Math.max(F.width,F.height),fy*F.height,K,1)}RRQ=Q0;")
rep81("RR.st='ok';RR.bad=bad;RR.tp=R&&R.l.length?1:2;", "RR.st='ok';RR.bad=bad;if(RRQ&&!bad){const q=RRQ;RR.tp=3;RR.q3=q;RR.op=[];RR.oc=[];RR.ng='';RR.zoom=tapCrop(F,0,0,q.b);const d=grp(q.u)==='c'&&QX&&grp(QX.u)==='c';recFill(id,{q:String(q.q),u:q.u,pk:q.pk>1?String(q.pk):''},1);if(QX){QX.qa=0;QX.uu=1;recLab();recPv()}rrDraw();return}RR.tp=R&&R.l.length?1:2;")
rep81("e.innerHTML=R.tp===1?`", "if(R.tp===3){e.innerHTML=`<div class=\"rrb ok\"><b>✓ 填好了：${esc(R.q3.lab)}</b>${z}<p>${+x.p?'跟照片一樣嗎？不對可以直接改。':'跟照片一樣嗎？照片上有價格的話，再點一下價格。'}</p></div>`;return}e.innerHTML=R.tp===1?`")
rep81("<b>點一下照片上的價格</b>，幫你填好", "<b>點一下照片上的價格或重量</b>，幫你填好")
rep81("在上面放大的圖上，再點一次數字；還是不行就看著圖自己打。", "在放大的圖上，再點一次數字；還是不行就看著圖自己打。")
S56["script"] = S56["script"].rstrip("\n") + r"""
// 點到「淨含量 210 克」「500ml」這種：填重量、容量，不當成價格。far=0 只看手指正下方那一行
var RRQ=null;
// 往左右找到完整的一行（原本只看手指附近，「克」常被切掉）
function rowAll(F,l){const h=l.h,k=26/h,W=h*30,cx=Math.max(l.x0,Math.min(l.x1,0)),c=tagDraw(F,l.T,cx-W/2,l.cy-h*.55,W,h*1.1,k),I=flatInk(c),w=I.W,co=new Uint8Array(w);for(let x=0;x<w;x++){let n=0;for(let y=3;y<I.H-3;y++)if(I.o[y*w+x]>I.mx*.42)n++;co[x]=n>1?1:0}
 let m=w/2|0;const g=26*1.15;for(let d=0;d<26*4;d++){if(co[m-d]){m-=d;break}if(co[m+d]){m+=d;break}}let a=m,b=m,q=0;for(let x=m;x>=0;x--){if(co[x]){a=x;q=0}else if(++q>g)break}q=0;for(let x=m;x<w;x++){if(co[x]){b=x;q=0}else if(++q>g)break}return {...l,x0:cx-W/2+a/k,x1:cx-W/2+(b+1)/k}}
async function tapQty(w,F,tx,ty,K,far){const L=tapLines(F,tx,ty).map(l=>({...l,gap:Math.max(0,Math.abs(l.cy)-l.h/2)})).filter(l=>l.h>10&&l.gap<l.h*(far?3.2:.3)).sort((a,b)=>a.gap/a.h-b.gap/b.h||b.n-a.n),U=[];L.forEach(l=>{if(U.length<(far?6:3)&&!U.some(o=>Math.abs(o.cy-l.cy)<l.h*.25&&Math.abs(o.h-l.h)<l.h*.2))U.push(l)});const vt={};
 for(const l0 of U){const l=rowAll(F,l0);if(l.x1-l.x0<l.h*1.1||l.x1-l.x0>l.h*28)continue;const th0=Math.min(44,1500/((l.x1-l.x0)/l.h+1));let v='';for(const th of [th0,th0*.72,Math.min(60,th0*1.3)]){if(OC.tk!==K)return null;let t=(await lineRead(w,F,l,'',th)).replace(/(\d)\s+(?=\d)/g,'$1');if(!/\d/.test(t))continue;if(/[$＄¥￥元円]|NT|(?:每|\/)\s*\d*\s*(?:g|克|ml|毫升)/i.test(t))break;v=v||t;
   t=t.replace(/((?:^|\D)[1-9]\d{2})\s*%\s*$/,'$1克');if(/[含净淨]\s*[量重]/.test(t))t=t.replace(/(\d{2,5})\s*[%兒充亮見]?\s*$/,'$1克');
   const P=parsePkg([{t,cf:80,ws:[],h:l.h,y:0}]).filter(c=>!/單位自己選/.test(c.lab)&&grp(c.u)!=='c'&&c.q>=1&&c.q<20000),p=P[0];if(!p||p.q<10&&!/kg|公斤|公升|L/.test(t))continue;
   const xm=(l.x0+l.x1)/2,S=Math.sin(l.t),C=Math.cos(l.t),mx=tx+xm*C-l.cy*S,my=ty+xm*S+l.cy*C,hw=Math.min(l.h*7,(l.x1-l.x0)/2);const k=p.q+p.u+(p.pk||1),e=vt[k]=vt[k]||{n:0,r:{q:p.q,u:p.u,pk:p.pk||1,lab:p.pk>1?`${p.q} ${UM[p.u][1]} × ${p.pk} 入`:`${p.q} ${UM[p.u][1]}`,b:[mx-hw,my-l.h/2,mx+hw,my+l.h/2]}};if(++e.n>1&&!Object.values(vt).some(o=>o!==e&&o.r.u===e.r.u&&String(e.r.q).endsWith(String(o.r.q))))return e.r}}const A=Object.values(vt).sort((a,b)=>b.n-a.n);if(!A.length)return null;const T=A[0],sh=A.find(o=>o!==T&&o.r.u===T.r.u&&o.r.q>=10&&String(T.r.q).endsWith(String(o.r.q)));return (sh||T).r}
"""
if SH76:
    rep81('<label for="wjn">你叫什麼名字？</label>', '<div id="wpv"></div><p class="sub" style="margin:10px 0 5px">以前加入過？點自己的名字就好：</p><div class="dlc">${d.m.map(m=>`<button type="button" data-w="jas" data-m="${esc(m)}">${esc(m)}</button>`).join(\'\')}</div><label for="wjn">第一次用，你叫什麼名字？</label>')
    rep81("else if(c==='jme')wJn(1);", "else if(c==='jme')wJn(1);else if(c==='jas'){$('wjn').value=b.dataset.m;wJn(1)}")
    rep81("data-w=\"jn\">加入</button></div>`)}", "data-w=\"jn\">加入</button></div>`);isPriv().then(v=>{const e=$('wpv');if(v&&e)e.innerHTML='<p class=\"wst\">🕶️ 你可能開了<b>無痕瀏覽</b>。關掉分頁後，這裡會忘記你是誰，自己記的東西也會不見。建議用一般分頁打開這個連結。</p>'})}")
    S56["script"] += r"""
// 蘋果的無痕瀏覽不讓網頁開檔案空間；測不出來就當作不是
async function isPriv(){try{if(!/^((?!chrome|android|crios|fxios).)*safari/i.test(navigator.userAgent)||!navigator.storage||!navigator.storage.getDirectory)return false;await navigator.storage.getDirectory();return false}catch(e){return /unknown transient reason/i.test(String(e&&e.message))}}
"""
