# -*- coding: utf-8 -*-
# v23：首頁「最近更新」＋標籤直接寫多了什麼功能
# 以後有新功能：改那個工具的那一行，或加在最上面。一個工具只放一條，才不會只主打同一個；第一筆旅遊分帳固定用大橫幅（文字在下面的 ban），其他顯示 3 筆
UPDATES = [
 ("split", "✈️", "怎麼分，都分得清清楚楚", "（旅遊分帳用上面的大橫幅，這行不會顯示）"),
 ("unit-price", "🛒", "特價不一定省，比到真的划算", "大小包裝、第二件打折、國外買都能比"),
 ("leave-2027", "🏖️", "2027 怎麼請，假期最長？", "想請 2 天還是 10 天，都幫你排好"),
 ("overtime", "⏰", "這個月加班費，有沒有少給？", "整個月一次算，跟薪資單對對看"),
]
assert len({u[0] for u in UPDATES}) == len(UPDATES)
BADGE.clear()
BADGE.update({"split": "外幣、公費都能記", "unit-price": "拍照讀價格", "leave-2027": "最多排 30 天", "severance": "失業給付也能算",
              "electricity": "新工具", "red-envelope": "新工具", "installment": "新工具", "savings": "新工具"})
def updates_html():
    by = {t["slug"]: t for t in TOOLS}
    ban = """<a class="ban th-split" href="split.html"><span class="bt">✈️ 旅遊分帳</span><b>怎麼分，都分得清清楚楚</b><span class="bd">國內國外都能分，台幣日圓混著花也算得清</span><span class="bx"><small>範例</small><span>小美 <i>→</i> 阿智</span><strong>3,822 元<em>約 ¥18,200</em></strong></span><span class="bc"><span>💱 各國幣別</span><span>🍺 有喝沒喝分開算</span><span>🍽️ 各點各的</span><span>💰 公費</span></span><span class="bb">開始分帳 →</span></a>"""
    rows = "".join(f'<a class="up th-{s}" href="{s}.html"><span class="ico" aria-hidden="true">{ic}</span><span class="ut"><b>{ti}</b><span>{x}</span><em>{by[s]["name"]}</em></span><i aria-hidden="true">›</i></a>' for s, ic, ti, x in UPDATES[1:4])
    return ban+f'<div class="ups"><h2>🆕 新功能，試試看</h2>{rows}</div>'
CSS += """
/* ---- v23 首頁最近更新 ---- */
.ups{background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px 4px;margin:14px 0 4px}
.ups h2{font-size:16px;margin:0 0 2px}
.up{display:flex;align-items:center;gap:12px;padding:10px 0;text-decoration:none;color:var(--ink);border-top:1px solid var(--line)}
.ups h2+.up{border-top:0}
.up .ico{flex:none;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;background:var(--th-soft);color:var(--th)}.up .ico svg{width:20px;height:20px}
.up .ut{flex:1;min-width:0;line-height:1.45}.up .ut b{display:block;font-size:15px}.up .ut span{display:block;font-size:14px;color:var(--muted)}
.up .ico{font-size:19px}.up .ut em{display:inline-block;font-style:normal;font-weight:700;font-size:12.5px;color:var(--th);background:var(--th-soft);border-radius:999px;padding:1px 9px;margin-top:4px}
.up i{flex:none;font-style:normal;font-size:24px;line-height:1;color:var(--th)}.up:hover b{color:var(--th)}
"""

CSS += """
.ban{display:block;position:relative;overflow:hidden;background:linear-gradient(135deg,#c2255c,#d6336c 60%,#e8590c);color:#fff;border-radius:20px;padding:18px;margin:14px 0 0;text-decoration:none}
.ban .bt{display:inline-block;font-size:13.5px;font-weight:700;background:rgba(255,255,255,.2);border-radius:999px;padding:2px 11px}
.ban>b{display:block;font-size:23px;line-height:1.35;margin:9px 0 2px}.ban .bd{display:block;font-size:15px;opacity:.96}
.ban .bx{display:flex;align-items:center;gap:10px;background:#fff;color:var(--ink);border-radius:14px;padding:11px 14px;margin:13px 0 11px;font-weight:700}
.ban .bx small{font-weight:500;font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:6px;padding:0 6px}.ban .bx i{font-style:normal;color:#e8590c}
.ban .bx strong{margin-left:auto;text-align:right;font-size:18px;color:#c2255c;line-height:1.25}.ban .bx em{display:block;font-style:normal;font-weight:500;font-size:12.5px;color:var(--muted)}
.ban .bc{display:flex;flex-wrap:wrap;gap:6px;font-size:13.5px;font-weight:700}.ban .bc span{background:rgba(255,255,255,.18);border-radius:999px;padding:3px 10px}
.ban .bb{display:block;text-align:center;background:#fff;color:#c2255c;font-weight:800;font-size:16.5px;border-radius:13px;padding:11px;margin-top:14px}
"""
