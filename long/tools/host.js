// Doc Pip: the ONE recurring host. Never redraw him differently; always call drawHost.
// drawHost(g, x, y, s, {mood:'happy'|'wow'|'think'|'sad'|'laugh', talk:0..1, blink:bool, point:-1|0|1, t:seconds})
function drawHost(g,x,y,s,o){o=o||{};const t=o.t||0,mood=o.mood||'happy',talk=o.talk||0;
 g.save();g.translate(x,y+Math.sin(t*2.2)*4*s);g.scale(s,s);g.lineJoin='round';g.lineCap='round';
 const ink='#1e293b',body='#38bdf8',belly='#e0f2fe',beak='#f59e0b',coat='#ffffff';
 // feet
 g.fillStyle=beak;g.strokeStyle=ink;g.lineWidth=6;for(const fx of[-40,40]){g.beginPath();g.ellipse(fx,205,34,14,0,0,7);g.fill();g.stroke()}
 // lab coat body
 g.fillStyle=coat;g.beginPath();g.moveTo(-110,40);g.quadraticCurveTo(-130,200,-80,200);g.lineTo(80,200);g.quadraticCurveTo(130,200,110,40);g.closePath();g.fill();g.stroke();
 g.fillStyle=belly;g.beginPath();g.moveTo(-40,60);g.lineTo(0,190);g.lineTo(40,60);g.closePath();g.fill();g.stroke();
 // arm (pointing or resting)
 const p=o.point||0;g.strokeStyle=coat;g.lineWidth=34;g.beginPath();g.moveTo(95,80);g.lineTo(p?150+20*Math.sin(t*3):120,p?-10:170);g.stroke();
 g.strokeStyle=ink;g.lineWidth=5;g.beginPath();g.moveTo(-95,80);g.lineTo(-120,170);g.stroke();
 g.fillStyle=body;g.beginPath();g.arc(p?150+20*Math.sin(t*3):120,p?-10:170,20,0,7);g.fill();g.stroke();
 // head
 g.fillStyle=body;g.strokeStyle=ink;g.lineWidth=7;g.beginPath();g.ellipse(0,-40,135,120,0,0,7);g.fill();g.stroke();
 // ear tufts
 for(const sx of[-1,1]){g.beginPath();g.moveTo(sx*80,-140);g.lineTo(sx*120,-195);g.lineTo(sx*125,-120);g.closePath();g.fill();g.stroke()}
 // face disc
 g.fillStyle=belly;g.beginPath();g.ellipse(0,-30,105,80,0,0,7);g.fill();
 // round glasses + eyes
 const blink=o.blink||((t%4.1)<0.12);const er=mood=='wow'?30:24;
 for(const ex of[-48,48]){g.fillStyle='#fff';g.beginPath();g.arc(ex,-50,42,0,7);g.fill();g.lineWidth=8;g.strokeStyle='#7c3aed';g.stroke();
  g.fillStyle=ink;if(blink||mood=='laugh'){g.lineWidth=7;g.strokeStyle=ink;g.beginPath();g.arc(ex,-45,18,3.4,6.0);g.stroke()}
  else{g.beginPath();g.arc(ex+(mood=='think'?10:0),-48+(mood=='think'?-8:0),er*.55,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(ex+6,-56,5,0,7);g.fill()}}
 g.strokeStyle='#7c3aed';g.lineWidth=8;g.beginPath();g.moveTo(-8,-50);g.lineTo(8,-50);g.stroke();
 // brows
 g.strokeStyle=ink;g.lineWidth=7;for(const sx of[-1,1]){g.beginPath();const lift=mood=='wow'?-18:mood=='sad'?8:0;g.moveTo(sx*25,-105+lift+(mood=='sad'?-sx*0:0));g.lineTo(sx*75,-110+lift+(mood=='sad'?12:0));g.stroke()}
 // beak / mouth (opens with talk)
 const m=Math.max(0,Math.min(1,talk));g.fillStyle=beak;g.strokeStyle=ink;g.lineWidth=6;
 g.beginPath();g.moveTo(-22,0);g.lineTo(22,0);g.lineTo(0,22);g.closePath();g.fill();g.stroke();
 g.beginPath();g.moveTo(-18,6+m*4);g.lineTo(18,6+m*4);g.lineTo(0,22+m*26);g.closePath();g.fillStyle='#b45309';g.fill();g.stroke();
 if(mood=='happy'||mood=='laugh'){g.fillStyle='rgba(244,114,182,.5)';for(const sx of[-1,1]){g.beginPath();g.ellipse(sx*85,5,18,10,0,0,7);g.fill()}}
 // bow tie
 g.fillStyle='#ef4444';g.strokeStyle=ink;g.lineWidth=5;g.beginPath();g.moveTo(0,70);g.lineTo(-38,50);g.lineTo(-38,92);g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(0,70);g.lineTo(38,50);g.lineTo(38,92);g.closePath();g.fill();g.stroke();
 g.restore()}
if(typeof module!=='undefined')module.exports={drawHost};
