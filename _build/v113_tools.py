# v113：各點各的，沒填總金額就自動加總
S113 = {t["slug"]: t for t in TOOLS}["split"]
def rep113(k, a, b, n=1):
    assert S113[k].count(a) == n, (S113[k].count(a), a[:90]); S113[k] = S113[k].replace(a, b)
_k = [k for k in S113 if isinstance(S113[k], str) and '<div id="parts"></div>' in S113[k]][0]
rep113(_k, '<div id="parts"></div>', '<div id="parts"></div><div class="aum" id="aum" role="status"></div>')
rep113(_k, 'id="solo">各點各的</button>', 'id="solo">各點各的，幫我加總</button>')
rep113("script", "function calcForm(){btnT();", """// 各點各的：總金額空著就自動加總；自己填了總金額就不動它。auV 是自動填進去的數字
let auV='';
function auSum(){if(!parts.some(p=>p.o))return 0;const c=curNow(),s=realParts().reduce((a,p)=>a+p.a,0),rt=Math.min(100,Math.max(0,nv($('svrate').value)));return rdc(kind==='meal'&&sv==='in'?s*(100+rt)/100:s,c)}
function auFill(){const a=$('am'),n=$('aum'),v=auSum(),auSolo=parts.some(p=>p.o);if(auV&&a.value!==auV)auV='';
 if((auV||!a.value.trim())&&document.activeElement!==a){a.value=auV=v>0?String(v):''}
 a.classList.toggle('au',!!auV);['sharelab','sharers'].forEach(i=>$(i).style.display=auV||auSolo&&!a.value.trim()?'none':'');if(!auV){n.innerHTML='';return}
 const S=T(),no=parts.filter(p=>p.o&&!(nv(p.a)>0)).map(p=>mName(S,[...p.to][0]));
 n.innerHTML=`✓ 總金額自動加好了：<b>${mon(v,curNow())}</b>${no.length?`<br>${no.map(esc).join('、')}還沒填，先算 0 元`:''}<small>有一起吃的菜？把最上面的金額改成帳單總金額，多的會自動平分。</small>`}
function calcForm(){auFill();btnT();""")
rep113("script", "還多，請檢查一下。`;return}", "還多，請檢查一下。`;if(parts.some(p=>p.o))c.insertAdjacentHTML('beforeend',`<br><button type=\"button\" class=\"ghost\" data-aufix=\"1\">總金額改成 ${mon(auSum(),F.c)}</button>`);return}")
rep113("script", "${s.length?`<br>分開算 ${mon(sp,F.c)}，剩下 ${mon(Math.max(0,F.b-sp),F.c)} 平分${F.sv", "${s.length&&(F.b-sp>.5||F.sv)?`<br>分開算 ${mon(sp,F.c)}${F.b-sp>.5?`，剩下 ${mon(F.b-sp,F.c)} 平分`:''}${F.sv")
rep113("script", "function clearExtra(){clearShort();", "function clearExtra(){if(auV&&$('am').value===auV)$('am').value='';auV='';clearShort();")
# 修改以前記的：總金額剛好等於大家加起來的，就繼續自動加總
rep113("script", "if(d.e)$('am').value=d.e;drawParts()}", "if(d.e)$('am').value=d.e;if(d.e&&auSum()===d.e)auV=$('am').value;drawParts()}")
rep113("script", "$('am').addEventListener('input',calcForm);", "$('am').addEventListener('input',calcForm);$('am').addEventListener('blur',()=>{if(!$('am').value.trim())calcForm()});\n$('calc').addEventListener('click',e=>{if(e.target.dataset.aufix){$('am').value=auV=String(auSum());calcForm()}});")
_q = [k for k in S113 if isinstance(S113[k], str) and "<h3>餐點是各點各的怎麼辦？</h3>" in S113[k]][0]
S113[_q], _n = re.subn(r"<h3>餐點是各點各的怎麼辦？</h3><p>.*?</p>", "<h3>餐點是各點各的怎麼辦？</h3><p>按「🍜 餐費」，再按「各點各的，幫我加總」，每個人會有自己的一格，填他點了多少錢就好，總金額會自動加起來。有一起吃的小菜，就把上面的金額改成帳單總金額，多出來的會由大家平分。</p>", S113[_q]); assert _n == 1
CSS += """
#partbox{margin-top:12px}.aum{margin:0 0 10px;font-size:15px;color:var(--accent)}.aum:empty{display:none}.aum small{display:block;margin-top:2px;font-size:14px;color:var(--muted)}#am.au{border-color:#0f7a5a;background:#eef8f3;font-weight:700}.calc.bad .ghost{margin-top:8px}
"""
