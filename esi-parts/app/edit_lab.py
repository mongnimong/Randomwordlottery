p = 'e-maker-src.html'
s = open(p).read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)


# ---------- 앱 이름 ----------
rep('<title>E씨 공방</title>', '<title>E씨 실험실</title>')
rep('<h1>E씨 공방</h1>', '<h1>E씨 실험실</h1>')
rep('<h2>🧪 새 파츠 만들기 (실험)</h2>', '<h2>새 파츠 만들기</h2>')
rep('흰 종이에 그린 파츠 그림(사진·스캔)을 올리면, 흰 바탕을 자동으로 지우고 캔버스에 붙여요.',
    '종이에 그린 파츠를 찍어 올리면, 그림만 남기고 종이·책상 같은 배경을 자동으로 지워 캔버스에 붙여요.')

# ---------- 새 파츠: 사진에서 그림만 골라내기 ----------
i = s.index("async function loadStk(f){")
j = s.index("function renderStkSw(){")
new = r"""// 처리된 그림 캔버스 → 투명도·채운 부분·밝기 정보(색 바꾸기·잡기용)
function setStkFromCanvas(cv){if(!cv){stkCv=null;return;}const w=cv.width,h=cv.height,d=cv.getContext('2d').getImageData(0,0,w,h).data;
  stkA=new Uint8Array(w*h);stkFill=new Uint8Array(w*h);stkLum=new Float32Array(w*h);
  for(let i=0;i<w*h;i++){const a=d[i*4+3],l=.3*d[i*4]+.59*d[i*4+1]+.11*d[i*4+2];stkA[i]=a;stkLum[i]=l;stkFill[i]=a>200&&l>110?1:0;}
  stkCv=cv;stkCache={};}
async function loadStk(f){if(!f)return;try{const url=URL.createObjectURL(f);const im=new Image();im.src=url;await im.decode();URL.revokeObjectURL(url);
  const sc=Math.min(1,1000/Math.max(im.naturalWidth,im.naturalHeight)),W=Math.round(im.naturalWidth*sc),H=Math.round(im.naturalHeight*sc),N=W*H;
  const c0=mk(W,H,g=>g.drawImage(im,0,0,W,H)),d=c0.getContext('2d').getImageData(0,0,W,H).data;
  const lum=new Float32Array(N),sat=new Float32Array(N);
  for(let i=0;i<N;i++){const r=d[i*4],g2=d[i*4+1],b=d[i*4+2];lum[i]=.3*r+.59*g2+.11*b;sat[i]=Math.max(r,g2,b)-Math.min(r,g2,b);}
  // 종이 밝기(밝은 쪽 상위값)와 그 자리의 조명(크게 흐린 밝기) → 그림자·얼룩진 종이에서도 먹선만 골라냄
  const P=[...lum].sort((a,b)=>a-b)[Math.floor(N*.9)];
  const box=(src,R)=>{const t=new Float32Array(N),o=new Float32Array(N);
    for(let y=0;y<H;y++){let acc=0;const row=y*W;for(let x=-R;x<W;x++){if(x+R<W)acc+=src[row+x+R];if(x-R-1>=0)acc-=src[row+x-R-1];if(x>=0)t[row+x]=acc/(Math.min(W-1,x+R)-Math.max(0,x-R)+1);}}
    for(let x=0;x<W;x++){let acc=0;for(let y=-R;y<H;y++){if(y+R<H)acc+=t[(y+R)*W+x];if(y-R-1>=0)acc-=t[(y-R-1)*W+x];if(y>=0)o[y*W+x]=acc/(Math.min(H-1,y+R)-Math.max(0,y-R)+1);}}return o;};
  const bgL=box(lum,Math.round(Math.max(W,H)/25));
  const ink=new Uint8Array(N),seed=new Uint8Array(N);
  for(let i=0;i<N;i++){ink[i]=(lum[i]<bgL[i]*.7&&lum[i]<P*.6)?1:0;seed[i]=ink[i]||(sat[i]>45&&lum[i]>70&&lum[i]<P*.98)?1:0;}
  // 선의 작은 끊김을 메우려고 살짝 부풀림
  const sd=new Uint8Array(N);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;if(seed[i]){for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const X=x+dx,Y=y+dy;if(X>=0&&Y>=0&&X<W&&Y<H)sd[Y*W+X]=1;}}}
  // 덩어리마다: 사진 가장자리에 닿거나(책상·종이 끝) 바깥이 어두운(종이 테두리) 덩어리는 버리고, 그림 덩어리만 남김
  const lab=new Int32Array(N),comps=[];let id=0;
  for(let s0=0;s0<N;s0++){if(!sd[s0]||lab[s0])continue;id++;const st2=[s0];lab[s0]=id;let area=0,edge=false,minx=W,miny=H,maxx=0,maxy=0;
    while(st2.length){const i=st2.pop();area++;const x=i%W,y=(i/W)|0;if(x===0||y===0||x===W-1||y===H-1)edge=true;if(x<minx)minx=x;if(x>maxx)maxx=x;if(y<miny)miny=y;if(y>maxy)maxy=y;
      if(x>0&&sd[i-1]&&!lab[i-1]){lab[i-1]=id;st2.push(i-1);}if(x<W-1&&sd[i+1]&&!lab[i+1]){lab[i+1]=id;st2.push(i+1);}
      if(y>0&&sd[i-W]&&!lab[i-W]){lab[i-W]=id;st2.push(i-W);}if(y<H-1&&sd[i+W]&&!lab[i+W]){lab[i+W]=id;st2.push(i+W);}}
    comps.push({id,area,edge,minx,miny,maxx,maxy});}
  const big=Math.max(1,...comps.filter(c=>!c.edge).map(c=>c.area));
  const keep=new Uint8Array(id+1);
  for(const c of comps){if(c.edge||c.area<big*.06||c.area<N*.0004)continue;
    // 덩어리 바로 바깥(테두리 상자 둘레) 밝기가 종이처럼 밝아야 그림
    let sum=0,cnt=0;const m=6,x0=Math.max(0,c.minx-m),x1=Math.min(W-1,c.maxx+m),y0=Math.max(0,c.miny-m),y1=Math.min(H-1,c.maxy+m);
    for(let x=x0;x<=x1;x+=2){sum+=lum[y0*W+x]+lum[y1*W+x];cnt+=2;}for(let y=y0;y<=y1;y+=2){sum+=lum[y*W+x0]+lum[y*W+x1];cnt+=2;}
    if(sum/cnt>P*.78)keep[c.id]=1;}
  const kept=new Uint8Array(N);for(let i=0;i<N;i++)if(sd[i]&&keep[lab[i]])kept[i]=1;
  // 선 안쪽(둘러싸인 곳)은 채움으로 포함: 바깥에서부터 범람시켜 닿지 않는 곳 = 그림 안
  const out=new Uint8Array(N),q=[];for(let x=0;x<W;x++)q.push(x,(H-1)*W+x);for(let y=0;y<H;y++)q.push(y*W,y*W+W-1);
  while(q.length){const i=q.pop();if(out[i]||kept[i])continue;out[i]=1;const x=i%W,y=(i/W)|0;if(x>0)q.push(i-1);if(x<W-1)q.push(i+1);if(y>0)q.push(i-W);if(y<H-1)q.push(i+W);}
  let x0=W,y0=H,x1=0,y1=0;for(let i=0;i<N;i++)if(!out[i]){const x=i%W,y=(i/W)|0;if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
  if(x1<=x0){toast('그림을 찾지 못했어요. 종이에 진한 선으로 그린 그림을 가까이 찍어 주세요.');return;}
  const pad=4,cw=x1-x0+1+pad*2,ch=y1-y0+1+pad*2,cv=mk(cw,ch,()=>{}),og=cv.getContext('2d'),od=og.createImageData(cw,ch);
  for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){const i=y*W+x,j=(y-y0+pad)*cw+(x-x0+pad);if(out[i])continue;
    const e=(x>0&&out[i-1])||(x<W-1&&out[i+1])||(y>0&&out[i-W])||(y<H-1&&out[i+W]);
    // 선 안쪽 종이 부분은 조명 얼룩을 지우고 깨끗한 흰색으로
    let r=d[i*4],g2=d[i*4+1],b=d[i*4+2];if(!ink[i]&&sat[i]<30&&lum[i]>bgL[i]*.8){r=g2=b=250;}
    od.data[j*4]=r;od.data[j*4+1]=g2;od.data[j*4+2]=b;od.data[j*4+3]=e?150:255;}
  og.putImageData(od,0,0);setStkFromCanvas(cv);
  const base=K*Math.min(1,260/Math.max(cw,ch));st.stk={x:500,y:470,scale:base,rot:0,base};st.stkColor=null;
  if(!st.order.includes('stk'))st.order.push('stk');renderStkSw();select('stk');renderLayers();toast('그림만 골라서 붙였어요. 끌어서 옮겨 보세요');}
  catch(e){console.error(e);toast('이 그림은 열 수 없어요. JPG나 PNG로 골라 주세요.');}}
"""
s = s[:i] + new + s[j:]
rep("$('#stkDel').onclick=()=>{stkCv=null;", "$('#stkDel').onclick=()=>{setStkFromCanvas(null);")

# ---------- 새 파츠도 저장·되돌리기에 포함 ----------
rep("function lightState(){const {sel,...rest}=st;return {s:JSON.stringify(rest),p:JSON.stringify(patColors()),m:mats[st.mat],bg:bgImg};}",
    "function lightState(){const {sel,...rest}=st;return {s:JSON.stringify(rest),p:JSON.stringify(patColors()),m:mats[st.mat],bg:bgImg,stk:stkCv};}")
rep("function sameState(a,b){return a&&b&&a.s===b.s&&a.p===b.p&&a.m===b.m&&a.bg===b.bg;}",
    "function sameState(a,b){return a&&b&&a.s===b.s&&a.p===b.p&&a.m===b.m&&a.bg===b.bg&&a.stk===b.stk;}")
rep("const mi=mats.indexOf(h.m);st.mat=mi>=0?mi:0;bgImg=h.bg;refreshUI();",
    "const mi=mats.indexOf(h.m);st.mat=mi>=0?mi:0;bgImg=h.bg;if(h.stk!==stkCv)setStkFromCanvas(h.stk);refreshUI();")
rep("bgPhoto:st.bg==='photo'?smallURL(bgImg,800):null};}",
    "bgPhoto:st.bg==='photo'?smallURL(bgImg,800):null,stkPng:stkCv&&st.stk?pngURL(stkCv,700):null,stkK:stkCv?Math.min(1,700/Math.max(stkCv.width,stkCv.height)):1};}\n"
    "function pngURL(cv,max){const sc=Math.min(1,max/Math.max(cv.width,cv.height));return mk(Math.round(cv.width*sc),Math.round(cv.height*sc),(g,w,h)=>g.drawImage(cv,0,0,w,h)).toDataURL('image/png');}")
rep("  if(st.bg==='photo'){const c=await urlToCanvas(S.bgPhoto);if(c)bgImg=c;else st.bg='clear';}",
    "  if(st.bg==='photo'){const c=await urlToCanvas(S.bgPhoto);if(c)bgImg=c;else st.bg='clear';}\n"
    "  if(S.stkPng&&st.stk){const c=await urlToCanvas(S.stkPng);if(c){setStkFromCanvas(c);const kk=S.stkK||1;st.stk.scale/=kk;st.stk.base/=kk;}else st.stk=null;}else{setStkFromCanvas(null);st.stk=null;}\n"
    "  if(!st.stk)st.order=st.order.filter(g=>g!=='stk');")

# ---------- 이미지 저장: 휴대폰에서 확실히 되게 ----------
rep("""  showModal(`<img alt="완성된 E씨" src="${o.toDataURL('image/png')}">`,'이미지를 길게 누르거나 오른쪽 클릭해서 저장하세요.');};""",
"""  // 공유 시트(아이폰: '이미지 저장')가 되면 그걸로, 아니면 이미지를 띄워 길게 눌러 저장
  try{const file=new File([blob],fname,{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],title:'E씨'});return;}}catch(e){if(e&&e.name==='AbortError')return;}
  const u=URL.createObjectURL(blob);
  showModal(`<img alt="완성된 E씨" src="${u}" style="-webkit-touch-callout:default;user-select:auto"><p style="margin:8px 0 0"><a class="btn small" href="${u}" download="${fname}">파일로 내려받기</a></p>`,'이미지를 길게 눌러 "사진 앱에 저장"을 고르거나, 아래 버튼으로 내려받으세요.');};""")
open(p, 'w').write(s)
print('ok')
