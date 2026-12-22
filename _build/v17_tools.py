# -*- coding: utf-8 -*-
# v17：請假攻略可選 1～15、20、30 天；特休頁連結不再限 8 天
_T = {t["slug"]: t for t in TOOLS}
lv = _T["leave-2027"]
a = '<select id="k"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option></select>'
assert a in lv["body"]
lv["body"] = lv["body"].replace(a, '<select id="k">' + ''.join(f'<option value="{n}"{" selected" if n==2 else ""}>{n} 天</option>' for n in list(range(1,16))+[20,30]) + '</select>')
a = "if(q&&+q>=1&&+q<=8)$('k').value=String(Math.floor(+q))"
assert a in lv["script"]
lv["script"] = lv["script"].replace(a, "if(q&&+q>=1&&+q<=30){const v=Math.floor(+q),o=[...$('k').options].map(x=>+x.value);$('k').value=String(o.includes(v)?v:o.filter(x=>x<=v).pop())}")
al = _T["annual-leave"]
a = "leave-2027.html?k=${Math.min(8,Math.floor(left))}\" style=\"font-weight:700\">用剩下的 ${Math.min(8,Math.floor(left))} 天"
assert a in al["script"]
al["script"] = al["script"].replace(a, "leave-2027.html?k=${Math.min(30,Math.floor(left))}\" style=\"font-weight:700\">用剩下的 ${Math.min(30,Math.floor(left))} 天")
