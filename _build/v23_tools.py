# -*- coding: utf-8 -*-
# v23：首頁「最近更新」＋標籤直接寫多了什麼功能
# 以後有新功能：改那個工具的那一行，或加在最上面。一個工具只放一條，才不會只主打同一個；首頁只顯示前 4 筆
UPDATES = [
 ("split", "✈️", "出去玩，誰該給誰多少？", "外幣自動換台幣，公費也一起算好"),
 ("unit-price", "🛒", "哪個比較划算？拍標價就能比", "大小包裝、國外買的，都換算給你看"),
 ("leave-2027", "🏖️", "2027 怎麼請，假期最長？", "想請 2 天還是 10 天，都幫你排好"),
 ("overtime", "⏰", "這個月加班費，有沒有少給？", "整個月一次算，跟薪資單對對看"),
]
assert len({u[0] for u in UPDATES}) == len(UPDATES)
BADGE.clear()
BADGE.update({"split": "外幣、公費都能記", "unit-price": "拍照讀價格", "leave-2027": "最多排 30 天", "severance": "失業給付也能算",
              "electricity": "新工具", "red-envelope": "新工具", "installment": "新工具", "savings": "新工具"})
def updates_html():
    by = {t["slug"]: t for t in TOOLS}
    rows = "".join(f'<a class="up th-{s}" href="{s}.html"><span class="ico" aria-hidden="true">{ic}</span><span class="ut"><b>{ti}</b><span>{x}</span><em>{by[s]["name"]}</em></span><i aria-hidden="true">›</i></a>' for s, ic, ti, x in UPDATES[:4])
    return f'<div class="ups"><h2>🆕 新功能，試試看</h2>{rows}</div>'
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
