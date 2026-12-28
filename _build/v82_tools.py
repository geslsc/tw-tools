# v82：拍照後打了一半就關掉，打的字留著；名稱和價格都有了就直接存好（一起用的人也看得到）
def rep82(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep82("$('pbx').onclick=pbClose;$('pbo').addEventListener('click',e=>{if(e.target===$('pbo')){pbClose();return}", "$('pbx').onclick=()=>recOut();$('pbo').addEventListener('click',e=>{if(e.target===$('pbo')){recOut();return}")
S56["script"] = S56["script"].rstrip("\n") + r"""
function recOut(){const x=QX,o=x&&x.dr&&H.find(h=>h.id===x.id);if(!o||!o.dr){pbClose();return}const has=String(x.n||'').trim()&&(parseFloat(x.p)>0||x.k==='any'),r=has&&(nqOk(x)?one({...x,u:'nq',q:'1'},0):one(x,0));
 if(r&&!r.err){const li=x.li,n=x.n.trim();saveRec();pbClose();setTimeout(()=>wToast(`✓ 幫你存好了「${n}」`+(li&&(WL.find(l=>l.id===li)||{}).sid?'，大家都看得到':''),li&&WL.some(l=>l.id===li)?li:0),60);return}
 Object.assign(o,{n:String(x.n||'').trim().slice(0,40),p:parseFloat(x.p)||0,q:x.qa?0:parseFloat(x.q)||0,pk:pkOf(x),u:x.u==='nq'?o.u:x.u,k:x.k,v:x.v,c:x.c,st:(x.st||'').trim()});hsave();pbClose()}
"""
