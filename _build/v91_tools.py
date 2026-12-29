# v91：旅遊分帳也能加其他幣別、自己取名填匯率（跟比價筆記同一套）。自己取的名字直接當代號「~名字」，一起記的朋友也看得到
def rep91(a, b, n=1): rep50("script", a, b, n)
rep91("const rdc=(v,c)=>{", """const okC=c=>{if(own(CX,c))return true;if(!/^~[^<>&"'`\\\\]{1,12}$/.test(c)&&!/^[A-Z]{3}$/.test(c))return false;const n=c.replace('~','');CX[c]={n,s:n+' ',d:2};return true},cuC=c=>c[0]==='~';
const optC=c=>{if(okC(c))['cur','fcur','tcmore'].forEach(k=>{const s=$(k),m=s.querySelector('[value=__more]');if(m&&![...s.options].some(o=>o.value===c)&&!(k==='tcmore'&&document.querySelector(`#tcs [data-tc="${c}"]`)))m.insertAdjacentHTML('beforebegin',`<option value="${c}">${k==='tcmore'?cPl(c):CX[c].n}</option>`)})};
const cPl=c=>own(TCP,c)?`${TCP[c]}（${CX[c].n}）`:CX[c].n;
const rdc=(v,c)=>{""")
rep91("own(CX,r.c)", "okC(r.c)"); rep91("own(CX,r.cc)", "okC(r.cc)"); rep91("own(CX,r.pc)", "okC(r.pc)")
rep91("""`<optgroup label="常用">${CUR.map(o).join('')}</optgroup><optgroup label="其他">${XCUR.map(o).join('')}</optgroup>`""", """CUR.map(o).join('')+'<option value="__more">＋ 其他幣別…</option>'""")
rep91("return {v:0,m:0,n:fxBusy?", "if(cuC(c))return {v:0,m:0,n:'填 1 塊等於多少台幣，下一筆會自動帶入'};return {v:0,m:0,n:fxBusy?")
rep91("function fillRate(){const c=curNow();", "const cuL={};\nfunction fillRate(){const c=curNow();cuL.cur=c;")
rep91("function setCur(c){$('cur').value=c;", "function setCur(c){optC(c);acShut('cur');$('cur').value=c;")
rep91("function fillFRate(){const c=$('fcur').value||'TWD';", "function fillFRate(){const c=$('fcur').value||'TWD';cuL.fcur=c;")
rep91("$('fcur').value=L?curOf(L):defCur();", "{const c=L?curOf(L):defCur();optC(c);acShut('fcur');$('fcur').value=c}")
rep91("[...CUR,...XCUR].filter(c=>!document.querySelector(`#tcs [data-tc=\"${c[0]}\"]`)).map(c=>`<option value=\"${c[0]}\">${TCP[c[0]]}（${CX[c[0]].n}）</option>`).join('');", "CUR.filter(c=>!document.querySelector(`#tcs [data-tc=\"${c[0]}\"]`)).map(c=>`<option value=\"${c[0]}\">${cPl(c[0])}</option>`).join('')+'<option value=\"__more\">＋ 找更多國家、幣別…</option>';")
rep91("function tcPick(c,keep){tcSel=c;", "function tcPick(c,keep){tcSel=c;cuL.tcmore=c;optC(c);acShut('tcmore');")
rep91(":'可不填';", ":cuC(c)?'例如 1.5':'可不填';")
rep91("$('tcu').textContent=`1 ${CX[c].n} ＝`;", "$('tcu').textContent=`1 ${CX[c].n} ＝`;$('tcrate').querySelector('small').textContent=cuC(c)?'填 1 塊等於多少台幣，之後每一筆都會自動帶入。':'填你換錢的匯率，之後每一筆都會自動帶入。不填就用當天的市場匯率。';")
rep91("$('tcmore').onchange=()=>{", "$('tcmore').onchange=()=>{if(acAsk('tcmore'))return;")
rep91("$('cur').onchange=()=>{", "$('cur').onchange=()=>{if(acAsk('cur'))return;")
rep91("$('fcur').onchange=()=>{", "$('fcur').onchange=()=>{if(acAsk('fcur'))return;acShut('fcur');")
rep91("$('tcur').textContent=`${TCP[c]||CX[c].n}・${CX[c].n}`;", "$('tcur').textContent=own(TCP,c)?`${TCP[c]}・${CX[c].n}`:'🌏 '+CX[c].n;S.exp.forEach(x=>{const k=curOf(x);if(k!=='TWD')optC(k)});")
rep91("function setCur(c){", """// 加其他幣別的小視窗：旅程設定、記一筆、收公費共用
const acBox={cur:'fxr',fcur:'ffxr',tcmore:'tcrate'};
function acShut(k){const o=$('ac_'+k);if(o)o.remove()}
function acAsk(k){const s=$(k);if(s.value!=='__more')return false;const v=cuL[k]||'TWD';s.value=[...s.options].some(o=>o.value===v)?v:'';if($('ac_'+k)){acShut(k);return true}
 $(acBox[k]).insertAdjacentHTML('beforebegin',`<div class="addcur" id="ac_${k}"><label style="margin-top:0">${k==='tcmore'?'這趟去哪個國家？':'要新增哪個幣別？'}</label><input placeholder="打國家或幣別，例如 捷克、克朗、CZK" maxlength="20" autocomplete="off" aria-label="搜尋幣別"><div class="acl"></div><p style="margin:8px 0 0"><button type="button" class="plain" data-acx>取消</button></p></div>`);
 const d=$('ac_'+k),q=d.querySelector('input'),l=()=>{const t=q.value.trim(),Q=t.toUpperCase(),all=[...CUR,...XCUR].filter(c=>c[0]!=='TWD'),hit=(t?all.filter(c=>c[0].includes(Q)||c[1].includes(t)||(c[4]||TCP[c[0]]||'').includes(t)):XCUR).slice(0,8),n=acNm(t);
  d.querySelector('.acl').innerHTML=hit.map(c=>`<button type="button" data-acc="${c[0]}">${c[1]}（${c[0]}）</button>`).join('')+(/^[A-Z]{3}$/.test(Q)&&!own(CX,Q)&&FXD&&FXD.r&&FXD.r[Q]>0?`<button type="button" data-acc="${Q}">${Q}（有自動匯率）</button>`:'')+(n&&!hit.some(c=>c[1]===n)?`<button type="button" data-acself="1">✏️ 自己取名「${n}」，匯率自己填</button>`:t?'':'<span class="sub" style="align-self:center">清單上找不到的，也可以自己取名字、自己填匯率。</span>')};
 q.oninput=l;l();d.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.acx!==undefined){acShut(k);return}const n=acNm(q.value),c=b.dataset.acc||(n?'~'+n:'');if(!c)return;optC(c);acShut(k);
  if(k==='tcmore')tcPick(c);else{$(k).value=c;$(k).onchange()}if(cuC(c))goField($({cur:'rate',fcur:'frate',tcmore:'tcr'}[k]))};
 if(FXD===null||!FXD)loadFxD();goField(q);return true}
const acNm=t=>t.replace(/[<>&"'`\\\\~]/g,'').trim().slice(0,12);
function setCur(c){""")
CSS += """
#splitapp .addcur,#renbox .addcur{margin:10px 0 14px}
"""
