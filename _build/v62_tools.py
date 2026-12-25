# v62：搜尋欄旁的 📷 直接開相機（跟下面的「拍照記價」一樣）；選截圖用下面的按鈕
rep62 = rep58
rep62("script", "$('hqc').onclick=$('qcam').onclick=$('snpic').onclick=()=>", "$('qcam').onclick=$('snpic').onclick=()=>")
rep62("script", "$('sncam').onclick=()=>", "$('hqc').onclick=$('sncam').onclick=()=>")
rep62("script", "打名稱，或按 📷 拍標價、選截圖。</p>'", "'+($('snap').hidden?'打名稱，或按 📷 選照片。':'打名稱，或按 📷 直接拍標價。')+'</p>'")
rep62("body", 'id="hqc" aria-label="拍標價或選截圖"', 'id="hqc" aria-label="拍標價"')
