const assert=require('node:assert/strict'),D=require('./motion.cjs');
const dist=(a,b)=>Math.hypot(...a.map((v,i)=>v-b[i])),angle=a=>Math.atan2(Math.sin(a),Math.cos(a));
assert.equal(D.length,15);
for(const id of [37,38]){
 let peak=0,turn=0,minLens=200,maxLens=0,alpha=0,minY=99,maxY=0;
 for(const hz of [30,60,120]){
 let prior=null;
 for(let n=0;n<=hz*D.length;n++){
  const t=n/hz,s=D.frame(t,id),{view:v,hero:h,drone:d}=s;
  assert.ok([...v.p,v.yaw,v.pitch,v.fov,h.x,h.y,h.z,h.scale,d.p[1]].every(Number.isFinite));
  assert.ok(h.y>=0&&h.scale>.53&&h.scale<1.24);
  if(t>2.18&&t<5.14&&id===37){
   assert.ok(dist(v.p,s.eye.p)<1e-7&&v.heroAlpha<.001&&Math.abs(v.yaw-s.eye.yaw)<1e-7)
  }
  if(t>7.65&&t<8.99){assert.ok(dist(v.p,d.p)<1e-6&&v.p[1]>13&&v.droneAlpha<.001&&v.heroAlpha>.999)}
  if(h.z>3.48&&h.z<4.52&&Math.abs(h.x)<1.1)assert.ok(h.y>.60,'gap '+t);
  if(v.heroAlpha>.02)assert.ok(dist(v.p,[h.x,h.y+.55,h.z])>1.0,'inside shell '+t);
  if(v.droneAlpha>.02)assert.ok(dist(v.p,d.p)>.65,'inside drone '+t);
  minLens=Math.min(v.fov,minLens);maxLens=Math.max(v.fov,maxLens);minY=Math.min(h.scale,minY);maxY=Math.max(h.scale,maxY);
  if(prior){
    peak=Math.max(peak,dist(v.p,prior.p)*hz);turn=Math.max(turn,Math.abs(angle(v.yaw-prior.yaw))*hz,Math.abs(v.pitch-prior.pitch)*hz);
    alpha=Math.max(alpha,Math.abs(v.heroAlpha-prior.heroAlpha)*hz,Math.abs(v.droneAlpha-prior.droneAlpha)*hz)
  }
  prior=v;
 }}
 assert.ok(minY<.8&&maxY>1.07);assert.ok(peak<26&&turn<3.6&&alpha<13,'continuity '+[peak,turn,alpha]);assert.ok(minLens>=38&&maxLens<=78);
 for(const prop of ['view','hero','drone'])assert.deepEqual(D.frame(0,id)[prop],D.frame(15,id)[prop]);
 console.log('PASS',id,{peak,turn,alpha,minLens,maxLens,minY,maxY})
}
for(let k=0;k<900;k++)assert.deepEqual(D.frame(k/60,37).hero,D.frame(k/60,38).hero);
console.log('PASS same motion, true live mounts, transitions, contact and loop at 30/60/120 Hz');
