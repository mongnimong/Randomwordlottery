p = 'e-maker-src.html'
s = open(p).read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)


# ---------- 폰트 ----------
rep('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=IBM+Plex+Sans+KR:wght@400;500;600&display=swap">',
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=IBM+Plex+Sans+KR:wght@400;500;600&family=Black+Han+Sans&family=Poor+Story&family=Noto+Sans+KR:wght@400;500;700&display=swap">')

# ---------- 화면 테마 고르기 (헤더) ----------
rep('''    <h1>E씨 실험실</h1>''', '''    <h1>E씨 실험실</h1>
    <div class="seg skinSeg" id="skinSeg" role="group" aria-label="화면 테마"><button data-k="base">기본</button><button data-k="folder">서류철</button><button data-k="linen">리넨</button><button data-k="folder2">서류철+자수</button></div>''')

css = r"""
/* ===== 화면 테마 시안 ===== */
.skinSeg{margin-left:auto}.skinSeg button{font-size:12px;padding:4px 10px}
@media (max-width:699px){.skinSeg{margin-left:0;order:3;width:100%}}

/* --- 시안 1·3: 서류철 (소다색 얇은 선, Black Han Sans 제목 + Noto Sans KR 본문) --- */
html:root[data-skin^="folder"]{color-scheme:light;
  --bg:#F4F1E8; --surface:#FFFDF7; --fg:#26323B; --muted:#6B7780; --line:#43B5E9; --ink:#2C3A44;
  --chip:#EEF7FC; --accent:#43B5E9; --soda-deep:#1E8FC4; --tabfill:#ECE8DC;
  --f-display:"Black Han Sans","Noto Sans KR",sans-serif; --f-body:"Noto Sans KR","Apple SD Gothic Neo",sans-serif}
html[data-skin^="folder"] h1{color:var(--soda-deep);letter-spacing:.01em}
html[data-skin^="folder"] .panel,html[data-skin^="folder"] .ctrl{border:1.5px solid var(--accent);border-radius:8px;box-shadow:none}
html[data-skin^="folder"] .board{border-radius:8px;box-shadow:0 0 0 1.5px var(--accent)}
html[data-skin^="folder"] .pane h2{font-family:var(--f-display);color:var(--soda-deep);font-size:19px}
html[data-skin^="folder"] .label{color:var(--soda-deep)}
/* 서류철 탭: 모서리가 둥근 사다리꼴, 고른 탭이 앞으로 나온 폴더 */
html[data-skin^="folder"] .panel{overflow:visible}
html[data-skin^="folder"] .tabs{border-bottom:1.5px solid var(--accent);background:var(--surface);padding:10px 10px 0;gap:2px;border-radius:8px 8px 0 0}
html[data-skin^="folder"] .tabs button{position:relative;isolation:isolate;border:0;background:none;color:var(--muted);font-family:var(--f-display);font-size:16px;padding:9px 4px 7px;margin-bottom:-1.5px}
html[data-skin^="folder"] .tabs button::before{content:"";position:absolute;inset:0 1px -0px 1px;z-index:-1;background:var(--tabfill);border:1.5px solid var(--accent);border-bottom:0;border-radius:9px 9px 0 0;transform:perspective(26px) rotateX(2.4deg);transform-origin:bottom}
html[data-skin^="folder"] .tabs button[aria-selected="true"]{color:var(--soda-deep);border-bottom-color:transparent}
html[data-skin^="folder"] .tabs button[aria-selected="true"]::before{background:var(--surface);bottom:-1.5px}
html[data-skin^="folder"] .btn{border:1.5px solid var(--accent);border-radius:7px;color:var(--soda-deep);font-weight:500;background:var(--surface)}
html[data-skin^="folder"] .btn.primary{background:var(--soda-deep);border-color:var(--soda-deep);color:#fff}
html[data-skin^="folder"] .seg{background:transparent;border:1.5px solid var(--accent);border-radius:7px;padding:2px}
html[data-skin^="folder"] .seg button{border-radius:5px;color:var(--soda-deep)}
html[data-skin^="folder"] .seg button[aria-pressed="true"]{background:var(--soda-deep);color:#fff}
html[data-skin^="folder"] .tile{border:1.5px solid var(--accent);border-radius:7px}
html[data-skin^="folder"] .tile[aria-pressed="true"]{border-color:var(--soda-deep);box-shadow:0 0 0 2px var(--soda-deep)}
/* 이름표: SAVE THIS 같은 꽉 찬 라벨 */
html[data-skin^="folder"] .tile .nm{background:rgba(30,143,196,.82);font-weight:500;letter-spacing:.02em}
html[data-skin^="folder"] .mini button{border:1.5px solid var(--accent);border-radius:7px;color:var(--soda-deep)}
html[data-skin^="folder"] .patopt{border:1.5px solid var(--accent);border-radius:8px;background:var(--chip)}
html[data-skin^="folder"] .layerBtn{border-color:var(--accent);color:var(--soda-deep);border-radius:7px}

/* --- 시안 2: 리넨 + 바느질 스티치 (Poor Story 제목 + Noto Sans KR 본문) --- */
html:root[data-skin="linen"]{color-scheme:light;
  --bg:#E6DCCB; --surface:#F2ECE0; --fg:#3A3230; --muted:#7A6F66; --line:#CBBFAA; --ink:#3A3230;
  --chip:#EAE2D3; --thread:#3FA2D2; --redthread:#D2433E;
  --f-display:"Poor Story","Noto Sans KR",sans-serif; --f-body:"Noto Sans KR","Apple SD Gothic Neo",sans-serif}
html[data-skin="linen"] body{background:var(--bg) var(--linen) repeat}
html[data-skin="linen"] h1{font-size:34px;color:#3A3230}
html[data-skin="linen"] .panel,html[data-skin="linen"] .ctrl{background:var(--surface) var(--linen-l) repeat;border:0;border-radius:14px;outline:2px dashed var(--thread);outline-offset:-7px;box-shadow:0 2px 0 rgba(0,0,0,.06)}
html[data-skin="linen"] .tabs{background:transparent;border-bottom:0;padding:6px 10px 0}
html[data-skin="linen"] .tabs button{font-family:var(--f-display);font-size:20px;color:var(--muted);border-bottom:0;background-image:none}
html[data-skin="linen"] .tabs button[aria-selected="true"]{color:var(--fg);background:var(--stitch-red) center bottom 4px/34px 5px repeat-x}
/* 노트 여백선: 빨간 체인 스티치 */
html[data-skin="linen"] .pane{background:var(--chain) left 16px top/10px 22px repeat-y;padding-left:38px}
html[data-skin="linen"] .pane h2{font-family:var(--f-display);font-size:23px;padding-bottom:6px;background:var(--stitch-blue) left bottom/40px 5px repeat-x}
html[data-skin="linen"] .board{border-radius:12px;box-shadow:none;outline:2px dashed var(--thread);outline-offset:-6px}
html[data-skin="linen"] .btn{border:2px dashed var(--thread);border-radius:12px;background:var(--surface);font-weight:500}
html[data-skin="linen"] .btn.primary{border-style:solid;background:var(--thread);color:#fff}
html[data-skin="linen"] .seg{background:transparent;border:2px dashed var(--thread);border-radius:12px}
html[data-skin="linen"] .seg button{font-family:var(--f-display);font-size:15px}
html[data-skin="linen"] .seg button[aria-pressed="true"]{background:var(--thread);color:#fff}
html[data-skin="linen"] .tile{border:2px dashed #B9AB94;border-radius:10px}
html[data-skin="linen"] .tile[aria-pressed="true"]{border:2px solid var(--thread);box-shadow:0 0 0 2px var(--thread)}
html[data-skin="linen"] .tile .nm{background:rgba(58,50,48,.72);font-family:var(--f-display);font-size:12px}
html[data-skin="linen"] .mini button{border:2px dashed var(--thread);border-radius:10px}
html[data-skin="linen"] .patopt{background:var(--chip);border:2px dashed var(--thread);border-radius:12px}
html[data-skin="linen"] .layerBtn,html[data-skin="linen"] .undoBar button{font-family:var(--f-display)}
"""
rep("</style>\n\n<div class=\"app\">", css + "</style>\n\n<div class=\"app\">")

# ---------- 리넨 질감·스티치 그림 + 테마 전환 ----------
rep("/* ---------- 시작 ---------- */", r"""/* ---------- 화면 테마 ---------- */
// 리넨 결: 가는 가로·세로 실결 + 얼룩 (사진 없이 계산)
function linenTile(base,seed){return mk(220,220,(g,w,h)=>{g.fillStyle=base;g.fillRect(0,0,w,h);const r=rng(seed);
  for(let y=0;y<h;y+=2){g.fillStyle=`rgba(${r()<.5?'90,70,50':'255,255,255'},${.04+r()*.07})`;g.fillRect(0,y,w,1);}
  for(let x=0;x<w;x+=2){g.fillStyle=`rgba(${r()<.5?'90,70,50':'255,255,255'},${.03+r()*.06})`;g.fillRect(x,0,1,h);}
  for(let i=0;i<260;i++){g.fillStyle=`rgba(90,70,50,${r()*.06})`;g.fillRect(r()*w,r()*h,1+r()*6,1);}});}
// 바느질 땀(살짝 들쭉날쭉) 한 줄, 체인 스티치 고리
const svgURL=x=>`url("data:image/svg+xml,${encodeURIComponent(x)}")`;
function stitchSVG(c){return svgURL(`<svg xmlns='http://www.w3.org/2000/svg' width='40' height='5'><g stroke='${c}' stroke-width='2.6' stroke-linecap='round'><path d='M2 2.6 L11 2.2'/><path d='M16 2.4 L24 2.9'/><path d='M29 2.5 L38 2.1'/></g></svg>`);}
function chainSVG(c){return svgURL(`<svg xmlns='http://www.w3.org/2000/svg' width='10' height='22'><path d='M5 1 C9 5 9 13 5 20 C1 13 1 5 5 1Z' fill='none' stroke='${c}' stroke-width='2.2'/></svg>`);}
(()=>{const r=document.documentElement.style;r.setProperty('--linen',`url(${linenTile('#E6DCCB',11).toDataURL()})`);r.setProperty('--linen-l',`url(${linenTile('#F2ECE0',12).toDataURL()})`);
  r.setProperty('--stitch-blue',stitchSVG('#3FA2D2'));r.setProperty('--stitch-red',stitchSVG('#D2433E'));r.setProperty('--chain',chainSVG('#D2433E'));})();
function applySkin(k,fromClick){if(k==='base')delete document.documentElement.dataset.skin;else document.documentElement.dataset.skin=k;
  $$('#skinSeg button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));try{localStorage.setItem('eSkin1',k);}catch(e){}
  // 시안 3: 몸통을 자수 노트 무늬로 바로 보여주기
  if(k==='folder2'&&fromClick){const i=mats.findIndex(m=>m.name==='자수 노트');if(i>=0){st.mat=i;coverTex();renderMats();draw();}}
  setTimeout(()=>{try{syncStageH();}catch(e){}},50);}
$('#skinSeg').onclick=e=>{const b=e.target.closest('button');if(b)applySkin(b.dataset.k,true);};
(()=>{let k='base';try{k=localStorage.getItem('eSkin1')||'base';}catch(e){}applySkin(k,false);})();

/* ---------- 시작 ---------- */""")

# ---------- 몸통 무늬: 자수 노트 (리넨 + 파란 러닝 스티치 + 빨간 체인 여백선) ----------
rep(" ['테라조','#EFE9E1','#F35C8A',", r""" ['자수 노트','#EFE6D6','#3FA2D2',(g,w,h,b,f)=>{g.fillStyle=b;g.fillRect(0,0,w,h);const r=rng(21);
   for(let y=0;y<h;y+=2){g.fillStyle=`rgba(${r()<.5?'90,70,50':'255,255,255'},${.05+r()*.08})`;g.fillRect(0,y,w,1);}
   for(let x=0;x<w;x+=2){g.fillStyle=`rgba(${r()<.5?'90,70,50':'255,255,255'},${.04+r()*.06})`;g.fillRect(x,0,1,h);}
   g.lineCap='round';
   // 파란 줄: 한 땀씩, 살짝 흔들리게 + 실의 볼록한 빛·그림자
   const P=800/26;for(let k=0;k<10;k++){const y0=40+k*80;for(let i=0;i<26;i++){const x0=i*P+P*.14,x1=x0+P*.66,dy=(r()-.5)*3,a=(r()-.5)*2.2;
     g.strokeStyle='rgba(40,30,20,.22)';g.lineWidth=8;g.beginPath();g.moveTo(x0,y0+dy+1.6);g.lineTo(x1,y0+dy+a+1.6);g.stroke();
     g.strokeStyle=f;g.lineWidth=7;g.beginPath();g.moveTo(x0,y0+dy);g.lineTo(x1,y0+dy+a);g.stroke();
     g.strokeStyle='rgba(255,255,255,.38)';g.lineWidth=2;g.beginPath();g.moveTo(x0+2,y0+dy-1.6);g.lineTo(x1-2,y0+dy+a-1.6);g.stroke();}}
   // 빨간 여백선: 체인 스티치 고리
   const Q=800/40;for(let i=0;i<40;i++){const y=i*Q,x=110+(r()-.5)*2;g.strokeStyle='#C93A36';g.lineWidth=3.6;g.beginPath();g.ellipse(x,y+Q/2,5,Q*.62,0,0,Math.PI*2);g.stroke();
     g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=1.2;g.beginPath();g.ellipse(x-1,y+Q/2-1,3.5,Q*.5,0,Math.PI*1.1,Math.PI*1.7);g.stroke();}}],
 ['테라조','#EFE9E1','#F35C8A',""")
open(p, 'w').write(s)
print('ok')
