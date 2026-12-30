# v112：在哪看到，跟著商品換；標價顯示原本的標價（不是打折後）
def rep112(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep112("['手機、平板','機車','家具'].forEach((k,i)=>ZC[k]=['zphone','zmoto','zfurn'][i]);", """['手機、平板','機車','家具'].forEach((k,i)=>ZC[k]=['zphone','zmoto','zfurn'][i]);
// 日用品也分類：零食、飲料、生鮮、米油、清潔、保養、保健、寵物，各有常見的店
Object.entries({zsnk:'泡麵|洋芋片|巧克力|餅乾|堅果|布丁、果凍|糖果',zdrk:'咖啡飲料|茶飲|豆漿|優格、優酪乳|鮮奶|果汁|運動飲料|汽水|礦泉水|啤酒',zwine:'酒類',zfrs:'雞蛋|豬肉|牛肉|雞肉|魚、海鮮|水果|蔬菜',zgro:'燕麥、麥片|冷凍食品|調味料|米|麵條|吐司、麵包|食用油|醬油|茶包、茶葉|咖啡豆、濾掛',zday:'衛生棉|衛生紙|廚房紙巾|濕紙巾|洗衣精|洗碗精|垃圾袋|電池',zbaby:'尿布|奶粉',zmed:'常備藥',zbty:'口紅、彩妝|洗髮、潤髮|沐浴乳|洗手乳|洗面乳|牙膏|牙刷|面膜|防曬|乳液、乳霜|精華液',zperf:'香水',zhlt:'保健食品|維他命|魚油|益生菌|葉黃素',zpet:'貓食|貓砂|狗食',zmc:'汽機車用品',zcup:'保溫瓶、杯子|鍋具、餐具|寢具',zwear:'上衣|外套|褲子、裙子|帽子、配件|襪子',zshoe:'鞋子',zbag:'皮夾、錢包|行李箱|包包、背包',ztoy:'樂高、積木|盲盒、扭蛋|公仔、娃娃|玩具、桌遊',zgame:'遊戲機、遊戲',zacc:'眼鏡|飾品',ztick:'門票、票券',zbook:'書、漫畫',ztech:'電腦、螢幕|相機|耳機|行動電源|充電器、充電線|記憶卡、硬碟|滑鼠、鍵盤|吹風機'}).forEach(([z,l])=>l.split('|').forEach(k=>ZC[k]=z));
const zDay=/^z(snk|drk|wine|frs|gro|day|baby|bty|perf|hlt|pet|cup|med)$/;""")
rep112("const SGT={", """const SGT={zsnk:['全聯','7-11','全家','家樂福','好市多','美廉社','蝦皮','日本 唐吉訶德'],zdrk:['全聯','7-11','全家','家樂福','好市多','美廉社','大潤發','萊爾富'],zwine:['家樂福','好市多','全聯','大潤發','酒類專賣店','免稅店','7-11'],zfrs:['全聯','傳統市場','家樂福','好市多','大潤發','美廉社','水果攤'],zgro:['全聯','家樂福','好市多','大潤發','美廉社','蝦皮','momo'],zday:['全聯','家樂福','好市多','寶雅','屈臣氏','大潤發','momo','蝦皮'],zbaby:['好市多','全聯','家樂福','屈臣氏','婦嬰用品店','momo','蝦皮'],zbty:['屈臣氏','康是美','寶雅','全聯','momo','蝦皮','日本 松本清','免稅店'],zperf:['百貨公司','免稅店','專櫃','屈臣氏','康是美','momo','蝦皮'],zhlt:['屈臣氏','康是美','藥局','好市多','momo','蝦皮','日本 松本清'],zpet:['寵物店','好市多','全聯','家樂福','momo','蝦皮','酷澎'],zmc:['車行','特力屋','好市多','家樂福','momo','蝦皮'],zmed:['屈臣氏','康是美','藥局','日本 松本清','日本 唐吉訶德'],zgame:['momo','PChome','蝦皮','露天','電玩店','誠品'],zacc:['眼鏡行','百貨公司','Outlet','蝦皮','momo','品牌官網'],zcup:['好市多','家樂福','IKEA','宜得利','寶雅','momo','蝦皮'],""")
# 你常去的：只算同一類記過的；一般東西不會冒出訂房網站、車行
rep112("const HOST=[[/shopee", "Object.assign(SGT,{zwear:SGT.wear,zshoe:SGT.shoe,zbag:SGT.bag,ztoy:SGT.toy,ztick:SGT.ticket,zbook:SGT.book,ztech:SGT.tech});\nconst HOST=[[/shopee")
rep112("/^z(car|lux|app|stay|phone|moto|furn)$/.test(sc)?stK(r)===sc:r.sc===sc", "/^z/.test(sc)?stK(r)===sc:r.sc===sc&&!stK(r)")
rep112("S.items.filter(x=>x.stt).sort(", "S.items.filter(x=>x.stt&&(sc?/^z/.test(sc)?stK(x)===sc:!stK(x):!stK(x)||zDay.test(stK(x)))).sort(")
rep112("else hs.forEach(r=>add(r.st));return m}", "else hs.filter(r=>!r.hn&&(stK(r)?zDay.test(stK(r)):!SGT[r.sc||guessOf(r.n)])).forEach(r=>add(r.st));return m}")
rep112("const sc=(i==='q'?stK(x)||recSc(x):S.sc)||''", "const sc=stK(x)||(i==='q'?recSc(x):S.sc)||''")
rep112("top=[...new Set([...mine.slice(0,5),", "top=[...new Set([...mine.slice(0,t2&&zDay.test(sc)?3:5),")
rep112("SGT[recSc(x)]||STORES0)", "(SGT[stK(x)]||SGT[recSc(x)])||STORES0)")
# 標價：優惠、買幾送幾、運費還沒算進去的那個數字
rep112("avgT=r=>(r.cnt||1)>1", """tagV=r=>{if((!r.k||r.k==='none')&&!shOf(r)&&(r.cnt||1)<2||r.k==='any')return r.twd;if(!r.c||r.c==='TWD')return +r.p||r.twd;const a=reC(r),b=reC({...r,k:'none',v:'',sh:''});return a&&b&&a.cost>0?r.twd*b.cost/a.cost:r.twd},tagT=r=>{const v=tagV(r);return `${fmt(v,v<100&&v%1?1:0)} 元`},avgT=r=>(r.cnt||1)>1""")
rep112("['標價',o=>pdT(o.r)+", "['標價',o=>tagT(o.r)+")
rep112("<small>標價 ${pdT(r)}", "<small>標價 ${tagT(r)}"); rep112("`標價 ${pdT(r)}$", "`標價 ${tagT(r)}$")
rep112("['拿到',o=>uM?gtQ(o.r)||'1 份':'']", "['拿到',o=>uM?(gtQ(o.r)||'1 份').replace(/^拿到 /,'')+((o.r.cnt||1)>1&&o.r.u!=='nq'?`<small>共 ${o.r.cnt} 份</small>`:''):'']")
rep112("Math.round(effC(r))===Math.round(r.twd)&&r.c==='TWD'?''", "Math.round(effC(r))===Math.round(tagV(r))&&r.c==='TWD'?''")
