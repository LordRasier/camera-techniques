'use strict';
// Bake only changing channels. Local transforms keep the camera and actors editable.
const fs=require('fs'),{T}=require('./mesh.cjs'),{stage,pose}=require('./stage.cjs'),D=require('./motion.cjs');
const {scene,apply}=stage(),cam=new T.PerspectiveCamera(54,960/636,.035,165);
const data=[],list=[],ids=new Map(),light=new T.Vector3(-6,12,5).normalize();
cam.name='06 · View';scene.add(cam);
const rgb=new T.Color(),normal=new T.Vector3();
function mesh(o){
 const {position,color,normal:norm}=o.geometry.attributes;
 const vertices=Array.from(position.array,x=>+x.toFixed(5)),faces=[];
 for(let i=0;i<position.count;i+=3){
  rgb.fromBufferAttribute(color,i);
  if(o.material.isMeshLambertMaterial){
   normal.fromBufferAttribute(norm,i);
   rgb.multiplyScalar(.56+.66*Math.max(0,normal.dot(light)));
  }
  faces.push(rgb.getHex())
 }
 return {vertices,faces}
}
scene.traverse(o=>{
 if(o===scene||o.isLight||o.name==='Rotor disk · light')return;
 const index=list.length;ids.set(o,index);list.push(o);
 data.push({name:o.name,parent:ids.get(o.parent)??-1,mesh:o.isMesh?mesh(o):null,camera:!!o.isCamera})
});
function sample(id){
 let tracks=list.map(()=>({}));
 for(let i=0;i<=900;i++){
  const s=D.frame(i/60,id);apply(s);pose(cam,s.view);
  list.forEach((o,j)=>{
   const track=tracks[j];
   const put=(k,x)=>{(track[k]??=[]).push(x)};
   put('location',o.position.toArray());put('scale',o.scale.toArray());
   let q=[o.quaternion.w,o.quaternion.x,o.quaternion.y,o.quaternion.z],prev=track.rotation_quaternion?.at(-1);
   if(prev&&q.reduce((r,x,i)=>r+x*prev[i],0)<0)q=q.map(x=>-x);
   put('rotation_quaternion',q);
   if(o.isCamera)put('lens',12/Math.tan(o.fov*Math.PI/360));
   if(o.name.startsWith('01 ·'))put('hidden',s.view.heroAlpha<.45);
   if(o.name.startsWith('04 ·'))put('hidden',s.view.droneAlpha<.45)
  })
 }
 for(const track of tracks)for(const [k,seq]of Object.entries(track)){
  const same=(a,b)=>Array.isArray(a)?a.every((x,i)=>Math.abs(x-b[i])<1e-7):a===b;
  track[k]=seq.flatMap((v,i)=>i&&same(v,seq[i-1])&&(k==='hidden'||i===900||same(v,seq[i+1]))?[]:[[i+1,v]])
 }
 return tracks
}
const dest=process.argv[2]||'overlook.json';
fs.writeFileSync(dest,JSON.stringify({nodes:data,takes:{37:sample(37),38:sample(38)}},(_,v)=>typeof v==='number'?+v.toFixed(7):v));
console.log(list.length,'objects,',fs.statSync(dest).size,'bytes');
