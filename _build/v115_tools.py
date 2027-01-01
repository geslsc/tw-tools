# v115：換分類看得到、猜到放錯類會提醒；比價格的種類跟記價格一樣；手機按住刪除鍵
def rep115(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep115("'電視','咖啡機'].includes(k)&&gpS(1).has('家電')&&!gpS(1).has(k)?'家電':k", "'電視','咖啡機'].includes(k)&&gpS(1).has('家電')&&!gpS(1).has(k)&&!H.some(h=>h.kd===k)?'家電':k")
# 修改時也能換分類
rep115("if(!x||!n||!(x.nu||x.dr)||x.ks==='住宿'&&!$('rks'))return;", "const ed=x&&!x.nu&&!x.dr;if(!x||!n||ed&&(!H.some(h=>h.id===x.id)||kX(x)==='住宿')||x.ks==='住宿'&&!$('rks'))return;")
rep115("${kdE(k)} 排進「${esc(k)}」${c?", "${kdE(k)} ${ed?'分在':'排進'}「${esc(k)}」${c?")
rep115("</span>${x.pid&&prodOf(x.pid)?'':`<label class=\"rks\">", "</span>${x.pid&&prodOf(x.pid)&&!ed?'':`<label class=\"rks\">")
# 比價格：種類改用記價格那一份
rep115("scG=()=>SGP.map(", "scG=()=>ckG(),scGo=()=>SGP.map(")
rep115("function drawScenes(){if(scMore", "var CKB='';function drawScenes(){if(CKB&&ckCard())return;if(scMore")
rep115("""class="${S.sc===s.id?'on':''}">${s.e} ${SN[s.id]||s.n}</button>`).join('')+(one1""", """class="${S.sc===s.id?'on':''}">${one1&&S.ck?S.cke+' '+esc(S.ck):s.e+' '+(SN[s.id]||s.n)}</button>`).join('')+(one1""")
rep115("$('tip').textContent='💡 '+s.tip}\n", "$('tip').textContent='💡 '+s.tip;if(S.ck&&!CKT.has(S.sc))$('tip').style.display='none'}\nvar CKT=new Set(['tissue','wash','skin','mask','supp','diaper','egg','rice','pet','coffee','book','ticket']);\n")
rep115("scOpen=scMore=false;const s=SC.find(x=>x.id===bt.dataset.s);if(!s)return;", "if(ckTap(bt))return;scOpen=scMore=false;const s=SC.find(x=>x.id===bt.dataset.s);if(!s)return;S.ck='';")
rep115("rec.pid=pidOk(x.pid,r1.g,x.id)||pidFind(rec.n,r1.g,x.id)||x.id;{const k=kdSet(rec.pid);if(k)rec.kd=k}", "rec.pid=pidOk(x.pid,r1.g,x.id)||pidFind(rec.n,r1.g,x.id)||x.id;{const k=kdSet(rec.pid)||(S.ck&&rec.n&&!kdG(rec.n)?S.ck:'');if(k)rec.kd=k}")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v115_ui.js"), encoding="utf-8").read()
CSS += """
.pkd{display:flex;align-items:center;gap:10px;margin:0 0 16px;padding:7px 7px 7px 14px;border-radius:13px;background:#f1f6f3;font-size:16px}.pkd span{flex:1;min-width:0}.pkd button{flex:none;min-height:44px;margin:0;padding:6px 14px;font-size:15.5px;background:#fff}
.lks{margin:-4px 0 12px;padding:12px 14px;border:1px solid #f0d9a8;border-radius:14px;background:#fff8e6;font-size:15.5px;line-height:1.55}.lks div{display:flex;gap:8px;margin-top:9px}.lks button{min-height:46px;margin:0;font-size:15.5px}.lks button:first-child{flex:1}
.kg1{margin:0 0 12px;padding:13px 14px;border-radius:14px;background:#fff8e6;border:1px solid #f0d9a8}.kg1 button{width:100%;margin:8px 0 0;min-height:50px}
.scenes .ckf{width:100%;margin:0 0 4px}.scenes .ckf input{width:100%}.scenes .ckf .dlc{margin:9px 0 0}.scenes .kgx{width:100%}
.ckc{width:100%;text-align:left}.ckc b{display:block;font-size:18px;margin:2px 0 4px}.ckc p{margin:0 0 12px;font-size:16px;line-height:1.55}.ckc button{width:100%;min-height:52px;margin:0 0 9px;font-size:16.5px}
.scenes .ckc button:first-of-type{background:var(--accent);border-color:var(--accent);color:#fff}.scenes .ckc button.plain{border:0;background:none;min-height:44px;margin:0;color:var(--muted)}
#vcmp.ckon #tip,#vcmp.ckon .wh .u,#vcmp.ckon #ugs,#vcmp.ckon #dd,#vcmp.ckon #additem,#vcmp.ckon #items,#vcmp.ckon #clritems,#vcmp.ckon #tzb,#vcmp.ckon #out,#vcmp.ckon #umsg,#vcmp.ckon .wh>.t{display:none!important}
#clx{position:absolute;z-index:3;width:44px;height:44px;min-height:0;margin:0;padding:0;border:0;background:none;display:grid;place-items:center;touch-action:manipulation}#clx[hidden]{display:none}#clx i{width:24px;height:24px;border-radius:50%;background:#8a938e;color:#fff;font:700 14px/24px sans-serif;text-align:center}
"""
# 抬頭跟其他工具一樣大，三個小標籤一直都在
CSS = re.sub(r"\.has \.pagehead\{[^}]*\}|\.has \.pagehead \.ico\{[^}]*\}|body\.first \.pagehead\{[^}]*\}|body\.first \.pagehead \.ico\{[^}]*\}|body\.first \.pagehead \.ico svg\{[^}]*\}|body\.first \.pagehead h1\{[^}]*\}", "", CSS)

CSS += "table.sevd{display:table;width:100%;table-layout:fixed}table.sevd tr{display:table-row}table.sevd td,table.sevd td:first-child{white-space:normal!important;overflow:visible!important;text-overflow:clip!important;max-width:none!important;overflow-wrap:anywhere;vertical-align:top}table.sevd td:first-child{width:38%}"
