# v44：選好照片自動讀；購物網站截圖專用讀法（彩色價格、標題、過濾銷量和免運）；先幫忙選好
S44 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep44(k, a, b, n=1):
    assert S44[k].count(a) == n, (S44[k].count(a), a[:80])
    S44[k] = S44[k].replace(a, b)
CSS += """#ocrmsg{white-space:pre-line;scroll-margin-top:76px}.ocrc.sm{text-align:center;background:#f1f3f4;border-radius:12px}.ocrc.sm canvas{width:auto!important;max-width:100%;max-height:34vh}#ocrbig{margin-top:6px}
"""
rep44("body", '<div class="ocrbtns" id="ocrbtns">', '<button type="button" class="plain" id="ocrbig" hidden>🔍 放大照片，用手指框數字</button><div class="ocrbtns" id="ocrbtns">')
rep44("body", "整排貨架的照片字太小，很難讀。</p>", "整排貨架的照片字太小，很難讀。網購的<b>手機截圖</b>也可以，價格和商品名稱都要在畫面上。</p>")
rep44("script", "按「辨識整張」就會一起找；讀錯的話，用手指框出數字再辨識一次會準很多。", "選好就會自動讀；讀錯的話，放大照片，用手指框出數字再讀一次會準很多。")
rep44("script", "拍完可以用手指框出數字，讀出來的價格和容量再看一眼對不對。", "網購的手機截圖也可以。讀出來的價格和容量，要再看一眼對不對。")
# 選好照片就自動讀整張
rep44("script", " openOcr();paint()});", " openOcr();paint();if(OC.bak){Object.assign(S.items[OC.i],OC.bak);save();draw();calc()}OC.bak=null;OC.hold=0;OC.tk=(OC.tk||0)+1;ocrSize(1);runOcr(false)});")
rep44("script", "OC.base=null;OC.full=null;$('ocrac').hidden=true}", "OC.base=null;OC.full=null;OC.tk=(OC.tk||0)+1;$('ocrac').hidden=true;if(OC.bak){const x=S.items[OC.i];if(x){Object.assign(x,OC.bak);save()}OC.bak=null;draw();calc()}}\nfunction ocrSize(sm){document.querySelector('.ocrc').classList.toggle('sm',!!sm);$('ocrbig').hidden=!sm}\n$('ocrbig').onclick=()=>ocrSize(0);")
rep44("script", "function finishOcr(){const x=S.items[OC.i],p=OC.pick||{};", "function finishOcr(){const x=S.items[OC.i],p=OC.pick||{};OC.bak=null;")
rep44("script", "p.n?'名稱':''].filter(Boolean)", "p.n?'名稱':'',p.s?'在哪看到':''].filter(Boolean)")
rep44("script", "L2.push({t:l.text,h:l.bbox?l.bbox.y1-l.bbox.y0:0})", "L2.push({t:l.text,h:l.bbox?l.bbox.y1-l.bbox.y0:0,y:l.bbox?(l.bbox.y0+l.bbox.y1)/2:0})")
rep44("script", "L2.map(l=>({t:norm(l.t).trim(),h:l.h}))", "L2.map(l=>({t:norm(l.t).trim(),h:l.h,y:l.y||0}))")
# 「$249 399」不要黏成 249,399（有 $ 的台幣價格，空白不是千分位）
rep44("script", "if(!m[2])continue;const raw=", "if(!m[2])continue;if(/[ \\u00a0]/.test(m[2])&&(/^(NT\\$|NTD|\\$)$/.test(m[1]||'')||m[4]==='元')){const a=m[0].indexOf(m[2]),k=m[2].search(/[ \\u00a0]/);TAGRE.lastIndex=m.index+a+k;m[2]=m[2].slice(0,k);m[3]=m[4]=undefined}const raw=")
rep44("script", "async function runOcr(useSel){", r"""// ---------- 購物網站截圖
const SHW=/已售|售出|購物車|直接購買|立即購買|立即結帳|聊聊|免運|運費|折價券|優惠券|賣場|鑑賞期|評價|收藏|現貨|正品|蝦皮|momo|pchome/ig;
const shopy=(L2,b)=>{const r=b.height/b.width,n=new Set((L2.map(l=>l.t).join(' ').match(SHW)||[]).map(s=>s.toLowerCase())).size;return r>=1.9&&r<2.6&&n>=1||n>=2};
const PROMO=/分期|利率|低至|低消|最高|折抵|折扣|即享|滿|免運|運費|VIP|立即加入|回饋|蝦幣|\d\s*折|折\s*\$|使用規則|鑑賞|評價|效期|\/\s*\d/i;
// 價格那一行：開頭就是 $，同一行常有「券後價」「已售出」
function shopRow(L2,H){const l=L2.filter(l=>l.y>H*.12&&l.y<H*.91).map(l=>{const m=l.t.match(/^\W{0,3}(?:NT)?\s*[$＄]\s*(\d{1,3}(?:,\d{3})+|\d{1,6})(?!\d)(?:\s*[-~–]\s*[$＄]?\s*(\d{1,3}(?:,\d{3})+|\d{2,6}))?/);if(!m||PROMO.test(l.t.replace(/[券卷]後價/,'').replace(/已售.*/,'')))return null;const n=v=>+v.replace(/,/g,''),ps=[n(m[1])];if(m[2]&&n(m[2])>ps[0])ps.push(n(m[2]));return {l,ps,cp:/[券卷]後/.test(l.t),k:/[券卷]後|已售|售出/.test(l.t)||(b=>b&&+b[2].replace(/,/g,'')>+b[1].replace(/,/g,''))(l.t.match(/[$]\s*([\d,]+)\s+[$]\s*([\d,]+)/))?1:0}}).filter(z=>z&&z.ps[0]>0).sort((a,b)=>b.k-a.k||b.l.h-a.l.h);return l[0]||null}
// 只留紅、橘、粉紅色的字（價格通常是這個顏色），整塊的按鈕拿掉
function inkPrice(src){const c=document.createElement('canvas'),W=c.width=src.width,H=c.height=src.height,g=c.getContext('2d');g.drawImage(src,0,0);const d=g.getImageData(0,0,W,H),a=d.data,m=new Uint8Array(W*H);
 for(let i=0,p=0;p<m.length;i+=4,p++){const r=a[i],G=a[i+1],b=a[i+2];if(r>140&&r-G>62&&r-b>38&&G<175)m[p]=1}
 const C=12,cw=Math.ceil(W/C),ch=Math.ceil(H/C),q=new Uint16Array(cw*ch);for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(m[y*W+x])q[((y/C)|0)*cw+((x/C)|0)]++;
 const seen=new Uint8Array(cw*ch),kill=new Uint8Array(cw*ch),near=(k,f)=>{const x=k%cw,y=(k-x)/cw;for(let v=-1;v<2;v++)for(let u=-1;u<2;u++){const X=x+u,Y=y+v;if(X>=0&&Y>=0&&X<cw&&Y<ch)f(Y*cw+X)}};
 for(let k=0;k<q.length;k++){if(seen[k]||q[k]<C*C*.97)continue;const st=[k],l=[];seen[k]=1;while(st.length){const z=st.pop();l.push(z);near(z,n=>{if(!seen[n]&&q[n]>=C*C*.97){seen[n]=1;st.push(n)}})}if(l.length>=8){const s2=[...l];l.forEach(z=>kill[z]=1);while(s2.length)near(s2.pop(),n=>{if(!kill[n]&&q[n]>C*C*.3){kill[n]=1;s2.push(n)}})}}
 for(let k=0;k<q.length;k++)if(kill[k]===1)near(k,n=>{if(!kill[n])kill[n]=2});
 let on=0;for(let y=0,p=0;y<H;y++)for(let x=0;x<W;x++,p++){const v=m[p]&&!kill[((y/C)|0)*cw+((x/C)|0)]&&y>H*.045&&y<H*.91?0:255;if(!v)on++;a[p*4]=a[p*4+1]=a[p*4+2]=v}
 if(on<120||on>W*H*.12)return null;g.putImageData(d,0,0);return c}
async function shopRead(w,L2){const out={ps:[],y:0,t:''},H=OC.base.height,num=t=>{const a=[];for(const m of t.matchAll(/(?:NT\s*)?[$＄S§]\s*(\d{1,3}(?:[,.]\d{3})+|\d{1,6})(?!\d)|(\d{1,3}(?:,\d{3})+|\d{1,6})\s*[元圓]/g)){const v=+(m[1]||m[2]).replace(/[,.]/g,'');if(v>0)a.push(v)}return [...new Set(a)]};
 const c=inkPrice(OC.base);if(c){try{await w.setParameters({tessedit_pageseg_mode:'11',tessedit_char_whitelist:'0123456789$,.-~NT'});const r=await w.recognize(c,{},{blocks:true,text:true}),bs=[];(r.data.blocks||[]).forEach(b=>(b.paragraphs||[]).forEach(p=>(p.lines||[]).forEach(l=>{if(/\d{2}/.test(l.text))bs.push({t:norm(l.text).trim(),b:l.bbox,h:l.bbox.y1-l.bbox.y0})})));
   await w.setParameters({tessedit_char_whitelist:''});const mx=Math.max(0,...bs.map(l=>l.h)),top=bs.filter(l=>l.h>=mx*.6).sort((a,b)=>(/\$/.test(b.t)-/\$/.test(a.t))||b.h-a.h)[0];
   if(top){const B=top.b,pd=Math.round(top.h*.45),x=Math.max(0,B.x0-pd*2),y=Math.max(0,B.y0-pd),k=document.createElement('canvas'),ww=Math.min(c.width-x,B.x1-B.x0+pd*4),hh=Math.min(c.height-y,B.y1-B.y0+pd*2),z=Math.min(2,70/top.h);k.width=ww*z+40;k.height=hh*z+40;const g=k.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,k.width,k.height);g.drawImage(c,x,y,ww,hh,20,20,ww*z,hh*z);
    await w.setParameters({tessedit_pageseg_mode:'7'});const t=norm((await w.recognize(k)).data.text||'');out.t=t;out.y=(B.y0+B.y1)/2;const a=num(t),b=num(top.t);out.ps=a.length&&(a.length>=b.length||!b.length)?a:b;if(!out.ps.length&&!/[$]/.test(top.t)){const u=(top.t.match(/^\D*(\d{2,6})/)||[])[1],v=(t.match(/^\D*(\d{2,6})/)||[])[1];if(u&&v){const n=u.startsWith(v)?v:v.startsWith(u)?u:'';if(n.length>1)out.ps=[+n]}}const mn=L2.filter(l=>/[$]\s*\d/.test(l.t)&&l.y>H*.045&&l.y<H*.9),nr=mn.find(l=>Math.abs(l.y-out.y)<l.h);if(nr&&/折|券|送|回饋/.test(nr.t)||mn.some(l=>l.y<out.y&&l.h>top.h*1.2)){out.ps=[];out.y=0}}}catch(_){}try{await w.setParameters({tessedit_char_whitelist:''})}catch(_){}}
 const A=shopRow(L2,H);if(A&&(A.k||!out.ps.length)){let v=A.ps;if(!out.ps.includes(v[0])){try{const F=OC.full||OC.base,k=F.height/H,h=Math.max(A.l.h,H*.02);await w.setParameters({tessedit_pageseg_mode:'7'});const t=norm((await w.recognize(prep(F,{x:0,y:Math.max(0,Math.round((A.l.y-h*1.1)*k)),w:Math.round(F.width*.62),h:Math.round(h*2.2*k)}))).data.text||''),q=(t.match(/[$＄S§]\s*(\d{1,3}(?:,\d{3})+|\d{1,6})/)||[])[1];if(q&&+q.replace(/,/g,'')!==v[0]&&out.ps.includes(+q.replace(/,/g,'')))v=[+q.replace(/,/g,'')]}catch(_){}}else if(out.ps.length>v.length&&!A.cp)v=out.ps;out.ps=v;out.y=A.l.y;out.cp=A.cp;out.k=A.k}
 return out}
// 標題那一塊用原圖再讀一次，中文會準很多
async function shopHead(w,y){try{const F=OC.full||OC.base,k=F.height/OC.base.height,W=F.width,y0=Math.round(y*k),h=Math.round(Math.min(F.height*.2,F.height*.91-y0));if(h<60)return [];const c=prep(F,{x:0,y:y0,w:W,h});await w.setParameters({tessedit_pageseg_mode:'6'});const r=await w.recognize(c,{},{blocks:true,text:true}),q=c.height/h;return lines(r.data).map(l=>({...l,t:l.t.replace(/(\d)\s*m[1I|!i]?(?![A-Za-z\d])/g,'$1ml'),h:l.h/q/k,y:y+l.y/q/k}))}catch(_){return []}}
function shopTag(L2,R,H){const bad=/分期|利率|低至|低消|最高|折抵|即享|VIP|回饋|商品選項|到貨|配達|已售|售出|免運|滿|運費|折|券|鑑賞|評|則|效期|正品|\d\s*人|\/\s*\d/,l=L2.filter(l=>l.y>H*.045&&l.y<H*.91),mx=Math.max(1,...l.filter(l=>/[$]/.test(l.t)).map(l=>l.h));
 let cs=parseTag(l.filter(l=>/[$元]/.test(l.t)).map(l=>({...l,t:l.t.replace(/(已售出?|售出|BEY)\s*[\d,.]+.*/,''),b:bad.test(l.t)}))).filter(c=>c.v>=5&&(!c.cur||c.cur==='TWD'));const lh=v=>Math.max(0,...l.filter(l=>l.t.replace(/,/g,'').includes('$'+v)&&!bad.test(l.t)).map(l=>l.h));
 cs=cs.map(c=>({...c,cur:'',hint:c.hint==='原價'?'原價':'',s:lh(c.v)/mx*100})).filter(c=>c.s>=55||c.hint);R.ps.slice().reverse().forEach(v=>{cs=cs.filter(c=>c.v!==v);cs.unshift({v,cur:'',s:300,lab:fmt(v),hint:''})});
 cs.sort((a,b)=>b.s-a.s);if(R.ps.length>1)cs.filter(c=>R.ps.includes(c.v)).forEach(c=>c.hint=c.v===Math.min(...R.ps)?'最低的規格':'不同規格');if(R.cp)cs.filter(c=>c.v===R.ps[0]).forEach(c=>c.hint='用券後');if(R.ps.length)cs=cs.filter(c=>R.ps.includes(c.v)||c.hint||!R.k&&!l.some(z=>bad.test(z.t)&&z.t.replace(/,/g,'').includes(c.v)));return cs.slice(0,4)}
const wd=t=>[...t].reduce((n,c)=>n+(c>'\u2e7f'?2:1),0);
function shopTitle(L2,y,H){const noise=/已售|購物車|直接購買|聊聊|運費|折價|優惠券|鑑賞|評價|收藏|付款|到貨|配達|下單|分期|利率|低消|低至|折抵|即享|使用規則|已領取|立即加入|VIP|滿額|商品選項|限時|結束於|蝦皮商城|正品保障|^\W*\$|^\W*\d*\s*折/,cj=t=>(t.match(/[\u3400-\u9fff]/g)||[]).length,z=L2.filter(l=>l.y>(y||H*.45)+4&&l.y<(y?y+H*.24:H*.88)&&!noise.test(l.t)),l=z.filter(l=>cj(l.t)>=3);if(!l.length)return {n:'',l:[]};
 const br=l.find(z=>/[【\[][^】\]]{2,14}[】\]]/.test(z.t)),f=br||l.find(z=>new RegExp('\\d\\s*'+UNITRE).test(z.t))||l[0],nx=z.find(q=>q.y>f.y+f.h*.5&&q.y<f.y+f.h*2.6);
 const ad=/現貨|直營|免運|台灣|特價|熱銷|限時|新品|預購|出貨|商城|公司貨|贈|送|折|買|官方|正品|效期|組|入/;let t=f.t.replace(/^[^【\[]{0,14}(?=[【\[])/,'').replace(/[【\[（(《]([^】\])）》]{0,14})[】\])）》]/g,(m,a)=>/^[【\[]/.test(m)&&!ad.test(a)?' '+a+' ':' ').replace(/^\s*(現貨|台灣現貨|免運|熱銷|特價|新品)+/,'');
 if(nx&&!new RegExp('\\d\\s*'+UNITRE).test(t)&&/[\u3400-\u9fff]\s*$/.test(t)&&/^[\u3400-\u9fff]/.test(nx.t.trim()))t=t.trim()+nx.t.trim();const many=(t.match(/\//g)||[]).length>1;
 const k=t.search(new RegExp('\\d+(?:\\.\\d+)?\\s*'+UNITRE)),pre=k>0?t.slice(0,k):k===0?t.replace(/^\S+\s*/,''):t;t=/[\u3400-\u9fff]{2}/.test(pre)?pre:t;
 const cut=t.search(/\s*(?:[（(｜|]|\s[-–]\s|[-–](?=[\u3400-\u9fff])|\/)/);if(cut>0&&cj(t.slice(0,cut))>=2)t=t.slice(0,cut);
 t=t.replace(/[|_~^*#@"'“”‘’<>=]+/g,' ').replace(/([\u3400-\u9fff])\s+\+/g,'$1+').replace(/\s+/g,' ').trim();if(!br)t=t.replace(/^[^\u3400-\u9fff]*?(?=[\u3400-\u9fff]|[A-Za-z]{3,}\s*[\u3400-\u9fff])/,'');
 if(wd(t)>40){let i=0,n=0;for(const c of t){n+=c>'\u2e7f'?2:1;if(n>40)break;i++}const q=t.slice(0,i+1).lastIndexOf(' ');t=t.slice(0,q>=5?q:i)}return {n:t.replace(/\s*\d+\s*[A-Za-z]{0,2}\W*$/,'').trim(),l:nx&&!l.includes(nx)?[...l,nx]:l,many}}
const shopSt=t=>/蝦皮|聊聊/.test(t)?'蝦皮':/momo/i.test(t)?'momo':/pchome/i.test(t)?'PChome':/酷澎|火箭/.test(t)?'酷澎':'';
// 讀完先幫忙選好；按「完成」才算數，關掉就還原
function autoPick(){const x=S.items[OC.i],box=$('ocrcand'),b=k=>box.querySelector(`[data-${k}="${k==='on'?1:0}"]`);if(OC.bak)Object.assign(x,OC.bak);OC.bak={p:x.p,c:x.c,q:x.q,u:x.u,pk:x.pk,n:x.n,st:x.st,pid:x.pid};OC.hold=1;OC.auto=1;let k=0;const sure=OC.shop&&OC.cands.length>0;
 if(!x.p&&sure&&b('oc')){b('oc').click();k++}if(OC.shop&&!OC.one&&!x.q&&OC.pc.length&&b('op')){b('op').click();k++}if(OC.shop&&!x.n&&b('on')){b('on').click();k++}if(!x.st&&b('os2')){b('os2').click()}OC.auto=0;
 if(k)omsg('✓ 先幫你選好了。對的話按「完成」，不對就點別的：'+(OC.cp?'\n🎟️ 價格是用了折價券之後的，沒領到券會比較貴。':'')+(OC.one?'\n📦 這一頁沒寫容量。包包、3C 這種算件的，點「1 件」就好；其他的看包裝自己填。':'')+(OC.many?'\n👀 這一頁有很多款，名稱和價格請確認是你要的那款。':''))}
async function runOcr(useSel){""")
rep44("script", "OC.cands=cs;OC.pc=OC.mode==='tag'?[]:parsePkg(L2).filter(c=>OC.mode==='pkg'||!/單位自己選/.test(c.lab));",
 "if(!useSel&&!OC.photo&&LANGS==='chi_tra+eng'&&!shopy(L2,OC.base)){OC.photo=1;setTimeout(()=>runOcr(useSel),0);return}OC.cands=cs;OC.pc=OC.mode==='tag'?[]:parsePkg(L2).filter(c=>OC.mode==='pkg'||!/單位自己選/.test(c.lab));OC.shop=OC.one=0;let SH=null;if(!useSel&&OC.mode==='both'&&!LANGS.startsWith('jpn')&&!LANGS.startsWith('kor')&&['','TWD'].includes((cs.find(c=>c.cur)||{}).cur||'')&&shopy(L2,OC.base)){omsg('看起來是購物網站的截圖，再仔細找一次價格…');const H=OC.base.height,R=await shopRead(w,L2),py=R.y||(L2.filter(l=>/\\$\\s*\\d/.test(l.t)&&l.y<H*.9).sort((a,b)=>b.h-a.h)[0]||{}).y||0,nc=shopTag(L2,R,H);SH=shopTitle(L2,py,H);if(py&&(!SH.n||/[£€&§©®]/.test(SH.n))){const HL=await shopHead(w,py+(L2.find(l=>Math.abs(l.y-py)<20)||{h:40}).h*.8),S2=shopTitle(HL,py,H);if(K!==OC.tk)return;if(S2.n)SH=S2}OC.shop=1;OC.many=SH.many||/商品選項/.test(L2.map(l=>l.t).join(' '));OC.cp=R.cp;OC.pc=parsePkg(L2.filter(l=>l.y>H*.06&&l.y<H*.91&&!PROMO.test(l.t)&&!/已售|配達|到貨/.test(l.t))).filter(c=>!/單位自己選/.test(c.lab));if(nc.length){cs.length=0;cs.push(...nc)}const tp=parsePkg(SH.l).filter(c=>!/單位自己選/.test(c.lab)),kk=c=>c.q*c.pk+c.u;OC.pc=tp.concat(OC.pc.filter(c=>!tp.some(d=>kk(d)===kk(c)))).slice(0,4);const mu=OC.pc.find(c=>c.pk>1);OC.one=0;if(!OC.pc.length){OC.one=1;OC.pc=[{q:1,pk:1,u:'jian',lab:'1 件',s:1}]}if(mu&&OC.pc[0]&&OC.pc[0].pk===1&&OC.pc[0].q===mu.q&&OC.pc[0].u===mu.u)OC.pc=[mu,...OC.pc.filter(c=>c!==mu)]}")
rep44("script", "const g=nameGuess(L2);OC.ng=g;", "const g=SH?SH.n:nameGuess(L2);OC.ng=g;OC.sg=SH&&!S.items[OC.i].st?shopSt(L2.map(l=>l.t).join(' ')):'';")
rep44("script", "h+='<button type=\"button\" class=\"ocdone\" data-ocdone=\"1\">完成</button>';$('ocrcand').innerHTML=h}}", "if(OC.sg)h+=`<div class=\"ocg\"><b>🏪 在哪看到</b><div class=\"ocrcand\"><button type=\"button\" data-os2=\"0\">${esc(OC.sg)}</button></div></div>`;h+='<button type=\"button\" class=\"ocdone\" data-ocdone=\"1\">完成</button>';$('ocrcand').innerHTML=h;if(OC.mode==='both'&&!useSel)autoPick();ocrSize(!useSel);$('ocrmsg').scrollIntoView({block:useSel?'nearest':'start'})}}")
rep44("script", " if(t.dataset.on){x.n=OC.ng;OC.pick.n=1;t.classList.add('on');t.textContent='✓ '+t.textContent;save();return}", " if(t.dataset.on){const o=!t.classList.contains('on');x.n=o?OC.ng:OC.bak?OC.bak.n:'';OC.pick.n=o?1:0;t.classList.toggle('on',o);t.textContent=(o?'✓ ':'')+`用「${OC.ng}」`;save();return}\n if(t.dataset.os2){const o=!t.classList.contains('on');x.st=o?OC.sg:OC.bak?OC.bak.st:'';x.stt=o?Date.now():0;OC.pick.s=o?1:0;t.classList.toggle('on',o);t.textContent=(o?'✓ ':'')+OC.sg;save();return}")
rep44("script", "t.classList.add('on');save();\n if(OC.mode!=='both'||", "t.classList.add('on');save();\n if(OC.hold)return;\n if(OC.mode!=='both'||")
rep44("script", "['kor','eng']:['eng','chi_tra']).join('+')", "['kor','eng']:OC.base.height/OC.base.width>=1.9&&!OC.photo?['chi_tra','eng']:['eng','chi_tra']).join('+')")
rep44("script", "!LANGS.startsWith(want)&&!ocrBusy", "!(want==='eng'?!/^(jpn|kor)/.test(LANGS):LANGS.startsWith(want))&&!ocrBusy")
rep44("script", "omsg(c==='JPY'?", "if(want!=='chi_tra+eng')omsg(c==='JPY'?")

rep44("script", "OC.userCur='';OC.sparse=0;", "OC.userCur='';OC.sparse=0;OC.photo=0;")
# 讀到一半換照片或關掉：舊的結果丟掉，不會填錯
rep44("script", "try{const w=await getWorker();await needLangs(w);OC.lastSel=useSel;", "const K=OC.tk;try{const w=await getWorker();if(K!==OC.tk)return;await needLangs(w);if(K!==OC.tk)return;OC.lastSel=useSel;")
rep44("script", "const L2=lines(r.data);const BP=", "if(K!==OC.tk)return;const L2=lines(r.data);const BP=")
rep44("script", "SH=shopTitle(L2,py,H);if(py", "if(K!==OC.tk)return;SH=shopTitle(L2,py,H);if(py")
rep44("script", "catch(err){omsg('辨識程式載入失敗", "catch(err){if(K===OC.tk)omsg('辨識程式載入失敗")
rep44("script", "finally{ocrBusy=false;", "finally{ocrBusy=false;if(K!==OC.tk&&OC.base)setTimeout(()=>runOcr(false),0);")
