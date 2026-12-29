# v109：商品網址太長時不再切掉後面（訂房網站的網址常超過 500 字）
assert S56["script"].count("return new URL(m[0]).href.slice(0,500)}") == 1
S56["script"] = S56["script"].replace("return new URL(m[0]).href.slice(0,500)}", "return new URL(m[0]).href.slice(0,4000)}")
def rep109(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep109("'打開訂房網頁':'打開商品頁'}</a></p>`:''}", "'打開訂房網頁':'打開商品頁'}</a></p>${uCut(r)?`<div class=\"ucw\"><b>⚠️ 這個網址沒有存完整</b><p>打開可能會是別的房間。請到訂房網站，重新複製網址${mine?'貼一次':'，再請他貼一次'}。</p>${mine?`<button type=\"button\" data-ed=\"${r.id}\" data-uf=\"1\">🔗 重新貼網址</button>`:''}</div>`:''}`:''}")
# 很長的網址不塞進文字裡，點分享的短連結就有
rep109("const lk=r=>urlOf(r.url)?", "const lk=r=>urlOf(r.url)&&cleanU(r.url).length<=150?")
rep109("${where(r)} ${tagR0(r)}${wGo(i,R,r)}", "${where(r)} ${tagR0(r)}${uCut(r)?'<span class=\"tg ex\">⚠️ 網址要重貼</span>':''}${wGo(i,R,r)}")
S56["script"] = S56["script"].rstrip("\n") + r"""
// 以前網址只存前 500 字，剛好 500 的就是被切掉的：打開可能是別的房間，請他重貼
function uCut(r){return String(r&&r.url||'').length===500}
document.addEventListener('click',e=>{if(e.target.closest('[data-uf]'))setTimeout(()=>{const x=QX,b=$('pbb');if(!x||!uCut(x))return;const c=b.querySelector('[data-urlx]');if(c)c.click();const i=b.querySelector('[data-ur]')||(b.querySelector('[data-lk]')&&(b.querySelector('[data-lk]').click(),b.querySelector('[data-ur]')));if(i){i.scrollIntoView({block:'center'});i.focus({preventScroll:true})}},60)});
"""
CSS += ".ucw{background:#fff4e0;border-radius:12px;padding:12px 14px;margin:12px 0}.ucw p{margin:4px 0 10px;font-size:15.5px}.ucw button{width:100%}\n"
