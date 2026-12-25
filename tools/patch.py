#!/usr/bin/env python3
"""Visual upgrade patch for galaxy-runner-3d (عدّاء المجرة: مدار).
Reads the pristine bundle from projects-registry, swaps only the visual
builder functions (ship/pilot, planet props, gate, rocks, shards, laser)
and animation hooks, re-gzips into game.pkg.js. Gameplay/save untouched.
Minified aliases in bundle: ze=Group Wt=Mesh ni=Sphere gs=Cone Hi=Cylinder
un=Box _s=Torus ki=Ring wr=Circle Ja=Plane Rr=Icosahedron Cr=Octahedron
Tn=MeshStandardMaterial He=MeshBasicMaterial re=ShaderMaterial ct=Color
Tr=CanvasTexture Sr=Sprite fs=SpriteMaterial ps=InstancedMesh P=Vector3
ne=Matrix4 cn=Quaternion me=AdditiveBlending Be=DoubleSide ge='srgb'"""
import re, base64, gzip, os, sys

SRC = os.path.expanduser("~/workspace/projects-registry/sources/galaxy-runner-3d/game.pkg.js")
DST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game.pkg.js")

s = open(SRC).read()
b64 = re.search(r'"([A-Za-z0-9+/=]+)"', s).group(1)
code = gzip.decompress(base64.b64decode(b64)).decode()
orig_len = len(code)

HELPERS = r'''
/* ===== visual upgrade: articulated pilot + painted atlases + props ===== */
function _rng(s){return function(){s|=0;s=s+0x6D2B79F5|0;var t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function _cv(w,h,fn){var c=document.createElement("canvas");c.width=w;c.height=h;fn(c.getContext("2d"),w,h);var t=new Tr(c);t.colorSpace=ge;t.anisotropy=4;return t}
function _ell(rx,ry,rz,mat,w){var m=new Wt(new ni(1,w||20,Math.max(10,(w||20)*.72|0)),mat);m.scale.set(rx,ry,rz);return m}
var _texCache={};
function _faceTex(){if(_texCache.face)return _texCache.face;return _texCache.face=_cv(512,256,function(g,w,h){
 var gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,"#f7c08a");gr.addColorStop(.55,"#efa76f");gr.addColorStop(1,"#dd8a4e");g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.fillStyle="#2b1c12";g.fillRect(306,0,206,h);
 g.beginPath();g.ellipse(128,14,158,64,0,0,7);g.fill();
 g.beginPath();g.ellipse(14,66,58,96,0,0,7);g.fill();g.beginPath();g.ellipse(244,66,52,96,0,0,7);g.fill();
 function eye(x){g.fillStyle="#fff";g.beginPath();g.ellipse(x,120,18,21,0,0,7);g.fill();g.fillStyle="#2a4a7a";g.beginPath();g.ellipse(x,123,10,13,0,0,7);g.fill();g.fillStyle="#0b0f18";g.beginPath();g.ellipse(x,124,5.5,7.5,0,0,7);g.fill();g.fillStyle="#fff";g.beginPath();g.arc(x-3,116,3.4,0,7);g.fill()}
 eye(92);eye(164);
 g.strokeStyle="#2b1c12";g.lineWidth=8;g.lineCap="round";
 g.beginPath();g.moveTo(72,94);g.quadraticCurveTo(92,85,112,93);g.stroke();
 g.beginPath();g.moveTo(144,93);g.quadraticCurveTo(164,85,184,94);g.stroke();
 g.strokeStyle="#c97a3f";g.lineWidth=5;g.beginPath();g.moveTo(128,130);g.quadraticCurveTo(121,148,130,152);g.stroke();
 g.strokeStyle="#8a3b2a";g.lineWidth=8;g.beginPath();g.arc(128,160,27,.22*Math.PI,.78*Math.PI);g.stroke();
 g.fillStyle="rgba(255,110,90,.45)";g.beginPath();g.ellipse(66,154,17,10,0,0,7);g.fill();g.beginPath();g.ellipse(190,154,17,10,0,0,7);g.fill();
 g.fillStyle="rgba(120,60,20,.55)";[106,117,140,151].forEach(function(x){g.beginPath();g.arc(x,148+(x%5),2.1,0,7);g.fill()});
})}
function _suitTex(){if(_texCache.suit)return _texCache.suit;return _texCache.suit=_cv(512,256,function(g,w,h){
 var gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,"#ffffff");gr.addColorStop(.6,"#e8edf6");gr.addColorStop(1,"#c3cede");g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.fillStyle="#ff7a26";g.fillRect(0,0,w,30);
 g.fillStyle="rgba(30,50,90,.16)";for(var x=0;x<w;x+=64)g.fillRect(x,0,3,h);
 g.fillStyle="#ff7a26";g.beginPath();g.roundRect(52,52,152,122,26);g.fill();
 g.fillStyle="#1b3a6b";g.beginPath();g.arc(128,104,34,0,7);g.fill();
 g.fillStyle="#ffd24a";g.beginPath();for(var k=0;k<10;k++){var a=-Math.PI/2+k*Math.PI/5,r=k%2?11:24,px=128+Math.cos(a)*r,py=104+Math.sin(a)*r;k?g.lineTo(px,py):g.moveTo(px,py)}g.closePath();g.fill();
 g.fillStyle="#fff";[84,128,172].forEach(function(x,i){g.fillStyle=["#4dd8ff","#7cf0d0","#ff6bd8"][i];g.beginPath();g.arc(x,152,8,0,7);g.fill()});
 g.fillStyle="#22304d";g.fillRect(0,204,w,30);g.fillStyle="#ffd24a";g.fillRect(106,208,44,22);
 g.fillStyle="rgba(255,122,38,.85)";g.fillRect(300,52,26,122);g.fillRect(402,52,26,122);
})}
function _hullTex(){if(_texCache.hull)return _texCache.hull;return _texCache.hull=_cv(512,256,function(g,w,h){
 var gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,"#eef3fa");gr.addColorStop(.5,"#b9c8dc");gr.addColorStop(1,"#7e93b0");g.fillStyle=gr;g.fillRect(0,0,w,h);
 g.strokeStyle="rgba(25,45,80,.4)";g.lineWidth=3;for(var x=0;x<=w;x+=86){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}
 [52,128,196].forEach(function(y){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()});
 g.fillStyle="#22304d";g.fillRect(0,58,w,20);g.fillStyle="#ff7a26";g.fillRect(0,82,w,10);
 g.fillStyle="#1b3a6b";g.beginPath();g.arc(128,150,30,0,7);g.fill();
 g.fillStyle="#fff";g.beginPath();for(var k=0;k<10;k++){var a=-Math.PI/2+k*Math.PI/5,r=k%2?9:21,px=128+Math.cos(a)*r,py=150+Math.sin(a)*r;k?g.lineTo(px,py):g.moveTo(px,py)}g.closePath();g.fill();
 g.fillStyle="rgba(20,35,60,.75)";for(var i=0;i<40;i++){g.beginPath();g.arc((i*67)%w,20+(i*41)%216,3,0,7);g.fill()}
 g.fillStyle="rgba(20,35,60,.55)";[300,356,412].forEach(function(x){g.fillRect(x,140,38,8);g.fillRect(x,156,38,8);g.fillRect(x,172,38,8)});
})}
function _rockTex(t){var key="rock"+t.id;if(_texCache[key])return _texCache[key];
 var rnd=_rng(900+t.id*37);
 var map=_cv(256,256,function(g,w,h){g.fillStyle="#55483a";g.fillRect(0,0,w,h);
  for(var i=0;i<260;i++){g.fillStyle=["#66573f","#463a2c","#77664a","#3a3128"][i%4];g.beginPath();g.ellipse(rnd()*w,rnd()*h,6+rnd()*26,4+rnd()*16,rnd()*3,0,7);g.fill()}
  g.fillStyle="rgba(255,240,210,.14)";for(var j=0;j<60;j++){g.beginPath();g.arc(rnd()*w,rnd()*h,2+rnd()*5,0,7);g.fill()}});
 var crack=_cv(256,256,function(g,w,h){g.fillStyle="#000";g.fillRect(0,0,w,h);g.strokeStyle=t.c1;g.lineCap="round";
  for(var i=0;i<16;i++){var x=rnd()*w,y=rnd()*h;g.lineWidth=2+rnd()*3;g.beginPath();g.moveTo(x,y);
   for(var s=0;s<5;s++){x+=(rnd()-.5)*70;y+=(rnd()-.5)*70;g.lineTo(x,y)}g.stroke()}});
 return _texCache[key]={map:map,crack:crack}}
function _planetTex(t,gas){var key="pl"+t.id+(gas?"g":"r");if(_texCache[key])return _texCache[key];
 var rnd=_rng(4000+t.id*91+(gas?7:0));
 return _texCache[key]=_cv(1024,512,function(g,w,h){
  g.clearRect(0,0,w,h);
  if(gas){for(var i=0;i<46;i++){var y=rnd()*h;g.fillStyle=i%3?t.pc2:t.rim;g.globalAlpha=.10+rnd()*.20;
    g.beginPath();g.ellipse(rnd()*w,y,120+rnd()*300,5+rnd()*13,0,0,7);g.fill()}
   g.globalAlpha=.5;g.fillStyle=t.rim;g.beginPath();g.ellipse(w*.3,h*.62,86,40,0,0,7);g.fill();
   g.globalAlpha=.65;g.fillStyle=t.pc1;g.beginPath();g.ellipse(w*.3,h*.62,52,24,0,0,7);g.fill();g.globalAlpha=1;return}
  for(var c=0;c<15;c++){var cx=rnd()*w,cy=h*.16+rnd()*h*.68;
   for(var b=0;b<22;b++){g.globalAlpha=.16+rnd()*.20;g.fillStyle=b%4?t.pc2:t.rim;
    g.beginPath();g.ellipse(cx+(rnd()-.5)*170,cy+(rnd()-.5)*76,14+rnd()*38,8+rnd()*22,rnd()*3,0,7);g.fill()}}
  g.globalAlpha=1;
  for(var k=0;k<26;k++){var x=rnd()*w,y=h*.14+rnd()*h*.72,r=7+rnd()*26;
   g.fillStyle="rgba(8,10,26,.22)";g.beginPath();g.arc(x,y,r,0,7);g.fill();
   g.strokeStyle="rgba(255,255,255,.35)";g.lineWidth=3;g.beginPath();g.arc(x,y,r,Math.PI*1.05,Math.PI*1.75);g.stroke()}
  g.fillStyle=t.gate;for(var d=0;d<130;d++){g.globalAlpha=.35+rnd()*.65;g.beginPath();g.arc(rnd()*w,h*.2+rnd()*h*.6,1.6+rnd()*2.2,0,7);g.fill()}
  g.globalAlpha=.30;g.fillStyle="#ffffff";
  g.beginPath();g.ellipse(w/2,-6,w*.62,44,0,0,7);g.fill();
  g.beginPath();g.ellipse(w/2,h+6,w*.62,44,0,0,7);g.fill();g.globalAlpha=1;
 })}
function _planetProps(n,i,t,e){
 var R=i.r,rnd=_rng(1234+i.i*777+t.id*131),k,a,zz,rr;
 var ov=new Wt(new ni(R*1.018,36,26),new Tn({map:_planetTex(t,e&&e.gas),transparent:true,depthWrite:false,metalness:0,roughness:.9}));
 ov.rotation.y=rnd()*6.28;ov.rotation.z=(rnd()-.5)*.5;n.add(ov);
 var m4=new ne(),q=new cn(),up=new P(0,1,0),dir=new P(),sc=new P();
 var cry=new ps(new gs(.3,1.2,6),new Tn({color:new ct(t.rim),emissive:new ct(t.c1),emissiveIntensity:.8,metalness:.2,roughness:.25,flatShading:true}),7);
 for(k=0;k<7;k++){a=rnd()*6.28;zz=.3+rnd()*.62;rr=Math.sqrt(1-zz*zz);dir.set(Math.cos(a)*rr,Math.sin(a)*rr,zz).normalize();
  q.setFromUnitVectors(up,dir);var hh=R*(.14+rnd()*.13);sc.set(hh*.55,hh,hh*.55);
  m4.compose(new P(dir.x*R*.97,dir.y*R*.97,dir.z*R*.97),q,sc);cry.setMatrixAt(k,m4)}
 n.add(cry);
 a=rnd()*6.28;zz=.55+rnd()*.35;rr=Math.sqrt(1-zz*zz);dir.set(Math.cos(a)*rr,Math.sin(a)*rr,zz).normalize();
 var tower=new ze();tower.position.copy(dir).multiplyScalar(R*.97);tower.quaternion.setFromUnitVectors(up,dir);
 var dark=new Tn({color:0x1b2740,metalness:.7,roughness:.45});
 var dome=_ell(R*.13,R*.09,R*.13,new Tn({color:0xdfe7f2,metalness:.4,roughness:.4}),16);dome.position.y=R*.02;tower.add(dome);
 var mast=new Wt(new Hi(.04,.07,R*.26,8),dark);mast.position.y=R*.15;tower.add(mast);
 var dish=new Wt(new gs(R*.085,R*.1,14),new Tn({color:0xdfe7f2,metalness:.5,roughness:.4,side:Be}));
 dish.rotation.x=Math.PI*.82;dish.position.set(R*.06,R*.24,0);tower.add(dish);
 var blink=new Wt(new ni(R*.035,10,8),new He({color:new ct(t.gate),transparent:true,opacity:1}));
 blink.position.y=R*.3;tower.add(blink);n.add(tower);
 var moon=_ell(R*.21,R*.19,R*.19,new Tn({map:_rockTex(t).map,color:new ct(t.pc2).lerp(new ct(0xffffff),.55),roughness:.95,flatShading:true}),18);n.add(moon);
 var sat=new ze();
 var body=new Wt(new un(R*.11,R*.11,R*.16),dark);sat.add(body);
 var panelMat=new Tn({color:0x2a5fc0,metalness:.6,roughness:.3,side:Be,emissive:0x123a7a,emissiveIntensity:.5});
 [-1,1].forEach(function(s){var pn=new Wt(new Ja(R*.27,R*.12),panelMat);pn.position.x=s*R*.21;sat.add(pn)});
 var eye=new Wt(new ni(R*.05,10,8),new He({color:new ct(t.gate)}));eye.position.z=R*.1;sat.add(eye);
 n.add(sat);
 n.userData={ov:ov,moon:moon,sat:sat,blink:blink,R:R,ph:rnd()*6.28,ms:.1+rnd()*.09,ss:-(.16+rnd()*.1)};
}
function _animPilot(t,dt,mode,hold){var p=t.userData.pilot;if(!p)return;
 p.ph+=dt*(mode==="fly"?13:hold?11:8.5);var ph=p.ph;
 var sL=Math.sin(ph),sR=Math.sin(ph+Math.PI);
 function leg(L,s,off,side){L.hip.rotation.x=-(0.15+1.15*Math.max(0,s));
  L.hip.rotation.z=side*(0.07+0.16*Math.max(0,-s));
  L.kn.rotation.x=0.35+1.3*Math.max(0,Math.sin(ph+off+0.9))}
 function arm(A,s,side){A.sh.rotation.x=-(0.1+1.0*Math.max(0,s));
  A.sh.rotation.z=side*(0.34+0.24*Math.max(0,-s));
  A.el.rotation.x=-(0.5+0.7*Math.max(0,s))}
 leg(p.lL,sL,0,-1);leg(p.lR,sR,Math.PI,1);
 arm(p.aL,sR,-1);arm(p.aR,sL,1);
 p.root.position.z=.18+Math.sin(ph*2)*.07;
 p.root.rotation.x=Math.sin(ph*2)*.06-(mode==="fly"?.12:0);
 p.head.rotation.x=-.15+Math.sin(ph*2+1)*.08;
 p.head.rotation.z=Math.sin(ph)*.07;
 p.scarf.forEach(function(sg,i){sg.rotation.x=.3+Math.sin(ph*1.4-i*1.1)*.3;sg.rotation.z=Math.sin(ph*.9-i)*.24});
 p.wings.forEach(function(w,i){w.rotation.z=(i?1:-1)*Math.sin(ph*.7)*.06});
 if(p.flame2)p.flame2.scale.y=t.userData.flame.scale.y;
}
function _animWorld(g,dt){var now=performance.now()/1000;
 if(g.planets)g.planets.forEach(function(p){var u=p.mesh.userData;if(!u||!u.ov)return;
  u.ov.rotation.y+=dt*.02;
  var a=now*u.ms+u.ph;u.moon.position.set(Math.cos(a)*u.R*1.45,Math.sin(a)*u.R*1.45,-u.R*.6);u.moon.rotation.y+=dt*.4;
  var b=now*u.ss+u.ph*2;u.sat.position.set(Math.cos(b)*u.R*1.32,Math.sin(b)*u.R*1.32,-u.R*.35);
  u.sat.rotation.z=b+Math.PI/2;u.sat.rotation.y+=dt*1.1;
  if(u.blink)u.blink.material.opacity=.3+.7*Math.abs(Math.sin(now*2.4+u.ph))});
 if(g.gate&&g.gate.userData.segs)g.gate.userData.segs.rotation.z-=dt*.85;
 if(g.lasers)g.lasers.forEach(function(l){var d=l.mesh.userData.drone;
  if(d){d.rotation.y+=dt*2.6;d.rotation.x=Math.sin(now*3)*.2}});
}
'''

SHIP = r'''
function eh(i){
 var t=new ze();
 var accent=new Tn({color:new ct(i.c1),metalness:.35,roughness:.35,emissive:new ct(i.c1),emissiveIntensity:.45});
 var hullMat=new Tn({map:_hullTex(),metalness:.45,roughness:.38});
 var dark=new Tn({color:0x1b2740,metalness:.7,roughness:.45});
 var suit=new Tn({map:_suitTex(),metalness:.08,roughness:.6});
 var orange=new Tn({color:0xff7a26,metalness:.1,roughness:.55});
 var white=new Tn({color:0xf4f6fb,metalness:.08,roughness:.6});
 var skin=new Tn({map:_faceTex(),metalness:0,roughness:.65});
 var hairMat=new Tn({color:0x2b1c12,metalness:0,roughness:.85});
 var hull=_ell(.66,1.72,.4,hullMat,28);hull.position.set(0,-.1,-.3);t.add(hull);
 var nose=_ell(.4,.74,.34,accent,20);nose.position.set(0,1.52,-.3);t.add(nose);
 var keel=_ell(.3,1.1,.22,dark,16);keel.position.set(0,-.5,-.64);t.add(keel);
 var wings=[];
 [-1,1].forEach(function(s){
  var wg=new ze();wg.position.set(s*.45,-.55,-.32);
  var w=_ell(.82,.32,.09,accent,18);w.position.set(s*.72,-.26,0);w.rotation.z=s*-.38;wg.add(w);
  var tip=_ell(.15,.28,.12,dark,12);tip.position.set(s*1.38,-.56,.02);wg.add(tip);
  var lamp=new Wt(new ni(.11,12,10),new He({color:0xffffff}));lamp.position.set(s*1.42,-.56,.15);wg.add(lamp);
  t.add(wg);wings.push(wg)});
 [-1,1].forEach(function(s){
  var e=new Wt(new Hi(.2,.27,.62,14),dark);e.rotation.x=Math.PI/2;e.position.set(s*.42,-1.7,-.32);t.add(e);
  var ring=new Wt(new _s(.21,.055,8,20),accent);ring.position.set(s*.42,-2.0,-.32);t.add(ring)});
 var flame=new Wt(new gs(.36,1.9,16),new He({color:0x9fe8ff,transparent:true,opacity:.78,blending:me,depthWrite:false}));
 flame.rotation.z=Math.PI;flame.position.set(0,-2.8,-.32);t.add(flame);
 var flame2=new Wt(new gs(.19,1.3,12),new He({color:0xffffff,transparent:true,opacity:.95,blending:me,depthWrite:false}));
 flame2.rotation.z=Math.PI;flame2.position.set(0,-2.55,-.3);t.add(flame2);
 var glow=new Sr(new fs({map:nh(),color:0x7fd6ff,blending:me,transparent:true,depthWrite:false,opacity:.34}));
 glow.scale.set(2.6,2.6,1);glow.position.set(0,-2.1,-.55);t.add(glow);
 var pilot=new ze();pilot.position.set(0,.15,.18);t.add(pilot);
 var torso=_ell(.56,.82,.46,suit,24);torso.position.set(0,.28,0);pilot.add(torso);
 var hips=_ell(.47,.42,.41,orange,20);hips.position.set(0,-.54,-.02);pilot.add(hips);
 [-1,1].forEach(function(s){
  var tank=new Wt(new Hi(.15,.15,.85,12),accent);tank.position.set(s*.62,.32,-.3);pilot.add(tank);
  var cap=_ell(.15,.16,.15,dark,12);cap.position.set(s*.62,.78,-.3);pilot.add(cap)});
 var headG=new ze();headG.position.set(0,1.34,.14);pilot.add(headG);
 headG.add(_ell(.54,.58,.52,skin,28));
 var hair=_ell(.56,.42,.54,hairMat,20);hair.position.set(0,.3,-.16);headG.add(hair);
 var bubble=new Wt(new ni(.7,24,18),new Tn({color:0xbfeaff,transparent:true,opacity:.15,metalness:.1,roughness:.05,depthWrite:false}));
 bubble.scale.set(1,1.05,1);headG.add(bubble);
 var rim=new Wt(new _s(.63,.07,10,32),accent);rim.rotation.x=Math.PI/2.3;rim.position.set(0,-.22,0);headG.add(rim);
 var ant=new Wt(new Hi(.025,.025,.55,6),dark);ant.position.set(.42,.72,-.1);ant.rotation.z=-.35;headG.add(ant);
 var antTip=new Wt(new ni(.09,10,8),new He({color:0xffd24a}));antTip.position.set(.52,.98,-.1);headG.add(antTip);
 var scarf=[],parent=pilot,py=.92;
 for(var si=0;si<3;si++){var sg=new ze();sg.position.set(0,si?-.48:py,si?0:-.12);
  var seg=_ell(.3-si*.05,.3,.09,accent,14);seg.position.y=-.24;sg.add(seg);
  parent.add(sg);scarf.push(sg);parent=sg}
 function arm(s){var sh=new ze();sh.position.set(s*.58,.74,.06);
  var up=_ell(.18,.36,.18,orange,16);up.position.y=-.31;sh.add(up);
  var el=new ze();el.position.y=-.64;sh.add(el);
  var fo=_ell(.16,.32,.16,white,16);fo.position.y=-.28;el.add(fo);
  var glove=_ell(.2,.23,.2,accent,14);glove.position.y=-.62;el.add(glove);
  pilot.add(sh);return{sh:sh,el:el}}
 function leg(s){var hip=new ze();hip.position.set(s*.28,-.74,0);
  var th=_ell(.22,.42,.22,white,16);th.position.y=-.37;hip.add(th);
  var kn=new ze();kn.position.y=-.76;hip.add(kn);
  var sn=_ell(.18,.38,.18,orange,16);sn.position.y=-.34;kn.add(sn);
  var boot=_ell(.21,.31,.25,dark,14);boot.position.set(0,-.74,.07);kn.add(boot);
  var sole=_ell(.22,.12,.27,accent,12);sole.position.set(0,-.92,.07);kn.add(sole);
  pilot.add(hip);return{hip:hip,kn:kn}}
 t.userData={flame:flame,glow:glow,accent:accent,
  pilot:{root:pilot,head:headG,aL:arm(-1),aR:arm(1),lL:leg(-1),lR:leg(1),
         scarf:scarf,wings:wings,flame2:flame2,ph:0}};
 t.scale.setScalar(1.8);return t}
var Wr=null;
'''

GATE = r'''
function th(i,t){var e=new ze,n=new ct(t.gate),s=new Wt(new _s(i.r,.55,10,64),new He({color:n}));e.add(s);
 var r=new Wt(new _s(i.r,2.1,8,64),new He({color:n,transparent:true,opacity:.22,blending:me,depthWrite:false}));e.add(r);
 var a=new Wt(new wr(i.r*.98,48),new re({transparent:true,depthWrite:false,blending:me,side:Be,uniforms:{c:{value:n},t:{value:0}},vertexShader:"varying vec2 vP; void main(){ vP=position.xy; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }",fragmentShader:"varying vec2 vP; uniform vec3 c; uniform float t; void main(){ float r=length(vP)/"+i.r.toFixed(1)+"; float sw=0.5+0.5*sin(atan(vP.y,vP.x)*5.0+t*3.0-r*9.0); float a=(1.0-r)*0.5*(0.35+0.65*sw); gl_FragColor=vec4(c,a); }"}));e.add(a);
 var segs=new ze();
 var segMat=new Tn({color:0x22304d,metalness:.7,roughness:.4,emissive:new ct(t.gate),emissiveIntensity:.35});
 var cryMat=new Tn({color:new ct(t.rim),emissive:new ct(t.gate),emissiveIntensity:1.1,metalness:.2,roughness:.25,flatShading:true});
 for(var k=0;k<8;k++){var ang=k/8*Math.PI*2;
  var seg=_ell(.6,1.6,.6,segMat,14);seg.position.set(Math.cos(ang)*i.r,Math.sin(ang)*i.r,0);seg.rotation.z=ang;segs.add(seg);
  var lamp=new Wt(new ni(.3,12,10),new He({color:0xffffff}));
  lamp.position.set(Math.cos(ang)*i.r,Math.sin(ang)*i.r,.62);segs.add(lamp);
  var cry=new Wt(new gs(.45,1.9,6),cryMat);
  cry.position.set(Math.cos(ang+.39)*(i.r-1.25),Math.sin(ang+.39)*(i.r-1.25),0);
  cry.rotation.z=ang+.39+Math.PI/2;segs.add(cry)}
 e.add(segs);
 var outer=new Wt(new _s(i.r+1.7,.14,8,72),new He({color:n,transparent:true,opacity:.5,blending:me,depthWrite:false}));e.add(outer);
 return e.position.set(i.x,i.y,0),e.userData={torus:s,halo:r,disc:a,segs:segs},e}
'''

ROCKS = r'''
function ih(i,t){var tex=_rockTex(t),n=new Rr(1,1),s=n.attributes.position,rnd=_rng(555+t.id);
 var seen={};
 for(var o=0;o<s.count;o++){var x=s.getX(o),y=s.getY(o),z=s.getZ(o);
  var key=Math.round(x*50)+","+Math.round(y*50)+","+Math.round(z*50);
  if(seen[key]===undefined)seen[key]=.74+rnd()*.55;
  var l=seen[key];s.setXYZ(o,x*l,y*l*.92,z*l)}
 n.computeVertexNormals();
 var r=new Tn({map:tex.map,emissiveMap:tex.crack,emissive:0xffffff,emissiveIntensity:1.15,roughness:.95,metalness:.15,flatShading:true});
 var a=new ps(n,r,i);return a.instanceMatrix.setUsage(Ro),a.frustumCulled=false,a}
function sh(i,t){var e=new Cr(.8,0),s=e.attributes.position;
 for(var o=0;o<s.count;o++)s.setXYZ(o,s.getX(o)*.72,s.getY(o)*1.65,s.getZ(o)*.72);
 e.computeVertexNormals();
 var n=new Tn({color:t,emissive:t,emissiveIntensity:1.9,metalness:.15,roughness:.18,flatShading:true});
 var m=new ps(e,n,i);m.instanceMatrix.setUsage(Ro),m.frustumCulled=false;
 var r=new zi(new se,new ms({color:t,size:1.4,map:nh(),transparent:true,blending:me,depthWrite:false}));
 return{mesh:m,glow:r}}
function rh(i){var t=new ze,
 e=new Wt(new un(1,1,1),new He({color:i,transparent:true,opacity:.85,blending:me,depthWrite:false})),
 n=new Wt(new un(1,1,1),new He({color:16777215,transparent:true,opacity:.95}));
 t.add(e),t.add(n);
 var drone=new ze();
 var core=_ell(.85,.85,.85,new Tn({color:0x22304d,metalness:.75,roughness:.35,emissive:new ct(i),emissiveIntensity:.45}),20);drone.add(core);
 var eye=new Wt(new ni(.42,16,12),new He({color:new ct(i)}));eye.position.z=.62;drone.add(eye);
 var ring=new Wt(new _s(1.25,.13,8,36),new Tn({color:new ct(i),emissive:new ct(i),emissiveIntensity:.9,metalness:.4,roughness:.4}));
 ring.rotation.x=Math.PI/2.6;drone.add(ring);
 for(var k=0;k<3;k++){var ang=k/3*Math.PI*2;
  var prong=new Wt(new gs(.22,1.1,8),new Tn({color:0x1b2740,metalness:.7,roughness:.45}));
  prong.position.set(Math.cos(ang)*1.05,Math.sin(ang)*1.05,0);prong.rotation.z=ang-Math.PI/2;drone.add(prong)}
 drone.position.z=.4;t.add(drone);
 return t.userData={beam:e,core:n,drone:drone},t}
var Vt=null,rn=null,qi=null,ah=false,Do=false;
'''

def swap_func(code, name, next_name, new_text):
    a = code.index("function %s(" % name)
    b = code.index("function %s(" % next_name)
    assert a < b, (name, next_name)
    return code[:a] + new_text.strip() + code[b:]

def rep(code, old, new, cnt=1):
    n = code.count(old)
    assert n == cnt, (old[:80], n)
    return code.replace(old, new)

# helpers before planet builder
code = rep(code, "function Qc(", HELPERS.strip() + "\nfunction Qc(")
# planet props hook at end of Qc
code = rep(code, "return n.position.set(i.x,i.y,0),n}",
           "_planetProps(n,i,t,e);return n.position.set(i.x,i.y,0),n}")
# gate / ship / rocks+shards+laser whole-function swaps
code = swap_func(code, "th", "eh", GATE)
code = swap_func(code, "eh", "nh", SHIP)
code = swap_func(code, "ih", "Yi", ROCKS)
# pilot animation in normal camera update
code = rep(code, 'this.ship.userData.glow.scale.setScalar(c.mode==="fly"?4.2:3)}',
           'this.ship.userData.glow.scale.setScalar(c.mode==="fly"?4.2:3),_animPilot(this.ship,t,c.mode,this.hold)}')
# pilot animation on title demo orbit
code = rep(code, "this.ship.rotation.z=ri(this.ship.rotation.z,Math.atan2(e.vy,e.vx)-Math.PI/2,1-Math.exp(-t*10));return}",
           "this.ship.rotation.z=ri(this.ship.rotation.z,Math.atan2(e.vy,e.vx)-Math.PI/2,1-Math.exp(-t*10)),_animPilot(this.ship,t,\"orbit\",false);return}")
# world props animation
code = rep(code, "this.sky.material.uniforms.t.value=performance.now()/1e3}",
           "this.sky.material.uniforms.t.value=performance.now()/1e3,_animWorld(this,t)}")
# lighting / exposure lift
code = rep(code, "new Ir(10470655,1708080,.85)", "new Ir(10470655,1708080,1.05)")
code = rep(code, "new Ur(16777215,2.1)", "new Ur(16777215,2.35)")
code = rep(code, "n.toneMappingExposure=1,", "n.toneMappingExposure=1.06,")
# star sparkle cross for bright stars
code = rep(code, "float a=smoothstep(0.5,0.0,d); gl_FragColor=vec4(col,a*0.95);",
           "float a=smoothstep(0.5,0.0,d); float cr=max(0.0,1.0-abs(c.x)*14.0)*max(0.0,1.0-abs(c.y)*3.0)+max(0.0,1.0-abs(c.y)*14.0)*max(0.0,1.0-abs(c.x)*3.0); a=min(1.0,a+cr*step(1.5,vS)*0.8); gl_FragColor=vec4(col,a*0.95);")
# sky milky-way band
code = rep(code, "col+=vec3(st)*0.9;",
           "float mw=exp(-pow(abs(d.y*0.7+d.x*0.45),2.0)*7.0); col+=cB*mw*(0.16+0.3*n2)*neb; col+=vec3(st)*0.9;")

gz = gzip.compress(code.encode(), compresslevel=9, mtime=0)
out = 'window.__GPKG="' + base64.b64encode(gz).decode() + '";\n'
open(DST, "w").write(out)
print(f"code {orig_len} -> {len(code)} chars; pkg {len(out)} bytes")
