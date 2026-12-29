# v90：每個工具自己的頁面也看得到更新（從桌面圖示直接進來的人）。只列這個工具的，看過就不再出現
import hashlib as _h90
_a90 = post36
def post36():
    _a90()
    by = {}
    for d, s, t, x in NEWS:
        if s != "home": by.setdefault(s, []).append((d, t.replace("比價群組", "同類排行"), x.replace("比價群組", "同類排行")))
    for s, L in by.items():
        p = os.path.join(OUT, s + ".html"); h = open(p, encoding="utf-8").read(); nid = _h90.sha1(L[0][1].encode()).hexdigest()[:8]
        data = {"unit-price": "twtools:uph", "split": "twtools:trips"}.get(s, "")
        a = '<nav><a href="index.html">全部工具</a></nav>'; assert h.count(a) == 1
        h = h.replace(a, '<nav class="tnav"><button type="button" class="bell" id="tnl" aria-label="最近更新">🔔<span> 更新</span></button><a href="index.html">全部工具</a></nav>')
        rows = "".join(f'<div class="nw th-{s}"><span><small>{d}</small><b>{t}</b><span>{x}</span></span></div>' for d, t, x in L[:10])
        n = sum(1 for z in L if z[0] == L[0][0]); more = f"，還有 {n-1} 項" if n > 1 else ""
        bar = f'<button type="button" class="nbar" id="tnb" hidden><span class="nt">NEW</span><span>{L[0][1]}{more}</span><i>看更新 ›</i></button>'
        b = '<div class="card">'; assert b in h; h = h.replace(b, bar + b, 1)
        js = """<div class="nwrap" id="tnw" hidden><div class="nsheet" role="dialog" aria-modal="true" aria-labelledby="tnh"><div class="nhd"><h2 id="tnh">🔔 最近更新</h2><button type="button" id="tnx" aria-label="關閉">✕</button></div>__R__</div></div>
<script>/*v90*/(function(){var $=function(i){return document.getElementById(i)},g=function(k){try{return localStorage.getItem(k)}catch(e){return null}},w=function(k,v){try{localStorage.setItem(k,v)}catch(e){}},K='twtools:nw:__S__',V='__V__',D='__D__',l=null,o=g(K),d=D&&g(D),old=o!==null||d&&d.length>4,seen=o===V||g('twtools:news')==='__N__';
if(!seen&&!old){if(D)w(K,V);seen=true}if(!seen){$('tnb').hidden=false;$('tnl').insertAdjacentHTML('beforeend','<i class="rd"></i>')}
function done(){w(K,V);$('tnb').hidden=true;var r=$('tnl').querySelector('.rd');if(r)r.remove()}
function op(){l=document.activeElement;$('tnw').hidden=false;document.body.style.overflow='hidden';done();$('tnx').focus()}function cl(){$('tnw').hidden=true;document.body.style.overflow='';if(l&&l.offsetParent)l.focus()}
$('tnl').onclick=$('tnb').onclick=op;$('tnx').onclick=cl;$('tnw').onclick=function(e){if(e.target===this)cl()};document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!$('tnw').hidden)cl()})})()</script>"""
        for k, v in (("__R__", rows), ("__S__", s), ("__V__", nid), ("__D__", data), ("__N__", NEWS_ID)): js = js.replace(k, v)
        assert h.count("</body>") == 1; h = h.replace("</body>", js + "</body>"); open(p, "w", encoding="utf-8").write(h)
CSS += """
.tnav{display:flex;align-items:center;gap:12px}.tnav .bell{white-space:nowrap}#tnb[hidden],#tnw[hidden]{display:none}#tnb{margin:0 0 12px}#tnw .nw{border-top:1px solid var(--line)}#tnw{z-index:60}.first #tnb{display:none}@media(max-width:374px){.tnav .bell span{display:none}}@media(max-width:374px){.tnav{gap:7px}.tnav .bell{padding:6px 9px}.tnav a{font-size:14px;white-space:nowrap;padding:0}.top:has(.tnav) .brand{font-size:16px;gap:7px}}
"""
