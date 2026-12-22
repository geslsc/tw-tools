# -*- coding: utf-8 -*-
# v24：旅遊分帳——開啟共編前，先說清楚資料會存到雲端
_S24 = {t["slug"]: t for t in TOOLS}["split"]
_a = '不用註冊也不用下載 App。</p><button type="button" class="blue" id="gocloud">'
assert _S24["script"].count(_a) == 1
_S24["script"] = _S24["script"].replace(_a, '不用註冊也不用下載 App。</p><p class="sub" style="margin:0 0 10px">🔔 開啟後，這本帳（成員名字、花費、備註等）會存到 Google 雲端，拿到連結的人都看得到。名字建議用暱稱。詳見<a href="privacy.html">隱私權政策</a>。</p><button type="button" class="blue" id="gocloud">')
