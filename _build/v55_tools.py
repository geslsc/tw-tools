# v55：旅遊分帳—先選自己的名字、按鈕寫出內容、記完可復原、怪怪的才跳確認
rep50("body", '<div class="step"><b>2</b><span id="formtitle">', '<div id="mebox"></div>\n<div class="step"><b>2</b><span id="formtitle">')
rep50("body", '<p class="msg" id="emsg"></p>', '<p class="msg" id="emsg"></p>\n<div id="saved" class="saved" hidden role="status"></div>\n<div id="odd" class="odd" hidden role="dialog" aria-modal="true" aria-labelledby="oddt"><div class="oddb" id="oddb"></div></div>')
rep50("script", "function drawMembers(){const S=T();", r"""let pbT=false,oddOK=false;
const meOf=S=>S.me&&S.members.some(m=>m.id===S.me)?S.me:'';
function drawMe(){const S=T(),b=$('mebox'),me=meOf(S);if(S.members.length<2){b.innerHTML='';return}
 if(me)b.innerHTML=`<p class="mel"><b>${esc(mName(S,me))}</b>，已經幫你選好了<button type="button" class="plain" data-mx="1">更換</button></p>`;
 else if(S.nome)b.innerHTML='<p class="mel">還沒選你的名字<button type="button" class="plain" data-mx="1">選名字</button></p>';
 else b.innerHTML=`<div class="meq"><b>點一下自己的名字吧</b><p>以後記帳就先幫你選好，不用每次找。</p><div class="chips">${S.members.map(m=>`<button type="button" data-me="${m.id}">${esc(m.name)}</button>`).join('')}</div><div class="mea"><button type="button" class="plain" data-madd="1">沒看到我的名字</button><button type="button" class="plain" data-mno="1">等一下再選</button></div></div>`}
$('mebox').onclick=e=>{const d=e.target.dataset,S=T();if(d.me){S.me=d.me;delete S.nome;pbT=false}else if(d.mno)S.nome=1;else if(d.mx){delete S.me;delete S.nome}else if(d.madd){goField($('nm'));return}else return;save();draw()};
function btnT(){const F=formNow(),b=$('adde'),p=$('pb').value;b.textContent=F.amt>0&&p?`${editId?'更新':'記下'}：${p===FUND?'公費付':mName(T(),p)+'先付'} ${mon(F.amt,F.c)}`:editId?'更新這筆':'記下這筆'}
function savedBar(S,x,id,old){const b=$('saved'),n=x.to.length,o=shareOf(x,S.members.map(m=>m.id))||{},v=x.to.map(i=>o[i]||0),same=!partsOf(S,x)&&v.length&&Math.max(...v)-Math.min(...v)<1.01;
 b.hidden=false;b.innerHTML=`<div>✓ ${old?'已更新':'已記下'}：<b>${esc(x.item||'花費')} ${bothT(x)}</b><br>${esc(payerT(S,x))}，${isAll(S,x.to)?`${n} 個人分`:'分給 '+esc(names(S,x.to))}${same?`，每人 ${fmt(v[0])} 元`:''}</div><div class="sva"><button type="button" class="plain" data-sv="e">修改</button><button type="button" class="plain" data-sv="u">復原</button></div>`;
 b.onclick=e=>{const k=e.target.dataset.sv;if(!k)return;b.hidden=true;if(k==='e'){$('list').onclick({target:{dataset:{ee:id}}});return}if(old)opSaveExp(Object.assign({},old));else opDelExp(id);msg('emsg',old?'已改回原本的內容':'已復原，剛剛那筆拿掉了',true)}}
function oddOf(S,x,old){const A=S.exp.filter(e=>!isPay(e)&&!isFA(e)&&!isCfg(e)&&e.id!==x.id),now=Date.now();if(old&&old.amt===x.amt)return null;
 if(!old){const d=A.slice().reverse().find(e=>curOf(e)===curOf(x)&&Math.abs(faceOf(e)-faceOf(x))<.01&&(e.item===x.item||!e.item||!x.item)&&now-(e.t||0)<432e5);if(d)return {k:'d',e:d}}
 const l=A.map(e=>e.amt).sort((a,b)=>a-b),m=l.length?l[l.length>>1]:0,mx=l.length?l[l.length-1]:0;if(x.amt>=5000&&l.length>=3&&x.amt>m*8&&x.amt>mx*2||x.amt>=1e5&&mx<5e4)return {k:'b'};return null}
function askOdd(S,w,x){const o=$('odd'),line=e=>`<div class="oddl"><b>${esc(e.item||'花費')}　${bothT(e)}</b><span>${esc(payerT(S,e))}</span></div>`,t=w.e&&w.e.t?new Date(w.e.t):null;
 $('oddb').innerHTML=w.k==='d'?`<h3 id="oddt">這筆是不是記過了？</h3><p>帳本裡已經有一筆很像的${t?`（${t.getMonth()+1}/${t.getDate()} ${String(t.getHours()).padStart(2,'0')}:${String(t.getMinutes()).padStart(2,'0')} 記的）`:''}：</p>${line(w.e)}<p>你現在要記的：</p>${line(x)}<div class="oddx"><button type="button" class="plain" data-o="n">重複了，不記</button><button type="button" data-o="y">不是同一筆，記下</button></div>`
  :`<h3 id="oddt">金額有點大，對嗎？</h3>${line(x)}<p>看一下是不是多打了一個 0。</p><div class="oddx"><button type="button" class="plain" data-o="b">回去改</button><button type="button" data-o="y">沒錯，記下</button></div>`;
 o.hidden=false;o.querySelector('[data-o]').focus();const close=()=>{o.hidden=true;document.onkeydown=null};document.onkeydown=e=>{if(e.key==='Escape')close()};
 o.onclick=e=>{const k=e.target.dataset.o;if(e.target===o){close();return}if(!k)return;close();if(k==='y'){oddOK=true;$('adde').click()}else if(k==='n'){resetForm();sel=new Set();draw();msg('emsg','好，這筆沒有記下',true)}else goField($('am'))}}
function drawMembers(){const S=T();drawMe();""")
rep50("script", "if(S.members.some(m=>m.id===pv)||hf&&pv===FUND)$('pb').value=pv;", "if(S.members.some(m=>m.id===pv)||hf&&pv===FUND)$('pb').value=pv;else pbT=false;{const me=meOf(S);if(me){const o=[...$('pb').options].find(o=>o.value===me);if(o)o.textContent+='（我）';if(!pbT&&!editId)$('pb').value=me}}")
rep50("script", "function calcForm(){", "function calcForm(){btnT();")
rep50("script", "$('pb').addEventListener('change',()=>{", "$('pb').addEventListener('change',()=>{pbT=true;btnT();")
rep50("script", "function resetForm(){clearExtra();editId=null;", "function resetForm(){clearExtra();editId=null;$('saved').hidden=true;pbT=pbT&&$('pb').value===FUND;")
rep50("script", "const wasEdit=!!editId;resetForm();sel=new Set();opSaveExp(x).then(()=>{if(wasEdit)msg('emsg','已更新這筆',true)});draw()};",
 "if(!oddOK){const w=oddOf(S,x,old);if(w){askOdd(S,w,x);return}}oddOK=false;const oc=old?JSON.parse(JSON.stringify(old)):null;resetForm();sel=new Set();opSaveExp(x);const sid=x.id||S.exp[S.exp.length-1].id;draw();savedBar(S,S.exp.find(e=>e.id===sid)||x,sid,oc)};")
rep50("script", "$('formtitle').textContent='修改這筆花費';draw();$('pb').value=x.by;", "$('formtitle').textContent='修改這筆花費';$('saved').hidden=true;draw();$('pb').value=x.by;btnT();")
CSS += """.saved[hidden],.odd[hidden]{display:none}.mel{font-size:15px;color:var(--muted);margin:14px 0 -4px}.mel b{color:var(--ink)}.meq{background:#fdeef3;border:1.5px solid #f3b6cb;border-radius:16px;padding:16px;margin:18px 0 4px}.meq>b{font-size:18px}.meq p{margin:4px 0 12px;font-size:15px}.meq .chips button::before{content:none}.meq .chips button{min-height:46px;padding:8px 18px;font-size:16px;font-weight:700}.mea{display:flex;gap:18px;margin-top:8px}
#adde{max-width:100%;white-space:normal;overflow-wrap:anywhere}.saved{background:var(--accent-soft);border-radius:14px;padding:12px 14px;margin-top:10px;font-size:15px;line-height:1.55;overflow-wrap:anywhere}.saved b{font-size:16px}.sva{display:flex;gap:18px}.sva .plain{color:var(--accent);font-weight:700;min-height:44px;padding:6px 8px 6px 0}
.odd{position:fixed;inset:0;background:rgba(10,20,15,.5);z-index:90;display:grid;place-items:center;padding:18px}.oddb{background:#fff;border-radius:20px;padding:20px;max-width:420px;width:100%;max-height:85vh;overflow:auto}.oddb h3{margin:0 0 8px;font-size:20px}.oddb p{margin:10px 0 6px;font-size:15px}.oddl{background:var(--warm-soft);border-radius:12px;padding:10px 14px;overflow-wrap:anywhere}.oddl b{display:block;font-size:18px}.oddl span{font-size:15px;color:var(--muted)}.oddx{display:flex;flex-direction:column-reverse;gap:8px;margin-top:16px}.oddx button{width:100%;min-height:50px}
"""
# 說明文章
rep50("article", "名字打錯，點名字就能改。</li>", "名字打錯，點名字就能改。</li>\n<li><b>點一下自己的名字</b>：之後記帳，「誰先付的」會先幫你選好自己。每個人用自己的手機選，不會影響別人；幫朋友記的時候，改選他就好。</li>")
rep50("article", "誰付的、多少錢、分給誰。記錯了按「修改」。</li>", "填好之後，按鈕會寫出「記下：誰先付多少元」，看一眼再按。</li>")
rep50("article", "<h2>常見問題</h2>", "<h2>常見問題</h2>\n<h3>記錯了怎麼辦？</h3><p>剛記完的那一筆，下面會出現「修改」和「復原」，按「復原」就會拿掉。之前記的，在「結算」那一段的清單，按「修改」或「刪除」就可以。</p>\n<h3>怕兩個人記到同一筆？</h3><p>如果項目和金額跟半天內記過的一樣，會先問你是不是記過了；金額比平常大很多，也會請你再看一眼，避免多打一個 0。確定沒錯再記下就好，其他時候不會跳出來。</p>")
rep50("article", "換手機或清除瀏覽器資料就會不見。", "換手機、清除瀏覽器資料，或很久沒打開，都可能會不見。")
