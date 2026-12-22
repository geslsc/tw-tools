# -*- coding: utf-8 -*-
# v20：框選時加一道「大字價格」辨識：找出最大的數字和右上角的小字（例如 4⁴⁹、259⁰⁰），只用數字模式分開讀，再投票決定
U = {t["slug"]: t for t in TOOLS}["unit-price"]
def rep(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b, 1)
sc = U["script"]
sc = rep(sc, "async function runOcr(useSel){", r"""function grayOf(src,x,y,w,h,H){const k=Math.min(4,H/h),c=document.createElement('canvas');c.width=Math.max(8,Math.round(w*k));c.height=Math.max(8,Math.round(h*k));const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(src,x,y,w,h,0,0,c.width,c.height);
 const d=g.getImageData(0,0,c.width,c.height).data,a=new Uint8Array(c.width*c.height);for(let i=0;i<a.length;i++)a[i]=(d[i*4]*.299+d[i*4+1]*.587+d[i*4+2]*.114)|0;return {c,a,W:c.width,H:c.height}}
function findPriceDigits(G){const {a,W,H}=G,hist=new Array(256).fill(0);for(const v of a)hist[v]++;let sum=0;for(let i=0;i<256;i++)sum+=i*hist[i];
 let sb=0,wb=0,best=0,th=128;for(let t=0;t<256;t++){wb+=hist[t];if(!wb)continue;const wf=a.length-wb;if(!wf)break;sb+=t*hist[t];const mb=sb/wb,mf=(sum-sb)/wf,v=wb*wf*(mb-mf)*(mb-mf);if(v>best){best=v;th=t}}
 const dark=new Uint8Array(a.length);let nd=0;for(let i=0;i<a.length;i++){dark[i]=a[i]<=th?1:0;nd+=dark[i]}if(nd>a.length/2)for(let i=0;i<a.length;i++)dark[i]^=1;
 const lab=new Int32Array(a.length),comps=[],st=[];let id=0;
 for(let p=0;p<a.length;p++){if(!dark[p]||lab[p])continue;id++;let x0=W,y0=H,x1=0,y1=0,n=0;st.push(p);lab[p]=id;
  while(st.length){const q=st.pop(),x=q%W,y=(q-x)/W;n++;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;
   for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const xx=x+dx,yy=y+dy;if(xx<0||yy<0||xx>=W||yy>=H)continue;const r=yy*W+xx;if(dark[r]&&!lab[r]){lab[r]=id;st.push(r)}}}
  const w=x1-x0+1,h=y1-y0+1,f=n/(w*h);if(h<.08*H||h>.8*H||w>.85*W||w/h>4||w/h<.12||f<.15||f>.85||x0<=1||y0<=1||x1>=W-2||y1>=H-2)continue;comps.push({x:x0,y:y0,w,h})}
 if(!comps.length)return null;const top=comps.reduce((m,c)=>c.h>m.h?c:m),hm=top.h,mid=top.y+top.h/2;
 const big=comps.filter(c=>c.h>=.72*hm&&c.y<=mid&&c.y+c.h>=mid);const B={x:Math.min(...big.map(c=>c.x)),y:Math.min(...big.map(c=>c.y)),x1:Math.max(...big.map(c=>c.x+c.w)),y1:Math.max(...big.map(c=>c.y+c.h))};
 const sm=comps.filter(c=>c.h>=.25*hm&&c.h<.72*hm&&c.x>=B.x1-2&&c.x<=B.x1+1.6*hm&&c.y>=B.y-.15*hm&&c.y<=B.y+.45*hm);
 const C=sm.length?{x:Math.min(...sm.map(c=>c.x)),y:Math.min(...sm.map(c=>c.y)),x1:Math.max(...sm.map(c=>c.x+c.w)),y1:Math.max(...sm.map(c=>c.y+c.h))}:null;return {B,C,pad:Math.round(hm*.15)}}
async function readDigits(w,G,R,pad,want){const out={};for(const HH of [40,48,56,64,72]){const x=Math.max(0,R.x-pad),y=Math.max(0,R.y-pad),ww=Math.min(G.W-x,R.x1-R.x+2*pad),hh=Math.min(G.H-y,R.y1-R.y+2*pad);
  const k=HH/hh,c=document.createElement('canvas');c.width=Math.round(ww*k)+40;c.height=HH+40;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(G.c,x,y,ww,hh,20,20,ww*k,HH);
  for(const m of ['8','13']){try{await w.setParameters({tessedit_pageseg_mode:m,tessedit_char_whitelist:'0123456789'});const r=await w.recognize(c);const s=(r.data.text||'').replace(/\D/g,'');if(s)out[s]=(out[s]||0)+1}catch(_){}}}
 try{await w.setParameters({tessedit_char_whitelist:''})}catch(_){}let e=Object.entries(out).sort((a,b)=>b[1]-a[1]||b[0].length-a[0].length);if(want){const f=e.filter(x=>x[0].length===want);if(f.length)e=f}return e.length?e[0][0]:''}
async function bigPrice(w,F,s){try{const G=grayOf(F,s.x,s.y,s.w,s.h,300),R=findPriceDigits(G);if(!R)return null;const b=await readDigits(w,G,R.B,R.pad);if(!b||b.length>5)return null;if(b.length<2&&!R.C)return null;
  const c=R.C?await readDigits(w,G,R.C,Math.round(R.pad*.6),2):'';const v=+(b+(c&&c.length<=2?'.'+c.padEnd(2,'0'):''));return v>0?{v,two:!!c,d:b+(c||'')}:null}catch(_){return null}}
async function runOcr(useSel){""")
sc = rep(sc, "const L2=lines(r.data);", "const L2=lines(r.data);const BP=useSel&&s0&&OC.mode!=='pkg'?await bigPrice(w,F,{x:s0.x*rk,y:s0.y*rk,w:s0.w*rk,h:s0.h*rk}):null;")
sc = rep(sc, "const cs=OC.mode==='pkg'?[]:parseTag(L2).filter(c=>OC.mode!=='both'||c.v>=10||c.cur);OC.cands=cs;",
 "const cs=OC.mode==='pkg'?[]:parseTag(L2).filter(c=>OC.mode!=='both'||c.v>=10||c.cur);if(BP&&!cs.some(c=>Math.abs(c.v-BP.v)<.005||String(c.lab).replace(/\D/g,'')===BP.d))cs.unshift({v:BP.v,cur:'',s:999,lab:fmt(BP.v,BP.two?2:0),hint:'大字價格'});OC.cands=cs;")
U["script"] = sc
