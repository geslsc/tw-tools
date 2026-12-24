# v58：記價格也會看名稱換單位；新增衣服、鞋子、包包、玩具、精品、居家、票券；備份說明；提醒可以拍照
def rep58(k, a, b, n=1):
    assert S56[k].count(a) == n, (S56[k].count(a), a[:80]); S56[k] = S56[k].replace(a, b)
# ---- 單位與種類
rep58("script", "['jian','件','c',1]];", "['jian','件','c',1],['tai','台','c',1],['fu','副','c',1],['pair','雙','c',1],['zhi','隻','c',1],['zhang','張','c',1],['set','組','c',1]];")
rep58("script", "公司貨和平行輸入的保固常常不同。'},\n];", """公司貨和平行輸入的保固常常不同。'},
 {id:'wear',e:'👕',n:'衣服、褲子',u:'jian',ex:['羽絨外套','牛仔褲','T 恤'],tip:'同一件衣服，換季和週年慶的折扣常常差很多。看到價格先記下來，記得寫品牌或款式。'},
 {id:'shoe',e:'👟',n:'鞋子、襪子',u:'pair',ex:['慢跑鞋','帆布鞋','襪子'],tip:'同款鞋不同顏色、尺寸，價格也可能不一樣，記得寫款式。'},
 {id:'bag',e:'👜',n:'包包、行李箱',u:'pc',ex:['後背包','皮夾','行李箱'],tip:'留意是專櫃公司貨、平行輸入還是二手，價格會差很多。'},
 {id:'toy',e:'🧸',n:'玩具、公仔',u:'pc',ex:['公仔','樂高','絨毛娃娃'],tip:'留意是現貨、預購還是二手，盒況也會影響價格。'},
 {id:'lux',e:'💍',n:'精品、手錶、飾品',u:'jian',ex:['手錶','項鍊','太陽眼鏡'],tip:'國外買記得選當地的錢，會自動換成台幣；有退稅的話，填退稅後的價格。'},
 {id:'home',e:'🛋️',n:'家具、寢具、鍋具',u:'pc',ex:['床墊','棉被','平底鍋'],tip:'大件的記得看含不含運費和安裝。'},
 {id:'ticket',e:'🎫',n:'票券、門票',u:'zhang',ex:['樂園門票','餐券','演唱會門票'],tip:'留意使用期限，還有假日能不能用。'},
];
const ONE=new Set(['ben','jian','tai','fu','pair','zhi','zhang']),SGL=new Set(['book','tech','wear','shoe','bag','toy','lux','home','ticket']);
// 看名稱挑最自然的單位；沒對到就用種類的預設
const UNM={tech:[[/遊戲片|記憶卡|光碟/,'piece'],[/傳輸線|充電線|網路線|延長線|hdmi/i,'bar'],[/耳機|airpods/i,'fu'],[/手機|iphone|手錶|watch|手環|滑鼠筆|觸控筆|吹風機|pixel|galaxy s/i,'stick'],[/筆電|電腦|平板|ipad|macbook|switch|ps ?\\d|xbox|主機|相機|電視|螢幕|冷氣|冰箱|洗衣機|除濕機|清淨機|吸塵器|掃地機|電風扇|氣炸鍋|微波爐|烤箱|咖啡機|印表機|投影機|路由器/i,'tai']],
 wear:[[/褲|裙(?!裝)|圍巾|皮帶|領帶|毛巾/,'bar'],[/帽(?!T|t|外套)/,'pc'],[/手套/,'pair']],shoe:[],bag:[],toy:[[/樂高|lego|積木|盲盒|拼圖|桌遊|鋼彈|模型/i,'box'],[/公仔|娃娃|玩偶|手辦|絨毛|figure/i,'zhi']],lux:[[/錶/,'stick'],[/項鍊|手鍊|腳鍊|錶帶/,'bar'],[/眼鏡|墨鏡|耳環|耳針/,'fu'],[/戒|手環|手鐲/,'pc']],
 home:[[/床墊|桌|椅|沙發|地毯|床架/,'zhang'],[/棉被|被子|涼被|毛毯|浴巾/,'bar'],[/床包|餐具|碗盤/,'set'],[/刀|傘/,'stick'],[/枕/,'ball']],ticket:[],daily:[[/牙刷|刮鬍刀|傘|筆/,'stick'],[/電池|燈泡/,'ball'],[/垃圾袋|保鮮膜|膠帶/,'roll'],[/牙膏/,'bar']],skin:[[/口紅|唇膏|護唇|眉筆|眼線|睫毛膏/,'stick'],[/粉餅|眼影|腮紅/,'pc']]};
const uFor=(id,n)=>{const s=SC.find(z=>z.id===id);return (((UNM[id]||[]).find(r=>r[0].test(String(n||'')))||[])[1])||(s?s.u:'')};""")
rep58("script", "book:'ben',tech:'jian'};", "book:'ben',tech:'jian',wear:'jian',shoe:'pair',bag:'pc',toy:'pc',lux:'jian',home:'pc',ticket:'zhang'};")
rep58("script", "['pc','ball','jian','stick','bar'].includes(u)", "['pc','ball','jian','stick','bar','tai','fu','pair','zhi','zhang','set'].includes(u)")
rep58("script", "filled=x=>parseFloat(x.q)>0||(x.u==='ben'||x.u==='jian')&&parseFloat(x.p)>0", "filled=x=>parseFloat(x.q)>0||dq(x)&&parseFloat(x.p)>0")
rep58("script", "const dq=x=>x.u==='ben'||x.u==='jian',qv=", "const qv=")
rep58("script", "const grp=u=>", "function dq(x){return ONE.has(x.u)||grp(x.u)==='c'&&SGL.has(x.n&&guessOf(x.n)||S.sc)}\nconst grp=u=>")
rep58("script", "const GUESS=[['tech',", r"""const GUESS=[['bag',/包包|手提包|後背包|背包|側背|斜背|肩背|托特|皮夾|錢包|零錢包|行李箱|書包|腰包|媽媽包|公事包|化妝包|筆電包|電腦包/],['home',/電腦桌|電腦椅|電競椅|書桌|書架|書櫃|平底鍋|炒鍋|湯鍋|不沾鍋|鑄鐵鍋|壓力鍋/],['tech',/智慧手|watch|garmin|小米手環|pixel|galaxy|gopro|dyson|switch|ps ?[45]|投影機|電動牙刷/i],
 ['shoe',/鞋(?!盒|櫃|架|油)|靴|襪|跑鞋|拖鞋|涼鞋/],['toy',/玩具|公仔|娃娃(?!菜)|玩偶|手辦|模型|樂高|lego|積木|盲盒|扭蛋|轉蛋|拼圖|桌遊|鋼彈|水晶球|吊飾|泡泡瑪特|labubu|吉伊卡哇|絨毛|芭比|figure/i],['diaper',/尿布|尿褲|拉拉褲|褲型|濕紙巾|濕巾/],['ticket',/門票|車票|機票|入場券|票券|電影票|住宿券|餐券|泡湯券|禮券/],
 ['wear',/上衣|衣服|t ?恤|t-?shirt|襯衫|外套|大衣|羽絨|毛衣|洋裝|裙(?!帶)|褲|內衣|睡衣|帽|圍巾|泳衣|西裝|背心|發熱衣|涼感衣|童裝|制服|手套(?!箱)|皮帶/i],['lux',/手錶|腕錶|錶帶|項鍊|手鍊|手環|手鐲|戒指|耳環|耳針|飾品|墨鏡|眼鏡(?!布|盒)|精品/],
 ['home',/沙發|床墊|床架|床包|棉被|涼被|枕頭|枕套|餐桌|茶几|椅|衣櫃|地毯|窗簾|毛毯|檯燈|保溫瓶|保溫杯|馬克杯|餐具|收納/],['skin',/香水|口紅|眼影|眉筆|睫毛膏|腮紅|氣墊/],['tech',""")
rep58("script", "|辣椒/]];", r"|辣椒/],['lux',/\blv\b|gucci|chanel|香奈兒|herm[eè]s|愛馬仕|prada|\bdior\b|迪奧|coach|burberry|celine|balenciaga|巴黎世家|louis/i]];")
rep58("script", "const s=SC.find(x=>x.id===id),nm=SN[id]||s.n;\n if(S.items.some(filled)", "const s0=SC.find(x=>x.id===id),s={...s0,u:uFor(id,S.items[i].n)},nm=SN[id]||s.n;\n if(S.items.some(filled)")
rep58("script", "&&!dq({u:s.u})){", "&&(!dq({u:s.u})||SGL.has(id)&&SGL.has(S.sc))){")
rep58("script", "S.sc=id;setG(grp(s.u));drawScenes();syncU();g.textContent=`看名稱", "S.sc=id;setG(grp(s.u),s.u);S.items.forEach(x=>{if(!filled(x))x.u=s.u});drawScenes();syncU();g.textContent=`看名稱")
# ---- 店家
rep58("script", "['國外',['日本 松本清'", "['服飾、玩具、居家',['Uniqlo','GU','NET','ABC-MART','Outlet','玩具反斗城','IKEA','宜得利','特力屋']],['票券',['KKday','Klook']],['國外',['日本 松本清'")
rep58("script", "'全國電子','好市多'],'':[", "'全國電子','好市多'],wear:['Uniqlo','GU','NET','百貨公司','蝦皮','momo','Outlet'],shoe:['ABC-MART','百貨公司','Outlet','蝦皮','momo','品牌官網'],bag:['百貨公司','Outlet','蝦皮','momo','品牌官網','免稅店'],toy:['蝦皮','玩具反斗城','momo','露天','PChome','全家','7-11'],lux:['百貨公司','免稅店','Outlet','品牌官網','蝦皮'],home:['IKEA','宜得利','特力屋','好市多','momo','蝦皮'],ticket:['KKday','Klook','蝦皮','品牌官網'],'':[")
rep58("script", "t2=sc==='book'||sc==='tech',mine", "t2=!!(sc&&SGT[sc]),mine")
rep58("script", "[/poya/,'寶雅']", "[/poya/,'寶雅'],[/uniqlo/,'Uniqlo'],[/ikea/,'IKEA'],[/nitori/,'宜得利'],[/kkday/,'KKday'],[/klook/,'Klook'],[/toysrus/,'玩具反斗城']")
rep58("script", "'原價屋','Apple']),netOf", "'原價屋','Apple','KKday','Klook']),netOf")
# ---- 價格顯示：一件一件賣的不用寫「每 1 件」和小數
rep58("script", "pr:r=>fmt(upR(r)*per,2)}}", "sg:gR(rs[0])==='c:one'||gR(rs[0])==='c:ben',pr:r=>{const v=upR(r)*per;return fmt(v,v>=100&&Math.abs(v-Math.round(v))<.005&&(gR(r)==='c:one'||gR(r)==='c:ben')?0:2)}}}")
rep58("script", "最低 ${P.pl} ${P.pr(P.low)} 元</span>", "最低 ${P.sg?'':P.pl+' '}${P.pr(P.low)} 元</span>")
# ---- 記一筆：看名稱換單位
rep58("script", """placeholder="例如 來一客 牛肉口味" autocomplete="off">
<label for="rp">""", """placeholder="例如 PS5、外套、洗衣精" autocomplete="off"><p class="rgs" id="rgs" role="status"></p>
<label for="rp">""")
rep58("script", '<label for="rq">一入多少？有幾入？</label><div class="qp">', '<label for="rq" id="rql">一入多少？有幾入？</label><div class="qp" id="rqp">')
s = S56["script"]; a = s.index(" if(d.r==='n'&&x.nu&&!x.q&&!x.pid){"); b = s.index("\n", a)
S56["script"] = s[:a] + " if(d.r==='u'){x.uu=1;$('rgs').textContent='';recLab()}if(d.r==='q')x.qa=0;if(d.r==='n')autoU();" + s[b:]
rep58("script", "function recPv(){", r"""// 打名稱就換單位；自己改過單位或填過數量，就不再動
function recLab(){const x=QX;if(!x||!$('rql'))return;const sg=SGL.has(guessOf(x.n)||x.sc)&&grp(x.u)==='c'&&pkOf(x)===1;$('rql').textContent=sg?`買幾${UM[x.u][1]}？`:'一入多少？有幾入？';$('rqp').classList.toggle('sg1',sg)}
function autoU(){const x=QX;if(!x||!$('rgs'))return;if(x.pn!==undefined&&nkey(x.n)!==nkey(x.pn)){delete x.pn;x.pid='';x.sc='';x.qa=1;x.uu=0}
 const id=guessOf(x.n),l=prodOf(pidFind(x.n,'m')||pidFind(x.n,'v')||pidFind(x.n,'c')||'-'),g=$('rgs'),s=SC.find(z=>z.id===id);
 if((x.nu||x.dr)&&!x.uu&&!x.pid){const u=l?l.rs[0].u:id?uFor(id,x.n):'',had=!!String(x.q||'').trim()&&!x.qa;let ch=0;
  if(u&&(!had||grp(u)===grp(x.u))){ch=1;x.u=u;$('pbb').querySelector('[data-r=u]').value=u}
  if(!had){if(ch&&SGL.has(id)&&grp(x.u)==='c'){x.q='1';x.qa=1}else if(x.qa){x.q='';x.qa=0}if(document.activeElement!==$('rq'))$('rq').value=x.q||''}
  g.textContent=ch?(l?`之前記過，單位一樣用「${UM[x.u][1]}」。`:`看起來是「${SN[id]||s.n}」，單位先幫你選「${UM[x.u][1]}」，不對可以改。`):''}
 if(x._sc!==id){x._sc=id;const e=$('pbb').querySelector('.sto');if(e&&!e.contains(document.activeElement))e.outerHTML=storeHTML(x,'q')}const dk=String(dq(x))+x.u;if(x._dk!==dk&&x.k==='none'&&!x.dm){x._dk=dk;$('rdl').innerHTML=dealHTML(x,'q')}recLab()}
function recPv(){""")
rep58("script", "if(st)st.outerHTML=storeHTML(x,'q');recPv()}", "if(st)st.outerHTML=storeHTML(x,'q');autoU();recPv()}")
rep58("script", ",o||{});drawRec();", ",o||{});if(QX.pid&&QX.nu)QX.pn=QX.n;drawRec();if(QX.n)autoU();else recLab();recPv();")
rep58("script", "R.op.length&&(R.one", "R.op.length&&!x.qa&&(R.one")
# ---- 紀錄上限
rep58("script", "if(H.length>500)H.splice(500).forEach(r=>r.ph&&phDel(r.id));", "if(H.length>2000)H.splice(2000).forEach(r=>r.ph&&phDel(r.id));")
rep58("script", "return l.slice(0,500).filter(", "return l.slice(0,2000).filter(")
# ---- 備份說明
rep58("body", '<h3>💾 把紀錄留好</h3><p class="sub" style="margin:0">紀錄只存在這支手機裡，不會傳到我們這邊。放久了可能會不見，記得傳一份給自己。</p>', '<h3>💾 先存一份，以後都叫得回來</h3><p class="sub" style="margin:0">你記的價格只放在這支手機裡，我們這邊沒有。<b>太久沒打開、清除瀏覽紀錄或換手機，都可能會不見。</b></p><p class="sub" style="margin:8px 0 0">傳一份到自己的 LINE，之後點開那則訊息，價格就會全部回來，可以接著比。</p>')
rep58("script", "`還沒備份過，現在有 ${H.filter(r=>!r.gp).length} 筆。`", "`⚠️ 這 ${H.filter(r=>!r.gp).length} 筆還沒備份，不見就找不回來了。`")
rep58("script", "，之後又記了 ${n} 筆`", "，後來記的 ${n} 筆還沒存`")
rep58("script", "筆，還沒備份</b>按一下傳到自己的 LINE，換手機也找得回來。<br>", "筆，存一份比較安心</b>價格只放在這支手機，太久沒打開可能會不見。傳到自己的 LINE，以後點開就全部回來。<br>")
rep58("script", "return n>=20&&n>=", "return n>=(BK.t||BK.c?20:5)&&n>=")
rep58("script", "${Math.max(newN(),f?20:0)}", "${Math.max(newN(),f?5:0)}")
# ---- 提醒可以拍照
rep58("body", 'placeholder="打名稱，例如 PS5" aria-label="搜尋記過的價格">', 'placeholder="打名稱，例如 PS5" aria-label="搜尋記過的價格"><button type="button" id="hqc" aria-label="拍標價或選截圖">📷</button>')
rep58("script", "打名稱，看看是不是真的便宜。</p>'", "打名稱，或按 📷 拍標價、選截圖。</p>'")
rep58("body", '<div class="snap" id="snap" hidden>', '<div class="snap" id="snap" hidden><div class="snt" id="snt" hidden><span>不用打字！<b>拍標價或選截圖</b>，幫你填好</span><button type="button" id="sntx" aria-label="關掉">✕</button></div>')
rep58("script", "</div><div id=\"rrd\"></div>", "</div>${x.nu&&!x.ph&&!x.img?`<div class=\"rcam\"><b>不想打字？</b>用照片幫你填名稱和價格<div>${document.body.classList.contains('snapon')?'<button type=\"button\" data-ph=\"c\">📷 拍標價</button>':''}<button type=\"button\" data-ph=\"p\">🖼️ 選截圖</button></div></div>`:''}<div id=\"rrd\"></div>")
rep58("script", "$('qcam').onclick=$('snpic').onclick=", """$('pbb').addEventListener('click',e=>{const b=e.target.closest('[data-ph]');if(b){const f=$(b.dataset.ph==='c'?'qfc':'qf');f.value='';f.click()}});
const sntOff=()=>{$('snt').hidden=true;if(!BK.s){BK.s=1;bks()}};$('sntx').onclick=sntOff;setTimeout(()=>{$('snt').hidden=!!BK.s},0);
$('hqc').onclick=$('qcam').onclick=$('snpic').onclick=""")
rep58("script", " const id=nid(),r={id,n:'',p:0,q:0,pk:1,u:scene()?scene().u:'g',k:'none',v:'',c:defCur(),f:false,st:'',", " sntOff();const k0=QX&&QX.nu?QX:null,id=nid(),r={id,n:k0?k0.n.trim():'',p:k0?+k0.p||0:0,q:k0&&!k0.qa?+k0.q||0:0,pk:1,u:k0?k0.u:scene()?scene().u:'g',k:'none',v:'',c:k0?k0.c:defCur(),f:false,st:k0?k0.st:'',")
rep58("script", "openRec({...r,rd:1});", "openRec({...r,rd:1},k0?{pid:k0.pid||'',kd:k0.kd||'',day:k0.day||'',ev:k0.ev||'',bt:k0.bt||0,uu:k0.uu||0}:{});")
rep58("article", "看到價格先記下來", "看到價格先記下來") if S56["article"].count("看到價格先記下來") == 1 else None
CSS += """.fnd #hlist~*{display:none!important}.rgs{margin:6px 0 0;font-size:14.5px;color:var(--accent)}.rgs:empty{display:none}.qp.sg1 i,.qp.sg1 [data-r=pk]{display:none}
.rcam{background:#fff7e6;border-radius:14px;padding:12px 14px;margin:0 0 14px;font-size:15px}.rcam>b{font-size:16px;margin-right:6px}.rcam div{display:flex;gap:8px;margin-top:10px}.rcam button{flex:1;min-height:48px;background:#d9660a;color:#fff;font-size:16px;padding:6px}.rcam button+button,.rcam button:only-child{background:#fff;color:#a34a05;border:1.5px solid #e6b483}
#hqw{position:relative}#hqw #hq{padding-right:64px}#hqc{position:absolute;right:6px;top:50%;transform:translateY(-50%);width:50px;min-height:40px;height:calc(100% - 12px);padding:0;font-size:21px;background:#fff1df;border-radius:10px}#hq::-webkit-search-cancel-button{display:none}
.snap{flex-wrap:wrap}.snt[hidden]{display:none}.snt{position:absolute;left:14px;right:14px;bottom:calc(100% + 8px);display:flex;align-items:center;gap:8px;background:#22332c;color:#fff;border-radius:14px;padding:6px 6px 6px 14px;font-size:15px;box-shadow:0 6px 18px rgba(0,0,0,.22);animation:sntb 1.1s ease 2}.snt span{flex:1}.snt b{color:#ffd76a}.snt::after{content:'';position:absolute;left:23%;top:100%;border:9px solid transparent;border-top-color:#22332c}.snt button{flex:none!important;width:44px;min-height:44px!important;background:none!important;color:#fff!important;font-size:16px!important}@keyframes sntb{0%,100%{transform:none}50%{transform:translateY(-6px)}}@media(prefers-reduced-motion:reduce){.snt{animation:none}}
"""
rep58("script", "gT=setTimeout(()=>autoSc(i),300)", "gT=setTimeout(()=>{if(!S.items[i])return;autoSc(i);calc()},300)")
rep58("script", "S.items.q=blank(QX?QX.u:'g');", "S.items.q=OC.qx=blank(QX?QX.u:'g');")
rep58("script", "const t=setInterval(()=>{if(RR.k!==k", "const t=setInterval(()=>{if(!S.items.q)S.items.q=OC.qx;if(RR.k!==k")
