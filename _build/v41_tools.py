# v41：分頁改名「比價格」「幫我記價」＋小字說明；商品名稱的例子改成商品
import re as _re
S41 = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep41(k, a, b, n=1):
    assert S41[k].count(a) == n, (S41[k].count(a), a[:80])
    S41[k] = S41[k].replace(a, b)
CSS += """.vt button{line-height:1.3;padding:9px 4px 8px}.vt small{display:block;font-size:12.5px;font-weight:500;color:var(--muted);margin-top:2px}.vt button.on small{color:#4b555b}
"""
rep41("body", ">🔍 比一比</button>", ">🔍 比價格<small>比兩個以上的商品</small></button>")
rep41("body", '>📒 我的價格本<i id="hcnt" hidden></i></button>', '>📒 幫我記價<i id="hcnt" hidden></i><small>先記下來、查以前的</small></button>')
rep41("body", 'aria-label="搜尋價格本"', 'aria-label="搜尋記過的價格"')
rep41("script", "這些本來就在你的價格本裡。", "這些你本來就記過了。")
rep41("script", "${L1.length>1?'全部':''}存到我的價格本", "${L1.length>1?'全部':''}幫我記下來")
rep41("script", "都已經記在價格本裡。", "都已經記在「幫我記價」裡。")
rep41("script", "這些會存到你的價格本，", "這些會存到「幫我記價」，")
for k in ("body", "script", "article"):
    for a, b in (("自動記到「我的價格本」", "自動記到「幫我記價」"), ("「我的價格本」", "「幫我記價」"), ("在價格本按", "在「幫我記價」按"), ("在價格本裡", "在「幫我記價」裡"), ("在價格本最下面", "在「幫我記價」最下面"), ("在「比一比」", "在「比價格」"), ("拿去比一比", "拿去比價格"), ("拿來比一比", "拿來比價格")):
        S41[k] = S41[k].replace(a, b)
    assert "價格本" not in _re.sub(r"(?m)^\s*//.*$", "", S41[k]) and "比一比" not in _re.sub(r"(?m)^\s*//.*$", "", S41[k]), (k, [m.group(0) for m in _re.finditer(".{15}(價格本|比一比).{10}", S41[k])])
_ex = {"veg": "高麗菜|有機高麗菜|蘋果", "meat": "豬五花|雞胸肉|鮭魚", "milk": "鮮奶|鮮奶 大瓶|綠茶", "tissue": "抽取式衛生紙|捲筒衛生紙|廚房紙巾", "wash": "洗衣精|洗衣精 補充包|沐浴乳", "skin": "精華液|乳液|防曬乳", "mask": "保濕面膜|美白面膜|泥膜", "supp": "維他命 C|魚油|益生菌", "diaper": "尿布 M 號|尿布 L 號|濕紙巾", "egg": "雞蛋|土雞蛋|洗選蛋", "rice": "白米|糙米|麵條", "pet": "貓飼料|狗飼料|貓砂", "coffee": "濾掛咖啡|咖啡豆|紅茶包", "snack": "牛肉泡麵|洋芋片|巧克力", "daily": "3 號電池|牙刷|垃圾袋", "book": "原子習慣|原子習慣 二手|漫畫 第 1 集", "tech": "無線耳機|行動電源|吹風機"}
for k, v in _ex.items():
    S41["script"], n = _re.subn(r"(\{id:'" + k + r"',e:'[^']*',n:'[^']*',u:'\w+',ex:\[)[^\]]*\]", lambda m: m.group(1) + ",".join(f"'{x}'" for x in v.split("|")) + "]", S41["script"]); assert n == 1, k
CSS += ".vt i{line-height:1.35;vertical-align:1px}@media(max-width:350px){.vt button{font-size:15px;padding-left:1px;padding-right:1px}.vt small{font-size:11.5px;letter-spacing:-.3px}.vt i{min-width:18px;padding:0 4px;font-size:11.5px}}\n"
