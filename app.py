"""DHASA · Ejecutar con python app.py"""
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = r"""<!doctype html>
<html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>DHASA · Cierre de mes</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#11132b;color:#fff6dc;font:bold clamp(12px,1.7vw,17px) monospace;text-align:center;display:grid;place-items:center;min-height:100svh;background-image:radial-gradient(#26274a 1px,transparent 1px);background-size:16px 16px}
main{width:min(96vw,940px);padding:12px 0}canvas{image-rendering:pixelated;width:100%;display:block}
button{font:inherit;color:inherit;border:3px solid #535582;background:#26284c;box-shadow:0 4px #080c21;cursor:pointer;padding:10px;touch-action:none;user-select:none}
button:active{transform:translateY(3px)}button:hover,button.selected{border-color:#ffdc69;background:#393662}
#cards{display:flex;gap:1%;justify-content:center;flex-wrap:wrap;row-gap:10px}
#cards button{width:19%;padding:6px 0}#cards canvas{width:min(90%,124px);margin:auto}
small{display:block;color:#bfc6ef;margin:5px 0;font-size:.8em}
.primary{background:#ffcb50;border-color:#fff199;color:#301938;box-shadow:0 5px #c56137;padding:12px 30px}
#info{color:#65f4da;min-height:2.4em}#game{border:3px solid #686599}
.bar{display:flex;justify-content:space-between;gap:6px;margin:10px 0}
.pad{display:flex;gap:7px}.pad button{min-width:0;height:56px}.pad button:nth-child(3){margin-left:auto;background:#753d96}
[hidden]{display:none!important}dialog{background:#23244a;color:white;border:4px solid #ffcf56}dialog::backdrop{background:#10112999}
@media(max-width:580px){#cards button{width:31%}#cards canvas{width:74px}}
@media(orientation:landscape) and (max-height:600px){#play{width:min(96vw,136svh);margin:auto;position:relative;padding-bottom:10svh}.pad{position:absolute;bottom:0;width:100%;opacity:.73}.pad button{height:10svh;padding:2px}.hint{display:none}.bar{margin:0 0 5px}.bar button{padding:3px}main{padding:0}}

.pad{margin-top:12px;gap:clamp(5px,2vw,16px);touch-action:none}
.pad button{width:20%;height:clamp(64px,10svh,84px);font-size:clamp(13px,3.6vw,19px);border-radius:12px;padding:0;-webkit-touch-callout:none}
.pad button:nth-child(-n+2){font-size:25px;background:#344276;border-color:#8192d6}
.pad button.down{transform:translateY(4px);filter:brightness(1.5);box-shadow:none}
@media(pointer:coarse){.hint{display:none}}
@media(orientation:landscape) and (max-height:600px){
 #play{width:min(98vw,calc((100svh - 112px)*1.77));padding:0}
 .pad{position:static;opacity:1;margin:5px auto;width:min(96vw,850px);position:relative;left:50%;transform:translateX(-50%)}
 .pad button{height:58px}
 .bar{align-items:center;height:36px}.bar p{margin:0}
}

#turn{display:none}
#home{position:relative;width:min(96vw,174svh,940px);margin:auto}
#enter{position:absolute;bottom:5%;left:50%;transform:translateX(-50%);font-size:clamp(16px,4svh,28px);padding:2svh 5vw;letter-spacing:2px}
#enter:active{bottom:4%}
main{padding:0}
#menu{width:min(94vw,940px);margin:auto}
#cards button{width:19%}
#cards canvas{width:min(90%,26svh,124px)}
#homeBtn{margin-right:10px}
@media(orientation:landscape) and (max-height:720px){
 #menu p{margin:2svh 0}
 #menu p:last-child,.hint{display:none}
 #cards button{padding:2px}
 #info{min-height:2em}
 #play{width:min(96vw,calc((100svh - 110px)*1.75));position:relative;margin:auto;padding:0}
 .bar{align-items:center;height:36px;margin:0 0 4px}.bar p{margin:0}.bar button{padding:5px}
 .pad{position:relative;left:50%;transform:translateX(-50%);width:min(94vw,850px);margin:5px auto}
 .pad button{height:54px}
}
@media(orientation:portrait){
 main,dialog[open]{display:none}
 #turn{display:block;font-size:17px;padding:24px}
 #turn b{display:block;color:#ffcf56;font-size:54px}
}

@media(orientation:landscape){
 #play{position:fixed;inset:0;width:100vw;height:100dvh;overflow:hidden;touch-action:none;background:#181936}
 #game{width:100%;height:100%;border:none}
 #play .bar{position:absolute;inset:2% 2% auto auto;height:auto;margin:0}
 #play .bar button{color:white;border:2px solid #ffffff90;border-radius:12px;padding:0;width:clamp(35px,11dvh,58px);aspect-ratio:1;font-size:clamp(16px,6dvh,28px);background:#191c42ce}
 #play #place,#play .hint{display:none}
 #play .pad{position:absolute;inset:auto 2.5% 2% 2.5%;width:auto;transform:none;margin:0;gap:2vw;pointer-events:none;align-items:end}
 #play .pad button{pointer-events:auto;display:grid;place-items:center;width:clamp(44px,min(20dvh,13vw),104px);aspect-ratio:1;height:auto;background:#20254bc9;border:2px solid #d1eaffce;border-radius:50%;font-size:clamp(19px,8dvh,40px);box-shadow:inset 0 -5px #0003,0 3px #10132c80;color:white;text-shadow:0 2px #17194780}
 #play #power{background:#772dc3d9;border-color:#ffc9ff;font-size:clamp(12px,4.5dvh,23px);align-content:center}
 #power:before{content:'★';font-size:1.45em;color:#fff197}
 #play .pad button:last-child{background:#ffbf36ed;border-color:#fff5bd;color:#462139;font-size:clamp(12px,4.5dvh,23px);align-content:center;text-shadow:none}
 .pad button:last-child:before{content:'▲';font-size:1.4em}
 #play .pad button.down{filter:brightness(1.45);transform:scale(.92)}
 #menu{font-size:clamp(11px,3.8dvh,17px)}
}
@media(max-height:290px){#menu p{margin:3px}#cards canvas{width:22dvh}#menu button{padding:4px}#info{min-height:1.4em}}

#cards button{border:2px solid #535880;border-radius:10px;background:linear-gradient(160deg,#363860,#191d40);position:relative;transition:transform .18s}
#cards button.selected{border-color:var(--accent);box-shadow:0 4px var(--accent);transform:translateY(-4px);background:linear-gradient(145deg,color-mix(in srgb,var(--accent) 35%,#161833),#191b39)}
#cards button.selected:after{content:'✓';position:absolute;right:5%;top:4%;color:var(--accent)}
#cards canvas{width:min(90%,25dvh,154px)}
#menu p:first-child{font-size:clamp(13px,5dvh,26px);letter-spacing:2px;color:#ffda75;margin:3dvh auto 4dvh}
#menu #info{background:#202340;padding:2dvh 1vw;border-left:4px solid currentColor;margin:3dvh auto;min-height:0}
#menu p:last-child{display:none}
#play #fire{background:#146982ed;border-color:#95ffff;font-size:clamp(11px,4dvh,21px);align-content:center}
#fire:before{content:'◉';font-size:1.6em}
#play #power{margin-left:0}
#talk{position:absolute;inset:0;background:#14153433;display:flex;align-items:end;justify-content:center;padding:3dvh}
#talk button{width:min(92vw,850px);display:flex;align-items:center;text-align:left;gap:2vw;background:#fff6db;color:#23233f;border:4px solid #353354;outline:3px solid #ffcb65;border-radius:12px;font-size:clamp(13px,4.3dvh,22px);line-height:1.35}
#talk canvas{width:min(18vw,29dvh,158px);border-radius:8px}
#talk strong,#talk small{display:block;color:#653691}
#talk small{color:#095c69;text-align:right}
#talk span{flex:1}
#play.scene .pad,#play.scene .bar{display:none}
@keyframes appear{from{transform:translateY(24px);opacity:0}}
#talk button,#cards button.selected canvas{animation:appear .25s ease-out}
body{background:linear-gradient(#c6edff,#f3fbff 70%,#d9f6ed);color:#193552}
#menu p:first-child{color:#173656;margin:0 auto 6dvh}
#cards{margin-bottom:7dvh}
#cards button,#homeBtn{background:white;color:#173656;border:2px solid #bad9e9;box-shadow:0 4px #a7cada;border-radius:12px;padding-bottom:2.5dvh}
#cards button.selected{background:color-mix(in srgb,var(--accent) 14%,white);border-color:var(--accent);box-shadow:0 5px var(--accent)}
#cards button.selected:after{color:#193552}
#homeBtn,#start{padding:2dvh 4vw;border-radius:10px}
#turn b{color:#00618b}
#hud{position:absolute;top:2%;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:.75em;padding:.38em 1em;border-radius:99px;background:#fff;border:2px solid #ffffffdb;box-shadow:0 3px 0 #285f833d,0 5px 15px #17476525;white-space:nowrap;font:800 clamp(10px,min(1.7vw,3.9dvh),21px) Arial,sans-serif;color:#173552;pointer-events:none}
#hud canvas{width:5.8em;image-rendering:auto}
#zone{border-left:1px solid #bfd6e6;padding-left:.72em;display:flex;align-items:center;gap:.32em}
#zone svg{width:1em;fill:#008b90}
#stage{background:#d5f6f1;color:#086763;border-radius:99px;padding:.38em .7em;font-size:.85em;letter-spacing:.04em}
#hearts{display:flex;gap:.18em;color:#f44868}
#hearts svg{width:1.12em;filter:drop-shadow(0 1px #a5254d)}
#play .bar button{border-radius:50%;box-shadow:0 3px #20416644}
@media(max-width:640px),(max-aspect-ratio:3/2){#hud{font-size:1.68vw;gap:.5em;padding:.4em .7em}#play .bar{left:2%;justify-content:space-between;pointer-events:none}#play .bar button{pointer-events:auto}}

#home{position:fixed;inset:0;width:100vw;height:100dvh;overflow:hidden}
#logo{height:100%;width:100%}
#enter{border-radius:99px;background:linear-gradient(#ffe77a,#ffb632);border:clamp(2px,.7dvh,5px) solid #fff6c0;box-shadow:0 1.2dvh #cc602a,0 2dvh 3dvh #10183277;padding:0 10dvh;height:16dvh;font-size:clamp(15px,6dvh,38px);animation:float 2.4s ease-in-out infinite}
@keyframes float{50%{filter:brightness(1.1) drop-shadow(0 0 7px #ffce5480)}}
#enter:active{animation:none;bottom:4%}
@media(prefers-reduced-motion:reduce){#enter{animation:none}}
</style>
<aside id="turn"><b>↻</b><h2>Gira tu celular</h2>Para jugar DHASA, coloca la pantalla en horizontal.</aside><main>
<section id="home">
<canvas id="logo" width="400" height="225" aria-label="DHASA Business Solutions en San Isidro"></canvas>
<button class="primary" id="enter">▶ INICIAR</button></section>
<section id="menu" hidden>
<p>ELEGIR PERSONAJE</p>
<div id="cards"></div>
<button id="homeBtn">‹ Portada</button><button class="primary" id="start">▶ JUGAR</button>
<p>Recoge soles, salta sobre las multas y llega a DHASA en San Isidro.</p>
</section>
<section id="play" hidden>
<div class="bar"><button id="back" aria-label="Equipo">‹</button><p id="place"></p><button id="pause" aria-label="Pausa">II</button></div>
<div id="hud"><canvas id="badge" width="400" height="120" aria-label="DHASA"></canvas><span id="zone"><svg viewBox="0 0 20 24"><path fill-rule="evenodd" d="M10 24Q0 14 0 10a10 10 0 1 1 20 0Q20 14 10 24M6 10a4 4 0 1 0 8 0a4 4 0 1 0-8 0"/></svg><span id="town"></span></span><span id="stage"></span><span id="hearts"></span></div>
<canvas id="game" width="400" height="225"></canvas>
<div class="pad"><button data-k="ArrowLeft">◀</button><button data-k="ArrowRight">▶</button><button data-k="KeyZ" id="fire">Disparo</button><button data-k="KeyX" id="power">Poder</button><button class="primary" data-k="Space">Saltar</button></div>
<div id="talk" hidden><button id="next"><canvas id="face" width="18" height="16"></canvas><span><strong id="speaker"></strong><span id="line"></span><small id="action"></small></span></button></div>
<p class="hint">← → Mover · Espacio Saltar · X Poder · P Pausa</p>
</section>
<dialog id="result"><h2 id="title"></h2><p id="score"></p><button id="team">Equipo</button> <button class="primary" id="again"></button></dialog>
</main>
<script>
const $=id=>document.getElementById(id),ink='#201c39',gold='#ffce43',white='#fff9e1',
people=[
['Joe',0,'#17ceba','Turbo','Corre más rápido y arrolla multas.'],
['Nicolás',1,'#549afa','Congelar','Detiene a los enemigos y permite atravesarlos.'],
['Sonia',1,'#eb629d','Koala','Se transforma, salta alto y aplasta multas al tocarlas.'],
['Ellen',3,'#ac79ff','Escudo','Una burbuja la protege de las multas.'],
['Rodrigo',2,'#ff793e','Vuelo','Mantén Subir para ascender y suelta para planear.']],
areas=['Surquillo','Santa Anita','SJL','San Isidro'],sites=['Mercado N° 1','Mercado Mayorista','Estación Los Jardines']
let c=$('logo').getContext('2d'),id=2,d=1,t=0
function box(x,y,w,h,col){c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),w,h)}
function label(s,x,y,size=8,col=white){c.font='bold '+size+'px monospace';c.fillStyle=col;c.textAlign='center';c.fillText(s,Math.round(x),y)}
function sprite(rows,pal,x,y){
 rows.forEach((r,j)=>[...r].forEach((v,i)=>{if(pal[v])box(x+i,y+j,1,1,pal[v])}))
}
function hero(i,x,y,k=false,step=0){
 let hair=['#382536','#402634','#52243c','#853b34','#231c32'][i],skin=['#efa66f','#ffbc86','#ffc299','#ffc692','#ffbc86'][i]
 const pal={h:hair,s:skin,b:ink,w:white,a:people[i][2],g:'#a5b3cd',p:'#fc9996',l:'#99edff'}
 if(!k&&(i===2||i===3))box(x+1,y+3,12,11,hair)
 if(!k&&i===2)box(x+4,y-1,5,3,hair)
 sprite(k?[
 'gggg......gggg','gppggggggggppg','gppggggggggppg','gggggggggggggg','..ggbgbbgbgg..','..ggggbbgggg..','...gggbbggg...','....gggggg....','...gggwwggg...','..gggwwwwggg..','..gggwwwwggg..','...gggwwggg...','....gggggg....','....gggggg....'
 ]:[
 '....hhhhhh....','..hhhhhhhhhh..','..hhhhhhhhhhh.','..hhhhhsssssh.','..hhhsssssssh.','..hsssbsssbss.','..hsssbsssbss.','...ssssssssss.','....ssssbbss..','...aaawwwaa...','..aaaaw bwaaa..'.replace(' ',''),'..saawbbwaas..','..saaawwaa as..'.replace(' ',''),'....bbbbbb....'
 ],pal,x,y)
 if(!k&&(i===1||i===2))sprite(['bbbbbbbbbbb','blllb.blllb','bbbbb.bbbbb'],pal,x+3,y+5)
 for(let j=0;j<2;j++){let a=x+4+j*4+(j?step:-step);box(a,y+14,2,2,k?pal.g:ink);box(a,y+16,3,1,ink)}
}
function sky(cam,h){
 let width=c.canvas.width
 box(0,0,width,h,['#68c9ed','#83dbed','#ffad85'][d])
 for(let j=0;j<5;j++)box(0,h-10-j*10,width,10,'rgba(255,240,189,'+(.7-j*.14)+')')
 box(319,10,28,36,'#fff3aa');box(315,14,36,28,'#fff3aa')
 for(let j=0;j<width/88+1;j++){let x=j*88-(cam*.06+t*.08)%88,y=13+j%3*9;box(x,y,44,5,white);box(x+8,y-5,25,6,white);box(x+14,y-10,12,6,white)}
 for(let j=0;j<width/8+14;j++){
 let x=j*8-cam*.15%96,a=10+Math.floor((1+Math.cos(j*Math.PI/6))*(d===2?28:10))
 box(x,h-a,8,a,d===2?'#bb7076':'#71b2cc')
 if(d===2)box(x,h-a,5,4,'#f9c688')
 }
 for(let j=0;j<width/31+4;j++){let x=j*31-cam*.28%93,a=12+j%3*6
 box(x,h-a,30,a,['#547ea9','#488cac','#934f70'][d])
 for(let z=4;z<28;z+=8)box(x+z,h-a+4,4,5,'#fdd584')}
}

function brand(x,y,w){
 c.save();c.translate(x,y);c.scale(w/200,w/200)
 box(0,0,200,60,'white')
 const nodes=[[34,9,'#00618b'],[55,30,'#e96200'],[34,51,'#ffcb00'],[13,30,'#99bc00']]
 nodes.forEach(([a,b,color],i)=>{
 let [u,v]=nodes[(i+1)%4]
 c.strokeStyle=color;c.lineWidth=3.4;c.beginPath();c.moveTo(a,b);c.lineTo(a+.73*(u-a),b+.73*(v-b));c.stroke()
 c.fillStyle='white';c.beginPath();c.arc(a,b,3.6,0,7);c.fill();c.stroke()
 })
 c.textAlign='center';c.fillStyle='black';c.font='1000 32px sans-serif'
 c.strokeStyle='black';c.lineWidth=1.3;c.strokeText('DHASA',128,34,128);c.fillText('DHASA',128,34,128)
 c.font='10px sans-serif';c.fillText('BUSINESS SOLUTIONS',128,48,119)
 c.restore()
}

// Portada panorámica
const calm=matchMedia('(prefers-reduced-motion: reduce)')
function cover(now){
 const canvas=$('logo'),w=Math.round(225*innerWidth/innerHeight),offset=Math.round(w/2)-200
 if(canvas.width!==w)canvas.width=w
 const prev=c,oldD=d,oldT=t
 c=canvas.getContext('2d');d=1;t=calm.matches?0:now/16.67
 sky(0,146)
 for(let i=0;i<w/43;i++){
  let a=i*43,b=66+Math.round(22*Math.sin(i*7))
  box(a,b,38,146-b,'#78b8cc');box(a+4,b-4,28,4,'#78b8cc')
  for(let j=0;j<4;j++)for(let k=b+6;k<131;k+=11)box(a+5+j*8,k,5,7,'#ade0e3')
 }
 box(0,146,w,79,'#57ab76');box(0,163,w,62,'#31375b');box(0,163,w,5,'#ffe0a6')
 for(let i=0;i<w;i+=32)box(i,196,18,3,'#9293ae')
 c.save();c.translate(offset,0)
 for(let side of [-1,1])for(let j=225;j<w/2+55;j+=85){
  let a=200+side*j
  box(a-4,105,8,58,'#723f3c')
  for(let k=-1;k<=1;k++){
   let u=a+k*17+Math.round(Math.sin(t/40+j)*2),v=90+Math.abs(k)*14
   box(u-19,v-10,38,39,'#17594d');box(u-23,v,46,20,'#21715b')
   box(u-16,v-18,32,27,'#58a551');box(u-9,v-21,18,7,'#a2cc53')
  }
  box(a-16,151,32,12,'#20694e');box(a-12,147,24,7,'#67b24e')
  for(let k=0;k<5;k++)box(a-12+k*5,151+k%2*4,3,3,k%2?gold:white)
 }
 const scale=Math.min(1,w/353)
 c.translate(200,163);c.scale(scale,scale);c.translate(-200,-163)
box(72,17,256,146,ink)
box(76,21,248,142,'#4d5180')
for(let i=0;i<10;i++){
 let u=81+24*i
 box(u,94,21,65,ink);box(u+2,96,17,59,'#57abc5')
 box(u+2,96,4,59,'#9edbe2');box(u+2,118,17,4,ink)
}
function panel(a,b,width,h,r,color){
 c.beginPath();c.roundRect(a,b,width,h,r);c.fillStyle=color;c.fill()
}
panel(65,10,270,86,16,'#214464');panel(68,12,264,80,14,'white')
brand(80,16,240)
for(let i=0;i<3;i++){
 let l=3+Math.round(2*Math.sin(t/16+i*2)),a=[76,322,306][i],b=[25,76,14][i]
 box(a-l,b,2*l+1,1,gold);box(a,b-l,1,2*l+1,gold)
}
box(158,112,84,51,ink);box(151,106,98,10,'#ffbe46')
for(let a of [165,202]){
 box(a,120,33,42,'#326395');box(a+3,123,27,30,'#75c3d3')
 box(a===165?191:205,138,4,10,gold)
}
for(let a of [27,373,66,334]){
 box(a-6,111,12,51,'#663e46');box(a-3,124,3,37,'#bd7750')
 for(let j of [-1,1,0]){
 let u=a+j*19,b=(a===27||a===373?67:103)+Math.abs(j)*13
 box(u-16,b-16,32,38,'#184d49');box(u-21,b-10,42,23,'#23705b')
 box(u-14,b-20,28,25,'#489957');box(u-10,b-23,20,8,'#94ce59')
 for(let n=0;n<4;n++)box(u-13+n*7,b+n%2*6,3,4,'#203d3e')
 }}
box(15,124,81,25,white);box(17,126,77,21,'#17534d')
label('SAN ISIDRO',55,135,9);label('EL OLIVAR',55,144,8,gold)
for(let i=0;i<5;i++){
 const phase=(t-i*17+360)%240,hop=phase<36?Math.sin(phase*Math.PI/36):0
 let a=124+i*38
 panel(a-10,164,20,3,2,'#94654d88')
 c.save();c.translate(a,165-Math.round(hop*13));c.scale(1.45,1.45)
 hero(i,-7,-17,false,Math.round(hop*2));c.restore()
}
c.restore()
for(let i=0;i<12;i++){
 let a=(i*113+t*.35)%(w+30)-15,b=70+(i*31+t*.32)%90
 if(Math.abs(a-w/2)>138){box(a,b,5,2,'#c5de55');box(a+3,b-1,3,2,'#f8dc53')}
}
c=prev;d=oldD;t=oldT
}
cover(0)
$('enter').onclick=()=>{$('home').hidden=true;$('menu').hidden=false}
$('homeBtn').onclick=()=>{$('menu').hidden=true;$('home').hidden=false}
const portrait=matchMedia('(orientation: portrait)')
portrait.onchange=()=>{if(portrait.matches&&run)stop('Pausa',true)}
people.forEach(([n,a],i)=>{
 let b=document.createElement('button');b.style.setProperty('--accent',people[i][2]);b.innerHTML='<canvas width="26" height="22"></canvas>'+n
 $('cards').append(b);c=b.firstChild.getContext('2d');hero(i,6,3)
 b.onclick=()=>{id=i;d=a;[...$('cards').children].forEach(e=>e.classList.toggle('selected',e===b));b.setAttribute('aria-label',n)}
})
$('cards').children[id].click()
c=$('badge').getContext('2d');brand(0,0,400)
c=$('game').getContext('2d')
let x,y,v,ground,hp,coins,foes,tiles,active,cool,hurt,run=false,keys={},count,cam,checkpoint
let W=400,fx=[],face=1,land=0
function fit(){
 if(portrait.matches)return
 W=Math.round(244*innerWidth/innerHeight)
 $('game').width=W;$('game').height=244
 c.imageSmoothingEnabled=false
}
addEventListener('resize',fit)
function burst(a,b,color,n=9){
 for(let i=0;i<n;i++)fx.push({a,b,u:Math.random()*3-1.5,v:-Math.random()*2.5,color,l:12+Math.random()*10})
}
let zoom=0,level=1,bank=0,shots=[],delay=0,win=0
const greetings=[
 '¡Mercado de Surquillo a la vista! Con mi turbo llego antes del cierre.',
 'Traje los libros de Santa Anita. Si aparece una multa, ¡la congelo!',
 '¡Vamos, Santa Anita! En modo koala puedo saltar sobre esos puestos.',
 '¡Salgo del centro financiero de San Isidro con los balances listos! ¡Escudo preparado!',
 'El tren ya salió de Los Jardines. ¡Hoy me toca volar!']
function talk(message,action,fn){
 run=false;keys={};$('play').classList.add('scene')
 $('talk').hidden=false
 const ctx=$('face').getContext('2d')
 ctx.fillStyle=people[id][2];ctx.fillRect(0,0,18,16)
 let prev=c;c=ctx;hero(id,2,2);c=prev
 $('speaker').textContent=people[id][0]+'  ·  '+(win?'DHASA':level+'/2  ·  '+(level===1?areas[d]:'San Isidro'))
 $('line').textContent=message
 $('action').textContent=action+' ▶'
 $('next').onclick=()=>{$('talk').hidden=true;$('play').classList.remove('scene');fn()}
 $('next').focus({preventScroll:true})
}
function start(stage=1){
 level=stage;if(stage===1)bank=0
 shots=[];zoom=delay=win=0

 fit();fx=[];face=1;land=0
 $('menu').hidden=true;$('play').hidden=false;$('place').textContent=people[id][0]+' · '+areas[d]
 x=30;y=184;v=active=cool=hurt=count=t=cam=0;ground=true;hp=3;keys={};checkpoint=30
 count=bank;let gaps=level===2?[245,515,810]:[[320,700],[290,650],[395,730],[355,665]][d]
 tiles=[];coins=[];foes=[]
 let a=0
 for(let b of [...gaps,1100]){
 tiles.push([a,184,b-a])
 let m=Math.floor((a+b)/2)
 tiles.push([m-47,level===2?126:138,94]);if(b<1100)tiles.push([b-77,154,52])
 for(let k=-1;k<=1;k++)coins.push([m+k*24,level===2?109:121])
 coins.push([a+62,166],[b===1100?b-100:b-48,b===1100?165:136])
 foes.push({x:m,l:m-55,r:m+55,s:level===2?.78:.55,kind:foes.length%2})
 a=b+40
 }
 draw()
 talk(level===1?greetings[id]+' Usa Disparo (Z) contra las multas.':'¡Ya estoy en El Olivar! La oficina está al otro lado del parque. Que no se me escape el cierre.', 'Empezar',()=>run=true)
}
function stop(msg,paused=false){
 run=false;keys={};$('title').textContent=msg;$('score').textContent=people[id][0]+' · '+count+' de '+(level===1?15:35)+' soles'
 $('again').textContent=paused?'Continuar':'Otra vez';$('again').onclick=()=>{$('result').close();if(paused)run=true;else start(level)}
 $('result').showModal()
}
function menu(){run=false;$('result').close();$('menu').hidden=false;$('play').hidden=true}
$('start').onclick=()=>start(1);$('back').onclick=$('team').onclick=menu
$('pause').onclick=()=>stop('Pausa',true);$('result').oncancel=e=>e.preventDefault()
function press(k){
 if(!run)return
 keys[k]=true
 if(k==='KeyZ')fire()
 if(k==='Space'&&ground){v=active&&id===2?-8:-6.6;ground=false}
 if(k==='KeyX'&&!cool){burst(x,y-9,people[id][2],24);zoom=45;active=240;cool=540;if(id===4){v=-4;ground=false}}
 if(k==='KeyP')stop('Pausa',true)
}
onkeydown=e=>{if(run&&['ArrowLeft','ArrowRight','Space','KeyX','KeyZ','KeyP'].includes(e.code)){e.preventDefault();if(!e.repeat)press(e.code)}}
onkeyup=e=>keys[e.code]=false
onblur=()=>{if(run)stop('Pausa',true)}
document.querySelectorAll('[data-k]').forEach(b=>{
 b.onpointerdown=e=>{b.classList.add("down");b.setPointerCapture(e.pointerId);press(b.dataset.k)}
 b.onlostpointercapture=b.onpointerup=b.onpointercancel=()=>{b.classList.remove("down");keys[b.dataset.k]=false}
 b.oncontextmenu=e=>e.preventDefault()
})
function fire(){
 if(delay)return
 delay=active?10:19
 shots.push({a:x+face*7,b:y-10,u:face*5,l:72,big:!!active})
}
function tick(){
 if(delay)delay--
 if(keys.KeyZ)fire()
 shots=shots.filter(p=>{
  p.a+=p.u
  let f=foes.find(f=>!f.dead&&Math.abs(f.x-p.a)<14&&Math.abs(p.b-175)<15)
  if(f){f.dead=true;burst(f.x,172,people[id][2],18);if(!p.big)return false}
  return --p.l>0
 })
 t++;if(land)land--
 fx=fx.filter(p=>{p.a+=p.u;p.b+=p.v;p.v+=.16;return --p.l>0})
 if(keys.ArrowRight||keys.ArrowLeft){
 face=keys.ArrowRight?1:-1
 if(ground&&t%6===0)burst(x-face*6,y-2,white,2)
 }
 if(active&&t%3===0)burst(x,y-10,people[id][2],2)
 if(active)active--;if(cool)cool--;if(hurt)hurt--
 x=Math.max(9,x+((keys.ArrowRight?1:0)-(keys.ArrowLeft?1:0))*(active&&id===0?3:2))
 let old=y
 if(active&&id===4){
  v=keys.Space?-2.4:Math.min(.85,v+.13)
  y=Math.max(78,y+v)
  if(y===78)v=0
 }else{v+=.34;y+=v}
 ground=false
 for(let [a,b,w] of tiles)if(x>a-5&&x<a+w+5&&old<=b&&y>=b){
 if(v>3){land=5;burst(x,b-1,white,6)}
 y=b;v=0;ground=true;if(b===184&&x>a+12&&x<a+w-12)checkpoint=a+25
 }
 if(y>250){hp--;x=checkpoint;y=184;v=0;hurt=75}
 for(let f of foes){
 if(f.dead)continue
 if(!(active&&id===1)){f.x+=f.s;if(f.x<f.l||f.x>f.r)f.s*=-1}
 if(Math.abs(x-f.x)<13&&y>=168&&y<200){
 if(old<=169&&v>0){burst(f.x,173,"#ff764f",16);f.dead=true;v=-5}
 else if(active&&[0,2].includes(id)){burst(f.x,173,"#ff764f",16);f.dead=true}
 else if(!hurt&&(!active||id===4)){hurt=100;hp--}
 }}
 coins=coins.filter(([a,b])=>{if(Math.abs(x-a)<12&&Math.abs(y-9-b)<15){burst(a,b,gold);count++;return false}return true})
 cam=Math.max(0,Math.min(1100-W,Math.round(x-W*.32)))
 if(hp<=0)stop('¡Se venció el plazo!')
 else if(x>=1030&&ground&&y===184){
  run=false;keys={};active=hurt=0;draw()
  if(level===1){
   bank=count
   talk('¡Listo! Reuní '+count+' de 15 soles. Ahora toca cruzar El Olivar y entregar los libros en DHASA.','Ir a San Isidro',()=>start(2))
  }else{
   win=1;$('play').classList.add('scene')
  }
 }
}
function draw(){
 let origin=d
 if(level===2||d===3)d=0
 sky(cam,165)
 if(d!==2)for(let j=0;j<W/35+4;j++){let a=j*35-Math.floor(cam*.23)%105,b=55+j%3*12;box(a,b,31,50,"#75b3ce");box(a+5,b-4,16,5,"#75b3ce");for(let k=0;k<4;k++)for(let z=0;z<3;z++)box(a+4+k*6,b+5+z*10,4,6,"#a6d8df")}
 box(0,165,W,79,'#444266')
 box(0,165,W,5,'#b7a6ab')
 for(let a=-cam%42;a<W;a+=42)box(a,175,21,2,'#908298')
 if(level===2){
  box(0,123,W,44,'#74b96d');box(0,162,W,22,'#e5bb83')
  for(let a=-Math.floor(cam*.65)%130;a<W+70;a+=130){
   box(a,83,9,80,'#684944')
   for(let j=-1;j<=1;j++){
    let u=a+j*21,b=79+Math.abs(j)*14
    box(u-20,b-10,46,41,'#235953');box(u-25,b,56,18,'#347663')
    box(u-17,b-16,38,29,'#599956');box(u-11,b-19,24,8,'#a1cb62')
    for(let i=0;i<5;i++)box(u-12+i*7,b+i%2*9,3,4,ink)
   }
   box(a+32,143,39,10,'#995535');box(a+32,155,39,4,'#703e38')
   for(let k of [35,65])box(a+k,159,3,6,ink)
  }
 }else if(origin===3){
  for(let j=0;j<W/78+4;j++){
   let a=j*78-Math.floor(cam*.48)%234,b=42+j%3*18
   box(a,b,74,165-b,'#315579');box(a+4,b+4,66,159-b,'#477fa1')
   for(let u=6;u<68;u+=11)for(let z=b+6;z<145;z+=13)box(a+u,z,8,10,(u+z)%4?'#88c9da':'#c8edee')
   box(a+23,141,30,24,ink);box(a+25,143,12,22,'#80bade');box(a+39,143,12,22,'#80bade')
   box(a+15,137,46,5,'#ffbe60');box(a+3,153,16,12,'#3a8e65')
  }
 }else for(let j=0;j<W/100+3;j++){
 let a=j*100-Math.floor(cam*.48)%200
 if(d===2){
 box(a,106,100,10,'#6e5267');box(a+20,116,12,49,'#89687a')
 let b=(a+Math.floor(t*.6)%100)
 box(b,84,97,22,white);box(b,99,97,5,'#28a66d')
 for(let m=3;m<96;m+=14)box(b+m,87,10,9,'#445785')
 }else{
 box(a+6,92,86,16,'#b96950');box(a+9,89,80,5,'#ffe4aa')
 box(a,99,98,66,d?'#dc855a':'#ffc279');box(a+7,122,83,43,'#71425d')
 for(let m=0;m<10;m++){box(a+m*10,112,10,14,m%2?white:d?'#20ad86':'#e85151')
 box(a+m*10+1,125,8,4,m%2?'#eac9a8':d?'#137363':'#ab3b4a')
 box(a+m*10+2,143-m%3*4,5,6,'#78bb4f')
 box(a+m*10,148-m%3*4,9,10,['#fa5552',gold,'#8ad452'][m%3])}
 box(a,155,98,10,'#a35344')
 if(d){box(a+12,136,23,19,'#ad643c');box(a+12,139,23,3,'#ffc677')}
 }}
 for(let a=55-Math.floor(cam*.72)%212;a<W;a+=212){
 box(a,84,4,84,'#32415c');box(a-5,164,14,5,ink)
 box(a-2,83,24,4,ink);box(a+11,87,11,5,'#fff1a8')
 }
 d=origin;let final=level===2
 
 $('place').textContent=people[id][0]+' · '+(final?'San Isidro':areas[d])
 c.save();c.translate(-cam,0)
 if(!final){
  box(1026,94,5,90,ink);box(985,96,99,23,white);box(987,98,95,19,'#186055')
  label(id===3?'EL OLIVAR →':'SAN ISIDRO →',1034,111,10)
 }else{
 c.save();c.translate(-530,0)
 box(1350,92,280,92,'#9ec88a')
 box(1350,150,280,34,'#74b46b')
 box(1350,174,280,10,'#e1bc86')
 for(let a of [1369,1418,1475,1617]){
 box(a-5,109,10,65,'#604437');box(a-2,123,3,49,'#a6794a')
 for(let j=-1;j<=1;j++){
 let u=a+j*17,b=92+Math.abs(j)*15
 box(u-17,b-12,34,34,'#265844');box(u-22,b-6,44,21,'#327359')
 box(u-13,b-17,26,22,'#599451');box(u-9,b-19,16,6,'#9bb954')
 for(let n=0;n<5;n++)box(u-15+n*7,b+n%2*7,3,4,'#233e38')
 }}
 box(1405,124,4,49,'#684233');box(1371,121,74,15,white);box(1372,122,72,13,'#225443')
 label('EL OLIVAR',1408,132,10)
 box(1510,95,98,89,ink);box(1514,99,90,85,'#7164b4');box(1543,138,35,46,ink)
 brand(1514,100,90);label('META',1560,152)
 c.restore()}
 for(let [a,b,w] of tiles){
 let h=b===184?62:12
 box(a,b,w,h,ink);box(a+2,b+2,w-4,h-4,'#934561')
 for(let j=3;j<w-12;j+=14){box(a+j,b+4,11,5,'#da7359');if(h>12)box(a+j,b+17,10,8,'#733952')}
 if(h>12){
 box(a+2,b+12,w-4,50,'#442d51')
 for(let r=0;r<4;r++)for(let q=3+r%2*10;q<w-20;q+=22)box(a+q,b+14+r*13,20,11,r%2?'#603658':'#75415c')
 }
 box(a,b,w,4,b===184?'#50df96':gold);box(a,b,w,1,white)
 }
 for(let [a,b] of coins){b+=Math.round(Math.sin(t/12+a)*2);let w=2+Math.round(4*Math.abs(Math.cos(t*.06+a)))
 box(a-w,b-5,w*2,11,'#bb5b29');box(a-w+1,b-6,w*2-2,11,gold)
 box(a-w+1,b-4,2,6,white);if(w>4)label('S',a+1,b+3,9,'#944421')}
 for(let f of foes)if(!f.dead){
 let a=Math.round(f.x)-8;c.save();c.translate(0,active&&id===1?0:-Math.round(Math.abs(Math.sin(t/7))*3))
 box(a,167,16,15,ink);box(a+1,168,14,13,active&&id===1?'cyan':f.kind?'#ff6767':white)
 label(f.kind?'%':'IGV',a+8,175,7,ink)
 for(let j of [2,10]){box(a+j,176,4,2,ink);box(a+j,181,4,3,ink)}
 c.restore()}
 for(let p of shots){
  let r=p.big?8:5
  for(let i=4;i>=0;i--){c.globalAlpha=1-i*.19;box(p.a-r-i*p.u*.7,p.b-r+i,2*r,2*r-i*2,people[id][2])}
  box(p.a-r+2,p.b-r+2,r*2-4,r*2-4,white)
 }
 let X=Math.round(x),Y=Math.round(y)
 if(win){
  for(let j=0;j<85;j++)box(cam+(j*73+Math.sin(j+win/12)*14+W)%W,(j*37+win*(1+j%3))%244,4,3,people[j%5][2])
  for(let j=0;j<5;j++)if(j!==id)hero(j,903+j*22,167-Math.round(9*Math.abs(Math.sin(win/9+j))))
  Y-=Math.round(28*Math.abs(Math.sin(win*Math.PI/40)))
 }
 for(let p of fx)box(p.a,p.b,p.l>8?3:1,2,p.color)
 if(active){
 let r=17+Math.sin(t/5)*2
 c.strokeStyle=id===3?'cyan':gold;c.lineWidth=1.5;c.beginPath();c.arc(X,Y-12,r,0,7);c.stroke()
 for(let j=0;j<4;j++)box(X+Math.cos(t*.1+j*1.57)*r,Y-12+Math.sin(t*.1+j*1.57)*r,3,3,white)
 }
 let running=keys.ArrowLeft||keys.ArrowRight
 let phase=Math.sin(t*.37),bounce=ground&&running?Math.round(Math.abs(phase)*2):0
 c.save();c.translate(X,Y-bounce);c.scale(face*(land?1.65:1.42),land?1.16:ground?1.42:1.5)
 if(active&&id===4&&zoom<34){
  for(let side of [-1,1])for(let j=0;j<5;j++){
   let a=side*(6+j*2)-1,b=-9+Math.round(j*Math.sin(t*.38)*1.7)
   box(a,b,3,8-j,'#82c8ff');box(a,b,3,6-j,white)
  }
 }
 if(!hurt||hurt%10<6)hero(id,-7,-17,active&&id===2&&zoom<34,!ground?2:running?Math.round(phase*2):0)
 c.restore();c.restore()
 const locationName=final?'El Olivar · San Isidro':id===3?'San Isidro':areas[d]
 if($('town').textContent!==locationName)$('town').textContent=locationName
 if($('stage').textContent!=='NIVEL '+level)$('stage').textContent='NIVEL '+level
 if($('hearts').dataset.hp!=hp){
  $('hearts').dataset.hp=hp
  $('hearts').setAttribute('aria-label',hp+' vidas')
  $('hearts').innerHTML=[0,1,2].map(i=>'<svg viewBox="0 0 24 22" fill="'+(i<hp?'currentColor':'#dae5ec')+'"><path d="M12 21C9 18 1 13 1 7C1 0 9 -1 12 4C15 -1 23 0 23 7C23 13 15 18 12 21"/></svg>').join('')
 }
 document.querySelector('[data-k="Space"]').textContent=active&&id===4?'Subir':'Saltar'
 $('power').textContent=active?''+Math.ceil(active/60)+'s':cool?Math.ceil(cool/60)+'s':'Poder'
}
let last=0,acc=0
function loop(now){
 if(!portrait.matches&&!$('home').hidden)cover(now)
 acc+=Math.min(100,now-last);last=now
 while(acc>=1000/60){if(run){if(zoom)zoom--;else tick()}
 else if(win&&win<161&&!portrait.matches){
  win++;draw()
  box(W/2-96,49,192,25,ink);label('★ ¡CIERRE EXITOSO! ★',W/2,66,14,gold)
  if(win===161)talk('¡Llegué a DHASA! El balance cuadra y el equipo ya puede descansar. Reuní '+count+' de 35 soles en los dos niveles.','Volver al equipo',()=>{win=0;menu()})
 }
 acc-=1000/60}
 if(run){
  draw()
  if(zoom){
   const f=1-zoom/45,r=Math.min(1,f*4,(1-f)*4),scale=1+2.4*r*r*(3-2*r)
   const u=x-cam,b=y-12
   c.save()
   c.globalAlpha=r;box(0,0,W,244,ink)
   let cx=u+(W/2-u)*r,cy=b+(112-b)*r
   c.translate(cx,cy)
   for(let j=0;j<28;j++){
    c.rotate(Math.PI/14)
    c.globalAlpha=r*(j%2?.23:.1)
    c.fillStyle=people[id][2];c.beginPath();c.moveTo(0,0);c.lineTo(W,-W*.06);c.lineTo(W,W*.06);c.fill()
   }
   c.restore()
   c.save();c.translate(cx,cy);c.scale(face*scale*1.45,scale*1.45)
   if(id===4&&zoom<34)for(let side of [-1,1])for(let j=0;j<5;j++)box(side*(6+j*2)-1,-2-j+Math.round(j*Math.sin(zoom*.4)),3,8-j,white)
   hero(id,-7,-9,id===2&&zoom<34,1)
   c.restore()
   if(r>.75){
    for(let j=0;j<24;j++){
     let a=j*Math.PI/12,l=68+(j*13+f*90)%45
     box(W/2+Math.cos(a)*l,110+Math.sin(a)*l,4,4,j%2?gold:white)
    }
    box(W/2-76,35,152,22,ink);label('★ '+people[id][3].toUpperCase()+' ★',W/2,50,13,gold)
   }
  }
 }
 requestAnimationFrame(loop)
}
requestAnimationFrame(loop)
</script></html>""".encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(PAGE)))
        self.end_headers()

    def do_GET(self):
        self.do_HEAD()
        self.wfile.write(PAGE)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8080"))), Handler).serve_forever()
