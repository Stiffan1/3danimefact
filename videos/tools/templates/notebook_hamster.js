window.DURATION=27.5;
const T=[0.15,2.49,5.022,8.471,10.683,14.73,18.073,21.117,23.947];
function hatch(){} // notebook doodle: flat marker fills
const FUR='#eaa456',BELLY='#fff3df',PINK='#f6b3b3',BR='#8a5a3b',BRL='#c28d64';
// front-facing sitting hamster, base y=0, ~560 tall at s=1
function hamster(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s,s);
 const ck=o.cheek||0, br=Math.sin(t*3)*5;
 // feet
 ell(-80,-10,55,24,PINK,4);ell(80,-10,55,24,PINK,4);
 // body
 ell(0,-190,200+ck*20,185+br,FUR,6);ell(0,-165,125,130,BELLY,4);
 // head
 X.save();X.translate(0,-370);X.rotate(Math.sin(t*1.9)*0.04+(o.tilt||0));
 circ(-110,-120,48,FUR,5);circ(110,-120,48,FUR,5);circ(-110,-120,28,PINK,3);circ(110,-120,28,PINK,3);
 // cheeks behind head outline
 const cr=90+ck*110, cR=o.cheekR!=null?90+o.cheekR*110:cr;
 const wob2=Math.sin(t*10)*ck*4;
 ell(-120-ck*70,40,cr,cr*0.85+wob2,FUR,6);ell(120+ck*70*(cR/cr),40,cR,cR*0.85-wob2,FUR,6);
 circ(0,0,150,FUR,6);ell(0,50,80,62,BELLY,4);
 const md=o.mood||'happy';
 for(const e of[-1,1]){const ex=e*62,ey=-25;
  if(md==='smug'){wline([[ex-24,ey+4],[ex,ey-8],[ex+24,ey+4]],7)}
  else if(md==='tired'){wline([[ex-24,ey],[ex+24,ey]],7);wline([[ex-20,ey+18],[ex+20,ey+18]],3,'#9b7bb0')}
  else{circ(ex,ey,md==='wide'?30:22,INK,3);dot(ex+7,ey-8,7,'#fff')}}
 ell(0,28,16,11,'#e07a8a',3);
 if(md==='wide'){X.fillStyle=INK;X.beginPath();X.ellipse(0,72,20,16,0,0,7);X.fill()}
 else{wline([[-22,55],[0,64],[22,55]],5)}
 // teeth
 shape(rect(-12,64,24,22),'#fffdf5',3);
 for(const e of[-1,1])for(let i=0;i<3;i++)wline([[e*55,40+i*12],[e*(150+i*8)+e*ck*90,24+i*20+Math.sin(t*3+i)*4]],3);
 X.restore();
 // paws
 if(o.paws!==false){ell(-60,-300+(o.pawLift||0),34,26,PINK,4);ell(60,-300+(o.pawLift||0),34,26,PINK,4)}
 X.restore()}
function hamXray(x,y,s,t,fill){ // pouches from cheeks down sides to hips
 X.save();X.translate(x,y);X.scale(s,s);
 for(const e of[-1,1]){const P=[];
  for(let i=0;i<=16;i++){const u=i/16;P.push([e*(150+60*Math.sin(u*3.1)),-330+u*240])}
  for(let i=16;i>=0;i--){const u=i/16;P.push([e*(60+30*Math.sin(u*3.1)),-330+u*240])}
  fillPoly(P,'#ffd23f',0.55);wline(P,6,'#2a6fdb',true);
  const n=Math.floor(fill*14);for(let k=0;k<n;k++){const u=(k%7)/7+0.05,v=Math.floor(k/7);dot(e*(95+v*45+20*Math.sin(u*3)),-310+u*220,13,'#a8743f')}}
 X.restore()}
function hamSide(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s,s);const r=o.run?t*22:0;
 for(const k of[0,1,2,3]){const ph=r+k*1.6;const lx=(k<2?-90:70)+Math.sin(ph)*30;wline([[lx-10*(k<2?1:-1),-50],[lx,0+Math.min(0,Math.cos(ph)*12)]],18,PINK)}
 ell(0,-130,190,115,FUR,6);ell(20,-90,130,60,BELLY,4);
 circ(170,-190,95,FUR,6);ell(200,-150,70,58,FUR,5);circ(140,-270,34,FUR,5);circ(140,-270,20,PINK,3);
 dot(195,-215,11);dot(199,-219,4,'#fff');ell(262,-180,12,9,'#e07a8a',3);
 for(let i=0;i<3;i++)wline([[250,-170+i*10],[330,-185+i*18+Math.sin(t*4+i)*4]],3);
 if(o.sweat){for(let i=0;i<2;i++){const u=(t*1.5+i/2)%1;X.save();X.globalAlpha=1-u;circ(110+i*40,-300+u*80,10,'#bfe3ff',3);X.restore()}}
 X.restore()}
function bear(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s,s);
 ell(-80,-12,60,26,BRL,4);ell(80,-12,60,26,BRL,4);
 ell(0,-200,190,200,BR,6);ell(0,-170,110,130,BRL,4);
 X.save();X.translate(0,-420);X.rotate(Math.sin(t*1.3)*0.03);
 circ(-110,-110,45,BR,5);circ(110,-110,45,BR,5);circ(-110,-110,24,BRL,3);circ(110,-110,24,BRL,3);
 circ(0,0,145,BR,6);ell(0,50,75,58,BRL,4);ell(0,22,26,18,INK,3);
 const md=o.mood||'shock';
 for(const e of[-1,1]){const ex=e*58,ey=-30;
  if(md==='tired'){wline([[ex-22,ey],[ex+22,ey]],7);wline([[ex-24,ey+14],[ex,ey+22],[ex+24,ey+14]],4,'#5a3d6e');wline([[ex-24,ey+26],[ex,ey+34],[ex+24,ey+26]],4,'#5a3d6e')}
  else{circ(ex,ey,md==='shock'?26:18,'#fff',4);dot(ex,ey,9)}}
 if(md==='shock'){X.fillStyle=INK;X.beginPath();X.ellipse(0,82,22,20+Math.sin(t*9)*3,0,0,7);X.fill()}else wline([[-24,74],[0,66],[24,74]],5);
 X.restore();
 if(o.facepalm){X.save();X.translate(0,-440);ell(40,-30,70,45,BR,5,-0.4);X.restore()}
 if(o.mug){shape(rect(110,-300,70,80),'#fffdf5',4);wline([[180,-285],[200,-275],[200,-245],[180,-235]],5);hand('☕',145,-262,1,'#fff')}
 X.restore()}
function melon(x,y,r,rot=0){X.save();X.translate(x,y);X.rotate(rot);ell(0,0,r,r*0.78,'#3e9b4f',5);for(let i=-2;i<=2;i++)wline([[i*r*0.3,-r*0.72],[i*r*0.35,r*0.72]],4,'#23713a');X.restore()}
function pumpkin(x,y,r,rot=0){X.save();X.translate(x,y);X.rotate(rot);ell(-r*0.4,0,r*0.6,r*0.8,'#f28a2e',4);ell(r*0.4,0,r*0.6,r*0.8,'#f28a2e',4);ell(0,0,r*0.6,r*0.85,'#f79a3e',4);shape(rect(-6,-r*0.95,12,r*0.25),'#3e7d3a',3);X.restore()}
function bread(x,y,r,rot=0){X.save();X.translate(x,y);X.rotate(rot);ell(0,0,r*1.2,r*0.6,'#d9a05b',4);for(let i=-1;i<=1;i++)wline([[i*r*0.5-12,-r*0.3],[i*r*0.5+12,-r*0.5]],4,'#a86c2e');X.restore()}
function snack(k,x,y,r,rot){[melon,pumpkin,bread][k%3](x,y,r,rot)}
function ground(y,c='#cfe3b5'){fillPoly([[0,y],[W,y],[W,H],[0,H]],c);wline([[-20,y],[W+20,y]],6)}
function bubble(s,x,y,sz=44){X.save();X.translate(x,y);X.font=sz+'px AB';const w=X.measureText(s).width+60;shape([[-w/2,-50],[w/2,-50],[w/2,36],[20,36],[-6,70],[-14,36],[-w/2,36]],'#fffdf5',4);hand(s,0,-6,sz,INK);X.restore()}
function shelfItems(x0,y0,n,gone,cols){for(let i=0;i<n;i++){if(i<gone)continue;const x=x0+i*78;shape(rect(x,y0-90,58,90),cols[i%cols.length],4);fillPoly(rect(x+8,y0-60,42,24),'#fffdf5')}}
function paper(){X.fillStyle='#fbfaf3';X.fillRect(0,0,W,H);
 X.strokeStyle='rgba(90,140,210,0.28)';X.lineWidth=3;for(let y=150;y<H;y+=70){X.beginPath();X.moveTo(0,y);X.lineTo(W,y);X.stroke()}
 X.strokeStyle='rgba(225,80,80,0.5)';X.lineWidth=4;X.beginPath();X.moveTo(110,0);X.lineTo(110,H);X.stroke();
 for(const y of[400,960,1520]){X.fillStyle='#e6e3d6';X.beginPath();X.arc(52,y,22,0,7);X.fill()}}
const G=1500;
window.seek=function(t){
 BOIL=Math.floor(t*10);SEED=0;X.setTransform(1,0,0,1,0,0);paper();
 X.setTransform(1,0,0,1,Math.sin(t*0.7)*5,Math.cos(t*0.5)*4);
 if(t<T[1]){ // HOOK
  const z=1+t*0.025;X.save();X.translate(540,1300);X.scale(z,z);X.translate(-540,-1300);
  ground(G);
  bear(170,G,0.55,t,{mood:'shock'});
  const cyc=(t*0.9)%1, push=ease(cyc/0.7);
  hamster(600,G,1.0,t,{cheek:0.55+0.35*push,cheekR:0.6+0.4*push,mood:'smug',pawLift:-20});
  // watermelon being stuffed into right cheek
  const mx=600+150+230-110*push, my=G-370;
  X.save();X.globalAlpha=cyc<0.85?1:cl((1-cyc)/0.15);melon(mx,my,110*(1-0.4*push),0.3);X.restore();
  bubble('?!',170,G-590,56);
  X.restore();
  txt('WHAT IF A HAMSTER',540,240,96,'#fff','center',-0.02);txt('WERE AS BIG',540,370,120,'#ffd23f','center',0.015,1+Math.sin(t*6)*0.03);txt('AS A BEAR?',540,500,120,'#fff','center',-0.01);
 } else if(t<T[2]){ // 300 kg
  const u=t-T[1];const g=ease((u-0.15)/1.6);ground(G);
  shape(rect(420,G-50,560,50),'#c9ccd2',5);
  hamster(700,G-50,0.12+0.73*g,t,{mood:g>0.95?'smug':'happy'});
  bear(230,G,0.78,t,{mood:'shock'});
  lcd(fmt(300*g)+' kg',600,1690,560);
  if(u>1.8)tag('SAME SIZE AS ME?!',260,G-760,32,-0.05);
  cap('PICTURE A',260,T[1],t,100,'#fff');cap('300 KG HAMSTER',390,T[1]+0.5,t,104,'#ffd23f');
 } else if(t<T[3]){ // 1/5 of weight in cheeks
  const u=t-T[2];const f=ease((u-0.3)/2.6);ground(G);
  hamster(560,G,1.0,t,{cheek:0.1+0.9*f,mood:'happy'});
  // seeds flying in
  for(let i=0;i<6;i++){const p=((u*1.6+i/6)%1);const sx=(i%2?1000:80),sy=900+i*40;const ex=(i%2?720:400),ey=G-370;X.save();X.globalAlpha=p<0.9?1:0;ell(sx+(ex-sx)*p,sy+(ey-sy)*p-Math.sin(p*3.14)*120,22,14,'#a8743f',3,p*6);X.restore()}
  // pie gauge
  const px=860,py=720;ell(px,py,120,120,'#fffdf5',5);X.save();X.fillStyle='#ffd23f';X.beginPath();X.moveTo(px,py);X.arc(px,py,112,-Math.PI/2,-Math.PI/2+f*0.2*Math.PI*2);X.closePath();X.fill();X.restore();
  wline([[px,py],[px,py-118]],4);hand(Math.round(20*f)+'%',px,py+170,64,INK);hand('of its weight',px,py+225,34,INK);
  cap('ABOUT 1/5',290,T[2]+0.2,t,112,'#ffd23f');cap('IN ITS CHEEKS',430,T[2]+1.4,t,88,'#fff');
 } else if(t<T[4]){ // x-ray to hips
  const u=t-T[3];ground(G);
  hamster(540,G,1.05,t,{cheek:0.8,mood:'wide'});
  const a=cl(u/0.35);X.save();X.globalAlpha=0.55*a;X.fillStyle='#163a6b';X.fillRect(0,700,W,G-680);X.restore();
  X.save();X.globalAlpha=a;hamXray(540,G,1.05,t,0.7);X.restore();
  tag('X-RAY',190,760,40,-0.05);
  if(u>0.6){const k=cl((u-0.6)/0.4);arrow(930,1180,820+0*k,1300,'#ffd23f');tag('HIPS!',930,1130,44,0.05);arrow(150,1000,300,1050,'#ffd23f');tag('POUCH',170,950,38,-0.04)}
  cap('ALL THE WAY',290,T[3],t,104,'#fff');cap('TO THE HIPS!',430,T[3]+0.6,t,112,'#ffd23f');
 } else if(t<T[5]){ // 60 kg of snacks
  const u=t-T[4];const g=ease((u-0.2)/2.8);ground(G);
  hamster(540,G,0.95,t,{cheek:0.4+1.0*g,mood:g>0.9?'smug':'happy'});
  for(let i=0;i<5;i++){const p=((u*1.1+i/5)%1);const left=i%2==0;const sx=left?-80:1160,sy=760+i*60;const ex=left?250:830,ey=G-380;
   if(u<3.1){X.save();X.globalAlpha=p<0.88?1:0;snack(i,sx+(ex-sx)*p,sy+(ey-sy)*p-Math.sin(p*3.14)*160,60*(1-p*0.5),p*5);X.restore()}}
  shape(rect(240,1600,600,150),'#fffdf5',6);hand('SNACKS IN CHEEKS',540,1640,38,INK);hand(fmt(60*g)+' kg',540,1705,74,'#e23b2a');
  cap('~60 KG OF SNACKS',290,T[4]+0.1,t,96,'#ffd23f');cap('IN ITS FACE.',430,T[4]+2.5,t,116,'#fff');
 } else if(t<T[6]){ // wheel 9 km
  const u=t-T[5];X.save();X.fillStyle='#1d2a4a';X.fillRect(0,640,W,H-640);X.restore();
  for(let i=0;i<40;i++){const sx=(nz(i*3)*0.5+0.5)*W,sy=660+(nz(i*5)*0.5+0.5)*500;dot(sx,sy,2+((i+BOIL)%3==0?2:0),'#fff7c2')}
  circ(900,780,60,'#fff3b0',4);
  ground(1720,'#2c3d2a');
  const cx=540,cy=1260,R=420,a=t*2.2;
  wline([[cx-200,1720],[cx,cy],[cx+200,1720]],16,'#b9b2a8');
  X.save();X.strokeStyle=INK;X.lineWidth=10;X.beginPath();X.arc(cx,cy,R,0,7);X.stroke();X.strokeStyle='#d9d4cc';X.lineWidth=6;X.stroke();X.restore();
  for(let i=0;i<12;i++){const b=a+i/12*Math.PI*2;wline([[cx+Math.cos(b)*R,cy+Math.sin(b)*R],[cx+Math.cos(b)*(R-40),cy+Math.sin(b)*(R-40)]],5,'#d9d4cc')}
  for(let i=0;i<6;i++){const b=a+i/6*Math.PI*2;wline([[cx,cy],[cx+Math.cos(b)*R,cy+Math.sin(b)*R]],4,'rgba(217,212,204,.7)')}
  hamSide(cx,cy+R-8,0.85,t,{run:true,sweat:u>2});
  const km=9*ease((u-0.2)/2.8);
  shape(rect(250,1760,580,130),'#fffdf5',6);hand('KM TONIGHT',540,1795,36,INK);hand(km.toFixed(1)+' km',540,1855,64,'#2a6fdb');
  cap('ABOUT 9 KM',290,T[5]+0.1,t,112,'#ffd23f');cap('IN ONE NIGHT',430,T[5]+0.9,t,96,'#fff');
 } else if(t<T[7]){ // street awake
  const u=t-T[6];X.save();X.fillStyle='#1d2a4a';X.fillRect(0,640,W,H-640);X.restore();
  // big wheel behind
  const cx=760,cy=1050,R=330,a=t*2.4;X.save();X.strokeStyle='#d9d4cc';X.lineWidth=8;X.beginPath();X.arc(cx,cy,R,0,7);X.stroke();X.restore();
  for(let i=0;i<6;i++){const b=a+i/6*Math.PI*2;wline([[cx,cy],[cx+Math.cos(b)*R,cy+Math.sin(b)*R]],4,'rgba(217,212,204,.6)')}
  hamSide(cx,cy+R-8,0.6,t,{run:true});
  if(Math.floor(t*4)%2==0)txt('SQUEAK!',760,660+0,58,'#fff','center',0.08,1,9);
  ground(1650,'#2c3d2a');
  const lit=Math.min(4,Math.floor(u*1.8)+1);
  for(let i=0;i<3;i++){const hx=150+i*300,hy=1650;shape(rect(hx-110,hy-260,220,260),['#e6b8a2','#b8cbe6','#d9e6b8'][i],5);shape([[hx-140,hy-260],[hx,hy-380],[hx+140,hy-260]],'#9a5a4a',5);
   for(const e of[-1,1]){shape(rect(hx+e*55-35,hy-200,70,70),i*2+(e>0?1:0)<lit+1?'#ffe27a':'#3b4566',4)}}
  bear(185,1610,0.28,t,{mood:'tired',mug:true});
  tag('AWAKE: '+Math.min(6,lit+2),820,1760,40,0.04);
  cap('THE WHOLE STREET',270,T[6]+0.9,t,92,'#fff');cap('IS AWAKE',400,T[6]+1.4,t,112,'#ffd23f');
 } else if(t<T[8]){ // supermarket empty
  const u=t-T[7];ground(G,'#e9e4d8');
  shape(rect(140,640,440,110),'#e23b2a',5);hand('SUPERMARKET',360,698,48,'#fff');
  const gone=Math.floor(ease(u/2.2)*5);
  for(let r=0;r<3;r++){const y=900+r*210;shelfItems(170,y,5,gone+(r==1?0:r==0?0:0),['#6fb7e0','#f2b6c8','#9cd38a','#ffd23f']);shape(rect(150,y,420,18),'#a86c45',4)}
  hamster(810,G,0.5,t,{cheek:1.6,cheekR:1.6,mood:'smug',paws:false});
  // items flying to hamster
  if(u<2.2)for(let i=0;i<4;i++){const p=((u*2+i/4)%1);const sx=230+i*90,sy=900+(i%3)*210-45;X.save();X.globalAlpha=1-p*0.6;shape(rect(sx+(780-sx)*p-25,sy+(1230-sy)*p-35,50,70),['#6fb7e0','#f2b6c8','#9cd38a','#ffd23f'][i],3);X.restore()}
  if(gone>=5){tag('EMPTY',360,1110,60,-0.08)}
  tag('(joke!)',880,1640,32,0.05);
  cap('EVERY SHELF:',270,T[7]+0.2,t,100,'#fff');cap('EMPTY.',400,T[7]+1.4,t,130,'#ffd23f');
 } else { // punchline
  const u=t-T[8];ground(G);
  hamster(520,G,0.8,t,{cheek:1.6,cheekR:1.6,mood:'happy',tilt:0.08});
  bear(930,G,0.36,t,{mood:'tired',facepalm:u>0.6});
  bubble('WHAT FOOD?',540,820,52);
  const s=back((u-1.2)/0.4);if(u>1.2){X.save();X.translate(540,400);X.scale(s,s);txt('HAM-',0,-90,160,'#ffd23f','center',-0.03);txt('STUFFED!',0,80,160,'#ffd23f','center',0.02,1+Math.sin(t*5)*0.03);X.restore();tag('(joke!)',880,600,32,0.05)}
 }
};
window.ready=document.fonts.load('100px AB');
