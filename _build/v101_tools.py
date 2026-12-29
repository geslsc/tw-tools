# v101：另外要付的錢有標籤、截圖一次選多張、訂房截圖幫忙填
def rep101(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep101("if(+x.xn>0&&d.fee)", "['xl','xr'].forEach(k=>{const v=String(x[k]||'').split('、').map(t=>t.trim().slice(0,10)).filter(t=>t&&!/[<>&\"]/.test(t)).slice(0,6).join('、');if(v&&o[k==='xl'?'xf':'xb'])o[k]=v});if(+x.xn>0&&d.fee)")
rep101("'xd','xn','ks'].map(k=>x[k]||'')", "'xd','xn','ks','xl','xr'].map(k=>x[k]||'')")
rep101("'hb','hc','hw','xd']", "'hb','hc','hw','xd','xl','xr']"); rep101("'hw','xd','xm','xn'],BD=", "'hw','xd','xm','xn','xl','xr'],BD=")
rep101("+r.xf?`另付 ＋${m0(+r.xf)}`:'',+r.xb?`拿回 －${m0(+r.xb)}`:''", "+r.xf?`${r.xl?esc(r.xl):'另付'} <span class=\"nb\">＋${m0(+r.xf)}</span>`:'',+r.xb?`${r.xr?esc(r.xr):'拿回'} <span class=\"nb\">－${m0(+r.xb)}</span>`:''")
rep101("o=>+o.r.xf?`＋${m0(+o.r.xf)}`:''", "o=>+o.r.xf?`＋${m0(+o.r.xf)}${xcT(o.r.xl)}`:''"); rep101("o=>+o.r.xb?`－${m0(+o.r.xb)}`:''", "o=>+o.r.xb?`－${m0(+o.r.xb)}${xcT(o.r.xr)}`:''")
rep101("function cTbl(L,sm){", "function xcT(v){return v?`<span class=\"tgs\">${String(v).split('、').map(t=>`<i>${esc(t)}</i>`).join('')}</span>`:''}\nfunction cTbl(L,sm){")
rep101("row('另外要付',+r.xf?`＋${m0(+r.xf)} 元`:'')", "row('另外要付',+r.xf?`＋${m0(+r.xf)} 元${xcT(r.xl)}`:'')"); rep101("row('會拿回',+r.xb?`－${m0(+r.xb)} 元`:'')", "row('會拿回',+r.xb?`－${m0(+r.xb)} 元${xcT(r.xr)}`:'')")
rep101("（有加上稅金等 ${m(+r.xf)}）", "（有加上${r.xl?esc(r.xl):'稅金等'} ${m(+r.xf)}）")
# 住宿也能從截圖開始；單張照片記得這是住宿
rep101("kd:k0.kd||'',day:k0.day||''", "kd:k0.kd||'',ks:k0.ks||'',hn:k0.hn||'',hp:k0.hp||'',hpn:k0.hpn||'',day:k0.day||''")
rep101("<b>不想打字？</b>用照片幫你填名稱和價格<div>", "<b>不想打字？</b><span class=\"rct\">用照片幫你填，截圖可以一次選好幾張</span><div>")
rep101("function recFill(id,v,force){", "var recFill=function(id,v,force){")
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v101_ui.js"), encoding="utf-8").read()
assert S56["body"].count('<input type="file" id="qf" accept="image/*" hidden>') == 1
S56["body"] = S56["body"].replace('<input type="file" id="qf" accept="image/*" hidden>', '<input type="file" id="qf" accept="image/*" multiple hidden>')
CSS = CSS.replace(",.stay .rcam{display:none!important}", ",.stay .rcam [data-ph=c]{display:none!important}")
CSS += """
.xcw{margin:9px 0 0}.xcw p{margin:0 0 7px;font-size:14px;color:#4a5852}.pbs .xcw .pqo button{min-height:42px;font-size:14.5px;padding:4px 12px}.tgs{display:flex;flex-wrap:wrap;gap:4px;margin-top:4px}.tgs i{font-style:normal;font-size:12.5px;font-weight:700;line-height:1.35;background:#fdf0d5;color:#6b4a00;border-radius:6px;padding:2px 7px}
#pqb{position:fixed;inset:0;z-index:200;background:rgba(20,30,26,.55);display:grid;place-items:center}#pqb div{background:#fff;color:#22332c;border-radius:16px;padding:18px 24px;font-size:17px;font-weight:700}
#pqh{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#eaf4fb;border-radius:14px;padding:8px 8px 8px 14px;margin:0 0 12px;font-size:16px;font-weight:700}#pqh small{display:block;font-weight:400;font-size:14px;color:#3f5160}.pbs #pqh button{flex:none;margin:0;min-height:44px;padding:0 14px;background:#fff;color:#0b5f45;border:1.5px solid #bcd9ca;font-size:15px}#srm{margin:0 0 11px;background:#fff;border-radius:11px;padding:9px 11px;font-size:14.5px;line-height:1.45;color:#0b5f45;font-weight:700}.pqx{margin-top:12px!important}
.tvs{margin:0 0 12px}.rkl{margin:0 0 4px}.rkl .rkn{font-style:normal;font-weight:700;flex:none;width:26px;height:26px;border-radius:50%;background:#e8efeb;color:#33443c;display:grid;place-items:center;font-size:14.5px}.rkl .win .rkn{background:#0f7a5a;color:#fff}
.nb{white-space:nowrap}
"""

_p101 = post36
def post36():
    _p101()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read()
    for a, b in [("<li><b>算完再比</b>：安裝費、", "<li><b>另外付的是什麼錢，也看得到</b>：填了多少錢之後，點一下「安裝費」「運費」「清潔費」這些標籤，放在一起比時就會寫出來。</li>\n<li><b>兩種看法隨時換</b>：放在一起比的時候，按「並排看」一項一項對照，按「排名看」就從便宜排到貴。</li>\n<li><b>算完再比</b>：安裝費、"),
                 ("<li><b>價格寫法不一樣也能比</b>", "<li><b>截圖可以一次選好幾張</b>：按「選截圖」把每一間的截圖一起選進來，會試著幫你填飯店名稱、價格、幾晚、有沒有早餐，你一張一張看對不對就好。全部存完會直接放在一起比。一次最多 10 張。</li>\n<li><b>價格寫法不一樣也能比</b>")]:
        assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)
