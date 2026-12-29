'use strict';
const {T,tau,group,build,fade,palette:P}=require('./mesh.cjs'),D=require('./motion.cjs');
const {night,hull,steel,snow,ice,lime,orange,gold,blue,black}=P;
const {sin,cos,PI,sqrt,abs}=Math;
const {pilot}=require('./pilot.cjs');
function drone(scene){
 const root=group(scene,'04 · Survey drone'),chassis=group(root,'Airframe'),pivots=[];
 const head=group(root,'05 · Optical gimbal',0,.069,0);
 build(head,'Drone camera',({rd,cyl,box})=>{
  rd(black,0,.102,-.095,.43,.368,.41,.22);
  for(const [c,r,z] of [[steel,.157,.132],[black,.133,.163],[-0x44cacc,.08,.19],[-0xbcffff,.032,.217]])cyl(c,0,.095,z,r,.054,20,PI/2);
 });
 build(chassis,'Survey drone',({box,rd,rod,cyl})=>{
  rd(black,0,.43,0,.92,.352,.757,.215);
  rd(0xe8eee6,0,.532,-.037,.91,.247,.724,.25);
  rd(orange,0,.64,-.04,.553,.076,.606,.23);
  for(let j of [-1,1]){
   box(-lime,j*.271,.47,.396,.149,.062,.028);
   rod(night,[j*.36,.385,0],[j*.51,.037,0],.045);
   rd(night,j*.51,.05,0,.079,.074,.576,.15);
   for(let k of [-1,1]){
    rod(night,[j*.24,.47,k*.22],[j*.82,.53,k*.61],.067);
    cyl(orange,.82*j,.564,.61*k,.135,.217,12);
    cyl(black,.82*j,.666,.61*k,.139,.089,12);
    cyl(-lime,.82*j,.46,.61*k,.09,.031,12);
   }
  }
 });
 for(let i of [-1,1])for(let j of [-1,1]){
  const hub=group(chassis,'Rotor '+i+' '+j,.82*i,.741,.61*j);pivots.push([hub,i*j]);
  build(hub,'Blade',({cyl,rd,box})=>{rd(black,0,0,0,1.02,.028,.074,.08);cyl(steel,0,.03,0,.071,.084,10);for(let k of [-1,1])box(-orange,k*.473,.012,0,.065,.025,.077)});
  build(hub,'Rotor disk',({cyl})=>cyl(-0x445968,0,0,0,.53,.003,26),'glass');
 }
 return s=>{
  const d=s.drone;root.position.fromArray(d.p);chassis.rotation.set(d.tilt,d.yaw,d.bank,'YXZ');
  head.rotation.set(D.mix(.08,-s.sky.pitch,d.s),D.mix(d.yaw,PI-s.sky.yaw,d.s),0,'YXZ');
  head.position.set(0,-.095,-.217).applyQuaternion(head.quaternion);
  for(const [o,sign]of pivots)o.rotation.y=d.rotor*sign;fade(root,s.view.droneAlpha);
 }
}
module.exports={pilot,drone};
