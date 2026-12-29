const WHITE='#fbfaf4',YEL='#ffd23f',DINO='#7cc46a',WOOD='#b9824c';
const G=1450;
function farm(t,lab=false,board=true){
 fillPoly([[0,G],[W,G],[W,H],[0,H]],lab?'#e6e0f0':'#cfe6a8');wline([[-20,G],[W+20,G]],6);
 if(!lab){ // barn + fence
  shape([[60,G],[60,G-300],[190,G-400],[320,G-300],[320,G]],'#d9604c',5);shape(rect(150,G-170,80,170),'#8a3a2c',4);
  for(let i=0;i<5;i++)wline([[700+i*80,G],[700+i*80,G-110]],6);wline([[680,G-80],[1060,G-80]],6);wline([[680,G-40],[1060,G-40]],6);
  circ(930,880,60,'#ffe08a',4);
 } else if(board){ shape(rect(700,G-260,300,260),'#fffdf5',4);for(let i=0;i<4;i++)wline([[730,G-220+i*55],[960,G-220+i*55]],3,'rgba(43,36,32,.4)');hand('LAB 2014',850,G-300,40)}
}
// tail polygon: from (0,0) going left. kind 'dino' or 'stick'
function tailShape(len,sw,kind){
 if(kind==='stick'){X.save();X.rotate(-0.25+sw*0.08);shape(rect(-len,-9,len,18),WOOD,4);ell(-len,0,22,20,'#c9a37a',4);X.restore();return}
 const pts=[],bot=[];const N=10;
 for(let i=0;i<=N;i++){const u=i/N;const x=-len*u, y=-40*u+Math.sin(u*3+sw)*60*u*u, w=(1-u)*70+6;pts.push([x,y-w/2]);bot.push([x,y+w/2])}
 const P=pts.concat(bot.reverse());shape(P,DINO,5);
 for(let i=1;i<N;i+=2){const u=i/N,x=-len*u,y=-40*u+Math.sin(u*3+sw)*60*u*u-((1-u)*70+6)/2;shape([[x-18,y+4],[x,y-34*(1-u)-10],[x+18,y+4]],'#5a9e4c',3)}
}
// chicken facing right, feet at (0,0). o: tail (0..1), kind, sw, jacket, xray(0..1 femur upright), walk, lean, mood, scale
function chicken(x,y,s,t,o={}){X.save();X.translate(x,y);X.scale(s,s);
 const walk=o.walk||0, step=Math.sin(walk*Math.PI*2), bob=Math.abs(step)*10, lean=o.lean||0;
 // legs
 const hipY=-170, kneeA=o.xray!=null?o.xray:0;
 for(const e of[-1,1]){const ph=e*step*30;
  wline([[-10+e*18,hipY+40],[ -10+e*18+ph,-8]],12,'#e8a33a');wline([[-10+e*18+ph,-6],[ 20+e*18+ph,0],[-30+e*18+ph,0]],8,'#e8a33a')}
 X.save();X.translate(0,-bob);X.rotate(lean);
 if(o.tail)X.save(),X.translate(-130,-250),tailShape(o.tail*(o.kind==='stick'?260:430),(o.sw||0),o.kind||'dino'),X.restore();
 ell(0,-260,170,130,WHITE,6);ell(-140,-300,60,80,'#f2ede0',5,-0.6); // body + back feathers
 ell(-20,-250,90,55,'#efe8d8',4,-0.2); // wing
 if(o.jacket){shape([[-150,-330],[60,-360],[80,-180],[-140,-170]],'#6fa8dc',5);for(let i=0;i<3;i++)wline([[-110+i*60,-340],[-100+i*60,-190]],3,'rgba(255,255,255,.6)');hand('VELCRO',-30,-260,34,'#fff')}
 // neck + head
 ell(120,-400,70,95,WHITE,6);
 shape([[100,-500],[115,-545],[135,-505],[150,-550],[165,-500],[180,-530],[185,-480]],'#e0433a',4);
 shape([[185,-420],[250,-400],[185,-385]],'#f2a23a',4);ell(185,-365,16,26,'#e0433a',3);
 const mood=o.mood||'proud';
 if(mood==='wide'){circ(150,-430,20,'#fff',4);dot(154,-430,9)}else{dot(150,-430,10);wline([[132,-452],[168,-446]],4)}
 X.restore();
 // xray femur overlay
 if(o.xr){X.save();X.globalAlpha=o.xr;shape(rect(-170,-420,330,300),'rgba(40,60,90,0.85)',4);
  const ang=(1-kneeA)*1.35+kneeA*0.75; // from horizontal-ish to more upright
  const hx=-40,hy=-300,kx=hx+Math.cos(ang)*150,ky=hy+Math.sin(ang)*150;
  wline([[hx,hy],[kx,ky]],18,'#f3f0e6');dot(hx,hy,16,'#f3f0e6');dot(kx,ky,14,'#f3f0e6');wline([[kx,ky],[kx-10,-130]],14,'#f3f0e6');
  X.restore();}
 X.restore();}
function bucket(x,y,tip,col='#9aa7b4'){X.save();X.translate(x,y);X.rotate(tip*1.45);shape([[-40,0],[40,0],[50,-90],[-50,-90]],col,4);wline([[-50,-90],[0,-140],[50,-90]],3);X.restore()}
function counterChip(n,x,y){X.save();X.translate(x,y);shape(rect(-230,-48,460,96),'#fffdf5',5);hand('KNOCKED OVER: '+n,0,4,44,INK);X.restore()}
function stamp(s1,s2,t0,t){const u=t-t0;if(u<0)return;const sc=1+2*Math.max(0,1-u/0.25);X.save();X.translate(540,660);X.rotate(-0.08);X.scale(sc,sc);X.globalAlpha=cl(u/0.15);
 X.strokeStyle='#c8322b';X.lineWidth=12;X.strokeRect(-420,-120,840,240);txt(s1,0,-40,74,'#e0433a','center',0,1,8);txt(s2,0,58,52,'#e0433a','center',0,1,8);X.restore()}
function gauge(x,y,v,lab){X.save();X.translate(x,y);shape(rect(-300,-40,600,80),'#fffdf5',5);shape(rect(-296,-36,592*v,72),'#f2a23a',0);wline(rect(-300,-40,600,80),5,INK,true);hand(lab,0,-80,44);X.restore()}
function coffee(x,y,t,rip){X.save();X.translate(x,y);shape(rect(-260,0,520,30),'#a5713f',5);shape([[-80,0],[-90,-160],[90,-160],[80,0]],'#fffdf5',5);wline([[90,-130],[140,-110],[140,-60],[85,-50]],8);
 ell(0,-150,88,18,'#6b3f1f',3);for(let k=0;k<3;k++){const r=((t*1.6+k/3)%1);X.globalAlpha=rip*(1-r);wline((()=>{const p=[];for(let i=0;i<20;i++){const a=i/20*6.283;p.push([Math.cos(a)*80*r,-150+Math.sin(a)*16*r])}return p})(),3,'#e8d2b0',true);X.globalAlpha=1}
 X.restore()}
function confetti(t,t0){const u=t-t0;if(u<0)return;for(let i=0;i<70;i++){const x=(nz(i*3)*0.5+0.5)*W,v=300+(nz(i*5)*.5+.5)*500,y=-50+u*v,rot=u*4+i;X.save();X.translate(x+Math.sin(u*3+i)*30,y);X.rotate(rot);X.fillStyle=['#e0433a','#ffd23f','#7cc46a','#6fa8dc','#f2a23a'][i%5];X.fillRect(-10,-6,20,12);X.restore()}}
const KO=[[0.1,1],[1.3,2],[3.4,3],[8.6,4],[12.6,5],[16.4,6],[20.6,7],[24.6,8],[25.6,9]];
const ko=t=>{let n=0;KO.forEach(([a,b])=>{if(t>=a)n=b});return n};
function hook(t){farm(t);
 const sw=Math.sin(t*3.2)*1.2;
 for(let i=0;i<3;i++){const hitT=[-0.2,1.3,99][i];bucket(150+i*130,G,ease((t-hitT)/0.35)*(i<2?1:0),['#9aa7b4','#c9b48a','#9fc0d6'][i])}
 chicken(640,G,1.05,t,{tail:1,sw:sw,mood:'proud',walk:t*0.4});
 txt('WHAT IF A CHICKEN',540,240,96,'#fff','center',-0.02);txt('HAD A',540,370,96,'#fff','center',0.015);txt('DINOSAUR TAIL?',540,510,128,YEL,'center',-0.01,1+Math.sin(t*6)*0.03);
 counterChip(ko(t),540,1700);
}
window.seek=function(t){
 BOIL=Math.floor(t*10);SEED=0;X.setTransform(1,0,0,1,0,0);X.fillStyle='#f4ecd8';X.fillRect(0,0,W,H);
 SPECK.forEach(([x,y,r,a])=>{X.fillStyle=`rgba(120,90,60,${a})`;X.fillRect(x,y,r,r)});
 X.strokeStyle='rgba(120,150,190,0.15)';X.lineWidth=2;for(let y=120;y<H;y+=64){X.beginPath();X.moveTo(0,y);X.lineTo(W,y);X.stroke()}
 X.setTransform(1,0,0,1,Math.sin(t*0.7)*5,Math.cos(t*0.5)*4);
 if(t<T[1]){hook(t);return}
 if(t<T[2]){const u=t-T[1];farm(t);
  chicken(600,G,1.0,t,{tail:1,sw:Math.sin(t*3)*1.2,mood:u>1?'wide':'proud'});
  bucket(200,G,ease((u-1.1)/0.3)*0.9+0.0,'#9fc0d6');
  cap('SOUNDS SILLY.',300,T[1],t,104,'#fff');
  stamp('SCIENTISTS',"ACTUALLY TRIED IT (2014)",T[1]+1.3,t);
  counterChip(ko(t),540,1700);return}
 if(t<T[3]){const u=t-T[2];farm(t,true);
  const s=0.55+ease(u/0.8)*0.25;
  chicken(470,G,s,t,{tail:ease((u-0.6)/0.6),kind:'stick',jacket:u>1.2,sw:Math.sin(t*2)*0.5,walk:u*0.3});
  cap('REAL EXPERIMENT',300,T[2],t,96,YEL);
  if(u>0.9)tag('WOODEN TAIL',190,G-480,40,-0.05);
  if(u>1.6)tag('VELCRO JACKET',640,G-560,40,0.04);
  if(u>2.4)cap('FROM A FEW DAYS OLD',440,T[2]+2.4,t,74,'#fff');
  bucket(900,G,ease((u-2.2)/0.3),'#c9b48a');
  counterChip(ko(t),540,1700);return}
 if(t<T[4]){const u=t-T[3];farm(t,true);
  // balance beam
  const tilt=0.12*Math.sin(t*2.2)*Math.max(0,1-u/2);X.save();X.translate(540,G-40);shape([[-60,40],[60,40],[0,-120]],'#d8cfc0',4);X.rotate(tilt);shape(rect(-380,-140,760,22),'#a5713f',4);X.restore();
  chicken(330,G-150+tilt*-200,0.55,t,{mood:'wide'});
  X.save();X.translate(770,G-180+tilt*200);shape(rect(-120,-8,240,16),WOOD,4);ell(-120,0,22,20,'#c9a37a',4);X.restore();
  const g=ease((u-0.5)/1.5);gauge(540,780,g*0.15,'TAIL = '+Math.round(g*15)+'% OF BODY WEIGHT');hand('(about)',540,860,36);hand('0%',250,850,30);hand('100%',830,850,30);
  cap('ABOUT 15%',330,T[3],t,120,YEL);
  if(u>2.3){for(let i=0;i<4;i++){if(u>2.3+i*0.3)tag(['NEW TAIL','EVERY','FEW','DAYS!'][i],180+i*240,1010,40,(i%2?0.05:-0.05))}}
  counterChip(ko(t),540,1700);return}
 if(t<T[5]){const u=t-T[4];farm(t,true,false);
  const up=ease((u-1.2)/1.2);
  chicken(300,G,0.8,t,{xr:1,xray:0,mood:'proud'});
  chicken(780,G,0.8,t,{xr:1,xray:up,tail:1,kind:'stick',lean:-0.12*up,mood:'wide'});
  hand('NO TAIL',300,G+90,44);hand('WITH TAIL',780,G+90,44);
  if(u>0.6)arrow(640,G-470,800,G-470,'#e0433a');
  cap('WEIGHT FORWARD',300,T[4]+0.5,t,96,'#fff');
  if(u>1.6)cap('THIGH BONE MORE UPRIGHT',440,T[4]+1.6,t,66,YEL);
  counterChip(ko(t),540,1700);return}
 if(t<T[6]){const u=t-T[5];farm(t);
  const px=-150+u*260;
  for(let k=0;k<8;k++){const fx=-150+k*95;if(fx<px-60){X.save();X.translate(fx,G+40+(k%2)*30);for(const a of[-0.5,0,0.5])wline([[0,0],[Math.sin(a)*34,-Math.cos(a)*26]],7,'#6b5a3a');X.restore()}}
  chicken(px,G,0.9,t,{tail:1,sw:Math.sin(t*4)*1.0,walk:u*1.4,lean:-0.12,mood:'proud'});
  bucket(820,G,ease((u-2.2)/0.3),'#9aa7b4');
  tag('KNEE ✗',220,820,48,-0.05);tag('HIP ✓',820,820,48,0.05);
  cap('WALKS FROM THE HIP',330,T[5],t,84,'#fff');
  if(u>2)cap('LIKE A DINOSAUR!',480,T[5]+2,t,96,YEL);
  if(u>3.2)hand('(how scientists think they walked)',540,960,34);
  counterChip(ko(t),540,1700);return}
 if(t<T[7]){const u=t-T[6];farm(t);
  const rip=cl(u/0.6);
  coffee(300,G-260,t,rip);
  hand("FARMER'S COFFEE",300,G-470,40);
  const stomp=Math.floor(u*2.4);const sh=(u*2.4%1)<0.2?6:0;X.save();X.translate(sh,0);
  chicken(820,G,0.75,t,{tail:1,sw:Math.sin(t*3)*0.8,walk:u*1.2,mood:'proud'});X.restore();
  bucket(560,G,ease((u-1.4)/0.3),'#c9b48a');bucket(660,G,ease((u-2.4)/0.3),'#9fc0d6');
  cap('...RIPPLE...',330,T[6]+0.2,t,100,'#fff');
  if(u>2.6){X.save();X.translate(900,G-640);shape([[-110,-55],[110,-55],[110,45],[10,45],[-20,80],[-20,45],[-110,45]],'#fffdf5',4);hand('cluck.',0,-4,44);X.restore()}
  tag('(joke!)',540,1820,30,0.03);
  counterChip(ko(t),540,1700);return}
 // ending
 const u=t-T[7];
 if(t>=28.6){hook(0.02*(t-28.6));const f=cl(1-(t-28.6)/0.2);if(f>0){X.setTransform(1,0,0,1,0,0);X.fillStyle=`rgba(244,236,216,${f})`;X.fillRect(0,0,W,H)}return}
 farm(t);
 chicken(560,G,1.0,t,{tail:1,sw:Math.sin(t*5)*1.4,mood:'proud',walk:t*0.5});
 bucket(150,G,1);bucket(280,G,1,'#c9b48a');
 confetti(t,T[7]);
 cap('CLUCK-A-SAURUS!',420,T[7],t,120,YEL);if(u>0.4)tag('(joke!)',540,560,34,0.04);
 counterChip(ko(t),540,1700);
};
window.ready=document.fonts.load('100px AB');
</script></body></html>
