p = 'e-maker-src.html'
s = open(p).read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


# ============ 1) 슬라이더 → 엄지용 작은 버튼 ============
rep("""      <div class="slide"><span>크기</span><input type="range" id="sz" min="20" max="300" value="100"><span id="szv">100%</span></div>
      <div class="slide"><span>회전</span><input type="range" id="rt" min="-180" max="180" value="0"><span id="rtv">0°</span></div>""",
"""      <div class="mini" role="group" aria-label="크기와 회전">
        <button id="szDn" aria-label="작게">−</button><span id="szv">100%</span><button id="szUp" aria-label="크게">+</button>
        <span class="gap"></span>
        <button id="rtL" aria-label="왼쪽으로 돌리기">↺</button><span id="rtv">0°</span><button id="rtR" aria-label="오른쪽으로 돌리기">↻</button>
        <input type="range" id="sz" min="20" max="300" value="100" hidden><input type="range" id="rt" min="-180" max="180" value="0" hidden>
      </div>""")
rep('<p class="hint">손·발·입은 바로 잡아서 옮겨요. 몸통과 재료는 위에서 "몸통"이나 "재료"를 고른 뒤 움직여요. 빈 곳을 쓸면 화면이 내려가요.</p>',
    '<p class="hint">손·발·입은 바로 잡아서 옮기고, 톡 누르면 그 메뉴로 가요. 크기·회전은 − + ↺ ↻ 버튼이나 두 손가락으로 바꿔요.</p>')
rep(".check{display:flex;gap:8px;align-items:center;cursor:pointer}",
    ".check{display:flex;gap:8px;align-items:center;cursor:pointer}\n"
    ".mini{display:flex;align-items:center;gap:4px}\n"
    ".mini button{width:34px;height:30px;border:1.5px solid var(--line);background:var(--surface);color:var(--fg);border-radius:10px;font:700 17px/1 var(--f-body);cursor:pointer;padding:0;touch-action:manipulation}\n"
    ".mini button:disabled{opacity:.35}\n"
    ".mini span{min-width:40px;text-align:center;font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}\n"
    ".mini .gap{flex:1;min-width:6px}\n"
    ".sw.more{background:var(--chip);color:var(--fg);font:700 12px var(--f-body);border-style:dashed;width:auto;min-width:32px;padding:0 8px;border-radius:999px}\n"
    ".tile.more{display:flex;align-items:center;justify-content:center;font:700 13px var(--f-body);color:var(--fg);border-style:dashed}\n"
    "/* 틀·무늬: 옆으로 밀어 넘기는 한 줄 */\n"
    "#shapeGrid,#matGrid{display:flex;overflow-x:auto;gap:8px;padding-bottom:4px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch}\n"
    "#shapeGrid .tile,#matGrid .tile{flex:0 0 68px;scroll-snap-align:start}\n"
    "/* 배경 영역 고르기 */\n"
    ".cropSheet{position:fixed;inset:0;z-index:50;background:rgba(30,27,36,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px;color:#fff}\n"
    ".cropSheet canvas{width:min(92vw,560px);border-radius:12px;touch-action:none;background:#000;box-shadow:0 0 0 2px #fff}\n"
    ".cropSheet .seg button{color:#fff}.cropSheet .seg{background:rgba(255,255,255,.15)}\n"
    ".cropSheet .seg button[aria-pressed=\"true\"]{background:#fff;color:#3a3542}\n"
    ".cropSheet .zoom{display:flex;align-items:center;gap:8px;width:min(92vw,560px)}.cropSheet .zoom input{flex:1}\n"
    ".cropSheet .btn{background:transparent;color:#fff;border-color:#fff}.cropSheet .btn.primary{background:#fff;color:#3a3542}")

rep("$('#sz').oninput=e=>{setScale(st.sel,baseScale(st.sel)*e.target.value/100);draw();};",
    "$('#sz').oninput=e=>{setScale(st.sel,baseScale(st.sel)*e.target.value/100);draw();};\n"
    "// 엄지 버튼: 누르고 있으면 계속\n"
    "function holdBtn(el,fn){let t=0,iv=0;const stop=()=>{clearTimeout(t);clearInterval(iv);};el.addEventListener('pointerdown',e=>{e.preventDefault();if(el.disabled)return;fn();t=setTimeout(()=>{iv=setInterval(fn,70);},380);});['pointerup','pointerleave','pointercancel'].forEach(k=>el.addEventListener(k,stop));}\n"
    "holdBtn($('#szDn'),()=>{const o=obj(st.sel);setScale(st.sel,Math.max(.05,o.scale/1.05));draw();});\n"
    "holdBtn($('#szUp'),()=>{const o=obj(st.sel);setScale(st.sel,o.scale*1.05);draw();});\n"
    "holdBtn($('#rtL'),()=>{const o=obj(st.sel);setRot(st.sel,o.rot-5*Math.PI/180);draw();});\n"
    "holdBtn($('#rtR'),()=>{const o=obj(st.sel);setRot(st.sel,o.rot+5*Math.PI/180);draw();});")
rep("$('#sz').disabled=$('#rt').disabled=off;", "$('#sz').disabled=$('#rt').disabled=off;['#szDn','#szUp','#rtL','#rtR'].forEach(q=>$(q).disabled=off);")

# ============ 2) 색: 자주 쓰는 색만 + 더보기 ============
rep("function swatchRow(el,list,get,set){const box=$(el);box.innerHTML='';\n"
    "  list.forEach(([n,c])=>{const b=document.createElement('button');b.className='sw';b.style.background=c;b.title=n;b.setAttribute('aria-label',n);b.setAttribute('aria-pressed',get()===c);b.onclick=()=>{set(c);swatchRow(el,list,get,set);draw();};box.appendChild(b);});",
    "// 자주 쓴 색을 앞으로. 접혀 있을 땐 앞의 몇 개만 보이고 '+N'으로 펼침\n"
    "var MRU={},OPEN={};try{MRU=JSON.parse(localStorage.getItem('eMRU1')||'{}')||{};}catch(e){}\n"
    "function useColor(key,c){const a=(MRU[key]||[]).filter(x=>x!==c);a.unshift(c);MRU[key]=a.slice(0,16);try{localStorage.setItem('eMRU1',JSON.stringify(MRU));}catch(e){}}\n"
    "function mruOrder(key,list,val){const m=MRU[key]||[],rank=v=>{const i=m.indexOf(val(v));return i<0?999:i;};return list.map((v,i)=>[v,i]).sort((a,b)=>rank(a[0])-rank(b[0])||a[1]-b[1]).map(x=>x[0]);}\n"
    "function swatchRow(el,list,get,set,show=7){const box=$(el);box.innerHTML='';const cur=get();\n"
    "  let items=mruOrder(el,list,v=>v[1]),more=0;\n"
    "  if(!OPEN[el]&&items.length>show+1){let vis=items.slice(0,show);if(cur&&!vis.some(v=>v[1]===cur)){const ci=items.find(v=>v[1]===cur);if(ci)vis[show-1]=ci;}more=items.length-vis.length;items=vis;}\n"
    "  items.forEach(([n,c])=>{const b=document.createElement('button');b.className='sw';b.style.background=c;b.title=n;b.setAttribute('aria-label',n);b.setAttribute('aria-pressed',cur===c);\n"
    "    b.onclick=()=>{const front=mruOrder(el,list,v=>v[1]).slice(0,show).some(v=>v[1]===c);set(c);if(!front)useColor(el,c);swatchRow(el,list,get,set,show);draw();};box.appendChild(b);});\n"
    "  if(more||OPEN[el]){const mb=document.createElement('button');mb.className='sw more';mb.textContent=more?'+'+more:'접기';mb.setAttribute('aria-label',more?`색 ${more}개 더 보기`:'색 접기');mb.onclick=()=>{OPEN[el]=!OPEN[el];swatchRow(el,list,get,set,show);};box.appendChild(mb);}")

# 몸통 단색 칸: 9개 + 더보기
rep("function renderMats(){const sg=$('#solidGrid'),gr=$('#matGrid');sg.innerHTML='';gr.innerHTML='';mats.forEach((m,i)=>{const b=document.createElement('button');b.className='tile';b.setAttribute('aria-pressed',i===st.mat);b.title=m.name;",
    "function renderMats(){const sg=$('#solidGrid'),gr=$('#matGrid');sg.innerHTML='';gr.innerHTML='';\n"
    "  const solids=mats.map((m,i)=>[m,i]).filter(x=>x[0].color),SHOW=9;let vis=mruOrder('solids',solids,x=>x[0].name),more=0;\n"
    "  if(!OPEN.solids&&vis.length>SHOW+1){const cur=vis.find(x=>x[1]===st.mat);vis=vis.slice(0,SHOW);if(cur&&!vis.includes(cur))vis[SHOW-1]=cur;more=solids.length-vis.length;}\n"
    "  const shown=new Set(vis.map(x=>x[1]));\n"
    "  const order=[...vis.map(x=>x[1]),...mats.map((m,i)=>i).filter(i=>!mats[i].color)];\n"
    "  order.forEach(i=>{const m=mats[i];const b=document.createElement('button');b.className='tile';b.setAttribute('aria-pressed',i===st.mat);b.title=m.name;")
rep("  b.onclick=()=>{st.mat=i;coverTex();if(!m.color)select('tex');else draw();renderMats();};(m.color?sg:gr).appendChild(b);});\n  syncPat();}",
    "  b.onclick=()=>{if(m.color&&!mruOrder('solids',solids,x=>x[0].name).slice(0,SHOW).some(x=>x[1]===i))useColor('solids',m.name);st.mat=i;coverTex();if(!m.color)select('tex');else draw();renderMats();};(m.color?sg:gr).appendChild(b);});\n"
    "  if(more||OPEN.solids){const mb=document.createElement('button');mb.className='tile more';mb.textContent=more?`+${more}`:'접기';mb.setAttribute('aria-label',more?`몸통 색 ${more}개 더 보기`:'몸통 색 접기');mb.onclick=()=>{OPEN.solids=!OPEN.solids;renderMats();};sg.appendChild(mb);}\n"
    "  syncPat();}")

# ============ 3) 캔버스에서 톡 → 그 파츠 메뉴로 ============
rep("cv.addEventListener('pointerdown',e=>{const pt=cpos(e);\n  if(ptrs.size===0){const g=grabTarget(pt);if(!g)return;st.sel=g;draw();}",
    "let tap0=null;\ncv.addEventListener('pointerdown',e=>{const pt=cpos(e);\n  if(ptrs.size===0){const g=grabTarget(pt);if(!g)return;st.sel=g;draw();tap0={x:pt.x,y:pt.y,t:Date.now(),g};}else tap0=null;")
rep("const pend=e=>{ptrs.delete(e.pointerId);gstart();};",
    "const pend=e=>{const pt=ptrs.get(e.pointerId);ptrs.delete(e.pointerId);gstart();\n"
    "  if(tap0&&pt&&e.type==='pointerup'&&ptrs.size===0&&Date.now()-tap0.t<350&&Math.hypot(pt.x-tap0.x,pt.y-tap0.y)<12)openMenuFor(tap0.g);tap0=null;};\n"
    "// 파츠별 메뉴 위치\n"
    "function openMenuFor(g){const map={handL:['limb','#handSw'],handR:['limb','#handSw'],legL:['limb','#footGrid'],legR:['limb','#footGrid'],mouth:['mouth','#mouthGrid'],body:['body','#shapeGrid'],tex:['body','#solidGrid'],stk:['out','.pane[data-pane=out] .patopt']};\n"
    "  const m=map[g];if(!m)return;const [tab,sel]=m;$$('.tabs button').forEach(x=>x.setAttribute('aria-selected',x.dataset.tab===tab));$$('.pane').forEach(p=>p.hidden=p.dataset.pane!==tab);if(tab==='out')renderBoard();\n"
    "  const el=$(sel);if(!el)return;const head=el.closest('.pane')?(el.previousElementSibling&&el.previousElementSibling.tagName==='H2'?el.previousElementSibling:el):el;\n"
    "  requestAnimationFrame(()=>{const top=head.getBoundingClientRect().top+scrollY-(mqMobile.matches?stageEl.offsetHeight+$('.tabs').offsetHeight+8:16);scrollTo({top:Math.max(0,top),behavior:'smooth'});});}")

# ============ 4) 메뉴로 내려가면 캔버스 작게(반반), 올리면 크게 ============
rep("  .board{max-width:clamp(220px,calc(100vh - 300px),100%);border-radius:14px}\n"
    "  @supports (height:100svh){.board{max-width:clamp(220px,calc(100svh - 300px),100%)}}",
    "  .board{max-width:clamp(220px,calc(100vh - 260px),100%);border-radius:14px;transition:max-width .25s ease}\n"
    "  @supports (height:100svh){.board{max-width:clamp(220px,calc(100svh - 260px),100%)}}\n"
    "  /* 메뉴를 쓰는 중(아래로 내림): 캔버스+탭이 화면의 절반 정도 */\n"
    "  html.compact .board{max-width:clamp(160px,calc(50vh - 150px),100%)}\n"
    "  @supports (height:100svh){html.compact .board{max-width:clamp(160px,calc(50svh - 150px),100%)}}\n"
    "  .board.wide,html.compact .board.wide{max-width:100%}\n"
    "  html.compact .ctrl .check{display:none}")
rep("try{new ResizeObserver(syncStageH).observe(stageEl);}catch(e){}addEventListener('resize',syncStageH);syncStageH();",
    "try{new ResizeObserver(syncStageH).observe(stageEl);}catch(e){}addEventListener('resize',syncStageH);syncStageH();\n"
    "addEventListener('scroll',()=>{if(!mqMobile.matches){document.documentElement.classList.remove('compact');return;}const c=document.documentElement.classList;if(scrollY>70&&!c.contains('compact'))c.add('compact');else if(scrollY<8&&c.contains('compact'))c.remove('compact');},{passive:true});")

# ============ 5) 아이패드·컴퓨터: 캔버스 왼쪽, 메뉴 오른쪽 넓게 ============
rep(".app{max-width:1100px;margin:0 auto;display:grid;gap:20px;grid-template-columns:minmax(0,1fr) 390px;align-items:start}",
    ".app{max-width:1200px;margin:0 auto;display:grid;gap:20px;grid-template-columns:minmax(0,1fr) minmax(340px,1fr);align-items:start}\n"
    "@media (min-width:700px){.stage{position:sticky;top:12px}.board{max-width:min(100%,calc(100vh - 210px))}.board.wide{max-width:100%}}")
rep("@media (max-width:880px){.app{grid-template-columns:minmax(0,1fr)}}", "@media (max-width:699px){.app{grid-template-columns:minmax(0,1fr)}}")
rep("@media (max-width:880px){\n  .stage{position:sticky;", "@media (max-width:699px){\n  .stage{position:sticky;")
rep("mqMobile=matchMedia('(max-width:880px)')", "mqMobile=matchMedia('(max-width:699px)')")

# ============ 6) 화면 비율(정사각 / 16:9) + 배경 영역 고르기 ============
rep("    link:{hand:true,leg:true},sel:'handL'};}", "    link:{hand:true,leg:true},ratio:'sq',bgCrop:null,sel:'handL'};}")
# 월드 좌표(0~1000)는 그대로 두고, 16:9일 땐 양옆으로 화면을 넓힌다
rep("function xf(c,o,k,flip){c.setTransform(k,0,0,k,0,0);", "var OX=0,VW=1000;\nfunction xf(c,o,k,flip){c.setTransform(k,0,0,k,k*OX,0);")
rep("function drawMat(c,k){const m=mats[st.mat];c.save();c.setTransform(k,0,0,k,0,0);", "function drawMat(c,k){const m=mats[st.mat];c.save();c.setTransform(k,0,0,k,k*OX,0);")
rep("function render(c,k,showSel){c.setTransform(k,0,0,k,0,0);c.clearRect(0,0,1000,1000);",
    "function render(c,k,showSel){c.setTransform(k,0,0,k,0,0);c.clearRect(0,0,VW,1000);c.setTransform(k,0,0,k,k*OX,0);")
rep("  if(st.bg==='photo'&&bgImg){const s2=Math.max(1000/bgImg.width,1000/bgImg.height);c.drawImage(bgImg,(1000-bgImg.width*s2)/2,(1000-bgImg.height*s2)/2,bgImg.width*s2,bgImg.height*s2);}\n"
    "  else if(st.bg!=='clear'&&st.bg!=='photo'){c.fillStyle=st.bg;c.fillRect(0,0,1000,1000);}",
    "  if(st.bg==='photo'&&bgImg){const r=bgRect();c.drawImage(bgImg,r.x,r.y,r.w,r.h,-OX,0,VW,1000);}\n"
    "  else if(st.bg!=='clear'&&st.bg!=='photo'){c.fillStyle=st.bg;c.fillRect(-OX,0,VW,1000);}")
rep("function cpos(e){const r=cv.getBoundingClientRect();return{x:(e.clientX-r.left)*1000/r.width,y:(e.clientY-r.top)*1000/r.height};}",
    "function cpos(e){const r=cv.getBoundingClientRect();return{x:(e.clientX-r.left)*VW/r.width-OX,y:(e.clientY-r.top)*1000/r.height};}")
rep("  const pt={x:(t.clientX-r.left)*1000/r.width,y:(t.clientY-r.top)*1000/r.height};",
    "  const pt={x:(t.clientX-r.left)*VW/r.width-OX,y:(t.clientY-r.top)*1000/r.height};")
rep("function snapshot(size,type){const o=document.createElement('canvas');o.width=o.height=size;",
    "function snapshot(size,type){const o=document.createElement('canvas');o.width=Math.round(size*VW/1000);o.height=size;")
rep("if(type==='image/jpeg'&&bg==='clear'){c.fillStyle='#ffffff';c.fillRect(0,0,size,size);}",
    "if(type==='image/jpeg'&&bg==='clear'){c.fillStyle='#ffffff';c.fillRect(0,0,o.width,size);}")
rep("$('#save').onclick=async()=>{const o=document.createElement('canvas');o.width=o.height=2000;",
    "$('#save').onclick=async()=>{const o=document.createElement('canvas');o.width=Math.round(2000*VW/1000);o.height=2000;")

rep('<label class="btn small">앨범 사진으로<input class="vh" id="bgFile" type="file" accept="image/*"></label>',
    '<label class="btn small">앨범 사진으로<input class="vh" id="bgFile" type="file" accept="image/*"></label>\n'
    '        <button class="btn small" id="bgReCrop" hidden>보여줄 영역 다시 고르기</button>\n'
    '      </div>\n'
    '      <div class="row"><span class="label">화면 비율</span>\n'
    '        <div class="seg" id="ratioSeg"><button data-r="sq" aria-pressed="true">정사각</button><button data-r="wide" aria-pressed="false">16:9</button></div>')

rep("let bgImg=null;", r"""let bgImg=null;
// 화면 비율 적용: 캔버스 폭과 월드 오프셋
function applyRatio(){const ar=st.ratio==='wide'?16/9:1;VW=Math.round(1000*ar);OX=(VW-1000)/2;if(cv.width!==VW)cv.width=VW;
  const b=$('#board');b.style.aspectRatio=String(ar);b.classList.toggle('wide',ar>1);
  $$('#ratioSeg button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.r===st.ratio));$('#bgReCrop').hidden=!(st.bg==='photo'&&bgImg);}
// 배경 사진에서 보여줄 부분(사진 픽셀 좌표). 없으면 가운데를 비율에 맞춰 꽉 채움
function bgRect(){const ar=VW/1000;if(st.bgCrop){const c=st.bgCrop;return{x:c.cx-c.w/2,y:c.cy-c.w/ar/2,w:c.w,h:c.w/ar};}
  const W=bgImg.width,H=bgImg.height;const w=Math.min(W,H*ar);return{x:(W-w)/2,y:(H-w/ar)/2,w,h:w/ar};}
// 영역 고르기 화면: 캔버스 = 실제로 보일 화면. 사진을 끌어 옮기고, 슬라이더·두 손가락으로 확대
function openCrop(){if(!bgImg)return;let ratio=st.ratio,c0=st.bgCrop?{...st.bgCrop}:null;
  const el=document.createElement('div');el.className='cropSheet';el.innerHTML=`<div style="font:600 15px var(--f-body)">보여줄 영역을 골라 주세요</div>
    <div class="seg" id="cR"><button data-r="sq">정사각</button><button data-r="wide">16:9</button></div><canvas id="cC"></canvas>
    <div class="zoom"><span>축소</span><input type="range" id="cZ" min="0" max="100" value="0" aria-label="확대"><span>확대</span></div>
    <div class="row"><button class="btn" id="cX">취소</button><button class="btn primary" id="cOk">이 영역으로</button></div>`;
  document.body.appendChild(el);const C=el.querySelector('#cC'),g=C.getContext('2d'),W=bgImg.width,H=bgImg.height;
  let cr;const ar=()=>ratio==='wide'?16/9:1,maxW=()=>Math.min(W,H*ar()),minW=()=>maxW()*.2;
  const fit=()=>{const w=maxW();cr=c0&&ratio===st.ratio?c0:{cx:W/2,cy:H/2,w};clamp();};
  const clamp=()=>{cr.w=Math.max(minW(),Math.min(maxW(),cr.w));const h=cr.w/ar();cr.cx=Math.max(cr.w/2,Math.min(W-cr.w/2,cr.cx));cr.cy=Math.max(h/2,Math.min(H-h/2,cr.cy));};
  const paint=()=>{const cw=1000,ch=Math.round(1000/ar());if(C.width!==cw||C.height!==ch){C.width=cw;C.height=ch;}const h=cr.w/ar();g.drawImage(bgImg,cr.cx-cr.w/2,cr.cy-h/2,cr.w,h,0,0,cw,ch);
    el.querySelectorAll('#cR button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.r===ratio));el.querySelector('#cZ').value=Math.round((1-(cr.w-minW())/(maxW()-minW()))*100);};
  fit();paint();
  el.querySelector('#cR').onclick=e=>{const b=e.target.closest('button');if(!b)return;const cx=cr.cx,cy=cr.cy,z=cr.w/maxW();ratio=b.dataset.r;cr={cx,cy,w:z*maxW()};clamp();paint();};
  el.querySelector('#cZ').oninput=e=>{const t=e.target.value/100;cr.w=maxW()-(maxW()-minW())*t;clamp();paint();};
  const P=new Map();let G=null;const pos=e=>{const r=C.getBoundingClientRect();return{x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height};};
  const gs=()=>{const a=[...P.values()];G=a.length>=2?{d:Math.hypot(a[0].x-a[1].x,a[0].y-a[1].y),w:cr.w}:a.length===1?{x:a[0].x,y:a[0].y}:null;};
  C.addEventListener('pointerdown',e=>{C.setPointerCapture(e.pointerId);P.set(e.pointerId,pos(e));gs();});
  C.addEventListener('pointermove',e=>{if(!P.has(e.pointerId)||!G)return;P.set(e.pointerId,pos(e));const a=[...P.values()];
    if(a.length>=2&&G.d){cr.w=G.w*G.d/Math.max(.01,Math.hypot(a[0].x-a[1].x,a[0].y-a[1].y));}
    else if(a.length===1&&G.x!==undefined){cr.cx-=(a[0].x-G.x)*cr.w;cr.cy-=(a[0].y-G.y)*cr.w/ar();G.x=a[0].x;G.y=a[0].y;}clamp();paint();});
  const up=e=>{P.delete(e.pointerId);gs();};C.addEventListener('pointerup',up);C.addEventListener('pointercancel',up);
  el.querySelector('#cX').onclick=()=>el.remove();
  el.querySelector('#cOk').onclick=()=>{st.ratio=ratio;st.bgCrop={...cr};applyRatio();el.remove();draw();toast('배경 영역을 정했어요');};}
$('#ratioSeg').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(st.ratio!==b.dataset.r){st.ratio=b.dataset.r;st.bgCrop=null;applyRatio();draw();}};
$('#bgReCrop').onclick=openCrop;""")
# 배경 사진을 고른 직후 영역 고르기 열기
rep("$('#board').classList.remove('clear');$('#board').style.background='';draw();toast('배경 사진을 깔았어요');}",
    "$('#board').classList.remove('clear');$('#board').style.background='';st.bgCrop=null;applyRatio();draw();openCrop();}")
# 불러오기·되돌리기 후에도 비율 반영
rep("function refreshUI(){renderMouths();", "function refreshUI(){applyRatio();renderMouths();")
open(p, 'w').write(s)
print('ok')
