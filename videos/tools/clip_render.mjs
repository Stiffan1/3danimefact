// node render.mjs [--stills t1,t2] [--fps 30] ; serves this folder on :8765
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import {spawnSync} from 'node:child_process';
const a=process.argv.slice(2), opt=(n,d)=>{const i=a.indexOf('--'+n);return i<0?d:a[i+1]};
const root=process.cwd(), types={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(8765);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
p.on('pageerror',e=>console.error('PAGEERR',e.message)); p.on('console',m=>m.type()==='error'&&console.error('CONSOLE',m.text()));
await p.goto('http://127.0.0.1:8765/index.html'); await p.waitForFunction(()=>window.seek&&window.ready);
await p.evaluate(async()=>{await document.fonts.ready;await window.ready});
const D=await p.evaluate(()=>window.DURATION), fps=+opt('fps',30);
const shot=async(t,f)=>{await p.evaluate(t=>window.seek(t),t);await p.screenshot({path:f,type:'jpeg',quality:92});};
const st=opt('stills',null);
if(st){fs.mkdirSync('stills',{recursive:true});for(const t of st.split(',').map(Number))await shot(t,`stills/s_${t.toFixed(2)}.jpg`);}
else{fs.rmSync('frames',{recursive:true,force:true});fs.mkdirSync('frames');const N=Math.round(D*fps),t0=Date.now();
  for(let i=0;i<N;i++){await shot(i/fps,`frames/${String(i).padStart(5,'0')}.jpg`);if(i%60==0)console.log(i,((Date.now()-t0)/1000).toFixed(0)+'s');}}
await b.close();srv.close();
