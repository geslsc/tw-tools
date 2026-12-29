# v102：同一間飯店的好幾張截圖，合成一筆
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v102_ui.js"), encoding="utf-8").read()
CSS += """
.sgt{margin:0 0 12px;font-size:15px}.sgc{border:1.5px solid #cfdcd5;border-radius:16px;padding:13px 14px;margin:0 0 12px}.sgn{display:block;font-size:17px;margin:0 0 9px}.sgc p{margin:9px 0 0;font-size:15px;line-height:1.5}.sgi{display:flex;gap:9px;overflow-x:auto;padding:2px}.sgi span{flex:none;width:92px}.sgi img{display:block;width:92px;height:124px;object-fit:cover;object-position:top;border-radius:10px;border:1px solid #d5dfda;background:#f3f5f4}.pbs .sgi button{min-height:40px;width:100%;margin:5px 0 0;padding:0;font-size:14px;background:#f1f5f3;color:#33443c}.pbs #sgs .sgi button{flex:none;width:72px;height:96px;margin:0;background:none}#sgs .sgi img{width:72px;height:96px}#sgs{margin:0 0 14px}#sgs>p{margin:0 0 6px;font-size:14.5px}
#sgb{position:fixed;inset:0;z-index:210;background:rgba(15,22,19,.9);display:flex;flex-direction:column}#sgb button{align-self:flex-end;margin:12px;min-height:46px;padding:0 18px;border-radius:12px;border:0;background:#fff;color:#22332c;font-size:16px;font-weight:700}#sgb div{flex:1;overflow:auto;text-align:center}#sgb img{max-width:100%}
"""
_p102 = post36
def post36():
    _p102()
    p = os.path.join(OUT, "unit-price.html"); s = open(p, encoding="utf-8").read()
    a = "<li><b>價格寫法不一樣也能比</b>"; assert s.count(a) == 1
    s = s.replace(a, "<li><b>同一間要截好幾張也可以</b>：價格一張、早餐和取消規定一張，一起選進來，會照飯店名稱幫你合成同一間。分錯了，按照片下面的「這張是別間」，或「跟上面那間是同一間」就能改。漏了一張，打開那一間按「這間還有別張截圖」補上。存好後只留有價格的那張截圖。</li>\n" + a)
    open(p, "w", encoding="utf-8").write(s)
