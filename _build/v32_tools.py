# -*- coding: utf-8 -*-
# v32：比價——先選「要比什麼」，單位自動帶好；每個商品的單位選單只剩同一類；打名稱會猜種類
S32 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep32(k, a, b, n=1):
    assert S32[k].count(a) == n, (S32[k].count(a), a[:100])
    S32[k] = S32[k].replace(a, b)
CSS += """
/* ---- v32 比價：種類與單位 ---- */
.wh{border:1px solid var(--line);border-radius:14px;padding:12px;margin:0 0 12px;background:#fff}.wh .t{font-weight:700;font-size:15.5px;margin:0 0 8px}.wh .t+.scenes{margin:0}
.wh .scenes{display:flex;flex-wrap:wrap;gap:6px;margin:0}.wh .scenes button{font-size:14.5px;padding:7px 11px;min-height:40px}.wh .scenes button.mo{border-style:dashed;color:var(--muted)}
.ugs{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}.wh .u{margin-top:12px}.ugs button{background:#f1f3f1;color:var(--ink);padding:7px 4px;line-height:1.3;font-size:15.5px;border-radius:11px}.ugs button small{display:block;font-weight:500;font-size:12px;color:var(--muted)}.ugs button.on{background:var(--th,#e67700);color:#fff}.ugs button.on small{color:#fff}
.gs{font-size:14px;color:#7a3f00;margin:9px 0 0}.gs:empty{display:none}.gs button{display:block;margin-top:7px;min-height:42px;padding:7px 14px;font-size:15px;background:var(--th,#e67700)}
"""
_b = S32["body"]; _i = _b.index('<details class="scd" id="scd">'); _j = _b.index("</details>", _i) + 10
S32["body"] = _b[:_i] + """<div class="wh"><div class="t">要比什麼？（單位會自動選好）</div><div class="scenes" id="scenes"></div>
<div class="t u">用什麼來比？</div><div class="ugs" id="ugs"></div><p class="gs" id="gs" role="status"></p></div>""" + _b[_j:]
S = "script"
rep32(S, "['time','次','c',1]]", "['can','罐','c',1],['box','盒','c',1],['bar','條','c',1],['time','次','c',1]]")
rep32(S, "n:'泡麵、零食',u:'pack'", "n:'泡麵、零食、糖果',u:'g'")
rep32(S, "tip:'同一款也比比看超商、超市和量販的「每包」價格，常常差到 3 成。'", "tip:'泡麵 5 包裝就填一包幾公克、5 入，下面會一起算出平均每包多少錢。包裝越大不一定越便宜。'")
rep32(S, "tip:'填一整串的「總抽數」最準：每包抽數 × 包數。也留意每抽大小和層數。'", "tip:'填每包幾抽、一串幾包（幾入）就好。也留意每抽大小和層數。'")
_s = S32[S]; _i = _s.index("function drawScenes(){"); _j = _s.index("const s=scene();$('tip')", _i)
S32[S] = _s[:_i] + r"""// 種類：前面 6 個直接看得到，其他按「更多」；CU＝這個種類用個數比時的單位
const TOP=['milk','snack','veg','meat','wash','tissue'],SN={milk:'飲料、鮮奶',snack:'泡麵、零食、糖果',veg:'蔬菜、水果',meat:'肉、海鮮',wash:'洗沐、清潔',tissue:'衛生紙'},CU={milk:'bottle',snack:'pack',veg:'ball',meat:'pack',egg:'ball',tissue:'sheet',wash:'bottle',skin:'bottle',mask:'piece',supp:'ball',diaper:'piece',rice:'pack',pet:'pack',coffee:'pack',daily:'pc'};
SC.sort((a,b)=>(TOP.indexOf(a.id)+1||99)-(TOP.indexOf(b.id)+1||99));let scMore=false;
const grp=u=>UM[u]?UM[u][2]:'m',filled=x=>parseFloat(x.q)>0,curG=()=>grp((S.items.find(filled)||S.items[0]).u);
const defU=g=>{const s=scene();return s&&grp(s.u)===g?s.u:g==='m'?'g':g==='v'?'ml':s&&CU[s.id]||'pc'};
function unitOpts(x){const g=grp(x.u),f=S.sc&&CU[S.sc];let l=UNITS.filter(u=>u[2]===g);if(g==='c'&&f)l=[UM[f],...l.filter(u=>u[0]!==f)];return l.map(u=>`<option value="${u[0]}"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}
// 只更新單位選單，不重畫輸入格，打字到一半也不會被打斷
function syncU(){S.items.forEach((x,i)=>{const e=$('items').querySelector(`.item[data-i="${i}"] select[data-k="u"]`);if(e)e.innerHTML=unitOpts(x)});const g=curG();$('ugs').innerHTML=[['m','重量','公克、台斤'],['v','容量','毫升、公升'],['c','個數',(UM[S.sc&&CU[S.sc]]||UM.bottle)[1]+'、'+(S.sc&&CU[S.sc]==='pack'?'個':'包')]].map(u=>`<button type="button" data-ug="${u[0]}" class="${u[0]===g?'on':''}" aria-pressed="${u[0]===g}">${u[1]}<small>${u[2]}</small></button>`).join('')}
// 全部商品換成同一類單位；還沒填數量的，直接用種類預設的單位
function setG(g,first){const t=first||defU(g);let ch=0;S.items.forEach(x=>{if(grp(x.u)!==g){if(filled(x))ch++;x.u=t}else if(!filled(x))x.u=t});return ch}
// 某個商品換單位後，還沒填的商品跟著一樣
function follow(i){const u=S.items[i].u;S.items.forEach((x,j)=>{if(j!==i&&!filled(x))x.u=u})}
const GUESS=[['tissue',/衛生紙|抽取式|面紙|廚房紙|捲筒|舒潔|五月花|春風|倍潔雅|柔情/],['diaper',/尿布|尿褲|濕紙巾|濕巾|幫寶適|滿意寶寶|妙而舒/],['pet',/飼料|貓砂|貓糧|狗糧|寵物|貓罐|狗罐/],['mask',/面膜/],['supp',/維他命|魚油|葉黃素|益生菌|膠囊(?!咖啡)|保健|善存/],['skin',/精華|乳液|面霜|乳霜|化妝水|防曬|粉底|卸妝|唇膏|護唇/],
 ['wash',/洗髮|潤髮|沐浴|洗衣|洗碗|洗手|洗面|清潔|漂白|柔軟精|漱口|多芬|麗仕|澎澎|一匙靈|白蘭|橘子工坊|毛寶|魔術靈|海倫仙度絲|潘婷|飛柔/],['daily',/電池|牙刷|刮鬍刀|燈泡|垃圾袋|金頂|勁量/],['coffee',/濾掛|咖啡豆|茶包|膠囊咖啡|三合一/],['egg',/雞蛋|鴨蛋|土雞蛋|洗選蛋/],['rice',/白米|糙米|^米$|麵條|義大利麵|麵粉|麵線/],
 ['snack',/糖|餅|酥|麵|來一客|滿漢|一度贊|阿Q|阿q|雙響泡|味味|農心|洋芋片|薯片|薯條|巧克力|堅果|花生|瓜子|海苔|零食|點心|果乾|肉乾|米果|泡芙|蛋糕|蝦味先|乖乖|仙貝|旺旺|蛋捲|布丁|果凍|可樂果|品客|樂事|多力多滋|奇多|卡迪那|孔雀|滿天星|新貴派|奧利奧|oreo|金莎|健達|士力架|kitkat|曼陀珠/i],
 ['milk',/鮮奶|鮮乳|牛奶|奶茶|豆漿|飲料|飲品|汁|茶|可樂|汽水|雪碧|沙士|西打|礦泉水|氣泡水|純水|啤酒|咖啡|優酪乳|優格|運動飲|養樂多|燕麥奶|舒跑|寶礦力|維大力|多喝水|悅氏|林鳳營|瑞穗|光泉|麥香|貝納頌|伯朗|黑松|紅牛|台啤|海尼根/],
 ['meat',/豬|牛肉|牛排|牛腩|牛腱|雞胸|雞腿|雞肉|雞翅|羊肉|魚|蝦|花枝|透抽|蛤|鮭|鯛|海鮮|火鍋肉|培根|香腸/],['veg',/菜|蘋果|香蕉|橘|柳丁|柳橙|芭樂|番茄|葡萄|西瓜|芒果|鳳梨|草莓|水梨|奇異果|木瓜|柚|桃|李子|蔥|薑|蒜|馬鈴薯|地瓜|蘿蔔|菇|玉米|水果|檸檬|火龍果|酪梨|小黃瓜|茄子|豆腐|辣椒/]];
// 使用者自己改過的，下次優先（S.lrn：名稱→種類）
const nk=n=>String(n||'').trim().toLowerCase();
const guessOf=n=>{const k=nk(n);if(!k)return '';const L0=S.lrn||{},hit=Object.keys(L0).filter(w=>w&&k.includes(w)).sort((a,b)=>b.length-a.length)[0];if(hit&&SC.some(s=>s.id===L0[hit]))return L0[hit];return (GUESS.find(g=>g[1].test(k))||[])[0]||''};
let gsI=0;
// 打名稱就猜：還沒填數量就直接換；已經有填、或自己選過用什麼比，就先問
function autoSc(i){gsI=i;const g=$('gs'),id=guessOf(S.items[i]&&S.items[i].n);if(!id||id===S.sc){if(g.querySelector('button'))g.textContent='';return}const s=SC.find(x=>x.id===id),nm=SN[id]||s.n;
 if(S.items.some(filled)||S.ug){g.innerHTML=`看名稱像是「${nm}」，要改用「${UM[s.u][1]}」來比嗎？<button type="button" data-gsc="${id}">好，換過去</button>`;return}
 S.sc=id;setG(grp(s.u));drawScenes();syncU();g.textContent=`看名稱像是「${nm}」，先幫你用「${UM[s.u][1]}」來比。不對的話按「換一種」。`;save()}
function drawScenes(){const ex=scMore||S.sc&&!TOP.includes(S.sc);$('scenes').innerHTML=SC.filter(s=>ex||TOP.includes(s.id)).map(s=>`<button type="button" data-s="${s.id}" class="${S.sc===s.id?'on':''}">${s.e} ${SN[s.id]||s.n}</button>`).join('')+(ex?'':'<button type="button" class="mo" data-more-sc="1">更多 ▾</button>');
 """ + _s[_j:]
rep32(S, "${UNITS.map(u=>`<option value=\"${u[0]}\"${x.u===u[0]?' selected':''}>${u[1]}</option>`).join('')}</select><i>×</i>", "${unitOpts(x)}</select><i>×</i>")
_s = S32[S]; _i = _s.index("$('scenes').onclick=e=>{"); _j = _s.index("$('items').addEventListener('input'", _i)
S32[S] = _s[:_i] + r"""$('scenes').onclick=e=>{const bt=e.target.closest('button');if(!bt)return;if(bt.dataset.moreSc){scMore=true;drawScenes();return}const s=SC.find(x=>x.id===bt.dataset.s);if(!s)return;$('gs').textContent='';
 if(S.sc===s.id){S.sc=null;draw();calc();return}
 const n0=nk(S.items[gsI]&&S.items[gsI].n);if(n0.length>1&&guessOf(n0)!==s.id){S.lrn=S.lrn||{};const ks=Object.keys(S.lrn);if(ks.length>99)delete S.lrn[ks[0]];S.lrn[n0]=s.id}
 const empty=S.items.every(x=>!x.p&&!x.q);S.sc=s.id;S.ug=0;const ch=setG(grp(s.u));if(empty&&s.d!==undefined)S.daily='';draw();calc();if(ch)$('gs').textContent=`已經填的商品也改成「${UM[s.u][1]}」了，請看一下數字對不對。`};
$('ugs').onclick=e=>{const b=e.target.closest('[data-ug]');if(!b||b.dataset.ug===curG())return;const g=b.dataset.ug;S.ug=1;const ch=setG(g);draw();calc();$('gs').textContent=ch?`全部商品都改成用「${GN[g]==='數量'?'個數':GN[g]}」比了，請看一下填過的數字對不對。`:''};
let gT=0;$('items').addEventListener('input',e=>{if(e.target.dataset.k!=='n')return;const i=+e.target.closest('.item').dataset.i;clearTimeout(gT);gT=setTimeout(()=>autoSc(i),300)});
$('gs').addEventListener('click',e=>{const b=e.target.closest('[data-gsc]');if(!b)return;const s=SC.find(x=>x.id===b.dataset.gsc);S.sc=s.id;S.ug=0;scOpen=scMore=false;const ch=setG(grp(s.u));draw();calc();$('gs').textContent=ch?`換好了。已經填的數字也變成「${UM[s.u][1]}」，請看一下對不對。`:'換好了。'});
""" + _s[_j:]
rep32(S, "if(k==='u'&&+it.dataset.i===0)drawDaily();", "if(k==='u'){follow(+it.dataset.i);syncU();drawDaily()}")
rep32(S, " $('additem').style.display=S.items.length>=8?'none':''}", " syncU();$('additem').style.display=S.items.length>=8?'none':''}")
# 拍照、從紀錄加入：還沒填的商品跟著同一種單位
rep32(S, "x.pk=c.pk>1?String(c.pk):'';", "x.pk=c.pk>1?String(c.pk):'';follow(OC.i);")
rep32(S, "S.items.push(it);i=S.items.length-1}else S.items[i]=it;", "S.items.push(it);i=S.items.length-1}else S.items[i]=it;follow(i);")
rep32(S, "沒辦法直接比較。請改成同一類單位，例如都用重量（公克、公斤、台斤）或都用容量（毫升、公升）。", "沒辦法直接比較。請在最上面「用什麼來比？」選一種，全部就會改成一樣的單位。")
rep32(S, "S.items=[blank(u),blank(u)];S.daily='';draw();calc()};", "S.items=[blank(u),blank(u)];S.daily='';S.ug=0;$('gs').textContent='';draw();calc()};")
# 選好種類就收成一行，要換再打開
rep32(S, "let scMore=false;", "let scMore=false,scOpen=false;")
rep32(S, "function drawScenes(){const ex=scMore||S.sc&&!TOP.includes(S.sc);$('scenes').innerHTML=SC.filter(s=>ex||TOP.includes(s.id))", "function drawScenes(){const one1=!!S.sc&&!scOpen,ex=scMore;$('scenes').innerHTML=SC.filter(s=>one1?s.id===S.sc:ex||TOP.includes(s.id)||s.id===S.sc)")
rep32(S, "(ex?'':'<button type=\"button\" class=\"mo\" data-more-sc=\"1\">更多 ▾</button>')", "(one1?'<button type=\"button\" class=\"mo\" data-open-sc=\"1\">換一種 ▾</button>':ex?'':'<button type=\"button\" class=\"mo\" data-more-sc=\"1\">更多 ▾</button>')")
rep32(S, "if(bt.dataset.moreSc){scMore=true;drawScenes();return}", "if(bt.dataset.openSc){scOpen=true;drawScenes();return}if(bt.dataset.moreSc){scMore=true;drawScenes();return}scOpen=scMore=false;")
# 猜種類的提示放在正在打的名稱正下方；重畫商品前先收回上面，才不會被清掉
rep32(S, "function autoSc(i){gsI=i;const g=$('gs'),", "const gsPut=i=>{const h=$('items').querySelector(`.item[data-i=\"${i}\"] .hd`);if(h)h.after($('gs'))},gsHome=()=>{const w=document.querySelector('.wh');if(w&&$('gs').parentNode!==w)w.appendChild($('gs'))};\nfunction autoSc(i){gsI=i;gsPut(i);const g=$('gs'),")
rep32(S, "function drawItems(){const s=scene();", "function drawItems(){gsHome();const s=scene();")
rep32(S, "const ch=setG(grp(s.u));draw();calc();$('gs').textContent=ch?`換好了。", "const ch=setG(grp(s.u));draw();calc();gsPut(gsI);$('gs').textContent=ch?`換好了。")
rep32(S, "if(!s)return;$('gs').textContent='';", "if(!s)return;gsHome();$('gs').textContent='';")
rep32(S, "return;const g=b.dataset.ug;S.ug=1;", "return;gsHome();const g=b.dataset.ug;S.ug=1;")
CSS += ".item .gs{margin:0 0 10px;background:#fff8e6;border:1px solid #f0dca8;border-radius:11px;padding:9px 11px}.item .gs:empty{display:none}\n"
