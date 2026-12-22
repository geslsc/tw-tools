# -*- coding: utf-8 -*-
# v5：旅遊分帳重寫——多個旅程、成員改名/刪除、花費可編輯、分享帳本連結
CSS += r"""
.tripbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:var(--accent-soft);border-radius:14px;padding:10px 12px;margin-bottom:14px}
.tripbar select{flex:1 1 180px;background:#fff;font-weight:700}
.tripbar button{min-height:40px;padding:8px 12px;font-size:14px}
.pill input{width:7em;padding:2px 6px;font-size:15px;border-radius:8px;min-height:0}
.pill .nm{cursor:pointer;border-bottom:1px dashed currentColor}
.exp.editing{background:var(--warm-soft);border-radius:10px;padding-left:8px;padding-right:8px}
.msg{font-size:14px;margin:6px 0 0;min-height:1em}
.msg.err{color:var(--danger)}.msg.ok{color:var(--accent)}
.importbox{background:var(--warm-soft);border:1px solid var(--warm);border-radius:14px;padding:14px;margin-bottom:14px}
"""

_sp = {t["slug"]: t for t in TOOLS}["split"]
_sp["short"] = "多個旅程分開記，自動算誰該轉給誰"
_sp["body"] = r"""
<div id="splitapp" data-custom>
<div id="importbox"></div>
<div class="tripbar"><label for="trip" style="margin:0;color:var(--accent-2);font-weight:700">旅程</label><select id="trip"></select>
 <button type="button" class="ghost" id="newtrip">＋ 新旅程</button><button type="button" class="ghost" id="rentrip">改名</button><button type="button" class="plain" id="deltrip">刪除</button></div>
<div id="renbox" style="display:none;margin:-6px 0 14px"><div style="display:flex;gap:8px"><input id="tripname" maxlength="20" placeholder="例如 2027 墾丁三天兩夜"><button type="button" id="saveren" style="flex:none">儲存</button></div></div>

<div class="step"><b>1</b>有哪些人</div>
<div style="display:flex;gap:8px"><input id="nm" placeholder="輸入名字，例如 阿智" maxlength="12"><button type="button" id="addm" style="flex:none">加入</button></div>
<div class="pills" id="members"></div>
<small class="hint">點名字可以改名，按 × 可以移除</small>
<p class="msg" id="mmsg"></p>

<div class="step"><b>2</b><span id="formtitle">記一筆花費</span></div>
<div class="chips" id="quick"><button type="button" data-q="油錢">⛽ 油錢</button><button type="button" data-q="過路費">過路費</button><button type="button" data-q="停車費">停車費</button><button type="button" data-q="住宿">住宿</button><button type="button" data-q="餐費">餐費</button><button type="button" data-q="門票">門票</button></div>
<div class="row">
 <div><label for="it">項目</label><input id="it" placeholder="例如 晚餐、住宿" maxlength="20"></div>
 <div><label for="am">金額（元）</label><input id="am" inputmode="decimal" placeholder="例如 2400"></div>
 <div><label for="pb">誰先付的</label><select id="pb"></select></div>
</div>
<label>分給誰</label>
<div class="chips" id="sharers"></div>
<details id="gasbox"><summary>沒有加油收據？用里程估算油錢</summary>
 <p class="sub" style="margin:8px 0 0">有加油收據的話，直接按上面的「⛽ 油錢」，填加油總金額就好。</p>
 <div class="row" style="margin-top:10px">
  <div><label for="gkm">總里程（公里）</label><input id="gkm" inputmode="decimal" placeholder="例如 300"></div>
  <div><label for="geff">油耗（公里/公升）</label><input id="geff" inputmode="decimal" placeholder="例如 12"></div>
  <div><label for="gpr">油價（元/公升）</label><input id="gpr" inputmode="decimal" placeholder="看加油站牌價"></div>
 </div>
 <button type="button" class="ghost" id="gasfill">算好填進金額</button> <span class="sub" id="gasmsg"></span>
</details>
<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center"><button type="button" id="adde">記下這筆</button><button type="button" class="plain" id="cancele" style="display:none">取消修改</button></div>
<p class="msg" id="emsg"></p>

<div class="step"><b>3</b>結算</div>
<div id="list"></div>
<div class="result" id="out"></div>
<p style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><button type="button" class="ghost" id="copytxt">複製結算結果（貼到 LINE）</button><button type="button" class="ghost" id="sharelink">複製帳本連結給朋友</button></p>
<p class="msg" id="smsg"></p>
</div>
"""
_sp["script"] = r"""
const KEY='twtools:trips',OLD='twtools:trip';
const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const newTrip=name=>({id:uid(),name,members:[],exp:[],t:Date.now()});
let D=null;
try{D=JSON.parse(localStorage.getItem(KEY)||'null')}catch(_){}
if(!D||!Array.isArray(D.trips)||!D.trips.length){D={cur:null,trips:[]};
 try{const o=JSON.parse(localStorage.getItem(OLD)||'null');if(o&&Array.isArray(o.members)&&o.members.length){const t=newTrip('我的旅程');t.members=o.members;t.exp=o.exp||[];D.trips.push(t)}}catch(_){}
 if(!D.trips.length)D.trips.push(newTrip('我的第一趟旅程'));D.cur=D.trips[0].id}
const T=()=>D.trips.find(t=>t.id===D.cur)||D.trips[0];
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(D))}catch(_){}};
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const msg=(id,t,ok)=>{const e=$(id);e.textContent=t||'';e.className='msg '+(ok?'ok':'err');if(t)clearTimeout(e._t),e._t=setTimeout(()=>{e.textContent=''},6000)};
let sel=new Set(),editIdx=null,editName=null;
// ---------- 旅程
function drawTrips(){$('trip').innerHTML=D.trips.map(t=>`<option value="${t.id}"${t.id===D.cur?' selected':''}>${esc(t.name)}（${t.exp.length} 筆）</option>`).join('')}
$('trip').onchange=()=>{D.cur=$('trip').value;resetForm();sel=new Set();draw()};
$('newtrip').onclick=()=>{const t=newTrip('新旅程 '+(D.trips.length+1));D.trips.unshift(t);D.cur=t.id;resetForm();sel=new Set();draw();$('renbox').style.display='block';$('tripname').value='';$('tripname').placeholder='幫這趟旅程取個名字，例如 2027 墾丁三天兩夜';$('tripname').focus()};
$('rentrip').onclick=()=>{const b=$('renbox');b.style.display=b.style.display==='none'?'block':'none';$('tripname').value=T().name;$('tripname').focus()};
const doRen=()=>{const v=$('tripname').value.trim();if(v)T().name=v;$('renbox').style.display='none';draw()};
$('saveren').onclick=doRen;$('tripname').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();doRen()}});
let delArm=false;$('deltrip').onclick=function(){if(!delArm){delArm=true;this.textContent='再按一次確認刪除';setTimeout(()=>{delArm=false;this.textContent='刪除'},3000);return}
 delArm=false;this.textContent='刪除';D.trips=D.trips.filter(t=>t.id!==D.cur);if(!D.trips.length)D.trips.push(newTrip('我的第一趟旅程'));D.cur=D.trips[0].id;resetForm();sel=new Set();draw()};
// ---------- 成員
function drawMembers(){const S=T();
 $('members').innerHTML=S.members.length?S.members.map((m,i)=>editName===i?`<span class="pill"><input id="renm" value="${esc(m)}" maxlength="12" aria-label="新名字"><button type="button" data-okm="${i}" aria-label="儲存">✓</button></span>`:`<span class="pill"><span class="nm" data-ed="${i}" title="點一下改名">${esc(m)}</span><button type="button" aria-label="移除 ${esc(m)}" data-rm="${i}">×</button></span>`).join(''):'<span class="sub">還沒有人，先加入成員</span>';
 const pv=$('pb').value;$('pb').innerHTML=S.members.map((m,i)=>`<option value="${i}">${esc(m)}</option>`).join('');if(pv!==''&&+pv<S.members.length)$('pb').value=pv;
 if(!sel.size)S.members.forEach((_,i)=>sel.add(i));
 $('sharers').innerHTML=S.members.length?`<button type="button" data-all="1">全部人</button>`+S.members.map((m,i)=>`<button type="button" class="${sel.has(i)?'on':''}" data-sh="${i}">${esc(m)}</button>`).join(''):'';
 const r=$('renm');if(r){r.focus();r.select();r.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();okName()}if(e.key==='Escape'){editName=null;drawMembers()}})}}
function okName(){const i=editName,r=$('renm');if(i===null||!r)return;const v=r.value.trim(),S=T();
 if(!v){msg('mmsg','名字不能空白');return}
 if(S.members.some((m,j)=>m===v&&j!==i)){msg('mmsg','已經有人叫「'+v+'」了');return}
 S.members[i]=v;editName=null;msg('mmsg','已改名為「'+v+'」，之前的記帳也一起改好了',true);draw()}
function addMember(){const v=$('nm').value.trim(),S=T();if(!v)return;
 if(S.members.includes(v)){msg('mmsg','已經有「'+v+'」了');$('nm').select();return}
 S.members.push(v);sel.add(S.members.length-1);$('nm').value='';$('nm').focus();draw()}
$('addm').onclick=addMember;$('nm').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();addMember()}});
$('members').addEventListener('click',e=>{const t=e.target,S=T();
 if(t.dataset.ed!==undefined){editName=+t.dataset.ed;drawMembers();return}
 if(t.dataset.okm!==undefined){okName();return}
 if(t.dataset.rm!==undefined){const i=+t.dataset.rm,n=S.exp.filter(x=>x.by===i||x.to.includes(i)).length;
  if(n){msg('mmsg',`「${S.members[i]}」有 ${n} 筆相關的花費，請先在下面修改或刪除那幾筆，才能移除。只是名字打錯的話，點名字就能改。`);return}
  S.members.splice(i,1);S.exp.forEach(x=>{if(x.by>i)x.by--;x.to=x.to.map(j=>j>i?j-1:j)});sel=new Set();msg('mmsg','');draw()}});
$('sharers').onclick=e=>{const b=e.target,S=T();if(b.dataset.all){sel=new Set(S.members.map((_,i)=>i))}else if(b.dataset.sh!==undefined){const i=+b.dataset.sh;sel.has(i)?sel.delete(i):sel.add(i)}else return;drawMembers()};
// ---------- 花費
function resetForm(){editIdx=null;$('it').value='';$('am').value='';$('adde').textContent='記下這筆';$('cancele').style.display='none';$('formtitle').textContent='記一筆花費'}
$('quick').onclick=e=>{const q=e.target.dataset.q;if(!q)return;$('it').value=q;$('am').focus()};
$('adde').onclick=()=>{const S=T(),amt=num('am');msg('emsg','');
 if(S.members.length<2){msg('emsg','先加入至少 2 個人');return}
 if(!amt||amt<=0){msg('emsg','請輸入金額');return}
 if(!sel.size){msg('emsg','至少選一個人分攤');return}
 const x={item:$('it').value.trim(),amt:Math.round(amt),by:+$('pb').value,to:[...sel].sort((a,b)=>a-b)};
 if(editIdx!==null){S.exp[editIdx]=x;msg('emsg','已更新這筆',true)}else S.exp.push(x);
 resetForm();sel=new Set();draw()};
$('cancele').onclick=()=>{resetForm();sel=new Set();draw()};
$('list').onclick=e=>{const S=T(),d=e.target.dataset;
 if(d.de!==undefined){S.exp.splice(+d.de,1);if(editIdx!==null)resetForm();draw();return}
 if(d.ee!==undefined){const i=+d.ee,x=S.exp[i];editIdx=i;$('it').value=x.item;$('am').value=x.amt;$('pb').value=x.by;sel=new Set(x.to);
  $('adde').textContent='更新這筆';$('cancele').style.display='';$('formtitle').textContent='修改這筆花費';draw();$('it').scrollIntoView({behavior:'smooth',block:'center'})}};
$('gasfill').onclick=()=>{const km=num('gkm'),ef=num('geff'),pr=num('gpr');if(!km||!ef||!pr){$('gasmsg').textContent='三格都要填';return}
 const v=Math.round(km/ef*pr);$('am').value=v;$('it').value='油錢';$('gasmsg').textContent=`約 ${fmt(v)} 元，已填好，按「記下這筆」`};
// ---------- 結算
function settle(S){const n=S.members.length,paid=Array(n).fill(0),owe=Array(n).fill(0);
 S.exp.forEach(x=>{paid[x.by]+=x.amt;const k=x.to.length;x.to.forEach(i=>owe[i]+=x.amt/k)});
 const net=paid.map((p,i)=>p-owe[i]);const cr=[],db=[];
 net.forEach((v,i)=>{if(v>0.5)cr.push([i,v]);else if(v<-0.5)db.push([i,-v])});
 cr.sort((a,b)=>b[1]-a[1]);db.sort((a,b)=>b[1]-a[1]);const tr=[];let a=0,b=0;
 while(a<db.length&&b<cr.length){const x=Math.min(db[a][1],cr[b][1]);tr.push([db[a][0],cr[b][0],Math.round(x)]);db[a][1]-=x;cr[b][1]-=x;if(db[a][1]<0.5)a++;if(cr[b][1]<0.5)b++}
 return {paid,owe,net,tr:tr.filter(t=>t[2]>0)}}
function draw(){const S=T();drawTrips();drawMembers();
 const total=S.exp.reduce((s,x)=>s+x.amt,0);
 $('list').innerHTML=S.exp.map((x,i)=>`<div class="exp${editIdx===i?' editing':''}"><div><div class="t">${esc(x.item||'花費')}</div><div class="m">${esc(S.members[x.by]||'?')} 先付・分給 ${x.to.length===S.members.length?'全部人':x.to.map(j=>esc(S.members[j])).join('、')}</div></div><div style="display:flex;align-items:center;gap:2px;flex-wrap:wrap;justify-content:flex-end"><span class="amt">${fmt(x.amt)} 元</span><button type="button" class="plain" data-ee="${i}">修改</button><button type="button" class="plain" data-de="${i}">刪除</button></div></div>`).join('');
 if(S.members.length<2||!S.exp.length){show('<span class="sub">先加入至少 2 個人，再記下花費。</span>');save();return}
 const r=settle(S);
 let h=`<div class="sub">「${esc(S.name)}」總共花了</div><div class="big">${fmt(total)} 元</div><div class="sub">平均每人 ${fmt(total/S.members.length)} 元</div>`;
 h+=r.tr.length?`<h3 style="margin:14px 0 4px">要這樣轉帳就結清了</h3>`+r.tr.map(t=>`<div class="transfer"><b>${esc(S.members[t[0]])}</b><span class="arrow">→ 轉給 →</span><b>${esc(S.members[t[1]])}</b><span class="amt">${fmt(t[2])} 元</span></div>`).join(''):'<p><b>大家剛好打平，不用轉帳 🎉</b></p>';
 h+=`<details><summary>每個人的明細</summary><table><tr><th>成員</th><th>先付了</th><th>應分攤</th><th>差額</th></tr>`+S.members.map((m,i)=>`<tr><td>${esc(m)}</td><td>${fmt(r.paid[i])}</td><td>${fmt(r.owe[i])}</td><td>${r.net[i]>=0?'+':''}${fmt(r.net[i])}</td></tr>`).join('')+`</table></details>`;
 show(h);save()}
function copy(t,b,label){const done=()=>{const o=b.textContent;b.textContent=label;setTimeout(()=>b.textContent=o,2500)};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,()=>prompt('複製以下內容：',t));else prompt('複製以下內容：',t)}
$('copytxt').onclick=function(){const S=T();if(S.members.length<2||!S.exp.length){msg('smsg','還沒有可以結算的花費');return}const r=settle(S),total=S.exp.reduce((s,x)=>s+x.amt,0);
 let t=`【${S.name}・分帳結算】總共 ${fmt(total)} 元\n`;t+=r.tr.length?r.tr.map(x=>`${S.members[x[0]]} → ${S.members[x[1]]}：${fmt(x[2])} 元`).join('\n'):'大家打平，不用轉帳';
 t+=`\n\n明細：\n`+S.exp.map(x=>`・${x.item||'花費'} ${fmt(x.amt)} 元（${S.members[x.by]} 付）`).join('\n')+`\n\n用「台灣生活小工具」算的：${location.href.split('#')[0].split('?')[0]}`;
 copy(t,this,'已複製，去 LINE 貼上 ✓')};
// ---------- 分享帳本連結（資料只放在網址 # 後面，不會傳到伺服器）
const enc=o=>btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
const dec=s=>JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g,'+').replace(/_/g,'/')))));
$('sharelink').onclick=function(){const S=T();if(!S.members.length){msg('smsg','先加入成員再分享');return}
 const u=location.href.split('#')[0].split('?')[0]+'#trip='+enc({n:S.name,m:S.members,e:S.exp.map(x=>[x.item,x.amt,x.by,x.to])});
 copy(u,this,'已複製連結 ✓');msg('smsg','朋友打開連結就能看到同一本帳，也可以存到他自己的手機。之後有人再修改，要重新傳一次連結。',true)};
function checkImport(){const m=location.hash.match(/^#trip=(.+)$/);if(!m)return;let o;try{o=dec(m[1])}catch(_){return}
 if(!o||!Array.isArray(o.m)||!Array.isArray(o.e))return;
 $('importbox').innerHTML=`<div class="importbox"><b>朋友傳來一本帳：「${esc(o.n||'旅程')}」</b><div class="sub">${o.m.length} 人、${o.e.length} 筆花費</div><p style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0"><button type="button" id="doimp">存到我的手機</button><button type="button" class="plain" id="noimp">不用</button></p></div>`;
 const clear=()=>{$('importbox').innerHTML='';try{history.replaceState(null,'',location.pathname+location.search)}catch(_){}};
 $('doimp').onclick=()=>{const t=newTrip(String(o.n||'朋友的旅程').slice(0,20));t.members=o.m.map(x=>String(x).slice(0,12));const n=t.members.length;
  t.exp=o.e.filter(x=>Array.isArray(x)&&x[2]>=0&&x[2]<n&&Array.isArray(x[3])).map(x=>({item:String(x[0]||'').slice(0,20),amt:Math.max(0,Math.round(+x[1]||0)),by:+x[2],to:x[3].filter(j=>j>=0&&j<n)})).filter(x=>x.to.length);
  D.trips=D.trips.filter(x=>x.members.length||x.exp.length);D.trips.unshift(t);D.cur=t.id;sel=new Set();clear();draw();msg('smsg','已存到你的手機 ✓',true)};
 $('noimp').onclick=clear}
checkImport();draw();
"""
_sp["article"] = r"""
<h2>怎麼用最快？</h2>
<ol><li><b>每趟旅遊開一本帳</b>：按「＋ 新旅程」幫這趟取名字，例如「2027 墾丁三天兩夜」。之前的旅程都會保留，從上方選單切換。</li>
<li><b>加人</b>：把一起出去的朋友加進來。名字打錯，點名字就能改。</li>
<li><b>每付一筆就記一筆</b>：誰付的、多少錢、分給誰。記錯了按「修改」。</li>
<li><b>最後看結算</b>：自動算出最少的轉帳次數，按「複製結算結果」貼到 LINE 群組。</li></ol>
<h2>可以讓朋友一起看嗎？</h2>
<p>按「複製帳本連結給朋友」，把連結貼到 LINE，朋友打開就能看到同一本帳，也能存到他自己的手機。帳本資料只放在連結裡，不會上傳到任何伺服器。</p>
<h2>為什麼轉帳次數會變少？</h2>
<p>假設 A 欠 B 500、B 又欠 C 500，其實只要 A 直接轉 500 給 C 就結清了。本工具會自動把這種來回抵銷掉，大家少轉幾次帳。</p>
<h2>常見問題</h2>
<h3>有人只吃一部分怎麼辦？</h3><p>把那筆拆成兩筆記：共同的部分分給全部人，他另外點的部分只分給他自己。</p>
<h3>油錢怎麼記？</h3><p>有加油收據最簡單：按「⛽ 油錢」，填這趟加油的總金額，記成一筆分給大家。沒有收據的話，展開「用里程估算油錢」。想讓駕駛免付，就把駕駛從「分給誰」取消。</p>
<h3>為什麼有人不能移除？</h3><p>有記帳紀錄的人不能直接移除，避免帳算錯。先把跟他有關的花費修改或刪除，就能移除了；只是名字打錯的話，點名字改名就好。</p>
<h3>資料會不見嗎？</h3><p>帳本存在你這支手機的瀏覽器裡，關掉網頁再打開都還在。換手機或清除瀏覽器資料就會不見，重要的帳可以先「複製帳本連結」傳給自己備份。</p>
"""
