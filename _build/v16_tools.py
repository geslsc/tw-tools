# -*- coding: utf-8 -*-
# v16：旅遊分帳重新整理時連線加速——提早下載雲端程式、沿用已登入的匿名身分、先顯示手機快取、分段狀態；?debug 顯示各步驟耗時
SP = {t["slug"]: t for t in TOOLS}["split"]
sc = SP["script"]
def rep(a, b):
    global sc
    assert a in sc, a[:70]
    sc = sc.replace(a, b, 1)
# 計時
rep("let fb=null,db=null,unsub=[],cloudReady=null;",
    "let fb=null,db=null,unsub=[],cloudReady=null;const T0=performance.now(),TM={},mark=k=>{if(!(k in TM))TM[k]=Math.round(performance.now()-T0);if(/debug/.test(location.search))document.title=Object.entries(TM).map(([a,b])=>a+'='+b).join(' ')};")
# 沿用已登入的匿名身分（不用每次重新登入）
rep("return firebase.auth().signInAnonymously()}).then(()=>db)",
    "mark('sdk');const au=firebase.auth();return new Promise(ok=>{const u=au.onAuthStateChanged(x=>{u();ok(x)})}).then(x=>{mark(x?'auth-restored':'auth-none');return x||au.signInAnonymously()})}).then(()=>{mark('auth');return db})")
# 快照：先顯示快取，再顯示已連上
rep("unsub.push(ref.onSnapshot(d=>{const t=D.trips.find(x=>x.id===tid);if(!t)return;if(!d.exists){setTag('gone');return}const v=d.data();t.name=v.name||t.name;t.members=Array.isArray(v.members)?v.members:[];setTag('on');",
    "unsub.push(ref.onSnapshot({includeMetadataChanges:true},d=>{const t=D.trips.find(x=>x.id===tid);if(!t)return;const fc=d.metadata&&d.metadata.fromCache;mark(fc?'snap-cache':'snap-server');if(!d.exists){if(!fc)setTag('gone');return}const v=d.data();t.name=v.name||t.name;t.members=Array.isArray(v.members)?v.members:[];setTag(fc?'cache':'on');")
rep("wait:'<span class=\"cloudtag on\"><span class=\"dot\"></span>連線中…</span>',",
    "wait:'<span class=\"cloudtag on\"><span class=\"dot\"></span>連線中…</span>',cache:'<span class=\"cloudtag on\"><span class=\"dot\"></span>已載入・正在更新最新資料…</span>',")
rep("function cloud(){if(!FB_CFG)return Promise.reject(new Error('nocfg'));if(cloudReady)return cloudReady;","function cloud(){if(!FB_CFG)return Promise.reject(new Error('nocfg'));if(cloudReady)return cloudReady;mark('start');")
SP["script"] = sc
# 頁面一開始就提早下載雲端程式（只有手機上有共編帳本、或打開共編連結時）
SP["body"] = r"""<script>(function(){try{var d=JSON.parse(localStorage.getItem('twtools:trips')||'null');if(/^#c=/.test(location.hash)||d&&d.trips&&d.trips.some(function(t){return t.cloud})){var B='https://www.gstatic.com/firebasejs/10.12.2/';['firebase-app-compat.js','firebase-auth-compat.js','firebase-firestore-compat.js'].forEach(function(f){var l=document.createElement('link');l.rel='preload';l.as='script';l.href=B+f;document.head.appendChild(l)});['https://firestore.googleapis.com','https://identitytoolkit.googleapis.com','https://securetoken.googleapis.com'].forEach(function(h){var l=document.createElement('link');l.rel='preconnect';l.href=h;l.crossOrigin='anonymous';document.head.appendChild(l)})}}catch(e){}})();</script>""" + SP["body"]
# 快速讀取：即時通道還在建立時，先用一般 HTTPS 請求抓最新資料
sc = SP["script"]
rep("function stopSync(){", r"""function fsVal(v){if(!v)return null;if('stringValue' in v)return v.stringValue;if('integerValue' in v)return +v.integerValue;if('doubleValue' in v)return v.doubleValue;if('booleanValue' in v)return v.booleanValue;
 if('arrayValue' in v)return (v.arrayValue.values||[]).map(fsVal);if('mapValue' in v){const o={},f=v.mapValue.fields||{};for(const k in f)o[k]=fsVal(f[k]);return o}return null}
const fsObj=f=>{const o={};for(const k in (f||{}))o[k]=fsVal(f[k]);return o};
function quickLoad(tid,cid){const u=firebase.auth().currentUser;if(!u)return;const base=`https://firestore.googleapis.com/v1/projects/${FB_CFG.projectId}/databases/(default)/documents/trips/${cid}`;
 u.getIdToken().then(tok=>{const h={headers:{Authorization:'Bearer '+tok}};return Promise.all([fetch(base,h).then(r=>r.ok?r.json():null),fetch(base+'/exp?pageSize=500',h).then(r=>r.ok?r.json():null)])})
 .then(([d,e])=>{mark('rest');if(!d||!e||'snap-server' in TM)return;const t=D.trips.find(x=>x.id===tid);if(!t||t.exp.some(x=>x._p))return;const v=fsObj(d.fields);
  t.name=v.name||t.name;if(Array.isArray(v.members))t.members=v.members;t.exp=(e.documents||[]).map(x=>Object.assign({id:x.name.split('/').pop()},fsObj(x.fields))).sort((a,b)=>(a.t||0)-(b.t||0));
  setTag('on');if(D.cur===tid)draw()}).catch(()=>{})}
function stopSync(){""")
rep("cloud().then(db=>{const ref=db.collection('trips').doc(S.cloud);const tid=S.id;",
    "cloud().then(db=>{const ref=db.collection('trips').doc(S.cloud);const tid=S.id;quickLoad(tid,S.cloud);")
SP["script"] = sc
