import re
# v111：油價自動帶入（中油牌價，放在自己網站的 gas-price.json，由 GitHub 每天檢查更新）
_GP = '{"d":"2026-12-28","p":{"92":31.2,"95":32.7,"98":34.7,"D":29.9},"c":"2026-12-30 14:20"}'
S111 = {t["slug"]: t for t in TOOLS}["gas"]; P111 = {t["slug"]: t for t in TOOLS}["split"]
def rep111(t, k, a, b, n=1):
    assert t[k].count(a) == n, (k, t[k].count(a), a[:80]); t[k] = t[k].replace(a, b)
_GPJ = r"""
// 中油牌價：先用內建的，再抓自己網站上每天檢查的那一份
let GP=@GP@;const gpT=()=>{const d=new Date(Date.now()+288e5);return d.toISOString().slice(0,10)};
const gpOk=j=>j&&/^\d{4}-\d\d-\d\d$/.test(j.d)&&j.p&&['92','95','98','D'].every(k=>+j.p[k]>5&&+j.p[k]<100);
const gpN={'92':'92','95':'95','98':'98',D:'柴油'},gpF={'92':'92汽油','95':'95汽油','98':'98汽油',D:'超級柴油'},gpM=t=>`${+t.slice(5,7)}/${+t.slice(8,10)}`,gpD=()=>gpM(GP.d),gpS=(k,v)=>`${gpF[k]||'自己填的油價'} ${v}/L ${gpT().replace(/-/g,'.')}`;
// 中油每週一公告新的生效日（沒漲跌也會換日期）：過了週一還是舊日期，就是還沒更新到
const gpOld=()=>{const t=new Date(gpT()+'T00:00:00Z'),m=new Date(t-((t.getUTCDay()+6)%7)*864e5).toISOString().slice(0,10);return GP.d<m||!GP.c||Date.parse(gpT())-Date.parse(GP.c.slice(0,10))>2*864e5};
const gpW=()=>`${gpD()}（${'日一二三四五六'[new Date(GP.d+'T00:00:00Z').getUTCDay()]}）起適用${GP.c?`・最後檢查 ${gpM(GP.c)} ${GP.c.slice(11,16)}`:''}`,gpA='<b>⚠️ 中油可能已經有新油價，這裡還沒更新到。</b><a href="https://www.cpc.com.tw/" target="_blank" rel="noopener">看中油官網 ›</a>';
function gpLoad(f){f();if(!/^https?:$/.test(location.protocol))return;fetch('gas-price.json?t='+Math.floor(Date.now()/36e5),{cache:'no-store'}).then(r=>r.ok?r.json():null).then(j=>{if(j&&j.d>gpT()&&j.o)j={...j.o,c:j.c};if(j&&!/^\d{4}-\d\d-\d\d \d\d:\d\d$/.test(j.c||''))delete j.c;if(gpOk(j)&&j.d>=GP.d&&j.d<=gpT()){GP=j;f()}}).catch(()=>{})}
""".replace("@GP@", _GP)
rep111(S111, "body", '<div><label for="price">油價（元/公升）</label><input id="price" inputmode="decimal" placeholder="看加油站牌價"></div>',
 '</div><div id="gpbox" style="display:none"><b class="gpl">⛽ 加哪一種油？</b><div class="gpc" id="gpc"></div><label for="price">油價（元/公升）</label><input id="price" inputmode="decimal" placeholder="例如 32.7"><small class="hint" id="gph"></small>')
rep111(S111, "body", '<div class="tabs" id="gmode">', '<div class="gpt" id="gpt"></div><div class="tabs" id="gmode">')
rep111(S111, "script", "$('kmbox').style.display=m==='km'?'grid':'none';", "$('kmbox').style.display=m==='km'?'grid':'none';$('gpbox').style.display=m==='km'?'':'none';")
rep111(S111, "script", "extra=`約 ${fmt(km/eff,1)} 公升`", "extra=`約 ${fmt(km/eff,1)} 公升`;pst=gpS(gk,pr)")
rep111(S111, "script", "let fuel=null,extra='';", "let fuel=null,extra='',pst='';")
rep111(S111, "script", "元${extra?`（${extra}）`:''}</td></tr>", "元${extra?`（${extra}）`:''}</td></tr>${pst?`<tr><td>用的油價</td><td>${pst}</td></tr>`:''}")
rep111(S111, "script", "let gm='sum';", "let gk='';let gm='sum';")
S111["script"] = S111["script"].rstrip("\n") + _GPJ + r"""
try{gk=localStorage.getItem('twtools:gask')||''}catch(_){}
function gpDraw(){const e=$('price'),v=e.value.trim();if(!gk)gk=v?'me':'95';
 if(gk!=='me'&&GP.p[gk]&&+v!==GP.p[gk]){e.value=GP.p[gk];e.dispatchEvent(new Event('change',{bubbles:true}))}
 $('gpc').innerHTML=Object.keys(gpN).map(k=>`<button type="button" data-gk="${k}" aria-pressed="${gk===k}" class="${gk===k?'on':''}"><b>${gpN[k]}</b></button>`).join('');
 $('gpt').innerHTML=`<div class="gth"><b>⛽ 中油最新油價</b><span>每天自動檢查</span></div><div class="gtr">${Object.keys(gpN).map(k=>`<button type="button" data-gt="${k}" aria-label="用 ${gpF[k]} ${GP.p[k]} 元估算"><i>${gpN[k]}</i><b>${GP.p[k].toFixed(1)}</b></button>`).join('')}</div><div class="gtd">${gpW()}</div>${gpOld()?`<div class="gta">${gpA}</div>`:''}`;
 $('gph').textContent=gk==='me'?'這是你自己填的。點上面的油種，就會換成中油牌價。':`已帶入上面的中油牌價${gpOld()?'，可能還不是最新的，請再確認一下':''}。跟你加的不一樣，可以直接改。`;calc()}
const gpSet=k=>{gk=k;try{localStorage.setItem('twtools:gask',k)}catch(_){}gpDraw()};
$('gpc').addEventListener('click',e=>{const b=e.target.closest('[data-gk]');if(b)gpSet(b.dataset.gk)});
$('gpt').addEventListener('click',e=>{const b=e.target.closest('[data-gt]');if(b){setMode('km');gpSet(b.dataset.gt)}});
$('price').addEventListener('input',()=>gpSet('me'));
setTimeout(()=>gpLoad(gpDraw),0);
"""
rep111(S111, "article", "<h3>油價要填多少？</h3><p>油價每週可能調整，請填出發當天加油站的牌價，算出來最準。</p>",
 "<h3>油價要自己查嗎？</h3><p>不用。按「用里程估算」，選 92、95、98 或柴油，就會自動帶入中油公告的牌價。中油通常週末公告，週一凌晨生效。我們每天自動檢查，畫面會寫最後檢查的時間；如果還沒更新到，也會提醒你。</p><h3>跟我加油的價格不一樣？</h3><p>台塑、其他加油站、自助加油或會員優惠，價格可能不同，直接改成你加的價格就好。油價資料來自台灣中油，在<a href=\"https://data.gov.tw/dataset/6339\" target=\"_blank\" rel=\"noopener\">政府資料開放平臺</a>公開。</p><h3>沒有過路費、停車費怎麼辦？</h3><p>空著就好，會當成 0 元。改任何一格，下面的結果都會馬上跟著變。</p>")
# 旅遊分帳：記油錢時，把當下的中油牌價一起記下來
k = [k for k in P111 if isinstance(P111[k], str) and '<details id="gasbox">' in P111[k]][0]
_h = P111[k]; _a = _h.index('<div class="kp" data-kp="gas"'); _b = _h.index('</details></div>', _a) + len('</details></div>'); _g = _h[_a:_b]
_m = re.search(r'<div class="row">.*?id="d_station".*?</div></div>', _g, re.S); assert _m and _g.count('id="gasmsg"') == 1
_ls = _m.group(0); _g = _g.replace(_ls, '')
_g = _g.replace('<details id="gasbox">', '<input type="hidden" id="d_oil" data-d="oil"><details id="gasbox">')
_g = _g.replace('</summary>', '</summary><div id="gpbox"><b class="gpl">⛽ 加哪一種油？</b><div class="gpc" id="gpc"></div><small class="hint" id="gph"></small><div class="gta" id="gpx" hidden></div></div><p class="sub" id="gpw" hidden></p>', 1)
_g = _g.replace('</details></div>', '<b class="gpl gpm">想多記一點？<small>可以不填</small></b>' + _ls + '</details></div>')
_g, _n = re.subn(r'<button type="button" class="ghost" id="gasfill">[^<]*</button> <span class="sub" id="gasmsg"></span>', '<div class="gam" id="gasmsg" role="status"></div>', _g); assert _n == 1
P111[k] = _h[:_a] + _g + _h[_b:]
P111["script"], _n = re.subn(r"\$\('gasfill'\)\.onclick=.*?calcForm\(\)\};\n", "", P111["script"], flags=re.S); assert _n == 1
rep111(P111, k, '<input id="gpr" inputmode="decimal" placeholder="看加油站牌價">', '<input id="gpr" inputmode="decimal" placeholder="例如 32.7">')
rep111(P111, "script", "gas:['liter','station']", "gas:['liter','station','oil']")
rep111(P111, "script", "A(f.liter,f.liter+' 公升');A(f.station);", "A(f.liter,f.liter+' 公升');A(f.station);A(f.oil,(/^自己/.test(f.oil)?'⛽ ':'⛽ 用中油牌價估算 ')+f.oil);")
P111["script"] = P111["script"].rstrip("\n") + _GPJ + r"""
// 直接填金額就不記油價；按「算好填進金額」才把用的油價記下來
let gk='95',gpMe=0,gpE='';try{const v=localStorage.getItem('twtools:gask');if(gpF[v])gk=v}catch(_){}
function gpDraw(){const tw=$('cur').value==='TWD',old=$('d_oil').value;$('gpbox').hidden=!tw;if(tw&&!gpMe)$('gpr').value=GP.p[gk];
 $('gpc').innerHTML=Object.keys(gpN).map(k=>`<button type="button" data-gk="${k}" aria-pressed="${!gpMe&&gk===k}" class="${!gpMe&&gk===k?'on':''}"><b>${gpN[k]}</b><small>${GP.p[k]} 元</small></button>`).join('');
 $('gph').textContent=`中油 ${gpD()} 起的牌價。加的價格不一樣，下面可以直接改。`;
 const x=$('gpx');x.hidden=!gpOld();if(gpOld())x.innerHTML=gpA;const w=$('gpw');w.hidden=!old||old!==gpE;w.textContent=old?`這筆記的是：${old}。重新估算才會換掉。`:''}
$('gpc').addEventListener('click',e=>{const b=e.target.closest('[data-gk]');if(!b)return;gk=b.dataset.gk;gpMe=0;try{localStorage.setItem('twtools:gask',gk)}catch(_){}gpDraw()});
$('gpr').addEventListener('input',()=>{gpMe=1;gpDraw()});$('cur').addEventListener('change',()=>{if(kind==='gas'){$('d_oil').value='';$('gpr').value='';gpMe=0;gpDraw();gpAuto()}});
// 里程、油耗、油價都有了就自動填進金額；換油種、改數字也跟著變
let gaV=0;function gpAuto(){const km=num('gkm'),ef=num('geff'),pr=num('gpr'),tw=$('cur').value==='TWD',m=$('gasmsg');
 if(km>0&&ef>0&&pr>0){const v=Math.round(km/ef*pr);gaV=v;$('am').value=v;if(!$('it').value.trim())$('it').value='油錢';if(tw){gpE='';$('d_oil').value=gpS(gpMe?'':gk,pr);const w=$('gpw');w.hidden=true}m.innerHTML=`約 ${fmt(km/ef,1)} 公升，<b>${fmt(v)} ${tw?'元':CS[$('cur').value]||''}</b><br>✓ 已自動填進上面的金額`;m.className='gam ok';calcForm()}
 else{if(gaV&&nv($('am').value)===gaV){$('am').value='';$('d_oil').value='';calcForm()}gaV=0;m.textContent=km||ef?'里程和油耗都填好，就會自動算出金額。':'填里程和油耗，金額會自動算好。';m.className='gam'}}
['gkm','geff','gpr'].forEach(i=>$(i).addEventListener('input',gpAuto));$('gpc').addEventListener('click',e=>{if(e.target.closest('[data-gk]'))gpAuto()});
// 自己改了金額，就不是估算的了
$('am').addEventListener('input',()=>{if(kind!=='gas')return;gaV=0;const m=$('gasmsg');if(m.classList.contains('ok')){m.textContent='金額你自己改過了，會用你填的。';m.className='gam'}if($('d_oil').value){$('d_oil').value='';gpDraw()}});
{const o=setKind;setKind=function(k){const w=kind;o(k);if(k==='gas'&&w!=='gas'){$('gasbox').open=false;$('d_oil').value='';$('gpr').value='';$('gkm').value='';gpMe=gaV=0;gpDraw();gpAuto()}else if(k!=='gas')$('d_oil').value=''}}
{const o=loadExtra;loadExtra=function(x){const r=o(x);if(kind==='gas'){const d=dOf(x),f=d?d.f:{};$('d_oil').value=gpE=f.oil||'';$('gasbox').open=!!(f.liter||f.station||f.oil);$('gkm').value='';gaV=0;gpDraw();gpAuto()}return r}}
gpLoad(gpDraw);
"""
CSS += """
.gam{background:var(--bg);border-radius:12px;padding:12px 14px;font-size:16px;line-height:1.6}.gam.ok{background:var(--accent-soft,#e6f5ef)}.gam b{font-size:19px}.gpm{border-top:1px solid var(--line);padding-top:14px}.gpm small{font-weight:400;margin-left:8px;opacity:.75}
#gpbox{margin-bottom:14px}.gpl{display:block;margin:14px 0 8px;font-size:16px}.gpc{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:12px}.gpc button{min-height:60px;padding:6px 2px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.3}.gpc button b{font-size:18px}.gpc button small{font-size:14px;color:inherit;opacity:.85}.gpt{background:linear-gradient(135deg,#123c5e,#1971c2);color:#fff;border-radius:16px;padding:14px;margin:0 0 16px}.gth{display:flex;justify-content:space-between;align-items:center;gap:8px}.gth b{font-size:19px}.gth span{font-size:13px;background:rgba(255,255,255,.2);border-radius:99px;padding:3px 10px;white-space:nowrap}.gtr{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:10px 0}.gtr button{background:rgba(255,255,255,.14);color:#fff;border:0;border-radius:12px;padding:8px 2px;min-height:68px;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.2}.gtr i{font-style:normal;font-size:15px}.gtr b{font-size:23px}.gtd{font-size:14px}.gta{background:#fff4e0;color:#5c3a00;border-radius:12px;padding:10px 12px;margin-top:10px;font-size:15px;line-height:1.5}.gta b{display:block}.gta a{color:#0b5394}
#gpc:not(:has(small)) button{min-height:48px}.gpc button.on{background:var(--accent);border-color:var(--accent);color:#fff}
"""

_q = [k for k in P111 if isinstance(P111[k], str) and "<h3>油錢怎麼記？</h3>" in P111[k]][0]
P111[_q], _n = re.subn(r"<h3>油錢怎麼記？</h3><p>.*?</p>", "<h3>油錢怎麼記？</h3><p>有加油收據最簡單：按「⛽ 油錢」，填這趟加油的總金額就好。沒有收據的話，點開「沒有收據？用里程估算油錢」，選加哪一種油，會自動帶入中油最新牌價，再填里程和油耗，金額就會自動算好。用的油價會一起記在那筆花費裡；加的價格不一樣，也可以自己改。想讓駕駛免付，就把駕駛從「分給誰」取消。</p>", P111[_q], flags=re.S); assert _n == 1

rep111(S111, "body", '<input id="toll" inputmode="decimal" value="0">', '<input id="toll" inputmode="decimal" placeholder="沒有就空著" data-opt>')
rep111(S111, "body", '<input id="park" inputmode="decimal" value="0">', '<input id="park" inputmode="decimal" placeholder="沒有就空著" data-opt>')
