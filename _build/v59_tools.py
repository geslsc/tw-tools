# v59：記價格放前面、當預設頁；說明文章、首頁介紹跟著更新
rep59 = rep58
_b = S56["body"]; _i = _b.index('<button type="button" data-vt="cmp" class="on">'); _j = _b.index('<button type="button" data-vt="book">'); _k = _b.index("</button>", _j) + 9
S56["body"] = _b[:_i] + _b[_j:_k].replace('data-vt="book"', 'data-vt="book" class="on"') + _b[_i:_j].replace(' class="on"', '') + _b[_k:]
rep59("body", '<div id="vcmp">', '<div id="vcmp" hidden>'); rep59("body", '<div id="vbook" class="bk" hidden>', '<div id="vbook" class="bk">')
S56["script"] = S56["script"].rstrip() + "\nsetV('book');/*v59 預設頁*/\n"
S56["desc"] = "看到想買的先記下來，下次特價就知道是不是真的便宜；也能把不同包裝、不同店家，馬上從便宜排到貴。"
S56["title"] = "比價計算機｜記下看過的價格，分辨真假特價；大小包裝、日本藥妝哪個划算"
rep59("article", "<h2>逛街先記下來，下次就知道是不是真的便宜</h2>", """<h2>看到先記下來，下次特價就知道是不是真的便宜</h2>
<ul><li><b>填今天的價格</b>：在「記價格」打商品名稱，點進去填今天賣多少，就會告訴你是不是記過最低的、跟最低價差多少。</li>
<li><b>哪個檔期比較便宜</b>：雙 11、聖誕節、過年這些檔期會照日期自動標，猜錯可以改。同一個檔期記滿兩年，就會幫你算平均。</li>
<li><b>可以補以前的價格</b>：翻到舊訂單，選「哪天看到的」就能補上。</li>
<li><b>每年都買的東西</b>：勾「這次有買」，明年就看得到上次多少錢買的。</li>
<li><b>單位自動選</b>：打「外套」用件、「慢跑鞋」用雙、「洗衣精」用毫升，不對可以自己改。</li>
<li>比的是你自己記過的價格，不會自動去網路上找，所以記得越多越準。</li></ul>
<h2>記價格的小技巧</h2>""")
rep59("article", "<p>紀錄只存在你的手機或電腦裡，不會傳到本站。iPhone 用 Safari 太久沒打開，或清除瀏覽資料，紀錄可能會不見，可以這樣做：</p>", "<p>紀錄只存在你的手機或電腦裡，不會傳到本站。太久沒打開、清除瀏覽資料或換手機，都可能會不見；超過 2,000 筆時，最舊的也會被刪掉。可以這樣做：</p>")
rep59("article", "換手機時點那則訊息就能找回來。資料就在那個連結裡", "之後點那則訊息，價格就會全部回來。過一陣子有新的紀錄，記得再傳一次。資料就在那個連結裡")
rep59("article", "<li><b>書、3C</b>：不用填數量，直接比每一本、每一件；網購的運費也會算進去。</li>", "<li><b>書、3C、衣服、包包、玩具</b>：不用填數量，直接比每一本、每一件；網購的運費也會算進去。</li>")
S56["short"] = "看到先記，特價真假一看就知道"
rep59("script", "setTimeout(()=>{$('snt').hidden=!!BK.s},0);", "setTimeout(()=>{$('snt').hidden=!!BK.s;setTimeout(()=>{$('snt').hidden=true},9000)},0);")
CSS += "body:has(#vbook[hidden]) .snt{display:none}\n"
