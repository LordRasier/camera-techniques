'use strict';
const {T,tau,group,build,fade,palette:P}=require('./mesh.cjs'),D=require('./motion.cjs');
const {night,hull,steel,snow,ice,lime,orange,gold,blue,black}=P;
const {sin,cos,PI,abs}=Math;
function alpine(scene){
 const set=group(scene,'Alpine reservoir');
 let seed=4506;const rand=()=>{seed=16807*seed%2147483647;return seed/2147483647};
 const choose=a=>a[Math.floor(rand()*a.length)];
 build(set,'Lake and mountains',({shape,box,cyl,rod})=>{
  box(-0x60bab9,0,-1.694,0,220,.06,220);
  for(let n=0;n<750;n++){
    const x=(rand()-.5)*93,z=(rand()-.65)*83;
    box(-choose([0x80d0ca,0x89d6c7,0x6cc2bd,0x52b0b7]),x,-1.653,z,.14+rand()*1.65,.008,.018+rand()*.041)
  }
  shape('sphere',-0xfff9cd,17,18.7,-54,4.25,4.25,4.25);
  for(let k=0;k<32;k++){
   let a=k*tau/32,h=8+rand()*18,r=10+rand()*9,x=cos(a)*55,z=sin(a)*55;
   shape('cone:7',choose([0x6495a2,0x4c8391,0x779ca9]),x,-2+h/2,z,r,h,r,0,a);
   let snowline=.24+rand()*.19;
   shape('cone:7',0xf7faf3,x,-2+h*(1-snowline/2),z,r*snowline+.12,h*snowline+.06,r*snowline+.1,0,a);
  }
  for(let j=0;j<19;j++){
   const x=(rand()-.5)*116,y=10+rand()*12,z=-43-rand()*10;
   for(let k=-1;k<=1;k++)shape('sphere:8',-0xf7fcf0,x+k*1.91,y-(k?.32:0),z,1.4+rand()*1.4,k?.3:.65,.84)
  }
  const pine=(x,y,z,h)=>{
    cyl(0x664337,x,y+.21*h,z,.039*h,h*.48,5);
    for(let i=0;i<3;i++)shape('cone:6',[0x124b4a,0x1b6960,0x33826b][i],x,y+h*(.37+.213*i),z,h*(.247-i*.044),h*.489,h*(.238-i*.045),0,i*.37);
  };
  const island=(x,z,r,count,base=0)=>{
   shape('disk:12',-0x81d5c3,x,-1.62,z,r*1.21,.035,r*1.16,0,.4);
   shape('disk:12',-0x4ca0a3,x,-1.58,z,r*1.11,.04,r*1.07,0,.4);
   shape('cap:12',0x536973,x,-1.1+base*.5,z,r,1.5+base,r,0,.4);
   shape('cap:12',0x8bae6c,x,-.32+base,z,.772*r,.36,.774*r,0,.4);
   for(let j=0;j<9;j++){
     let a=tau*rand(),b=r*(.84+rand()*.31),v=.11+r*rand()*.11;
     shape('gem',choose([0x799296,0x617685,0x819b9e]),x+cos(a)*b,-1.54,z+sin(a)*b,v,v*1.36,v,0,rand())
   }
   for(let j=0;j<count;j++){
     let a=tau*rand(),k=r*.508*sqrtR(rand());
     pine(x+cos(a)*k,-.16+base,z+sin(a)*k,Math.min(r*1.25,.92+rand()*3.6))
   }
  };
  function sqrtR(x){return Math.sqrt(x)}
  for(let j=0;j<21;j++){
   let a=j*tau/21,r=24+rand()*8;
   island(r*cos(a),r*sin(a),6+rand()*5,11,rand()*1.6);
  }
  for(let q of [[-12,-3.9,5.7,8],[-13.1,7.5,5.6,11],[8.75,5,3.7,6],[10.58,-6.42,4.28,6],[-4.1,-12.8,3.04,4],[1,-17.4,6,10],[-8.8,15,3.9,6],[2.3,16.7,4.25,6],[-3,4.04,1.04,1],[5,12.5,2.4,3]])island(...q);
  // Offshore navigation tower and gallery rail.
  const tx=5.91,tz=-10.24;island(tx,tz,3.34,0,.12);
  cyl(hull,tx,.142,tz,1.25,.4,12);
  shape('cap:12',snow,tx,2.36,tz,1.04,4.12,1.04);
  for(const y of [1.5,3.26])cyl(orange,tx,y,tz,1.04-.093*(y-.7),.69,12);
  cyl(night,tx,4.4,tz,1.12,.209,18);
  cyl(-0xffd04d,tx,5,tz,.65,.96,12);
  for(let j=0;j<8;j++){
   const a=tau*j/8;
   cyl(night,tx+.664*cos(a),5,tz+.664*sin(a),.052,1.08,6);
   cyl(night,tx+1.02*cos(a),4.75,tz+1.02*sin(a),.022,.62,5);
   rod(night,[tx+1.02*cos(a),5.02,tz+1.02*sin(a)],[tx+1.02*cos(a+PI/4),5.02,tz+1.02*sin(a+PI/4)],.026,5)
  }
  shape('cone:12',orange,tx,5.78,tz,.988,.74,.988);
  cyl(night,tx,6.27,tz,.046,.56,8);
  for(let j=0;j<8;j++){
    let a=j*tau/8;
    const x=7.4*cos(a)+1.5,z=8.9*sin(a);
    cyl(hull,x,-1.56,z,.17,.32);cyl(-orange,x,-1.32,z,.14,.19);cyl(snow,x,-1.16,z,.1,.14)
  }
 });
 const streaks=group(scene,'Surface ripples');
 build(streaks,'Sparkling water',({box})=>{for(let k=0;k<96;k++)box(-0xb4e9d5,rand()*27-13,-1.632,rand()*27-13,.1+.52*rand(),.009,.027)});
 const birds=[];
 for(let j=0;j<4;j++){
  const bird=group(scene,'Alpine tern '+j);birds.push(bird);
  build(bird,'Gull',({rod})=>{for(const side of [-1,1]){
   rod(0x2a5764,[0,0,0],[side*.245,.118,0],.033);rod(0x2a5764,[side*.245,.118,0],[side*.52,.054,-.03],.022)
  }})
 }
 return t=>{
  streaks.position.x=.34*sin(tau*t/3);
  for(let [j,bird]of birds.entries()){
   const a=tau*t/15+j*.035;bird.position.set(-7+j*.61+sin(a)*7,6.2+j*.32+cos(a)*1.5,-16+cos(a)*6+j*.32);bird.rotation.y=a-.4;bird.scale.y=1+.58*sin(tau*t+j)
  }
 }
}
module.exports=alpine;
