# v63：打開時自己看有沒有新版。剛打開還沒動就直接換新；已經在用就在上面出現一條，點了才換
import hashlib as _hl, json as _js, glob as _gl
_VJS = r"""<script>/*v63*/(function(){var V='@@',P='@P@',B=0,L=0,T=0;if(!/^https?:$/.test(location.protocol)||!window.fetch)return;
['pointerdown','keydown','input'].forEach(function(e){addEventListener(e,function(){T=1},{capture:true,passive:true})});
function go(v){try{sessionStorage.setItem('twtools:ver',P+v)}catch(e){}fetch(location.href.split('#')[0],{cache:'reload'}).catch(function(){}).then(function(){location.reload()})}
function bar(v){if(B)return;B=1;var b=document.createElement('button');b.type='button';b.id='newv';b.innerHTML='✨ 有新版本，<u>點這裡更新</u>';b.onclick=function(){b.disabled=true;b.textContent='更新中…';go(v)};document.body.appendChild(b)}
function ck(first){if(Date.now()-L<6e5)return;L=Date.now();fetch('ver.json?t='+L,{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){var v=j&&j[P],o='';if(!v||v===V)return;try{o=sessionStorage.getItem('twtools:ver')||''}catch(e){o=P+v}
if(first&&!T&&!location.hash&&Date.now()-S<5000&&o!==P+v&&![].some.call(document.querySelectorAll('[role=dialog]'),function(d){return d.offsetParent!==null||d.getClientRects().length}))go(v);else if(o!==P+v)bar(v)}).catch(function(){})}
var S=Date.now();ck(true);document.addEventListener('visibilitychange',function(){if(!document.hidden)ck(false)});addEventListener('pageshow',function(e){if(e.persisted)ck(false)})})();</script>
"""
CSS += """#newv{position:fixed;left:12px;right:12px;top:calc(env(safe-area-inset-top,0px) + 68px);z-index:60;margin:0 auto;max-width:420px;min-height:48px;background:#1b2b25;color:#fff;border:0;border-radius:14px;font-size:16px;font-weight:700;box-shadow:0 6px 20px rgba(0,0,0,.28)}#newv u{color:#ffd98a;text-underline-offset:3px}
"""
_p62 = post36
def post36():
    _p62(); vs = {}
    for f in sorted(_gl.glob(os.path.join(OUT, "*.html"))):
        n = os.path.basename(f)
        if n in ("b.html", "s.html", "trip.html"): continue
        s = open(f, encoding="utf-8").read(); assert s.count("</body>") >= 1, n
        v = _hl.md5((s + _VJS).encode()).hexdigest()[:8]; vs[n] = v
        i = s.rindex("</body>"); s = s[:i] + _VJS.replace("@@", v).replace("@P@", n) + s[i:]
        open(f, "w", encoding="utf-8").write(s)
    open(os.path.join(OUT, "ver.json"), "w").write(_js.dumps(vs))
