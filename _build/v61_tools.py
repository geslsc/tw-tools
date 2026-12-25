# v61：比價格「要比什麼」的更多種類，分成 6 大類收起來（樣子跟建立比價群組一樣）
rep61 = rep58
rep61("script", "function drawScenes(){", """const SGP=[['🍜','吃的、喝的',['milk','snack','coffee','veg','meat','egg','rice'],'飲料、零食、蔬果'],['🧴','清潔、保養、保健',['wash','tissue','daily','skin','mask','supp'],'面膜'],['👶','寶寶、寵物',['diaper','pet'],'尿布、飼料'],['👜','衣服、鞋子、包包',['wear','shoe','bag','lux'],'手錶、飾品'],['🧸','書、玩具、票券',['book','toy','ticket'],'公仔、門票'],['🛋️','3C、家電、居家',['tech','home'],'耳機、棉被']];
const scB=s=>`<button type="button" data-s="${s.id}" class="${S.sc===s.id?'on':''}">${s.e} ${SN[s.id]||s.n}</button>`,scG=()=>SGP.map(([e,n,l,h])=>{const a=l.map(k=>SC.find(s=>s.id===k));return `<details class="kmore kgx" name="scg"${l.includes(S.sc)?' open':''}><summary>${e} ${n}<small>${h}…</small></summary><div class="scenes">${a.map(scB).join('')}</div></details>`}).join('');
function drawScenes(){if(scMore&&(!S.sc||scOpen)){$('scenes').innerHTML=scG()+'<button type="button" class="mo" data-less-sc="1">收起 ▴</button>'+(!S.sc&&window._gok&&nwOn()&&!window._oth?'<button type="button" class="mo" data-oth="1">🤷 都不是</button>':'');const s=scene();$('tip').style.display=s?'':'none';if(s)$('tip').textContent='💡 '+s.tip;return}""")
rep61("script", "if(bt.dataset.moreSc){scMore=true;drawScenes();return}", "if(bt.dataset.moreSc){scMore=true;drawScenes();return}if(bt.dataset.lessSc){scMore=false;drawScenes();return}")
CSS += """@media(max-width:374px){.wh .kgx summary small{visibility:hidden}}.wh .scenes details.kgx{flex:0 0 100%;box-sizing:border-box;margin:0}.wh .scenes details.kgx .scenes{margin:2px 0 12px}
"""
# 收起時：8 個常用的排成方格，下面兩個按鈕一樣寬
rep61("script", "return}const one1=!!S.sc&&!scOpen,ex=scMore;", """return}
 if(!S.sc||scOpen){let l=TOP;if(S.sc&&!l.includes(S.sc))l=[...TOP.slice(0,-1),S.sc];$('scenes').innerHTML='<div class="sgr">'+l.map(k=>SC.find(s=>s.id===k)).map(s=>`<button type="button" data-s="${s.id}" class="${S.sc===s.id?'on':''}" aria-label="${SN[s.id]||s.n}"><i>${s.e}</i>${SS[s.id]||(SN[s.id]||s.n).split('、')[0]}</button>`).join('')+'</div><button type="button" class="mo" data-more-sc="1">更多種類 ▾</button>'+(!S.sc&&window._gok&&nwOn()&&!window._oth?'<button type="button" class="mo" data-oth="1">🤷 都不是</button>':'');const s=scene();$('tip').style.display=s?'':'none';if(s)$('tip').textContent='💡 '+s.tip;return}
 const one1=!!S.sc&&!scOpen,ex=scMore;""")
rep61("script", "const SGP=[", "const SS={milk:'飲料',snack:'零食泡麵',veg:'蔬菜水果',meat:'肉、海鮮',wash:'洗沐清潔',tech:'3C 家電',supp:'保健食品',pet:'寵物用品'};\nconst SGP=[")
CSS += """.wh .sgr{flex:0 0 100%;display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0 0 2px}.wh .scenes .sgr button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:74px;padding:8px 2px;font-size:14px;line-height:1.3;margin:0}.sgr i{font-style:normal;font-size:25px;line-height:1.2}.wh .scenes>button.mo{flex:1 1 0;min-height:44px}@media(max-width:374px){.wh .sgr{gap:6px}.wh .scenes .sgr button{font-size:12px;letter-spacing:-.4px}}
"""
rep61("article", "<li><b>書、3C、衣服、包包、玩具</b>：不用填數量", "<li><b>先點要比什麼</b>：在「比價格」點一個種類，例如「飲料」，就會幫你換成適合的單位。沒看到的按「更多種類」，照 6 大類點開來找；還是沒有就按「都不是」，自己選單位。</li>\n<li><b>書、3C、衣服、包包、玩具</b>：不用填數量")
