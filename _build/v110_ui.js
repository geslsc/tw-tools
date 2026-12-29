// ---------- 住宿：這個價格要登入才看得到嗎？是哪種房型？寫清楚，別人打開才不會覺得價格不對
function hlT(r){return r.hlg==='m'?'要登入會員':r.hlg==='a'?'要用 App 看':''}
function hlB(r){const t=r.hn&&hlT(r);return t?`<span class="tg hlg">🔑 ${t}</span>`:''}
const hlQ=x=>`<div id="hlq"><p class="stq">這個價格，要登入才看得到嗎？</p>${seg('hlg',x,[['m','要登入會員'],['a','要用 App'],['n','不用'],['','不確定']])}<p class="sth">傳給別人時會寫出來，他才找得到一樣的價格。</p></div>`;
const hrQ=x=>`<div class="xr"><label for="xhrm">🛏️ 是哪一種房型？</label><div class="xi"><input id="xhrm" data-xk="hrm" maxlength="24" placeholder="例如 家庭房 B館、雙床房" value="${esc(String(x.hrm||''))}" autocomplete="off"></div></div>`;
const hlTip='<p class="hlp">💡 <b>打開網站，看到的價格不一樣？</b><br>先看日期、人數、房型有沒有選對，再登入會員看看。房價也會隨時間改變。</p>';
{const u=stUp;stUp=function(){u();const x=QX,b=$('stb');if(!x||!b||!isSt(x))return;if(!$('hlq'))b.insertAdjacentHTML('beforeend',hlQ(x))}}
{const o=openWt;openWt=function(id,k){o(id,k);const t=$('pbb').querySelector('[data-w="inv"]');if(k==='住宿'&&t&&!$('pbb').querySelector('.hlp'))t.closest('.ab').insertAdjacentHTML('beforebegin',hlTip)}}
{const o=openFr;openFr=function(l){o(l);const L=window._fr||[],b=$('pbb');if(L.some(r=>r.hn)&&!b.querySelector('.hlp')){const a=b.querySelector('.dlc,.ctw~button,.fr');if(a)a.insertAdjacentHTML('afterend',hlTip)}}}
// 截圖裡有寫會員價，就先幫忙選好
{const p=stParse;stParse=function(L){const o=p(L),T=(L||[]).map(l=>l.t).join('\n').replace(/[ \t]/g,'');if(o&&o.o){if(/(黃金|白金|鑽石|白銀|銀級|金級|尊享)?會員(專屬)?(優惠|價|折扣)|Genius|MemberPrice/i.test(T)&&!/登入(即可|後|以)?(享|看|取得|獲)/.test(T))o.o.hlg='m';else if(/App(專屬|限定|獨享)|手機(專屬|限定)(價|優惠)/i.test(T))o.o.hlg='a'}return o}}
