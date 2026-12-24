# v47：首頁和每個工具都有自己的桌面圖示（圖由 pwa/ 裡的 png 提供）
import json as _j47
PWA47 = {  # slug: (圖檔, 桌面名稱, 完整名稱, 底色)
 "index": ("home", "生活工具", "台灣生活小工具", "#0f7a55"),
 "unit-price": ("price", "比價", "比價計算器", "#1f6b32"),
 "split": ("split", "分帳", "旅遊分帳", "#c2255c"),
 "leave-2027": ("leave", "請假", "2027 請假攻略", "#d9480f"),
 "annual-leave": ("annual", "特休", "特休天數試算", "#0c7489"),
 "overtime": ("overtime", "加班", "加班費試算", "#1c5cc4"),
 "severance": ("severance", "資遣", "被資遣了怎麼辦", "#495057"),
 "electricity": ("electric", "電費", "電費試算", "#996c00"),
 "red-envelope": ("redenv", "紅包", "紅包要包多少", "#c92a2a"),
 "mortgage": ("mortgage", "房貸", "房貸試算", "#7a4527"),
 "installment": ("install", "分期", "分期付款真實利率", "#5f3dc4"),
 "savings": ("savings", "存錢", "存錢目標計算", "#2b8a3e"),
 "gas": ("gas", "油錢", "油錢分攤計算", "#1f3f6b"),
}
_p46 = post36
def post36():
    _p46()
    for slug, (ic, short, name, col) in PWA47.items():
        pg = slug + ".html"
        m = {"id": f"/tw-tools/{pg}", "name": name, "short_name": short, "lang": "zh-Hant-TW", "start_url": pg,
             "scope": "./" if slug == "index" else pg, "display": "standalone", "background_color": "#ffffff", "theme_color": col,
             "icons": [{"src": f"{ic}-192.png", "sizes": "192x192", "type": "image/png"},
                       {"src": f"{ic}-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}]}
        with open(os.path.join(OUT, ic + ".webmanifest"), "w", encoding="utf-8") as f:
            f.write(_j47.dumps(m, ensure_ascii=False, separators=(",", ":")))
        fp = os.path.join(OUT, pg)
        s = open(fp, encoding="utf-8").read()
        if 'rel="manifest"' not in s:
            assert s.count("</head>") == 1, pg
            s = s.replace("</head>", f'<link rel="manifest" href="{ic}.webmanifest">\n<link rel="apple-touch-icon" href="{ic}-180.png">\n<meta name="apple-mobile-web-app-title" content="{short}">\n<meta name="apple-mobile-web-app-capable" content="yes">\n</head>')
            open(fp, "w", encoding="utf-8").write(s)
