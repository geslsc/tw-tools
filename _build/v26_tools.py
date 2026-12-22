# -*- coding: utf-8 -*-
# v26：旅遊分帳——旅程設定「去哪裡」：決定預設幣別與匯率；國內就把外幣選單收起來
# 設定存成一筆固定 id 的特殊紀錄（id:'cfg'，d.cc 幣別、d.cr 匯率），共編會同步，Firestore 規則不用改
S26 = {t["slug"]: t for t in TOOLS}["split"]
def rep26(k, a, b, n=1):
    assert S26[k].count(a) == n, (S26[k].count(a), a[:90])
    S26[k] = S26[k].replace(a, b)

_PL = [("TWD", "🇹🇼 國內"), ("JPY", "🇯🇵 日本"), ("KRW", "🇰🇷 韓國"), ("THB", "🇹🇭 泰國"), ("USD", "🇺🇸 美國"), ("EUR", "🇪🇺 歐洲")]
rep26("body", '<button type="button" class="ghost" id="rentrip">改名</button>', '<button type="button" class="ghost" id="rentrip">⚙️ 設定</button>')
rep26("body", '<div style="flex-basis:100%"><span id="ctag"></span></div>', '<div style="flex-basis:100%"><span id="tcur" class="tcur"></span> <span id="ctag"></span></div>')
a = S26["body"].index('<div id="renbox"'); b = S26["body"].index("</div></div>", a) + len("</div></div>")
S26["body"] = S26["body"][:a] + '''<div id="renbox" class="tripset" style="display:none">
<label for="tripname">旅程名稱</label><input id="tripname" maxlength="20" placeholder="例如 2027 墾丁三天兩夜">
<label style="margin-top:12px">這趟去哪裡？</label><div class="chips" id="tcs">''' + "".join(f'<button type="button" data-tc="{c}">{n}</button>' for c, n in _PL) + '''<select id="tcmore" aria-label="其他國家"></select></div>
<div id="tcrate"><div class="fxr"><span id="tcu"></span><input id="tcr" inputmode="decimal" maxlength="10" autocomplete="off" aria-label="換錢的匯率"><span>台幣</span><small>填你換錢的匯率，之後每一筆都會自動帶入。不填就用當天的市場匯率。</small></div></div>
<div style="display:flex;gap:8px"><button type="button" id="saveren">儲存</button><button type="button" class="plain" id="setcancel">取消</button></div></div>''' + S26["body"][b:]
CSS += """
/* ---- v26 旅程設定 ---- */
.tripset{background:#fff;border:1.5px solid var(--th);border-radius:14px;padding:14px;margin:-6px 0 14px}
.tripset .chips{margin:4px 0 12px}.tripset .chips select{width:auto;max-width:100%;border-radius:999px;padding:8px 12px;font-size:15px;min-height:40px;background:#fff}.tripset .chips select.on{border-color:var(--accent);color:var(--accent);background:var(--accent-soft)}
.tcur{display:inline-block;font-size:13px;font-weight:700;background:#fff;color:var(--th);border-radius:999px;padding:3px 10px;cursor:pointer}
#splitapp.nofx .cursel{display:none}#splitapp.nofx .amw{position:relative}#splitapp.nofx .amw input{padding-right:56px}
#splitapp.nofx .amw::after{content:"元";position:absolute;right:10px;top:50%;transform:translateY(-50%);font-size:14px;font-weight:700;color:var(--th);background:var(--th-soft);border-radius:8px;padding:2px 8px;pointer-events:none}
"""
# ---------- 資料
rep26("script", "const FUND='fund',", "const CFG='cfg',isCfg=x=>x.id===CFG;\nconst FUND='fund',")
rep26("script", "m:r.m?1:0,g:typeof", "m:r.m?1:0,cc:typeof r.cc==='string'&&own(CX,r.cc)?r.cc:'',cr:+r.cr>0?+r.cr:0,g:typeof")
rep26("script", "function defCur(){const S=T(),x=byT(S.exp).find(x=>!isPay(x));if(x)return curOf(x);let z=''", r"""const TCP=Object.assign({TWD:'🇹🇼 國內',JPY:'🇯🇵 日本',KRW:'🇰🇷 韓國',THB:'🇹🇭 泰國',USD:'🇺🇸 美國',EUR:'🇪🇺 歐洲',CNY:'🇨🇳 中國',HKD:'🇭🇰 香港',SGD:'🇸🇬 新加坡',MYR:'🇲🇾 馬來西亞',VND:'🇻🇳 越南',GBP:'🇬🇧 英國',AUD:'🇦🇺 澳洲'},Object.fromEntries(XCUR.map(c=>[c[0],String(c[4]||c[1]).split(' ')[0]])));
const cfgOf=S=>{const x=S.exp.find(isCfg),d=x&&dOf(x);return d&&d.cc?{c:d.cc,r:d.cr,t:x.t||0}:null};
function opSetTrip(c,r){const S=T(),x={item:'⚙️ 旅程設定',amt:0,by:CFG,to:[CFG],t:Date.now(),d:JSON.stringify({cc:c,cr:c==='TWD'?0:r||0})};S.exp=[...S.exp.filter(e=>!isCfg(e)),Object.assign({id:CFG},x)];curTouched=false;if(!editId){setCur(c)}draw();
 if(S.cloud)return cloud().then(()=>tripRef().collection('exp').doc(CFG).set(x)).catch(fail('smsg'));return Promise.resolve()}
// 預設幣別：旅程設定優先；沒設定過就看手機在哪個時區
function defCur(){const S=T(),g=cfgOf(S);if(g)return g.c;let z=''""")
rep26("script", "const m=L.find(x=>dOf(x).m);if(m)return", "const m=L.find(x=>dOf(x).m),g=cfgOf(T());if(g&&g.c===c&&g.r>0&&(!m||g.t>=(m.t||0)))return {v:g.r,m:0,n:'旅程設定的匯率，可以改'};if(m)return")
rep26("script", "const ex=S.exp.filter(x=>!isPay(x)&&!isFund(x)),rc=refOf(S)", "const ex=S.exp.filter(x=>!isPay(x)&&!isFund(x)&&!isCfg(x)),rc=refOf(S)", 2)
rep26("script", "$('list').innerHTML=S.exp.map(x=>{if(!isFund(x))", "$('list').innerHTML=S.exp.map(x=>{if(isCfg(x))return '';if(!isFund(x))")
rep26("script", "（${t.exp.length} 筆）", "（${t.exp.filter(x=>!isCfg(x)).length} 筆）")
# ---------- 畫面
rep26("script", "function drawFund(){const S=T(),", "function drawWhere(){const S=T(),c=defCur();$('tcur').textContent=`${TCP[c]||CX[c].n}・${CX[c].n}`;$('splitapp').classList.toggle('nofx',c==='TWD'&&curNow()==='TWD'&&$('fcur').value==='TWD'&&!S.exp.some(x=>curOf(x)!=='TWD'))}\nfunction drawFund(){drawWhere();if(!rateTouched&&!editId&&!$('am').value&&curNow()!=='TWD')fillRate();const S=T(),")
i = S26["script"].index("$('newtrip').onclick="); j = S26["script"].index("$('tripname').addEventListener('keydown'", i)
S26["script"] = S26["script"][:i] + r"""// ---------- 旅程設定：名稱、去哪裡、匯率
let tcSel='TWD',tcNew=false;
$('tcmore').innerHTML='<option value="">🌏 其他國家…</option>'+[...CUR,...XCUR].filter(c=>!document.querySelector(`#tcs [data-tc="${c[0]}"]`)).map(c=>`<option value="${c[0]}">${TCP[c[0]]}（${CX[c[0]].n}）</option>`).join('');
function tcPick(c,keep){tcSel=c;let hit=false;document.querySelectorAll('#tcs [data-tc]').forEach(b=>{const on=b.dataset.tc===c;hit=hit||on;b.classList.toggle('on',on)});$('tcmore').value=hit?'':c;$('tcmore').classList.toggle('on',!hit);
 $('tcrate').style.display=c==='TWD'?'none':'';$('tcu').textContent=`1 ${CX[c].n} ＝`;if(!keep)$('tcr').value='';$('tcr').placeholder=FXD&&FXD.r&&FXD.r[c]>0?'例如 '+rf(FXD.r[c]):'可不填';if(c!=='TWD'&&!FXD)loadFxD().then(()=>{if(tcSel===c&&FXD&&FXD.r[c]>0)$('tcr').placeholder='例如 '+rf(FXD.r[c])})}
function openSet(isNew){const g=cfgOf(T()),c=defCur();tcNew=!!isNew;$('renbox').style.display='block';$('tripname').value=isNew?'':T().name;$('tcr').value=g&&g.r?g.r:'';tcPick(c,1)}
const closeSet=()=>{$('renbox').style.display='none'};
$('tcs').onclick=e=>{const c=e.target.dataset.tc;if(c)tcPick(c)};$('tcmore').onchange=()=>{if($('tcmore').value)tcPick($('tcmore').value)};$('setcancel').onclick=closeSet;$('tcur').onclick=()=>openSet();
$('newtrip').onclick=()=>{const t=newTrip('新旅程 '+(D.trips.length+1));D.trips.unshift(t);D.cur=t.id;resetForm();sel=new Set();stopSync();draw();openSet(true);goField($('tripname'))};
$('rentrip').onclick=()=>{if($('renbox').style.display==='none')openSet();else closeSet()};
const doRen=()=>{const v=$('tripname').value.trim().slice(0,20),g=cfgOf(T()),r=tcSel==='TWD'?0:nv($('tcr').value);closeSet();if(!g||g.c!==tcSel||g.r!==r)opSetTrip(tcSel,r);if(v&&v!==T().name)opRenameTrip(v);else draw()};
$('saveren').onclick=doRen;""" + S26["script"][j:]
rep26("script", "$('trip').onchange=()=>{", "$('trip').onchange=()=>{closeSet();")
rep26("article", "<li><b>每趟旅遊開一本帳</b>：按「＋ 新旅程」幫這趟取名字，例如「2027 墾丁三天兩夜」。", "<li><b>每趟旅遊開一本帳</b>：按「＋ 新旅程」幫這趟取名字，再選要去哪裡，例如日本，之後記帳就會自動用日圓。")
rep26("article", "<p>在金額旁邊選幣別，填當地的金額就好。", "<p>開新旅程時選「這趟去哪裡」，記帳就會自動用當地的錢；已經開好的旅程，按「⚙️ 設定」也能改。某一筆要用別的幣別，在金額旁邊換就好。")
