# -*- coding: utf-8 -*-
# v22：全站「自動跳到欄位」改用同一個做法，修正手機鍵盤出現時畫面亂跳
# iPhone 的兩個規則：
#  1. 只有「手指按下的當下」才能叫出鍵盤，晚一點呼叫會被擋掉。
#  2. 鍵盤升起時，系統會用「叫鍵盤那一刻」記下的欄位位置推畫面；網頁若同時捲動，兩邊互搶就會跳來跳去。
# 所以手機上依序做：按下當下用一個隱形輸入格叫出鍵盤（它已在看得到的位置，系統不會推畫面）
#  → 等鍵盤站穩 → 平順捲一次 → 停穩後把游標交給真正的欄位（鍵盤已經開著，換欄位不會被擋）。
COMMON_JS += r"""
let goT=0,goR=0,goG=null,goV=null;const goVV=window.visualViewport;
function goStop(){clearTimeout(goT);cancelAnimationFrame(goR);if(goV){goVV.removeEventListener('resize',goV);goV=null}if(goG){const g=goG;goG=null;g.remove()}}
addEventListener('touchstart',goStop,{passive:true});
const goInput=e=>!!e&&e.id!=='kbghost'&&e.getClientRects().length>0&&(e.tagName==='TEXTAREA'||e.tagName==='INPUT'&&!/^(checkbox|radio|button|submit|file|range)$/.test(e.type));
// pin=1：一定停在固定位置；不給 pin：欄位已經在看得清楚的地方就不捲
function goField(e,pin){if(!e)return;goStop();if(!matchMedia('(pointer:coarse)').matches){e.focus();return}
 const h=document.querySelector('header.top'),hb=h?h.offsetHeight:0,b=e.getBoundingClientRect(),dist=()=>e.getBoundingClientRect().top-hb-140;
 e.classList.remove('hi');void e.offsetWidth;e.classList.add('hi');
 if(Math.abs(dist())<6||(!pin&&b.top>hb+20&&b.bottom<innerHeight*.45)){e.focus({preventScroll:true});return}
 const calm=matchMedia('(prefers-reduced-motion:reduce)').matches,T=calm?0:320,open=goInput(document.activeElement);
 const land=()=>{const g=goG;goG=null;if(e.isConnected){e.focus({preventScroll:true});if(g&&g.value){e.value+=g.value;e.dispatchEvent(new Event('input',{bubbles:true}))}}if(g)g.remove()};
 const glide=()=>{clearTimeout(goT);if(goV){goVV.removeEventListener('resize',goV);goV=null}if(!e.isConnected){goStop();return}
  const y0=scrollY,y1=Math.max(0,Math.min(y0+dist(),document.documentElement.scrollHeight-innerHeight));let t0=0;
  const step=t=>{t0=t0||t;const k=T?Math.min(1,(t-t0)/T):1;window.scrollTo({top:y0+(y1-y0)*(1-Math.pow(1-k,3)),behavior:'instant'});if(k<1)goR=requestAnimationFrame(step);else goT=setTimeout(land,120)};goR=requestAnimationFrame(step)};
 if(open){glide();return}
 const g=goG=document.createElement('input');g.id='kbghost';g.type='text';g.inputMode=e.inputMode||'text';g.tabIndex=-1;g.autocomplete='off';g.setAttribute('aria-hidden','true');
 g.style.cssText=`position:fixed;top:${hb+140}px;left:24px;width:60px;height:44px;opacity:0;font-size:16px;border:0;padding:0;margin:0;pointer-events:none;z-index:-1`;
 document.body.appendChild(g);g.focus({preventScroll:true});
 // 直接打開網站時，鍵盤高度停止變化就開始捲；包在別的頁面裡偵測不到，就等固定時間
 goT=setTimeout(glide,window.top===window.self?700:520);
 if(goVV&&window.top===window.self){goV=()=>{clearTimeout(goT);goT=setTimeout(glide,140)};goVV.addEventListener('resize',goV)}}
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
