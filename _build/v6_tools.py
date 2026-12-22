# -*- coding: utf-8 -*-
# v6：旅遊分帳多人即時共編（Firebase Firestore + 匿名登入）
# 設定檔：site_build/firebase_config.json（沒有這個檔案時，雲端共編按鈕會隱藏）
import json as _j, os as _o
_cfgp = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "firebase_config.json")
FB_CFG = _j.load(open(_cfgp, encoding="utf-8")) if _o.path.exists(_cfgp) else None

CSS += r"""
.cloudtag{font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px;display:inline-flex;align-items:center;gap:5px}
.cloudtag.on{background:#e6f0ff;color:#1f5fbf}.cloudtag.off{background:#eef1ee;color:var(--muted)}
.cloudtag .dot{width:8px;height:8px;border-radius:50%;background:currentColor}
.cloudbox{background:#f2f7ff;border:1px solid #cfe0fb;border-radius:14px;padding:14px;margin-top:14px}
.cloudbox h3{margin:0 0 4px;font-size:16px;color:#1f5fbf}
.cloudbox button.blue{background:#2f6fd6}.cloudbox button.blue:hover{background:#2459b0}
"""

_sp = {t["slug"]: t for t in TOOLS}["split"]
_sp["short"] = "揪團記帳一起編，自動算誰該轉給誰"
_sp["desc"] = "出去玩每個人輪流付錢，最後算不清楚？每趟旅程開一本帳，把連結丟到 LINE 群組，大家可以一起記帳、即時同步，自動算出最少的轉帳方式。免下載、免註冊。"
_sp["title"] = "旅遊分帳｜揪團出遊一起記帳、即時同步，自動算出誰該轉給誰（免下載 App）"

_sp["body"] = r"""
<div id="splitapp" data-custom>
<div id="importbox"></div>
<div class="tripbar"><label for="trip" style="margin:0;color:var(--accent-2);font-weight:700">旅程</label><select id="trip"></select>
 <button type="button" class="ghost" id="newtrip">＋ 新旅程</button><button type="button" class="ghost" id="rentrip">改名</button><button type="button" class="plain" id="deltrip">移除</button>
 <div style="flex-basis:100%"><span id="ctag"></span></div></div>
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
<p style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><button type="button" class="ghost" id="copytxt">複製結算結果（貼到 LINE）</button></p>
<div class="cloudbox" id="cloudbox"></div>
<p class="msg" id="smsg"></p>
</div>
"""

_sp["script"] = ("const FB_CFG=" + _j.dumps(FB_CFG) + ";\n") + r"""
const KEY='twtools:trips',OLD='twtools:trip';
const rid=(n=20)=>{const a='ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789';let s='';const r=new Uint32Array(n);(self.crypto||{}).getRandomValues?crypto.getRandomValues(r):r.forEach((_,i)=>r[i]=Math.random()*4e9);r.forEach(x=>s+=a[x%a.length]);return s};
const newTrip=name=>({id:rid(10),name,members:[],exp:[],t:Date.now()});
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const msg=(id,t,ok)=>{const e=$(id);e.textContent=t||'';e.className='msg '+(ok?'ok':'err');clearTimeout(e._t);if(t)e._t=setTimeout(()=>{e.textContent=''},7000)};
// ---------- 本機資料（成員與花費都用 id，方便多人同時編輯）
function migrate(t){if(t.members.length&&typeof t.members[0]==='string'){const ids=t.members.map(()=>rid(8));t.members=t.members.map((n,i)=>({id:ids[i],name:n}));t.exp=(t.exp||[]).map(x=>({id:rid(10),item:x.item||'',amt:x.amt,by:ids[x.by],to:x.to.map(j=>ids[j]).filter(Boolean)}))}
 t.exp=(t.exp||[]).map(x=>x.id?x:Object.assign({id:rid(10)},x));return t}
let D=null;try{D=JSON.parse(localStorage.getItem(KEY)||'null')}catch(_){}
if(!D||!Array.isArray(D.trips)||!D.trips.length){D={cur:null,trips:[]};
 try{const o=JSON.parse(localStorage.getItem(OLD)||'null');if(o&&Array.isArray(o.members)&&o.members.length){const t=newTrip('我的旅程');t.members=o.members;t.exp=o.exp||[];D.trips.push(t)}}catch(_){}
 if(!D.trips.length)D.trips.push(newTrip('我的第一趟旅程'));D.cur=D.trips[0].id}
D.trips.forEach(migrate);
const T=()=>D.trips.find(t=>t.id===D.cur)||D.trips[0];
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(D))}catch(_){}};
const mName=(S,id)=>{const m=S.members.find(x=>x.id===id);return m?m.name:'（已移除）'};
let sel=new Set(),editId=null,editName=null;

// ---------- 雲端（Firebase）
let fb=null,db=null,unsub=[],cloudReady=null;
function loadScript(u){return new Promise((ok,no)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=no;document.head.appendChild(s)})}
function cloud(){if(!FB_CFG)return Promise.reject(new Error('nocfg'));if(cloudReady)return cloudReady;
 const V='10.12.2',B='https://www.gstatic.com/firebasejs/'+V+'/';
 cloudReady=loadScript(B+'firebase-app-compat.js').then(()=>Promise.all([loadScript(B+'firebase-auth-compat.js'),loadScript(B+'firebase-firestore-compat.js')]))
  .then(()=>{fb=firebase.initializeApp(FB_CFG);db=firebase.firestore();try{db.enablePersistence({synchronizeTabs:true}).catch(()=>{})}catch(_){}
   return firebase.auth().signInAnonymously()}).then(()=>db).catch(e=>{cloudReady=null;throw e});return cloudReady}
function stopSync(){unsub.forEach(f=>{try{f()}catch(_){}});unsub=[]}
function startSync(){stopSync();const S=T();if(!S.cloud)return;setTag('wait');
 cloud().then(db=>{const ref=db.collection('trips').doc(S.cloud);const tid=S.id;
  unsub.push(ref.onSnapshot(d=>{const t=D.trips.find(x=>x.id===tid);if(!t)return;if(!d.exists){setTag('gone');return}const v=d.data();t.name=v.name||t.name;t.members=Array.isArray(v.members)?v.members:[];setTag('on');if(D.cur===tid)draw()},e=>setTag('err')));
  unsub.push(ref.collection('exp').onSnapshot(q=>{const t=D.trips.find(x=>x.id===tid);if(!t)return;t.exp=q.docs.map(d=>Object.assign({id:d.id},d.data())).sort((a,b)=>(a.t||0)-(b.t||0));if(D.cur===tid)draw()},e=>setTag('err')))})
 .catch(()=>setTag('err'))}
function setTag(s){const S=T(),e=$('ctag');if(!S.cloud){e.innerHTML='<span class="cloudtag off"><span class="dot"></span>只存在這支手機</span>';return}
 e.innerHTML={wait:'<span class="cloudtag on"><span class="dot"></span>連線中…</span>',on:'<span class="cloudtag on"><span class="dot"></span>多人共編中・即時同步</span>',err:'<span class="cloudtag off"><span class="dot"></span>暫時連不上雲端，顯示上次的資料</span>',gone:'<span class="cloudtag off"><span class="dot"></span>找不到這本共編帳本</span>'}[s]||''}
const tripRef=()=>db.collection('trips').doc(T().cloud);
function tx(fn){return cloud().then(db=>db.runTransaction(async t=>{const r=tripRef(),d=await t.get(r);const v=d.exists?d.data():{name:T().name,members:[]};const nv=fn(v);if(nv===false)return false;nv.updatedAt=Date.now();t.set(r,nv,{merge:true});return true}))}
const fail=id=>e=>msg(id,'雲端儲存失敗，請檢查網路後再試一次　錯誤代碼：'+((e&&(e.code||e.message))||'unknown'));
// 共用操作：雲端帳本寫雲端，本機帳本寫手機
function opAddMember(name){const S=T();const m={id:rid(8),name};
 if(S.cloud)return tx(v=>{if((v.members||[]).some(x=>x.name===name))return false;return {name:v.name,members:[...(v.members||[]),m]}}).then(ok=>{if(ok===false)msg('mmsg','已經有「'+name+'」了');else sel.add(m.id)}).catch(fail('mmsg'));
 S.members.push(m);sel.add(m.id);draw();return Promise.resolve()}
function opRename(id,name){const S=T();
 if(S.cloud)return tx(v=>({name:v.name,members:(v.members||[]).map(x=>x.id===id?{id,name}:x)})).catch(fail('mmsg'));
 S.members=S.members.map(x=>x.id===id?{id,name}:x);draw();return Promise.resolve()}
function opRemove(id){const S=T();
 if(S.cloud)return tx(v=>({name:v.name,members:(v.members||[]).filter(x=>x.id!==id)})).catch(fail('mmsg'));
 S.members=S.members.filter(x=>x.id!==id);draw();return Promise.resolve()}
function opRenameTrip(name){const S=T();S.name=name;
 if(S.cloud)return tx(v=>({name,members:v.members||[]})).catch(fail('smsg'));draw();return Promise.resolve()}
function opSaveExp(x){const S=T();
 if(S.cloud)return cloud().then(()=>{const r=tripRef().collection('exp');const data={item:x.item,amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()};return x.id?r.doc(x.id).set(data):r.add(data)}).then(()=>tripRef().set({updatedAt:Date.now()},{merge:true})).catch(fail('emsg'));
 if(x.id){S.exp=S.exp.map(e=>e.id===x.id?x:e)}else{x.id=rid(10);x.t=Date.now();S.exp.push(x)}draw();return Promise.resolve()}
function opDelExp(id){const S=T();
 if(S.cloud)return cloud().then(()=>tripRef().collection('exp').doc(id).delete()).catch(fail('emsg'));
 S.exp=S.exp.filter(e=>e.id!==id);draw();return Promise.resolve()}
// 本機帳本 → 開啟共編
function goCloud(){const S=T();if(S.cloud)return;if(S.members.length<1){msg('smsg','先加入成員，再開啟共編');return}
 const b=$('gocloud');b.disabled=true;b.textContent='建立中…';const tid=rid(20);
 cloud().then(db=>{const ref=db.collection('trips').doc(tid);
  return ref.set({name:S.name,members:S.members,createdAt:Date.now(),updatedAt:Date.now()}).then(()=>{const batch=db.batch();
   S.exp.forEach(x=>batch.set(ref.collection('exp').doc(x.id),{item:String(x.item||'').slice(0,30),amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()}));
   return S.exp.length?batch.commit():null})}).then(()=>{S.cloud=tid;save();startSync();draw();msg('smsg','已開啟多人共編！複製連結貼到 LINE 群組就好',true)})
 .catch(e=>{b.disabled=false;b.textContent='開啟多人共編';const c=(e&&(e.code||e.message))||'unknown';const h=/admin-restricted|operation-not-allowed/.test(c)?'（雲端的匿名登入還沒開啟）':/permission/.test(c)?'（雲端權限設定有問題）':'';msg('smsg','開啟失敗，請檢查網路後再試一次'+h+'　錯誤代碼：'+c);try{console.error(e)}catch(_){}})}
function joinLink(){const m=location.hash.match(/^#c=([A-Za-z0-9]{16,40})$/);if(!m)return false;const tid=m[1];
 let t=D.trips.find(x=>x.cloud===tid);if(!t){t=newTrip('共編帳本');t.cloud=tid;D.trips=D.trips.filter(x=>x.members.length||x.exp.length);D.trips.unshift(t)}
 D.cur=t.id;save();try{history.replaceState(null,'',location.pathname+location.search)}catch(_){}msg('smsg','已加入朋友的共編帳本，大家記的帳會即時同步',true);return true}

// ---------- 畫面
function drawTrips(){$('trip').innerHTML=D.trips.map(t=>`<option value="${t.id}"${t.id===D.cur?' selected':''}>${t.cloud?'☁ ':''}${esc(t.name)}（${t.exp.length} 筆）</option>`).join('')}
function drawMembers(){const S=T();
 $('members').innerHTML=S.members.length?S.members.map(m=>editName===m.id?`<span class="pill"><input id="renm" value="${esc(m.name)}" maxlength="12" aria-label="新名字"><button type="button" data-okm="${m.id}" aria-label="儲存">✓</button></span>`:`<span class="pill"><span class="nm" data-ed="${m.id}" title="點一下改名">${esc(m.name)}</span><button type="button" aria-label="移除 ${esc(m.name)}" data-rm="${m.id}">×</button></span>`).join(''):'<span class="sub">還沒有人，先加入成員</span>';
 const pv=$('pb').value;$('pb').innerHTML=S.members.map(m=>`<option value="${m.id}">${esc(m.name)}</option>`).join('');if(S.members.some(m=>m.id===pv))$('pb').value=pv;
 [...sel].forEach(id=>{if(!S.members.some(m=>m.id===id))sel.delete(id)});
 if(!sel.size&&editId===null)S.members.forEach(m=>sel.add(m.id));
 $('sharers').innerHTML=S.members.length?`<button type="button" data-all="1">全部人</button>`+S.members.map(m=>`<button type="button" class="${sel.has(m.id)?'on':''}" data-sh="${m.id}">${esc(m.name)}</button>`).join(''):'';
 const r=$('renm');if(r&&document.activeElement!==r){r.focus();r.select();r.onkeydown=e=>{if(e.key==='Enter'){e.preventDefault();okName()}if(e.key==='Escape'){editName=null;drawMembers()}}}}
function drawCloud(){const S=T(),b=$('cloudbox');
 if(!FB_CFG){b.style.display='none';return}b.style.display='';
 if(S.cloud)b.innerHTML=`<h3>☁ 多人共編中</h3><p class="sub" style="margin:0 0 10px">把連結貼到 LINE 群組，大家都能一起記帳，畫面會即時同步。拿到連結的人都能編輯，只傳給一起出遊的人就好。</p><button type="button" class="blue" id="copycl">複製共編連結</button><input id="cllink" readonly style="margin-top:10px;font-size:14px" value="${esc(location.href.split('#')[0].split('?')[0]+'#c='+S.cloud)}" onclick="this.select()" aria-label="共編連結">`;
 else b.innerHTML=`<h3>想讓朋友一起記帳？</h3><p class="sub" style="margin:0 0 10px">開啟多人共編後，會產生一個群組連結。朋友打開就能一起記、即時同步，不用註冊也不用下載 App。</p><button type="button" class="blue" id="gocloud">開啟多人共編</button>`;
 const g=$('gocloud');if(g)g.onclick=goCloud;const c=$('copycl');if(c)c.onclick=function(){copy(location.href.split('#')[0].split('?')[0]+'#c='+S.cloud,this,'已複製，去 LINE 貼上 ✓')}}
function settle(S){const ids=S.members.map(m=>m.id),ix=new Map(ids.map((id,i)=>[id,i])),n=ids.length,paid=Array(n).fill(0),owe=Array(n).fill(0);
 S.exp.forEach(x=>{const to=x.to.filter(id=>ix.has(id));if(!ix.has(x.by)||!to.length)return;paid[ix.get(x.by)]+=x.amt;to.forEach(id=>owe[ix.get(id)]+=x.amt/to.length)});
 const net=paid.map((p,i)=>p-owe[i]);const cr=[],db_=[];
 net.forEach((v,i)=>{if(v>0.5)cr.push([i,v]);else if(v<-0.5)db_.push([i,-v])});
 cr.sort((a,b)=>b[1]-a[1]);db_.sort((a,b)=>b[1]-a[1]);const tr=[];let a=0,b=0;
 while(a<db_.length&&b<cr.length){const x=Math.min(db_[a][1],cr[b][1]);tr.push([db_[a][0],cr[b][0],Math.round(x)]);db_[a][1]-=x;cr[b][1]-=x;if(db_[a][1]<0.5)a++;if(cr[b][1]<0.5)b++}
 return {paid,owe,net,tr:tr.filter(t=>t[2]>0)}}
function draw(){const S=T();drawTrips();drawMembers();drawCloud();if(!S.cloud)setTag();
 const total=S.exp.reduce((s,x)=>s+x.amt,0),allIds=S.members.map(m=>m.id).join();
 $('list').innerHTML=S.exp.map(x=>`<div class="exp${editId===x.id?' editing':''}"><div><div class="t">${esc(x.item||'花費')}</div><div class="m">${esc(mName(S,x.by))} 先付・分給 ${x.to.slice().sort().join()===S.members.map(m=>m.id).slice().sort().join()?'全部人':x.to.map(j=>esc(mName(S,j))).join('、')}</div></div><div style="display:flex;align-items:center;gap:2px;flex-wrap:wrap;justify-content:flex-end"><span class="amt">${fmt(x.amt)} 元</span><button type="button" class="plain" data-ee="${x.id}">修改</button><button type="button" class="plain" data-de="${x.id}">刪除</button></div></div>`).join('');
 if(S.members.length<2||!S.exp.length){show('<span class="sub">先加入至少 2 個人，再記下花費。</span>');save();return}
 const r=settle(S);
 let h=`<div class="sub">「${esc(S.name)}」總共花了</div><div class="big">${fmt(total)} 元</div><div class="sub">平均每人 ${fmt(total/S.members.length)} 元</div>`;
 h+=r.tr.length?`<h3 style="margin:14px 0 4px">要這樣轉帳就結清了</h3>`+r.tr.map(t=>`<div class="transfer"><b>${esc(S.members[t[0]].name)}</b><span class="arrow">→ 轉給 →</span><b>${esc(S.members[t[1]].name)}</b><span class="amt">${fmt(t[2])} 元</span></div>`).join(''):'<p><b>大家剛好打平，不用轉帳 🎉</b></p>';
 h+=`<details><summary>每個人的明細</summary><table><tr><th>成員</th><th>先付了</th><th>應分攤</th><th>差額</th></tr>`+S.members.map((m,i)=>`<tr><td>${esc(m.name)}</td><td>${fmt(r.paid[i])}</td><td>${fmt(r.owe[i])}</td><td>${r.net[i]>=0?'+':''}${fmt(r.net[i])}</td></tr>`).join('')+`</table></details>`;
 show(h);save()}

// ---------- 事件
$('trip').onchange=()=>{D.cur=$('trip').value;resetForm();sel=new Set();save();startSync();draw()};
$('newtrip').onclick=()=>{const t=newTrip('新旅程 '+(D.trips.length+1));D.trips.unshift(t);D.cur=t.id;resetForm();sel=new Set();stopSync();draw();$('renbox').style.display='block';$('tripname').value='';$('tripname').placeholder='幫這趟旅程取個名字，例如 2027 墾丁三天兩夜';$('tripname').focus()};
$('rentrip').onclick=()=>{const b=$('renbox');b.style.display=b.style.display==='none'?'block':'none';$('tripname').value=T().name;$('tripname').focus()};
const doRen=()=>{const v=$('tripname').value.trim().slice(0,20);$('renbox').style.display='none';if(v)opRenameTrip(v);else draw()};
$('saveren').onclick=doRen;$('tripname').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();doRen()}});
let delArm=false;$('deltrip').onclick=function(){if(!delArm){delArm=true;this.textContent=T().cloud?'再按一次，從這支手機移除':'再按一次確認刪除';setTimeout(()=>{delArm=false;this.textContent='移除'},3000);return}
 delArm=false;this.textContent='移除';stopSync();D.trips=D.trips.filter(t=>t.id!==D.cur);if(!D.trips.length)D.trips.push(newTrip('我的第一趟旅程'));D.cur=D.trips[0].id;resetForm();sel=new Set();save();startSync();draw()};
function okName(){const id=editName,r=$('renm');if(id===null||!r)return;const v=r.value.trim(),S=T();
 if(!v){msg('mmsg','名字不能空白');return}
 if(S.members.some(m=>m.name===v&&m.id!==id)){msg('mmsg','已經有人叫「'+v+'」了');return}
 editName=null;opRename(id,v).then(()=>msg('mmsg','已改名為「'+v+'」，之前的記帳也一起改好了',true))}
function addMember(){const v=$('nm').value.trim().slice(0,12),S=T();if(!v)return;
 if(S.members.some(m=>m.name===v)){msg('mmsg','已經有「'+v+'」了');$('nm').select();return}
 if(S.members.length>=30){msg('mmsg','一本帳最多 30 人');return}
 $('nm').value='';$('nm').focus();opAddMember(v)}
$('addm').onclick=addMember;$('nm').addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();addMember()}});
$('members').addEventListener('click',e=>{const t=e.target,S=T();
 if(t.dataset.ed!==undefined){editName=t.dataset.ed;drawMembers();return}
 if(t.dataset.okm!==undefined){okName();return}
 if(t.dataset.rm!==undefined){const id=t.dataset.rm,m=S.members.find(x=>x.id===id),n=S.exp.filter(x=>x.by===id||x.to.includes(id)).length;
  if(n){msg('mmsg',`「${m?m.name:''}」有 ${n} 筆相關的花費，請先在下面修改或刪除那幾筆，才能移除。只是名字打錯的話，點名字就能改。`);return}
  sel.delete(id);opRemove(id);msg('mmsg','')}});
$('sharers').onclick=e=>{const b=e.target,S=T();if(b.dataset.all){sel=new Set(S.members.map(m=>m.id))}else if(b.dataset.sh!==undefined){const id=b.dataset.sh;sel.has(id)?sel.delete(id):sel.add(id)}else return;drawMembers()};
function resetForm(){editId=null;$('it').value='';$('am').value='';$('adde').textContent='記下這筆';$('cancele').style.display='none';$('formtitle').textContent='記一筆花費'}
$('quick').onclick=e=>{const q=e.target.dataset.q;if(!q)return;$('it').value=q;$('am').focus()};
$('adde').onclick=()=>{const S=T(),amt=num('am');msg('emsg','');
 if(S.members.length<2){msg('emsg','先加入至少 2 個人');return}
 if(!amt||amt<=0||amt>10000000){msg('emsg','請輸入正確的金額');return}
 if(!sel.size){msg('emsg','至少選一個人分攤');return}
 const old=editId?S.exp.find(e=>e.id===editId):null;
 const x={id:editId||undefined,item:$('it').value.trim().slice(0,20),amt:Math.round(amt),by:$('pb').value,to:S.members.map(m=>m.id).filter(id=>sel.has(id)),t:old?old.t:undefined};
 const wasEdit=!!editId;resetForm();sel=new Set();opSaveExp(x).then(()=>{if(wasEdit)msg('emsg','已更新這筆',true)});draw()};
$('cancele').onclick=()=>{resetForm();sel=new Set();draw()};
$('list').onclick=e=>{const S=T(),d=e.target.dataset;
 if(d.de!==undefined){if(editId===d.de)resetForm();opDelExp(d.de);return}
 if(d.ee!==undefined){const x=S.exp.find(e=>e.id===d.ee);if(!x)return;editId=x.id;$('it').value=x.item||'';$('am').value=x.amt;sel=new Set(x.to);drawMembers();$('pb').value=x.by;
  $('adde').textContent='更新這筆';$('cancele').style.display='';$('formtitle').textContent='修改這筆花費';draw();$('pb').value=x.by;$('it').scrollIntoView({behavior:'smooth',block:'center'})}};
$('gasfill').onclick=()=>{const km=num('gkm'),ef=num('geff'),pr=num('gpr');if(!km||!ef||!pr){$('gasmsg').textContent='三格都要填';return}
 const v=Math.round(km/ef*pr);$('am').value=v;$('it').value='油錢';$('gasmsg').textContent=`約 ${fmt(v)} 元，已填好，按「記下這筆」`};
function copy(t,b,label){const done=()=>{const o=b.textContent;b.textContent=label;setTimeout(()=>b.textContent=o,2500)};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,()=>prompt('複製以下內容：',t));else prompt('複製以下內容：',t)}
$('copytxt').onclick=function(){const S=T();if(S.members.length<2||!S.exp.length){msg('smsg','還沒有可以結算的花費');return}const r=settle(S),total=S.exp.reduce((s,x)=>s+x.amt,0);
 let t=`【${S.name}・分帳結算】總共 ${fmt(total)} 元\n`;t+=r.tr.length?r.tr.map(x=>`${S.members[x[0]].name} → ${S.members[x[1]].name}：${fmt(x[2])} 元`).join('\n'):'大家打平，不用轉帳';
 t+=`\n\n明細：\n`+S.exp.map(x=>`・${x.item||'花費'} ${fmt(x.amt)} 元（${mName(S,x.by)} 付）`).join('\n')+`\n\n用「台灣生活小工具」算的：${location.href.split('#')[0].split('?')[0]}`;
 copy(t,this,'已複製，去 LINE 貼上 ✓')};
// 舊版「帳本副本」連結（#trip=）仍可匯入
const dec=s=>JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g,'+').replace(/_/g,'/')))));
function checkImport(){const m=location.hash.match(/^#trip=(.+)$/);if(!m)return;let o;try{o=dec(m[1])}catch(_){return}
 if(!o||!Array.isArray(o.m)||!Array.isArray(o.e))return;
 $('importbox').innerHTML=`<div class="importbox"><b>朋友傳來一本帳：「${esc(o.n||'旅程')}」</b><div class="sub">${o.m.length} 人、${o.e.length} 筆花費</div><p style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0"><button type="button" id="doimp">存到我的手機</button><button type="button" class="plain" id="noimp">不用</button></p></div>`;
 const clear=()=>{$('importbox').innerHTML='';try{history.replaceState(null,'',location.pathname+location.search)}catch(_){}};
 $('doimp').onclick=()=>{const t=newTrip(String(o.n||'朋友的旅程').slice(0,20));t.members=o.m.map(x=>String(x).slice(0,12));const n=t.members.length;
  t.exp=o.e.filter(x=>Array.isArray(x)&&x[2]>=0&&x[2]<n&&Array.isArray(x[3])).map(x=>({item:String(x[0]||'').slice(0,20),amt:Math.max(0,Math.round(+x[1]||0)),by:+x[2],to:x[3].filter(j=>j>=0&&j<n)})).filter(x=>x.to.length);
  migrate(t);D.trips=D.trips.filter(x=>x.members.length||x.exp.length);D.trips.unshift(t);D.cur=t.id;sel=new Set();clear();draw();msg('smsg','已存到你的手機 ✓',true)};
 $('noimp').onclick=clear}
joinLink();checkImport();draw();startSync();
"""

_sp["article"] = _sp["article"].replace(
 "<h2>可以讓朋友一起看嗎？</h2>\n<p>按「複製帳本連結給朋友」，把連結貼到 LINE，朋友打開就能看到同一本帳，也能存到他自己的手機。帳本資料只放在連結裡，不會上傳到任何伺服器。</p>",
 "<h2>可以讓朋友一起記帳嗎？</h2>\n<p>可以。按「開啟多人共編」，再按「複製共編連結」貼到 LINE 群組。朋友打開連結就能一起記帳，誰記了一筆，大家的畫面都會即時更新，不用註冊也不用下載 App。拿到連結的人都可以編輯，所以只傳給一起出遊的人就好。</p>")
_sp["article"] = _sp["article"].replace("<h3>資料會不見嗎？</h3><p>帳本存在你這支手機的瀏覽器裡，關掉網頁再打開都還在。換手機或清除瀏覽器資料就會不見，重要的帳可以先「複製帳本連結」傳給自己備份。</p>",
 "<h3>資料會不見嗎？</h3><p>還沒開共編的帳本存在你這支手機的瀏覽器裡，換手機或清除瀏覽器資料就會不見。開啟多人共編的帳本會存在雲端，換手機也能用共編連結找回來，建議把連結傳給自己備份。</p>")
