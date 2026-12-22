# -*- coding: utf-8 -*-
# v15：旅遊分帳共編加速——記帳立即顯示（同步中標示）、雲端程式並行下載、少一次寫入、刪除立即反應
CSS += r"""
.syncing{display:inline-block;margin-left:6px;font-size:12px;color:#8a6d00;background:#fff4cc;border-radius:999px;padding:0 8px;animation:sy 1.2s ease-in-out infinite}
@keyframes sy{50%{opacity:.45}}
"""
SP = {t["slug"]: t for t in TOOLS}["split"]
sc = SP["script"]
def rep(a, b):
    global sc
    assert a in sc, a[:70]
    sc = sc.replace(a, b, 1)

# 1) 三個雲端程式同時下載
rep("cloudReady=loadScript(B+'firebase-app-compat.js')",
    "['firebase-app-compat.js','firebase-auth-compat.js','firebase-firestore-compat.js'].forEach(f=>{const l=document.createElement('link');l.rel='preload';l.as='script';l.href=B+f;document.head.appendChild(l)});\n cloudReady=loadScript(B+'firebase-app-compat.js')")
# 2) 快照帶「同步中」狀態
rep("unsub.push(ref.collection('exp').onSnapshot(q=>{const t=D.trips.find(x=>x.id===tid);if(!t)return;t.exp=q.docs.map(d=>Object.assign({id:d.id},d.data()))",
    "unsub.push(ref.collection('exp').onSnapshot({includeMetadataChanges:true},q=>{const t=D.trips.find(x=>x.id===tid);if(!t)return;t.exp=q.docs.map(d=>Object.assign({id:d.id,_p:d.metadata.hasPendingWrites},d.data()))")
# 3) 記帳：先顯示在畫面，再寫雲端（自訂 id，快照會對上同一筆）；不再多寫一次 updatedAt
rep("if(S.cloud)return cloud().then(()=>{const r=tripRef().collection('exp');const data={item:x.item,amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()};return x.id?r.doc(x.id).set(data):r.add(data)}).then(()=>tripRef().set({updatedAt:Date.now()},{merge:true})).catch(fail('emsg'));",
    r"""if(S.cloud){const id=x.id||rid(20),data={item:x.item,amt:x.amt,by:x.by,to:x.to,t:x.t||Date.now()};const loc=Object.assign({id,_p:true},data);
  if(x.id)S.exp=S.exp.map(e=>e.id===id?loc:e);else S.exp.push(loc);draw();
  const slow=setTimeout(()=>msg('emsg','網路比較慢，這筆已經先記在手機上，連上網路後會自動同步給大家。'),8000);
  return cloud().then(()=>tripRef().collection('exp').doc(id).set(data)).then(()=>clearTimeout(slow)).catch(e=>{clearTimeout(slow);fail('emsg')(e)})}""")
rep("if(S.cloud)return cloud().then(()=>tripRef().collection('exp').doc(id).delete()).catch(fail('emsg'));",
    "if(S.cloud){S.exp=S.exp.filter(e=>e.id!==id);draw();return cloud().then(()=>tripRef().collection('exp').doc(id).delete()).catch(fail('emsg'))}")
# 4) 清單顯示「同步中…」
rep("<div class=\"m\">結清紀錄・${tm(x)}</div>", "<div class=\"m\">結清紀錄・${tm(x)}${x._p?'<span class=\"syncing\">同步中…</span>':''}</div>")
rep("x.to.map(j=>esc(mName(S,j))).join('、')}</div>", "x.to.map(j=>esc(mName(S,j))).join('、')}${x._p&&S.cloud?'<span class=\"syncing\">同步中…</span>':''}</div>")
# 5) 有共編帳本就一打開頁面先開始連線
rep("function stopSync(){", "if(D.trips.some(t=>t.cloud)||/^#c=/.test(location.hash))setTimeout(()=>cloud().catch(()=>{}),0);\nfunction stopSync(){")
SP["script"] = sc
