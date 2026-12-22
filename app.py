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
 #play .bar button{border:2px solid #ffffff90;border-radius:12px;padding:0;width:clamp(35px,11dvh,58px);aspect-ratio:1;font-size:clamp(16px,6dvh,28px);background:#191c42ce}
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
</style>
<aside id="turn"><b>↻</b><h2>Gira tu celular</h2>Para jugar DHASA, coloca la pantalla en horizontal.</aside><main>
<section id="home">
<canvas id="logo" width="400" height="225" aria-label="DHASA Business Solutions en San Isidro"></canvas>
<button class="primary" id="enter">▶ INICIAR</button></section>
<section id="menu" hidden>
<p>★ ELIGE TU PERSONAJE ★</p>
<div id="cards"></div><p id="info"></p>
<button id="homeBtn">‹ Portada</button><button class="primary" id="start">▶ JUGAR</button>
<p>Recoge soles, salta sobre las multas y llega a DHASA en San Isidro.</p>
</section>
<section id="play" hidden>
<div class="bar"><button id="back" aria-label="Equipo">‹</button><p id="place"></p><button id="pause" aria-label="Pausa">II</button></div>
<canvas id="game" width="400" height="225"></canvas>
<div class="pad"><button data-k="ArrowLeft">◀</button><button data-k="ArrowRight">▶</button><button data-k="KeyX" id="power">Poder</button><button class="primary" data-k="Space">Saltar</button></div>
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
['Ellen',0,'#ac79ff','Escudo','Una burbuja la protege de las multas.'],
['Rodrigo',2,'#ff793e','Vuelo','Mantén Subir para ascender y suelta para planear.']],
areas=['Surquillo','Santa Anita','SJL'],sites=['Mercado N° 1','Mercado Mayorista','Estación Los Jardines']
let c=$('logo').getContext('2d'),id=2,d=1,t=0
function box(x,y,w,h,col){c.fillStyle=col;c.fillRect(Math.round(x),Math.round(y),w,h)}
function label(s,x,y,size=8,col=white){c.font='bold '+size+'px monospace';c.fillStyle=col;c.textAlign='center';c.fillText(s,Math.round(x),y)}
function sprite(rows,pal,x,y){
 rows.forEach((r,j)=>[...r].forEach((v,i)=>{if(pal[v])box(x+i,y+j,1,1,pal[v])}))
}
function hero(i,x,y,k=false,step=0){
 let hair=['#382536','#402634','#52243c','#853b34','#231c32'][i],skin=['#efa66f','#ffbc86','#ffc299','#ffbc86','#ffbc86'][i]
 const pal={h:hair,s:skin,b:ink,w:white,a:people[i][2],g:'#a5b3cd',p:'#fc9996',l:'#99edff'}
 if(i===2||i===3)box(x+1,y+3,12,11,hair)
 if(i===2)box(x+4,y-1,5,3,hair)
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
sky(0,146)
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

// Portada de la oficina en El Olivar
box(0,146,400,79,'#57ab76')
box(0,163,400,62,'#31375b')
box(0,163,400,5,'#ffe0a6')
for(let i=0;i<400;i+=32)box(i,196,18,3,'#9293ae')
box(72,17,256,146,ink)
box(76,21,248,142,'#4d5180')
for(let i=0;i<10;i++){
 let u=81+24*i
 box(u,94,21,65,ink);box(u+2,96,17,59,'#57abc5')
 box(u+2,96,4,59,'#9edbe2');box(u+2,118,17,4,ink)
}
box(66,10,268,85,ink);box(70,14,260,77,'white');brand(75,15,250)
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
for(let i=0;i<5;i++)hero(i,129+i*32,151)
$('enter').onclick=()=>{$('home').hidden=true;$('menu').hidden=false}
$('homeBtn').onclick=()=>{$('menu').hidden=true;$('home').hidden=false}
const portrait=matchMedia('(orientation: portrait)')
portrait.onchange=()=>{if(portrait.matches&&run)stop('Pausa',true)}
people.forEach(([n,a],i)=>{
 let b=document.createElement('button');b.innerHTML='<canvas width="26" height="22"></canvas>'+n+'<small>'+areas[a]+'</small>'
 $('cards').append(b);c=b.firstChild.getContext('2d');hero(i,6,3)
 b.onclick=()=>{id=i;d=a;[...$('cards').children].forEach(e=>e.classList.toggle('selected',e===b));$('info').textContent=people[i][3]+' · '+people[i][4]}
})
$('cards').children[id].click()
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
function start(){
 fit();fx=[];face=1;land=0
 $('menu').hidden=true;$('play').hidden=false;$('place').textContent=people[id][0]+' · '+areas[d]
 x=30;y=184;v=active=cool=hurt=count=t=cam=0;ground=true;hp=3;keys={};checkpoint=30
 let gaps=[[350,800,1200],[290,680,1110],[410,730,1290]][d]
 tiles=[];coins=[];foes=[]
 let a=0
 for(let b of [...gaps,1630]){
 tiles.push([a,184,b-a])
 let m=Math.floor((a+b)/2)
 tiles.push([m-47,138,94],[b-77,154,52])
 for(let k=-1;k<=1;k++)coins.push([m+k*24,121])
 coins.push([a+62,166],[b-48,136])
 foes.push({x:m,l:m-55,r:m+55,s:.55,kind:foes.length%2})
 a=b+40
 }
 run=true;draw()
}
function stop(msg,paused=false){
 run=false;keys={};$('title').textContent=msg;$('score').textContent=people[id][0]+' · '+count+' de 20 soles'+(x>=1560?' · Oficina DHASA, San Isidro, cerca de El Olivar':'')
 $('again').textContent=paused?'Continuar':'Otra vez';$('again').onclick=()=>{$('result').close();if(paused)run=true;else start()}
 $('result').showModal()
}
function menu(){run=false;$('result').close();$('menu').hidden=false;$('play').hidden=true}
$('start').onclick=start;$('back').onclick=$('team').onclick=menu
$('pause').onclick=()=>stop('Pausa',true);$('result').oncancel=e=>e.preventDefault()
function press(k){
 if(!run)return
 keys[k]=true
 if(k==='Space'&&ground){v=active&&id===2?-8:-6.6;ground=false}
 if(k==='KeyX'&&!cool){burst(x,y-9,people[id][2],24);active=240;cool=540;if(id===4){v=-4;ground=false}}
 if(k==='KeyP')stop('Pausa',true)
}
onkeydown=e=>{if(run&&['ArrowLeft','ArrowRight','Space','KeyX','KeyP'].includes(e.code)){e.preventDefault();if(!e.repeat)press(e.code)}}
onkeyup=e=>keys[e.code]=false
onblur=()=>{if(run)stop('Pausa',true)}
document.querySelectorAll('[data-k]').forEach(b=>{
 b.onpointerdown=e=>{b.classList.add("down");b.setPointerCapture(e.pointerId);press(b.dataset.k)}
 b.onlostpointercapture=b.onpointerup=b.onpointercancel=()=>{b.classList.remove("down");keys[b.dataset.k]=false}
 b.oncontextmenu=e=>e.preventDefault()
})
function tick(){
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
 cam=Math.max(0,Math.min(1630-W,Math.round(x-W*.32)))
 if(hp<=0)stop('¡Se venció el plazo!')
 else if(x>=1560)stop('¡Cierre exitoso!')
}
function draw(){
 sky(cam,165)
 if(d!==2)for(let j=0;j<W/35+4;j++){let a=j*35-Math.floor(cam*.23)%105,b=55+j%3*12;box(a,b,31,50,"#75b3ce");box(a+5,b-4,16,5,"#75b3ce");for(let k=0;k<4;k++)for(let z=0;z<3;z++)box(a+4+k*6,b+5+z*10,4,6,"#a6d8df")}
 box(0,165,W,79,'#444266')
 box(0,165,W,5,'#b7a6ab')
 for(let a=-cam%42;a<W;a+=42)box(a,175,21,2,'#908298')
 for(let j=0;j<W/100+3;j++){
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
 let final=x>=1320
 
 $('place').textContent=people[id][0]+' · '+(final?'San Isidro':areas[d])
 c.save();c.translate(-cam,0)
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
 let X=Math.round(x),Y=Math.round(y)
 for(let p of fx)box(p.a,p.b,p.l>8?3:1,2,p.color)
 if(active){
 let r=17+Math.sin(t/5)*2
 c.strokeStyle=id===3?'cyan':gold;c.lineWidth=1.5;c.beginPath();c.arc(X,Y-12,r,0,7);c.stroke()
 for(let j=0;j<4;j++)box(X+Math.cos(t*.1+j*1.57)*r,Y-12+Math.sin(t*.1+j*1.57)*r,3,3,white)
 }
 let running=keys.ArrowLeft||keys.ArrowRight
 let phase=Math.sin(t*.37),bounce=ground&&running?Math.round(Math.abs(phase)*2):0
 c.save();c.translate(X,Y-bounce);c.scale(face*(land?1.65:1.42),land?1.16:ground?1.42:1.5)
 if(active&&id===4){
  for(let side of [-1,1])for(let j=0;j<5;j++){
   let a=side*(6+j*2)-1,b=-9+Math.round(j*Math.sin(t*.38)*1.7)
   box(a,b,3,8-j,'#82c8ff');box(a,b,3,6-j,white)
  }
 }
 if(!hurt||hurt%10<6)hero(id,-7,-17,active&&id===2,!ground?2:running?Math.round(phase*2):0)
 c.restore();c.restore()
 box(7,6,107,23,'#1b2044ee');label('♥'.repeat(Math.max(0,hp)),33,22,16,'#ff6984');label('S/ '+count,83,22,12,gold)
 box(7,31,122,16,ink);label(final?'San Isidro':areas[d]+' · '+people[id][0],68,42,9)
 let mid=Math.round(W/2)
 if(W>350){
 box(mid-65,7,130,25,'#1b2044ee');label(final?'Parque El Olivar':sites[d],mid,19,10)
 box(mid-59,23,118,4,'#515071');box(mid-59,23,Math.floor(x/1560*118),4,'#50df96')
 }
 let status=people[id][3]+(active?' '+Math.ceil(active/60)+'s':cool?' · '+Math.ceil(cool/60)+'s':' [X]')
 if(W>480){box(W-208,7,109,21,ink);label(status,W-154,21,10,active||!cool?gold:white)}
 document.querySelector('[data-k="Space"]').textContent=active&&id===4?'Subir':'Saltar'
 $('power').textContent=active?''+Math.ceil(active/60)+'s':cool?Math.ceil(cool/60)+'s':'Poder'
}
let last=0,acc=0
function loop(now){
 acc+=Math.min(100,now-last);last=now
 while(acc>=1000/60){if(run)tick();acc-=1000/60}
 if(run)draw()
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
