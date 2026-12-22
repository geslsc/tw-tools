# -*- coding: utf-8 -*-
# v23：首頁「最近更新」＋標籤直接寫多了什麼功能
# 以後有新功能：在 UPDATES 最上面加一行（日期, 工具代號, 圖示, 標題, 一句話），首頁只顯示前 3 筆
UPDATES = [
 ("12/23", "split", "✈️", "出國分帳，不用再按計算機", "日圓、韓元直接填，自動換成台幣，誰該給誰多少一看就懂。"),
 ("12/23", "split", "💰", "公費還剩多少？隨時看得到", "大家先繳一筆，吃飯、門票直接扣，沒用完還會算好退多少。"),
]
BADGE.clear()
BADGE.update({"split": "外幣、公費都能記", "unit-price": "拍照讀價格", "leave-2027": "最多排 30 天", "severance": "失業給付也能算",
              "electricity": "新工具", "red-envelope": "新工具", "installment": "新工具", "savings": "新工具"})
def updates_html():
    by = {t["slug"]: t for t in TOOLS}
    rows = "".join(f'<a class="up th-{s}" href="{s}.html"><span class="ico" aria-hidden="true">{ic}</span><span class="ut"><b>{ti}</b><span>{x}</span><em>{by[s]["name"]}・試試看 →</em></span><time>{d}</time></a>' for d, s, ic, ti, x in UPDATES[:3])
    return f'<div class="ups"><h2>🆕 最近更新</h2>{rows}</div>'
CSS += """
/* ---- v23 首頁最近更新 ---- */
.ups{background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 16px 4px;margin:14px 0 4px}
.ups h2{font-size:16px;margin:0 0 2px}
.up{display:flex;align-items:center;gap:12px;padding:10px 0;text-decoration:none;color:var(--ink);border-top:1px solid var(--line)}
.ups h2+.up{border-top:0}
.up .ico{flex:none;width:36px;height:36px;border-radius:10px;display:grid;place-items:center;background:var(--th-soft);color:var(--th)}.up .ico svg{width:20px;height:20px}
.up .ut{flex:1;min-width:0;line-height:1.45}.up .ut b{display:block;font-size:15px}.up .ut span{display:block;font-size:14px;color:var(--muted)}
.up{align-items:flex-start}.up .ico{font-size:19px}.up .ut em{display:inline-block;font-style:normal;font-weight:700;font-size:13.5px;color:var(--th);margin-top:3px}
.up time{flex:none;font-size:13px;color:var(--muted)}.up:hover b{color:var(--th)}
"""
