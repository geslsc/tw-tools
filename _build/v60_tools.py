# v60：備份連結縮短、備份訊息寫出裡面有什麼；比價群組補上衣服包包玩具等，並分門別類
rep60 = rep58
# ---- 群組種類
rep60("script", "const KD=[['🧺','洗衣精',", r"""const KD=[['👕','上衣',/上衣|t ?恤|t-?shirt|襯衫|毛衣|帽t|背心|衛衣|發熱衣|涼感衣|內衣|睡衣/],['🧥','外套',/外套|大衣|羽絨|夾克|風衣/],['👖','褲子、裙子',/(牛仔|長|短|西裝|運動|內|棉|休閒|寬|工作|瑜珈)褲|褲子|裙子|(長|短|百褶)裙|洋裝/],['🧢','帽子、配件',/帽|圍巾|手套(?!箱)|皮帶/],['👟','鞋子',/(?<!洗)鞋(?!櫃|架|油|盒|刷|劑)|靴(?!型)/],['🧦','襪子',/襪/],
 ['👛','皮夾、錢包',/皮夾|錢包|零錢包|卡夾/],['🧳','行李箱',/行李箱|登機箱/],['👜','包包、背包',/包包|手提包|背包|側背|斜背|肩背|托特|書包|腰包|公事包|化妝包|筆電包|媽媽包/],
 ['🧱','樂高、積木',/樂高|lego|積木/],['🎁','盲盒、扭蛋',/盲盒|扭蛋|轉蛋/],['🧸','公仔、娃娃',/公仔|娃娃(?!菜)|玩偶|手辦|絨毛|水晶球|labubu|figure/],['🎮','遊戲機、遊戲',/ps ?[45]|switch|xbox|遊戲/],['🎲','玩具、桌遊',/玩具|桌遊|拼圖|模型|鋼彈/],
 ['⌚','手錶',/手錶|腕錶|手環|watch/],['🕶️','眼鏡',/眼鏡(?!布|盒)|墨鏡/],['💍','飾品',/項鍊|手鍊|戒指|耳環|耳針|手鐲|飾品/],['💎','精品',/精品|gucci|chanel|香奈兒|herm[eè]s|愛馬仕|prada|迪奧|burberry|celine|巴黎世家/],
 ['🎫','門票、票券',/門票|車票|機票|入場券|票券|電影票|住宿券|餐券|禮券/],['📚','書、漫畫',/書(?!桌|架|櫃|包)|漫畫|小說|繪本|雜誌/],
 ['🛏️','寢具',/棉被|涼被|枕頭|枕套|床包|毛毯/],['🛋️','家具',/沙發|床墊|床架|餐桌|書桌|電腦桌|茶几|椅|書架|書櫃|衣櫃|地毯/],['🍳','鍋具、餐具',/平底鍋|炒鍋|湯鍋|不沾鍋|鑄鐵鍋|壓力鍋|餐具/],['🥤','保溫瓶、杯子',/保溫瓶|保溫杯|馬克杯|隨行杯|水壺/],
 ['💻','電腦、螢幕',/筆電|電腦|macbook|螢幕(?!保護)/],['📺','家電',/電視|冷氣|冰箱|洗衣機|除濕機|清淨機|電風扇|氣炸鍋|微波爐|烤箱|電鍋|咖啡機/],['📷','相機',/相機|gopro/],
 ['💄','口紅、彩妝',/口紅|唇膏|唇釉|眼影|眉筆|睫毛膏|腮紅|粉餅|氣墊/],['🌸','香水',/香水/],['🧺','洗衣精',""")
rep60("script", "const kdG=n=>{", """const KG=[['🍜','零食、飲料',['泡麵','餅乾','洋芋片','巧克力','糖果','堅果','布丁、果凍','茶飲','咖啡飲料','果汁','汽水','運動飲料','礦泉水','啤酒','鮮奶','豆漿','優格、優酪乳','茶包、茶葉','咖啡豆、濾掛']],
 ['🥩','生鮮、米麵',['水果','蔬菜','雞蛋','豬肉','牛肉','雞肉','魚、海鮮','米','麵條','吐司、麵包','食用油','醬油']],
 ['🧻','清潔、日用品',['衛生紙','廚房紙巾','濕紙巾','洗衣精','洗碗精','垃圾袋','電池','牙膏','牙刷','洗髮、潤髮','沐浴乳','洗手乳']],
 ['💄','保養、彩妝、保健',['洗面乳','乳液、乳霜','精華液','面膜','防曬','口紅、彩妝','香水','維他命','魚油','益生菌','葉黃素']],
 ['👶','寶寶、寵物',['尿布','貓食','貓砂','狗食']],
 ['👜','衣服、鞋子、包包',['上衣','外套','褲子、裙子','帽子、配件','鞋子','襪子','包包、背包','皮夾、錢包','行李箱']],
 ['🧸','玩具、書、票券',['公仔、娃娃','樂高、積木','盲盒、扭蛋','遊戲機、遊戲','玩具、桌遊','書、漫畫','門票、票券']],
 ['💍','精品、飾品',['精品','手錶','飾品','眼鏡']],
 ['📱','3C、家電',['手機、平板','電腦、螢幕','耳機','相機','行動電源','充電器、充電線','記憶卡、硬碟','滑鼠、鍵盤','家電','吹風機','吸塵器']],
 ['🛋️','居家',['寢具','家具','鍋具、餐具','保溫瓶、杯子']]];
// 一類一類收起來，點開才看得到；已經有的不再列
const kgHTML=(b,skip)=>KG.map(([e,n,l])=>{const a=l.filter(k=>!skip(k));return a.length?`<details class="kmore kgx" name="kg"><summary>${e} ${n}<small>${esc(a.slice(0,3).join('、').replace(/、[^、]*$/,m=>a.length>3||a.length<3?m:m))}…</small></summary><div class="dlc">${a.map(b).join('')}</div></details>`:''}).join('');
const kdG=n=>{""")
rep60("script", "<small>${esc(a.slice(0,3).join('、').replace(/、[^、]*$/,m=>a.length>3||a.length<3?m:m))}…</small>", "<small>${esc(a.slice(0,3).map(k=>k.split('、')[0]).join('、'))}${a.length>3?'…':''}</small>")
rep60("script", "com=['泡麵','鮮奶','茶飲','衛生紙','餅乾','洗衣精','尿布','水果','雞蛋','咖啡豆、濾掛'].filter(k=>!has.has(k)&&!mine.includes(k)),rest=[...new Set(KD.map(d=>d[1]))].filter(k=>!has.has(k)&&!mine.includes(k)&&!com.includes(k)),b=k=>", "com=['泡麵','鮮奶','衛生紙','洗衣精','外套','公仔、娃娃'].filter(k=>!has.has(k)&&!mine.includes(k)),b=k=>")
rep60("script", """<div class="kg">或直接點一個</div><div class="dlc">${com.map(b).join('')}</div><details class="kmore"><summary>更多種類</summary><div class="dlc" style="margin-top:9px">${rest.map(b).join('')}</div></details>`""", """${com.length?`<div class="kg">或直接點一個</div><div class="dlc">${com.map(b).join('')}</div>`:''}<div class="kg">照種類找</div>${kgHTML(b,k=>has.has(k)||mine.includes(k))}`""")
rep60("script", ",all=[...new Set(KD.map(d=>d[1]))].filter(k=>!mine.includes(k)),b=k=>", ",b=k=>")
rep60("script", """<div class="kg">其他種類</div><div class="dlc">${all.map(b).join('')}<button type="button" class="mo" data-kdp="-">不放群組</button></div>""", """<div class="kg">照種類找</div>${kgHTML(b,k=>mine.includes(k))}<div class="dlc" style="margin-top:12px"><button type="button" class="mo" data-kdp="-">不放群組</button></div>""")
rep60("script", "const kdU=k=>{const c=guessOf(k),s=SC.find(z=>z.id===c);return s?s.u:'g'};", "const kdU=k=>{const e={'食用油':'ml','醬油':'ml','遊戲機、遊戲':'jian','家電':'tai','寢具':'jian','家具':'jian'}[k];if(e)return e;const c=guessOf(k);return c&&uFor(c,k)||'g'};")
rep60("script", "openRec(null,{kd:k,u:f?f.u:kdU(k),sc:f&&f.sc||''});", "openRec(null,{kd:k,u:f?f.u:kdU(k),sc:f&&f.sc||guessOf(k)||''});")
rep60("script", "else if(d.kc){const p=PK||await pack();", "else if(d.kc){const p=PK||await packB();")
rep60("script", "else if(d.kex){const p=PK||await pack();", "else if(d.kex){const p=PK||await packB();")
rep60("script", "if(!/[#&][bsc]=[01]/.test(location.hash))return;", "if(!/[#&][bsc]=[0-3]/.test(location.hash))return;")
rep60("script", "/[#&][bsc]=[01]/.test(e.target.value)", "/[#&][bsc]=[0-3]/.test(e.target.value)")
rep60("article", "點一個種類或自己取名，例如「冷凍水餃」。", "照種類點開來選（例如「衣服、鞋子、包包」「玩具、書、票券」），或自己取名，例如「冷凍水餃」。")
rep60("article", "之後點那則訊息，價格就會全部回來。", "訊息會寫存了哪些商品、最低多少錢；之後點裡面的連結，價格和比價群組都會回來，照片不會。")
# ---- 備份：只放還原需要的，能重算的不放
rep60("script", "let PK=null,pkT=0;const pkPrep=", r"""// 短版備份：一筆一行，空的不寫；換算結果能重算的不放。編號用時間對回來，重複放也不會變兩筆
const BURL='https://geslsc.github.io/tw-tools/b?openExternalBrowser=1#b=',BF=['n','p','q','pk','u','k','v','c','f','st','sp','sh','url','until','sc','kd','ev','bt','fr','dr','gp','twd','base','cnt'],BD={pk:1,k:'none',c:'TWD',q:1,u:'g'};
const reC=r=>{const o=one({...blank(r.u),n:r.n||'',p:String(r.p||''),q:String(r.q||''),pk:pkOf(r)>1?String(pkOf(r)):'',k:r.k||'none',v:r.v||'',c:r.c||'TWD',f:!!r.f,sh:r.sh||'',st:r.st||'',sp:r.sp||'',url:r.url||''},0);return o&&!o.err?o:null},ne=(a,b)=>Math.abs((+a||0)-(+b||0))<=Math.max(.01,Math.abs(+b||0)*1e-6);
async function packB(){const l=H.filter(r=>r.n||r.p).sort((a,b)=>a.t-b.t),g={};let t0=0,gi=0;const rows=l.map(r=>{const t=Math.round(r.t/1000),d=(t-t0).toString(36);t0=t;const pd=r.pid||r.id,p0=g[pd]===undefined&&!r.gp,gx=r.gp?'':p0?(g[pd]=gi++,''):g[pd].toString(36),o=r.c==='TWD'||!r.c?reC(r):null,same=o&&ne(o.cost,r.twd)&&ne(o.base,r.base)&&ne(o.cnt,r.cnt||1);
  const a=[d,gx].concat(BF.map(k=>{let v=r[k];if(r.gp&&!['n','gp'].includes(k))return '';if(typeof v==='boolean')v=v?1:'';if(['twd','base','cnt'].includes(k)){if(same||r.dr)return '';v=+(+v||0).toFixed(3)}if(v===undefined||v===null||v===0&&k!=='q'||v===BD[k])return '';return String(v).replace(/[\t\n\r]/g,' ')}));while(a.length&&a[a.length-1]==='')a.pop();return a.join('\t')});
 const u=new TextEncoder().encode(rows.join('\n'));let c='3'+b64(u);try{if(window.CompressionStream){const z=new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new CompressionStream('deflate-raw'))).arrayBuffer());if(z.length<u.length)c='2'+b64(z)}}catch(_){}return {n:l.filter(r=>!r.gp).length,url:BURL+c}}
function readB(s){let t=0;const rows=s.split('\n').map(x=>x.split('\t')),own=new Map();H.forEach(h=>{const k=Math.round(h.t/1000);own.set(k,(own.get(k)||[]).concat(h))});const ps=[],gp={};
 const l=rows.map((a,i)=>{t+=parseInt(a[0],36)||0;const r={t:t*1000};BF.forEach((k,j)=>{r[k]=a[j+2]||''});r.gp=+r.gp||0;['f','bt','fr','dr'].forEach(k=>r[k]=r[k]==='1'?1:0);r.c=r.c||'TWD';r.k=r.k||'none';r.pk=+r.pk||1;r.p=+r.p||0;if(!r.u)r.u=r.gp?'pc':'g';r.q=r.gp||r.q==='0'?0:+r.q||1;
  if(!r.gp&&!r.base){const o=reC(r);r.twd=o?o.cost:0;r.base=o?o.base:0;r.cnt=o?o.cnt:1}else{r.twd=+r.twd||0;r.base=+r.base||0;r.cnt=+r.cnt||1}
  let h=7;for(const c of r.n+r.p+r.gp)h=(h*31+c.codePointAt(0))%2176782336;r.id='b'+t.toString(36)+h.toString(36).padStart(4,'0');const o=(own.get(t)||[]).find(x=>!!x.gp===!!r.gp&&(x.n===r.n||!r.gp&&+x.p===r.p));if(o)r.id=o.id;else if(r.gp&&H.some(x=>x.gp&&x.n===r.n))r.id='-';
  r._g=r.gp?-1:a[1]?parseInt(a[1],36):ps.push(1)-1;if(r._g>=0&&o)gp[r._g]=o.pid;return r}).filter(r=>r.id!=='-');
 l.forEach(r=>{if(r._g>=0)r.pid=gp[r._g]=gp[r._g]||r.id;else r.pid=r.id;delete r._g});return l}
let PK=null,pkT=0;const pkPrep=""")
rep60("script", "match(/[#&][bsc]=([01])([A-Za-z0-9_-]{4,})/)", "match(/[#&][bsc]=([0-3])([A-Za-z0-9_-]{4,})/)")
rep60("script", "let u=unb(m[2]);if(m[1]==='1'){", "let u=unb(m[2]);if(m[1]==='1'||m[1]==='2'){")
rep60("script", " const l=JSON.parse(new TextDecoder().decode(u));if(!Array.isArray(l))return null;", " if(m[1]>'1')return readB(new TextDecoder().decode(u));const l=JSON.parse(new TextDecoder().decode(u));if(!Array.isArray(l))return null;")
rep60("script", "pack().then(p=>PK=p)", "packB().then(p=>PK=p)")
rep60("script", "const p=PK||await pack();if(p.url.length>7000)", "const p=PK||await packB();if(p.url.length>7000)")
rep60("script", "return `我的比價紀錄（${d.getMonth()+1}/${d.getDate()}，${p.n} 筆）\\n要找回來時，點下面的連結：\\n${p.url}`};", r"""const ps=prods(),gs=kdList().filter(R=>R.me||R.it.length>1).map(R=>R.k),dr=H.filter(r=>r.dr&&(r.n||r.p)).length,M=8,cut=(s,n)=>[...s].length>n?[...s].slice(0,n).join('')+'…':s;
 return `📒 我的比價備份（${d.getFullYear()}/${d.getMonth()+1}/${d.getDate()}）\n${ps.length} 種商品、${p.n-dr} 筆價格${dr?`、${dr} 筆還沒填完`:''}\n${ps.length?'\n':''}${ps.slice(0,M).map(P=>{const r=P.low;return `・${cut(P.n||'沒寫名稱',14)}\n　${P.rs.length>1?`記過 ${P.rs.length} 次，最低 `:''}${unT(prT(r))}${one1(r)?'':'／'+unT(gdT(r))}${stT(r)?'，'+stT(r):''}\n`}).join('')}${ps.length>M?`…還有 ${ps.length-M} 種\n`:''}${gs.length?`\n🏆 比價群組：${gs.slice(0,6).join('、')}${gs.length>6?`…共 ${gs.length} 個`:''}\n`:''}\n👇 點這裡，價格和群組都會回來（照片不會）\n${p.url}`};""")
rep60("script", "const add=impList(l),nm=[...new Set(add.map(r=>r.n).filter(Boolean))];", "const add=impList(l),gn=add.filter(r=>r.gp===1).length,vn=add.filter(r=>!r.gp).length,nm=[...new Set(add.filter(r=>!r.gp).map(r=>r.n).filter(Boolean))];")
rep60("script", "pbOpen(`要放進 ${add.length} 筆紀錄嗎？`,", "pbOpen(vn?`要放進 ${vn} 筆價格${gn?`和 ${gn} 個群組`:''}嗎？`:'要放進比價群組嗎？',")
CSS += """details.kgx{margin:8px 0 0;padding:0 14px}details.kgx summary{display:flex;align-items:center;gap:8px;min-height:50px;padding:0;margin:0;font-weight:700;cursor:pointer;list-style:none}.kgx summary::-webkit-details-marker{display:none}.kgx summary small{font-weight:400;color:var(--muted);font-size:13.5px;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.kgx summary::after{content:'›';font-size:22px;color:var(--muted);transition:transform .15s}.kgx[open] summary::after{transform:rotate(90deg)}.kgx .dlc{margin:4px 0 12px}
"""
_p57 = post36
def post36():
    _p57()
    U = "https://geslsc.github.io/tw-tools/"; ti = "📒 我的比價備份"; de = "點開，記過的價格和群組就會回來。"
    open(os.path.join(OUT, "b.html"), "w", encoding="utf-8").write(f'''<!DOCTYPE html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{ti}</title><meta name="description" content="{de}"><meta name="robots" content="noindex"><meta property="og:type" content="website"><meta property="og:title" content="{ti}"><meta property="og:description" content="{de}"><meta property="og:image" content="{U}og-price.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{U}b"><meta name="twitter:card" content="summary_large_image"><script>location.replace("unit-price.html"+location.hash)</script></head><body><p><a href="unit-price.html" onclick="this.href+=location.hash">打開我的比價備份</a></p></body></html>''')
