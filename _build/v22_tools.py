# -*- coding: utf-8 -*-
# v22：全站「自動跳到欄位」改用同一個做法，修正手機鍵盤出現時畫面亂跳
# iPhone 叫出鍵盤時會自己推畫面，如果網頁同時也在捲動，兩邊互搶就會跳來跳去。
# 所以手機上依序做：平順捲一次（停在標題列下方，鍵盤蓋不到）→ 停穩 → 才把游標放進欄位、叫出鍵盤。
COMMON_JS += r"""
let goT=0,goR=0;
function goStop(){clearTimeout(goT);cancelAnimationFrame(goR);goT=0}
addEventListener('touchstart',goStop,{passive:true});
// pin=1：一定停在固定位置；不給 pin：欄位已經在看得清楚的地方就不捲
function goField(e,pin){if(!e)return;goStop();if(!matchMedia('(pointer:coarse)').matches){e.focus();return}
 const h=document.querySelector('header.top'),hb=h?h.offsetHeight:0,b=e.getBoundingClientRect(),d=b.top-hb-140;
 e.classList.remove('hi');void e.offsetWidth;e.classList.add('hi');
 if(Math.abs(d)<6||(!pin&&b.top>hb+20&&b.bottom<innerHeight*.45)){e.focus({preventScroll:true});return}
 const y0=scrollY,y1=Math.max(0,Math.min(y0+d,document.documentElement.scrollHeight-innerHeight)),T=matchMedia('(prefers-reduced-motion:reduce)').matches?0:320;let t0=0;
 const step=t=>{t0=t0||t;const k=T?Math.min(1,(t-t0)/T):1;window.scrollTo({top:y0+(y1-y0)*(1-Math.pow(1-k,3)),behavior:'instant'});if(k<1)goR=requestAnimationFrame(step)};goR=requestAnimationFrame(step);
 goT=setTimeout(()=>{if(e.isConnected)e.focus({preventScroll:true})},T+130)}
"""
CSS += """
/* ---- v22 手機輸入 ---- */
.hi{animation:hi 1.4s ease-out}@keyframes hi{0%,60%{border-color:var(--th,var(--accent));box-shadow:0 0 0 4px var(--th-soft,var(--accent-soft))}100%{box-shadow:0 0 0 0 transparent}}
/* 字小於 16px 的輸入格，iPhone 點下去會自動放大整個畫面 */
@media (pointer:coarse){input,select,textarea,.pill input,.stl input{font-size:16px!important}}
"""
_T22 = {t["slug"]: t for t in TOOLS}
def rep22(slug, a, b, n=1):
    s = _T22[slug]["script"]; assert s.count(a) == n, (slug, s.count(a), a)
    _T22[slug]["script"] = s.replace(a, b)
# 加班費：切換月薪／時薪、加一列
rep22("overtime", "$('pay').focus();", "goField($('pay'));")
rep22("overtime", "ins[ins.length-1].focus()", "goField(ins[ins.length-1])")
# 比價計算器：加商品、搜尋幣別、自訂幣別匯率
rep22("unit-price", "ps[ps.length-1].focus()", "goField(ps[ps.length-1])")
rep22("unit-price", "acList(d);inp.focus()}", "acList(d);goField(inp)}")
rep22("unit-price", "if(f){f.scrollIntoView({block:'center'});f.focus()}", "goField(f)")
# 旅遊分帳：旅程改名、只轉一部分、修改花費
rep22("split", "$('tripname').focus()", "goField($('tripname'))", 2)
rep22("split", "const inp=row.querySelector('.ppart input');inp.focus();", "const inp=row.querySelector('.ppart input');goField(inp);")
