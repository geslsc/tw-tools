# v85：換讀字引擎（PaddleOCR v6 小模型，在手機裡跑）；讀不到才用原本的
import shutil as _sh
def rep85(a, b, n=1):
    assert S56["script"].count(a) == n, (S56["script"].count(a), a[:90]); S56["script"] = S56["script"].replace(a, b)
_d85 = os.path.dirname(os.path.abspath(__file__))
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(_d85, "v85_ocr.js"), encoding="utf-8").read()
rep85("rrDraw();\n for(let i=0;ocrBusy&&i<200;i++)await new Promise(r=>setTimeout(r,100));if(OC.tk!==K)return;ocrBusy=true;let R=null,bad=0;", "rrDraw();if(PDbad<2&&await pdRead(F,fx,fy,K,id,old))return;if(OC.tk!==K)return;\n for(let i=0;ocrBusy&&i<200;i++)await new Promise(r=>setTimeout(r,100));if(OC.tk!==K)return;ocrBusy=true;let R=null,bad=0;")
rep85("<b>正在讀你點的地方…</b>", "<b>正在讀你點的地方…</b><p data-pdl role=\"status\"></p>")
rep85("function recRead(im,id,show){recBase(im);", "function recRead(im,id,show){recBase(im);pdReady();")
os.makedirs(os.path.join(OUT, "ocr6"), exist_ok=True)
for f in os.listdir(os.path.join(_d85, "ocr6")): _sh.copy(os.path.join(_d85, "ocr6", f), os.path.join(OUT, "ocr6", f))
