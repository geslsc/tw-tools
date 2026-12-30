"""檢查中油牌價，寫進 gas-price.json（c＝最後檢查的台灣時間）。資料怪怪的就停下來，不改。"""
import json, os, sys, urllib.request, datetime as dt
import xml.etree.ElementTree as ET
URL = "https://vipmbr.cpc.com.tw/CPCSTN/ListPriceWebService.asmx/getCPCMainProdListPrice_XML"
WANT = {"92無鉛汽油": "92", "95無鉛汽油": "95", "98無鉛汽油": "98", "超級柴油": "D"}

def parse(xml):
    p, d = {}, set()
    for t in ET.fromstring(xml).iter():
        if t.tag.split("}")[-1] != "Table": continue
        r = {c.tag.split("}")[-1]: (c.text or "").strip() for c in t}
        k = WANT.get(r.get("產品名稱"))
        if not k or "公升" not in r.get("計價單位", ""): continue
        p[k] = round(float(r["參考牌價_金額"]), 1); s = r["牌價生效日期"]
        d.add(dt.date(int(s[:-4]) + 1911, int(s[-4:-2]), int(s[-2:])).isoformat())
    if set(p) != set(WANT.values()) or not all(10 < v < 80 for v in p.values()): raise SystemExit(f"資料不完整，不更新：{p}")
    return {"d": max(d), "p": {k: p[k] for k in ("92", "95", "98", "D")}}

def main(path, xml=None, today=None):
    if xml is None:
        q = urllib.request.Request(URL, headers={"User-Agent": "tw-tools gas price (github.com/geslsc/tw-tools)"})
        xml = urllib.request.urlopen(q, timeout=40).read()
    new = parse(xml); today = today or (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=8)).date().isoformat()
    old = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else None
    now = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=8)).strftime("%Y-%m-%d %H:%M")
    same = bool(old) and {k: old[k] for k in ("d", "p")} == new
    if old and new["d"] < old["d"]: raise SystemExit("日期比現在的舊，不更新")
    if old and any(abs(new["p"][k] - old["p"][k]) > 8 for k in new["p"]): raise SystemExit("一次差太多，不更新，請人看一下")
    if same and old.get("o") and new["d"] > today: new["o"] = old["o"]
    elif old and not same and new["d"] > today: new["o"] = {k: old[k] for k in ("d", "p")}   # 還沒生效，先留著舊的
    new["c"] = now
    json.dump(new, open(path, "w", encoding="utf-8"), ensure_ascii=False); print("沒漲跌" if same else "更新", new); return not same

if __name__ == "__main__": main(sys.argv[1])
