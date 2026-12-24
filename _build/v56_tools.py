# v56：「幫我記價」拍完就自動讀名稱和價格（原本只存照片、沒有讀）
S56 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep56(k, a, b, n=1):
    assert S56[k].count(a) == n, (S56[k].count(a), a[:80]); S56[k] = S56[k].replace(a, b)
rep56("body", "📷 先拍下來", "📷 拍照記價")
rep56("article", "<li><b>趕時間先拍下來</b>：在「幫我記價」按「先拍下來」，回家再補價格。</li>", "<li><b>拍照記價</b>：在「幫我記價」按「拍照記價」，拍標價或選網購截圖，會先幫你讀名稱和價格。讀錯了直接改；趕時間可以先關掉，照片會留著，回家再補。</li>")
rep56("script", "function follow(i){", "function follow(i){if(i==='q')return;")
rep56("script", "if(e.key==='Escape'&&!$('pbo').hidden)pbClose()", "if(e.key==='Escape'&&!$('pbo').hidden&&$('ocr').hidden)pbClose()")
rep56("script", "function closeOcr(){$('ocr').hidden=true;document.body.style.overflow='';", "function closeOcr(){$('ocr').hidden=true;document.body.style.overflow=$('pbo').hidden?'':'hidden';")
rep56("script", "function finishOcr(){", "function finishOcr(){if(OC.i==='q'){const x=S.items.q,p=OC.pick||{};OC.bak=null;recFill(RR.id,{n:p.n?x.n:'',p:p.p?x.p:'',c:x.c,q:p.q?x.q:'',u:x.u,pk:x.pk,st:p.s?x.st:''},1);RR.st='fr';closeOcr();rrDraw();return}")
rep56("script", "$('rph').appendChild(g)}).catch(()=>{})}", "$('rph').appendChild(g)}).catch(()=>{});rrDraw()}")
rep56("script", "</div><label for=\"rn\">商品名稱</label><input id=\"rn\"", "</div><div id=\"rrd\"></div><label for=\"rn\">商品名稱</label><input id=\"rn\"")
rep56("script", "ph:x.ph?1:0,ocr:x.ocr||''", "ph:x.ph?1:0,rd:x.rd?1:0,ocr:x.ocr||''")
rep56("script", ",o||{});drawRec()}", ",o||{});drawRec();const x=QX;if(x.dr&&x.ph&&!x.n&&!x.p&&!x.rd&&!(RR&&RR.id===x.id&&RR.st==='run'))phGet(x.id).then(b=>b&&imgOf(b)).then(im=>{if(im&&QX&&QX.id===x.id)recRead(im,x.id)}).catch(()=>{})}")
rep56("script", "function drawRec(){", r"""// ---------- 記價的照片：借用比價的辨識，結果直接填進表單
let RR=null;const imgOf=async f=>{try{return await createImageBitmap(f,{imageOrientation:'from-image'})}catch(_){return await new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=URL.createObjectURL(f)})}};
function recBase(im){const cvs=m=>{const M=Math.max(im.width,im.height),k=Math.min(2,m/M),c=document.createElement('canvas');c.width=Math.round(im.width*k);c.height=Math.round(im.height*k);const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(im,0,0,c.width,c.height);return c};
 S.items.q=blank(QX?QX.u:'g');if(QX)S.items.q.c=QX.c;OC.i='q';OC.mode='both';OC.base=cvs(2000);OC.full=Math.max(im.width,im.height)>2000?cvs(4000):OC.base;OC.sel=null;OC.bak=null;OC.hold=0;OC.tk=(OC.tk||0)+1;$('ocrre').style.display='none';openOcr();paint();OC.cands=[];OC.pc=[];OC.shop=0;OC.cp=0;OC.many=0;ocrSize(1)}
function recRead(im,id,show){recBase(im);if(!show)$('ocr').hidden=true;const k=OC.tk;RR={id,k,st:'run'};let q=0;rrDraw();if(show)RR.st='fr';runOcr(false);if(show)return;
 const t=setInterval(()=>{if(RR.k!==k||OC.tk!==k){clearInterval(t);if(RR.k===k&&RR.st==='run'){RR.st='';rrDraw()}return}if(ocrBusy){q=0;rrMsg();return}if(++q<3)return;clearInterval(t);const x=S.items.q;OC.bak=null;
  RR.bad=/失敗/.test($('ocrmsg').textContent);RR.st='ok';RR.oc=(OC.cands||[]).slice(0,4);RR.op=(OC.pc||[]).slice(0,4);RR.ng=OC.ng;RR.shop=OC.shop;RR.cp=OC.cp;RR.one=OC.one;RR.many=OC.many;RR.f=recFill(id,{n:x.n,p:x.p,c:x.c,q:x.q,u:x.u,pk:x.pk,st:x.st,ocr:x.ocr,rd:RR.bad?0:1});rrDraw()},150)}
// 表單開著就填進空格；已經關掉就補進那筆紀錄。自己打的不會被蓋掉（force＝自己在照片上選的）
function recFill(id,v,force){const x=QX&&QX.id===id?QX:null,r=x||H.find(h=>h.id===id);if(!r)return 0;let n=0;const can=k=>force||!String(r[k]||'').trim()||r[k]===0;
 if(v.rd)r.rd=1;if(v.ocr)r.ocr=v.ocr;if(v.n&&can('n')){r.n=v.n.slice(0,40);n++}if(v.p&&r.k!=='any'&&can('p')){r.p=x?String(v.p):+v.p;r.c=v.c||r.c;n++}if(v.q&&can('q')){r.q=x?String(v.q):+v.q;r.u=v.u;r.pk=x?v.pk||'':+v.pk||1;n++}if(v.st&&can('st')){r.st=v.st;n++}
 if(!x){hsave();return n}const o=H.find(h=>h.id===id);if(o&&o.dr){if(v.rd)o.rd=1;['n','st'].forEach(k=>{if(!o[k])o[k]=x[k]||''});if(!o.p&&+x.p)Object.assign(o,{p:+x.p,c:x.c});if(!o.q&&+x.q)Object.assign(o,{q:+x.q,u:x.u,pk:pkOf(x)});hsave()}
 rrForm();return n}
function rrForm(){const x=QX;if(!x||!$('rn'))return;const s=(e,v)=>{if(e&&document.activeElement!==e)e.value=v||''};s($('rn'),x.n);if(x.k!=='any')s($('rp'),x.p);s($('rq'),x.q);s($('pbb').querySelector('[data-r=pk]'),x.pk);$('pbb').querySelector('[data-r=u]').value=x.u;const c=$('pbb').querySelector('[data-r=c]');if(![...c.options].some(o=>o.value===x.c)&&CM[x.c])c.insertAdjacentHTML('beforeend',`<option value="${x.c}">${esc(CS[x.c]||CM[x.c][1])}</option>`);c.value=x.c;if(x.c!=='TWD')loadFx();
 const st=$('pbb').querySelector('.sto');if(st)st.outerHTML=storeHTML(x,'q');recPv()}
const rrOn=()=>QX&&RR&&RR.id===QX.id;
function rrMsg(){const e=$('rrm');if(e&&rrOn()){const m=$('ocrmsg').textContent.split('\n')[0];e.textContent=/下載/.test(m)?m:'正在讀照片上的字…'+((m.match(/\d+%/)||[''])[0])}}
function rrDraw(){const e=$('rrd');if(!e)return;const x=QX;if(!x||!x.ph&&!rrOn()){e.innerHTML='';return}const st=rrOn()?RR.st:'',more=x.ph?'<button type="button" class="plain" data-rrf="1">🔍 放大照片，框出數字再讀</button>':'';
 if(st==='run'){e.innerHTML='<div class="rrb"><b id="rrm">正在讀照片上的字…</b><p>可以先自己填，或直接關掉，讀到的會幫你存著。</p></div>';rrMsg();return}
 if(st!=='ok'){e.innerHTML=more;return}
 const ch=(l,k,on)=>l.map((c,j)=>`<button type="button" class="${on(c)?'on':''}" data-rr${k}="${j}">${esc(c.lab)}${c.hint?`<small>${esc(c.hint)}</small>`:''}</button>`).join(''),R=RR,okP=R.shop&&R.oc.length;
 const T=R.bad?'照片辨識沒有載入成功':okP?'✓ 幫你填好了，看一下對不對':R.oc.length||R.op.length||R.ng?'讀到這些，點對的就會填進去':'這張讀不到價格，要自己填一下';
 const N=[R.bad?'請確認網路，或直接自己填。':'',okP&&R.cp?'🎟️ 價格是用了折價券之後的，沒領到券會比較貴。':'',okP&&R.many?'👀 這一頁有很多款，名稱和價格請確認是你要的那款。':'',okP&&R.one&&!x.q?'📦 這一頁沒寫容量。算件的點「1 件」就好，其他的看包裝填。':''].filter(Boolean);
 e.innerHTML=`<div class="rrb${okP?' ok':''}"><b>${T}</b>${N.map(t=>`<p>${t}</p>`).join('')}${R.oc.length>(okP?1:0)?`<div class="rrl">${okP?'價格不對？改選':'價格'}</div><div class="ocrcand">${ch(R.oc,'p',c=>+x.p===+c.v)}</div>`:''}${R.op.length&&(R.one||!okP||R.op.length>1)?`<div class="rrl">容量、數量</div><div class="ocrcand">${ch(R.op,'q',c=>+x.q===c.q&&x.u===c.u&&pkOf(x)===c.pk)}</div>`:''}${R.ng&&!x.n?`<div class="rrl">名稱</div><div class="ocrcand"><button type="button" data-rrn="1">用「${esc(R.ng)}」</button></div>`:''}${more}</div>`}
document.addEventListener('click',e=>{const b=e.target.closest('#rrd button');if(!b||!QX)return;const d=b.dataset,x=QX;if(d.rrp!==undefined){const c=RR.oc[+d.rrp];recFill(x.id,{p:String(c.v),c:c.cur||x.c},1)}else if(d.rrq!==undefined){const c=RR.op[+d.rrq];recFill(x.id,{q:String(c.q),u:c.u,pk:c.pk>1?String(c.pk):''},1)}else if(d.rrn){recFill(x.id,{n:RR.ng},1)}
 else if(d.rrf){if(rrOn()&&OC.i==='q'&&OC.base&&OC.tk===RR.k){$('ocr').hidden=false;ocrSize(0);return}b.textContent='打開照片中…';phGet(x.id).then(v=>v&&imgOf(v)).then(im=>{if(im)recRead(im,x.id,1);else b.textContent='這張照片不在這支手機裡'}).catch(()=>{b.textContent='照片打不開'});return}rrDraw()});
function drawRec(){""")
rep56("script", "const b=await new Promise(ok=>dr(1200).toBlob(ok,'image/jpeg',.75))", "const b=await new Promise(ok=>dr(1800).toBlob(ok,'image/jpeg',.8))")
rep56("script", ".catch(()=>{});openRec(r);const s=", ".catch(()=>{});openRec({...r,rd:1});if(QX)QX.rd=0;recRead(im,id);const s=")
rep56("script", "s.textContent='✓ 已經先記下來了，趕時間可以直接關掉。'", "s.textContent='✓ 照片已經存好了，趕時間可以直接關掉。'")
rep56("script", "OC.i=+b.dataset.ci;OC.mode=b.dataset.cam;", "OC.i=+b.dataset.ci;$('ocrre').style.display='';OC.mode=b.dataset.cam;")
CSS += """#ocr{z-index:70}.rrb{background:#fff7e6;border-radius:14px;padding:12px 14px;margin:12px 0 4px}.rrb.ok{background:var(--accent-soft)}.rrb>b{font-size:16px}.rrb p{margin:4px 0 0;font-size:15px}.rrl{font-size:14px;color:var(--muted);margin:10px 0 6px}.rrb .plain,#rrd>.plain{min-height:44px;padding:8px 0;font-size:15px}
"""
CSS += "#rph:has(+#rrd .rrb) .bigp{max-height:24vh}\n"
