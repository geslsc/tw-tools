# v105：還沒填完的可以刪掉（原本的刪除鈕在簡化表單後被藏起來了）
S56["script"] = S56["script"].rstrip("\n") + "\n" + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v105_ui.js"), encoding="utf-8").read()
CSS += """
.drw{display:flex;gap:8px;align-items:stretch;margin:0 0 10px}.drw .pc{flex:1;min-width:0;margin:0}.drx{flex:none;width:62px;margin:0;padding:4px 0;border-radius:14px;border:1.5px solid #e3cfcb;background:#fff;color:#a3342a;font-size:19px;line-height:1.25}.drx small{display:block;font-size:13.5px;font-weight:700}#rdx,[data-dfa]{color:#a3342a!important;min-height:46px}
"""
