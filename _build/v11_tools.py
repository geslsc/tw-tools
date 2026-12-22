# -*- coding: utf-8 -*-
# v11：比價計算器可以新增其他幣別（搜尋國家／幣別，或完全自訂名稱與匯率）
CSS += r"""
.addcur{background:var(--accent-soft);border-radius:12px;padding:12px;margin-top:10px}
.addcur input{font-size:16px}
.addcur .acl{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.addcur .acl button{background:#fff;color:var(--ink);border:1.5px solid var(--accent);border-radius:10px;padding:8px 12px;font-size:14px;font-weight:600;min-height:40px}
"""
U = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep(s, a, b):
    assert a in s, a[:60]
    return s.replace(a, b, 1)
sc = U["script"]
sc = rep(sc, "const CM=Object.fromEntries(CUR.map(c=>[c[0],c]));",
 r"""const CM=Object.fromEntries(CUR.map(c=>[c[0],c]));
const XCUR=[['CZK','捷克克朗','Kč ',0,'捷克 布拉格'],['HUF','匈牙利福林','Ft ',0,'匈牙利 布達佩斯'],['PLN','波蘭茲羅提','zł ',2,'波蘭'],['CHF','瑞士法郎','CHF ',2,'瑞士'],['SEK','瑞典克朗','',0,'瑞典'],['NOK','挪威克朗','',0,'挪威'],['DKK','丹麥克朗','',0,'丹麥'],['ISK','冰島克朗','',0,'冰島'],['RON','羅馬尼亞列伊','',2,'羅馬尼亞'],['BGN','保加利亞列弗','',2,'保加利亞'],['TRY','土耳其里拉','₺',0,'土耳其'],['RUB','俄羅斯盧布','₽',0,'俄羅斯'],['GEL','喬治亞拉里','',2,'喬治亞'],
 ['CAD','加拿大幣','C$',2,'加拿大 加幣'],['NZD','紐西蘭幣','NZ$',2,'紐西蘭 紐幣'],['MXN','墨西哥披索','',0,'墨西哥'],['BRL','巴西雷亞爾','R$',2,'巴西'],['ARS','阿根廷披索','',0,'阿根廷'],['CLP','智利披索','',0,'智利'],['PEN','秘魯索爾','S/',2,'秘魯'],['COP','哥倫比亞披索','',0,'哥倫比亞'],
 ['MOP','澳門幣','MOP ',1,'澳門'],['PHP','菲律賓披索','₱',0,'菲律賓'],['IDR','印尼盾','Rp ',0,'印尼 峇里島'],['INR','印度盧比','₹',0,'印度'],['KHR','柬埔寨瑞爾','',0,'柬埔寨 吳哥窟'],['LAK','寮國基普','',0,'寮國'],['MMK','緬甸元','',0,'緬甸'],['BND','汶萊幣','',2,'汶萊'],['NPR','尼泊爾盧比','',0,'尼泊爾'],['LKR','斯里蘭卡盧比','',0,'斯里蘭卡'],['MVR','馬爾地夫拉菲亞','',0,'馬爾地夫'],['MNT','蒙古圖格里克','',0,'蒙古'],['KZT','哈薩克堅戈','',0,'哈薩克'],['UZS','烏茲別克索姆','',0,'烏茲別克'],['BDT','孟加拉塔卡','',0,'孟加拉'],['PKR','巴基斯坦盧比','',0,'巴基斯坦'],
 ['AED','阿聯迪拉姆','',2,'阿聯 杜拜'],['SAR','沙烏地里亞爾','',2,'沙烏地阿拉伯'],['QAR','卡達里亞爾','',2,'卡達'],['ILS','以色列謝克爾','₪',2,'以色列'],['JOD','約旦第納爾','',2,'約旦'],['EGP','埃及鎊','',0,'埃及'],['MAD','摩洛哥迪拉姆','',2,'摩洛哥'],['ZAR','南非蘭特','R ',2,'南非'],['KES','肯亞先令','',0,'肯亞'],['FJD','斐濟幣','',2,'斐濟'],['XPF','太平洋法郎','',0,'大溪地 新喀里多尼亞']];
XCUR.forEach(c=>CM[c[0]]=c);
CUR.forEach(c=>c[4]={TWD:'台灣',JPY:'日本',KRW:'韓國 南韓',USD:'美國',CNY:'中國 大陸',HKD:'香港',THB:'泰國',SGD:'新加坡',MYR:'馬來西亞',VND:'越南',EUR:'歐洲 德國 法國 義大利 西班牙 荷蘭 奧地利 希臘 芬蘭 克羅埃西亞 葡萄牙 愛爾蘭 比利時',GBP:'英國',AUD:'澳洲'}[c[0]]);""")
sc = rep(sc, "S.fxm=S.fxm||{};S.items.forEach(x=>{if(!CM[x.c])x.c='TWD'});",
 "S.fxm=S.fxm||{};S.xc=S.xc||[];S.cc=S.cc||{};Object.entries(S.cc).forEach(([k,n])=>CM[k]=[k,n,'',2,'']);S.items.forEach(x=>{if(!CM[x.c])x.c='TWD'});\nconst curList=()=>[...CUR,...S.xc.filter(c=>CM[c]&&!CUR.some(b=>b[0]===c)).map(c=>CM[c])];")
sc = rep(sc, "${CUR.map(c=>`<option value=\"${c[0]}\"${x.c===c[0]?' selected':''}>${CS[c[0]]}</option>`).join('')}",
 "${curList().map(c=>`<option value=\"${c[0]}\"${x.c===c[0]?' selected':''}>${esc(CS[c[0]]||c[1])}</option>`).join('')}<option value=\"__more\">＋ 其他幣別…</option>")
sc = rep(sc, "CUR.forEach(c=>{const v=t[c[0].toLowerCase()];if(v>0)o[c[0]]=1/v});",
 "Object.keys(t).forEach(k=>{const v=t[k];if(v>0)o[k.toUpperCase()]=1/v});")
sc = rep(sc, "if(!it||!k)return;S.items[+it.dataset.i][k]=e.target.type",
 "if(!it||!k)return;if(k==='c'&&e.target.value==='__more'){e.target.value=S.items[+it.dataset.i].c;openAddCur(+it.dataset.i);return}S.items[+it.dataset.i][k]=e.target.type")
sc = rep(sc, "$('ocrcs').innerHTML=CUR.map(", "$('ocrcs').innerHTML=curList().map(")
sc = rep(sc, "${c[1]}${c[2]&&c[0]!=='TWD'?'（'+c[2].trim()+'）':''}</option>`", "${esc(c[1])}${c[2]&&c[0]!=='TWD'?'（'+esc(c[2].trim())+'）':''}</option>`")
sc = rep(sc, "draw();calc();if(usedCur().length)loadFx();", r"""draw();calc();if(usedCur().length)loadFx();
/* ---------- 新增其他幣別 ---------- */
function openAddCur(i){const box=$('items').querySelector(`.item[data-i="${i}"]`);if(!box)return;const old=box.querySelector('.addcur');if(old){old.querySelector('input').focus();return}
 const d=document.createElement('div');d.className='addcur';d.dataset.ai=i;
 d.innerHTML=`<label style="margin-top:0">要新增哪個幣別？</label><input placeholder="打國家或幣別，例如 捷克、克朗、CZK" maxlength="20" aria-label="搜尋幣別"><div class="acl"></div><p style="margin:8px 0 0"><button type="button" class="plain" data-acx>取消</button></p>`;
 box.querySelector('.camrow').before(d);const inp=d.querySelector('input');inp.addEventListener('input',()=>acList(d));acList(d);inp.focus()}
function acList(d){const q=d.querySelector('input').value.trim(),Q=q.toUpperCase(),l=d.querySelector('.acl');
 const all=[...CUR,...XCUR].filter(c=>c[0]!=='TWD');
 let hits=q?all.filter(c=>c[0].includes(Q)||c[1].includes(q)||(c[4]||'').includes(q)):XCUR.slice(0,8);
 hits=hits.slice(0,8);let h=hits.map(c=>`<button type="button" data-acc="${c[0]}">${esc(c[1])}（${c[0]}）</button>`).join('');
 if(q&&/^[A-Z]{3}$/.test(Q)&&!CM[Q]&&FX&&FX.r&&FX.r[Q])h+=`<button type="button" data-acc="${Q}" data-acn="${Q}">${Q}（有自動匯率）</button>`;
 if(q&&!hits.some(c=>c[1]===q))h+=`<button type="button" data-acself="1">✏️ 自己取名「${esc(q)}」，匯率自己填</button>`;
 if(!q)h+='<span class="sub" style="align-self:center">清單上找不到的，也可以自己取名字、自己填匯率。</span>';
 l.innerHTML=h||'<span class="sub">找不到，可以換個關鍵字，例如國家名稱。</span>'}
function pickCur(i,code){const x=S.items[i];if(!CUR.some(c=>c[0]===code)&&!S.xc.includes(code))S.xc.push(code);x.c=code;
 drawItems();drawFx();if(!S.cc[code]&&!autoRate(code))loadFx(true);else loadFx();calc();
 const sel=$('items').querySelector(`.item[data-i="${i}"] select[data-k="c"]`);if(sel)sel.focus()}
$('items').addEventListener('click',e=>{const d=e.target.closest('.addcur');if(!d)return;const i=+d.dataset.ai,b=e.target.closest('button');if(!b)return;
 if(b.dataset.acx!==undefined){d.remove();return}
 if(b.dataset.acc){const c=b.dataset.acc;if(b.dataset.acn&&!CM[c]){CM[c]=[c,c,'',2,''];S.cc[c]=c}pickCur(i,c);return}
 if(b.dataset.acself){const n=d.querySelector('input').value.trim().slice(0,12);if(!n)return;let k='X1';for(let j=1;CM[k];j++)k='X'+j;S.cc[k]=n;CM[k]=[k,n,'',2,''];pickCur(i,k);
  setTimeout(()=>{const f=$('fxbox').querySelector(`[data-fx="${k}"]`);if(f){f.scrollIntoView({block:'center'});f.focus()}},50)}});
""")
sc = rep(sc, "if(!it||!k||e.target.type==='checkbox')return;", "if(!it||!k||e.target.type==='checkbox'||e.target.tagName==='SELECT')return;")
U["script"] = sc
U["article"] = rep(U["article"], "<ul><li>日本標價看清楚", "<p>清單上沒有的幣別（例如捷克克朗、匈牙利福林、土耳其里拉），在幣別選單最下面按「＋ 其他幣別…」，打國家名稱就能找到，一樣會自動抓匯率；真的找不到的，也可以自己取名字、自己填匯率。</p>\n<ul><li>日本標價看清楚")
