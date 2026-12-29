# v71：想買清單跟著「我的同步」和備份走
def rep71(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep71("gp:r.gp===1||r.gp===2?r.gp:0,t:+r.t}))}", "gp:r.gp===1||r.gp===2?r.gp:0,t:+r.t,...(/^w[\\w]{1,24}$/.test(r.li)&&/^i[\\w]{1,24}$/.test(r.wi)?{li:r.li,wi:r.wi,...(r.w?{w:s(r.w,10)}:{})}:{})}))}")
rep71("'dr','gp','twd','base','cnt'],BD=", "'dr','gp','twd','base','cnt','li','wi'],BD=")
rep71("const u=new TextEncoder().encode(rows.join('\\n'));let c='3'", "const wl=SY.cList(WL)||[],u=new TextEncoder().encode(rows.join('\\n')+(wl.length?'\\n\\u0001'+JSON.stringify(wl):''));let c='3'")
rep71("function readB(s){let t=0;", "function readB(s0){const z=s0.split('\\n\\u0001'),s=z[0];let wl=[];if(z[1])try{wl=SY.cList(JSON.parse(z[1]))||[]}catch(_){}return Object.assign(s?readR(s):[],{wl})}\nfunction readR(s){let t=0;")
rep71("async function sendMe(){if(!H.some(r=>r.n||r.p))", "const wCnt=w=>(w||[]).reduce((n,l)=>n+l.it.length,0);\n// 放回清單：同名的清單合在一起，已經有的東西不重複\nfunction impW(w,dry){let n=0;(w||[]).forEach(l=>{if(l.sid){if(WL.some(x=>x.sid===l.sid))return;n++;if(!dry)WL.push({...l,id:WL.some(x=>x.id===l.id)?'w'+nid():l.id,m:[l.me],it:[],sn:Date.now()});return}let o=WL.find(x=>x.id===l.id)||WL.find(x=>nkey(x.n)===nkey(l.n));const has=new Set(o?o.it.map(i=>nkey(i.n)):[]),add=l.it.filter(i=>!has.has(nkey(i.n))&&has.add(nkey(i.n)));n+=add.length;if(dry||!add.length)return;if(!o){o={id:l.id,n:l.n,it:[]};WL.push(o)}const ids=new Set(o.it.map(i=>i.id));o.it.push(...add.map(i=>ids.has(i.id)?{...i,id:'i'+nid()}:i))});if(!dry&&n){wsv();drawHist();wAll()}return n}\nasync function sendMe(){if(!H.some(r=>r.n||r.p)&&!wCnt(WL))")
rep71("JSON.stringify({tool:'twtools-price',v:1,H,lrn:S.lrn||{}})", "JSON.stringify({tool:'twtools-price',v:1,H,WL:SY.cList(WL),lrn:S.lrn||{}})", 2)
rep71("const n=impH(j.H);$('bkmsg').textContent=impT(n,j.H.length)", "const wn=impW(SY.cList(j.WL||[])),n=impH(j.H)+wn;$('bkmsg').textContent=impT(n,j.H.length+wn)")
rep71("$('bkout').onclick=()=>{if(!H.length)", "$('bkout').onclick=()=>{if(!H.length&&!wCnt(WL))")
rep71("nm=[...new Set(add.filter(r=>!r.gp).map(r=>r.n).filter(Boolean))];if(!add.length)", "nm=[...new Set(add.filter(r=>!r.gp).map(r=>r.n).filter(Boolean))],wn=impW(l.wl,1);if(!add.length&&!wn)")
rep71("個群組`:''}嗎？`:'要放進比價群組嗎？',`<p>", "個群組`:''}嗎？`:gn?'要放進比價群組嗎？':`要放進 ${wn} 樣想買的東西嗎？`,`${wn&&(vn||gn)?`<p>🛒 還有想買清單 ${wn} 樣</p>`:''}<p>")
rep71("`<p>${l.length?'這些紀錄你都有了", "`<p>${l.length||wCnt(l.wl)?'這些紀錄你都有了")
rep71("n=impH(l);window._in=null;", "wn=impW(l.wl),n=impH(l)+wn;window._in=null;")
rep71("$('bkmsg').textContent=impT(n,l.length);tbGo('p');", "$('bkmsg').textContent=impT(n,l.length+wn);tbGo(l.length?'p':'w');")
rep71("個群組`:''}嗎？`", "個群組`:''}嗎？`") if 0 else None
rep71("…共 ${gs.length} 個`:''}\\n`:''}\\n👇", "…共 ${gs.length} 個`:''}\\n`:''}${wCnt(WL)?`\\n🛒 想買清單：${wCnt(WL)} 樣\\n`:''}\\n👇")
rep71("SY.init({clean,", "SY.init({clean,\n applyL(M,k){const mm=new Map(M.map(l=>[l.id,l])),out=[],mk=(l,o)=>l.sid?{m:[l.me],it:[],sn:Date.now(),...(o||{}),id:l.id,sid:l.sid,me:l.me,own:l.own,n:l.n}:{...(o||{}),...l};WL.forEach(l=>{if(mm.has(l.id)){out.push(mk(mm.get(l.id),l));mm.delete(l.id)}else if(!!l.sid!==(k==='shl'))out.push(l)});mm.forEach(l=>out.push(mk(l)));WL=out;wAll();if(!WL.length)WL=[{id:'w0',n:'想買的東西',it:[]}];wsv();drawHist();if(!$('pbo').hidden&&!QX&&wCur&&wCur.length<3&&!$('pbb').querySelector('input:focus')){const l=wL(wCur[0]);if(!l)pbClose();else if(wCur[1])openWi(wCur[0],wCur[1]);else openWl(l.id,1)}},")

def art71(a, b):
    assert S56["article"].count(a) == 1, (S56["article"].count(a), a); S56["article"] = S56["article"].replace(a, b)
art71("在「記價格」打商品名稱，點進去填今天賣多少", "在「記價格」點「記過的商品」，找到後點進去填今天賣多少")
art71("洗衣精」用毫升，不對可以自己改。</li>", "洗衣精」用毫升。認不出來的，點一下種類（飲料、衛生紙、書…），單位和店家就會換好。</li>")
art71("<h2>記價格的小技巧</h2>", """<h2>想買清單：想到先記，在店裡就知道便不便宜</h2>
<ul><li><b>先列出來</b>：打「衛生紙」加進清單，以前記過的衛生紙會直接排好，告訴你哪一個最便宜、多少錢。</li>
<li><b>看到就拍</b>：記好價格，會先告訴你是不是目前最便宜，再問你要不要放進清單，不放也沒關係。</li>
<li><b>設定多少元以下就買</b>：記到更低的價格，會跟你說「可以買了」。</li>
<li><b>買了就按「我買了」</b>：順便選買了哪一個，下次要買就知道上次買什麼、多少錢。</li>
<li>可以開好幾張清單，例如「家裡常買的」「日本要買的」。開了同步或傳備份，清單也會一起帶著走。</li></ul>
<h2>記價格的小技巧</h2>""")
art71("<b>下次打名稱就跳出來</b>：", "<b>打名稱就會找以前記過的</b>：記價格、加進想買清單、比價格都一樣，類似的也會列出來。例如")
art71("例如打「來一客」", "例如打「來一客」")
art71("<li><b>特價會過期</b>", "<li><b>買 1 送 1 怎麼算</b>：按了優惠，會寫清楚付幾份的錢、拿到幾份，單價是用拿到的全部去算。要買 2 份以上才有的價錢，也會提醒你。</li><li><b>還沒填完也能先存</b>：會告訴你還差什麼，之後在「還沒填完」補上就好。</li>\n<li><b>特價會過期</b>")
art71("在「記價格」按「建立比價群組」", "在「記價格」點「比價群組」，再按「＋ 建立比價群組」")
art71("在「記價格」裡可以挑幾樣商品分享。", "點「記過的商品」，最下面的「分享給朋友」可以挑幾樣商品。")
art71("到「記價格」最下面，點「在手機桌面放圖示」", "到「記價格」最下面，點開「備份和同步」，按「在手機桌面放圖示」")
art71("價格和比價群組都會回來", "價格、比價群組和想買清單都會回來")
art71("到「記價格」往下滑，按「開始同步」", "到「記價格」最下面點開「備份和同步」，按「開始同步」")
