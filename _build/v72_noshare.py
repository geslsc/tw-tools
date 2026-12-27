# 「找人一起用」還沒做成真的，先不放出來
import re as _r72
def rep72(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
rep72("・${l.sid?l.m.length>1?l.m.length+' 個人一起用':'等人加入':'只有你看得到'}</span>", "</span>")
_s = S56["script"]; _i = _s.index("const wBd="); _j = _s.index("\n", _i); S56["script"] = _s[:_i] + "const wBd=l=>'';" + _s[_j:]
_s = S56["script"]; _i = _s.index("${l.sid?'<button type=\"button\" class=\"full ghost\" data-w=\"inv\">"); _j = _s.index("'}", _i) + 2; print("v72", _s[_i:_j][-60:]); S56["script"] = _s[:_i] + _s[_j:]
rep72("'先只有你看得到，之後可以再找人一起用。'", "'想到什麼就先放進來。'", 2)
rep72("['家裡常買的','室友一起買','公司團購','日本要買的','露營要帶的']", "['家裡常買的','過年要買的','日本要買的','露營要帶的']")
rep72("l.sid?'一起用的人也會看到':'只有你看得到'", "''")
_s = S56["script"]; _i = _s.index("{const m=/^#l=("); _j = _s.index("\n", _i) if "\n" in _s[_i:_i+200] else _s.index("60)}", _i) + 4; print("v72", _s[_i:_j]); S56["script"] = _s[:_i] + _s[_j:]
_s = S56["script"]; _i = _s.index("addEventListener('storage',e=>{if(e.key&&e.key.startsWith(WS)"); _j = _s.index("\n", _i); S56["script"] = _s[:_i] + _s[_j:]
rep72("else if(c==='inv')wInv(l);else if(c==='mk')wMk(l);", "")
