'use strict';
// The player in every frame must be made only of parts from the original PlayerArt.
const assert=require('node:assert/strict'), {T}=require('./mesh.cjs'), {pilot}=require('./actors.cjs'),D=require('./motion.cjs');
const scene=new T.Scene(),update=pilot(scene);update(D.frame(0,38));
const art=scene.getObjectByName('03 · PlayerArt');
assert.ok(art,'Missing gallery PlayerArt. Do not substitute another cube.');
const model=require('./player.json');
assert.equal(model.source,'28_PlayerArt');
assert.equal(model.parts.length,13);
const nodes=[];
scene.getObjectByName('01 · Pilot route').traverse(o=>{if(o.isMesh)nodes.push(o)});
assert.deepEqual(nodes.map(o=>o.name).sort(),model.parts.map(o=>o.name).sort());
const rgb=new T.Color();
for(const p of model.parts){
 const ob=art.getObjectByName(p.name);assert.ok(ob && ob.isMesh,p.name);
 const g=ob.geometry.attributes;
 assert.equal(g.position.array.length,p.xyz.length);
 for(let i=0;i<p.xyz.length;i++)assert.ok(Math.abs(g.position.array[i]-p.xyz[i])<1e-6,p.name);
 for(let i=0;i<p.colors.length;i++)assert.equal(rgb.fromBufferAttribute(g.color,i*3).getHex(),p.colors[i]);
 assert.ok(ob.material.isMeshBasicMaterial,'Keep the original flat material colors')
}
for (let k=0;k<900;k++) {
 const s=D.frame(k/60,38);
 assert.equal(s.view.heroAlpha,1,'Shoulder shot must never ghost the hero at frame '+k);
}
const initial=art.scale.toArray();
for(let j=0;j<3;j++)assert.ok(Math.abs(initial[j]/model.scale[j] - initial[0]/model.scale[0])<1e-6);
const hull=art.getObjectByName('Pilot'),v=new T.Vector3();
for(let frame=0;frame<900;frame++){
 const s=D.frame(frame/60,38);update(s);scene.updateMatrixWorld(true);
 let bottom=Infinity;
 const verts=hull.geometry.attributes.position;
 for(let j=0;j<verts.count;j+=3)bottom=Math.min(bottom,v.fromBufferAttribute(verts,j).applyMatrix4(hull.matrixWorld).y);
 assert.ok(bottom>=s.hero.y-.001&&bottom<s.hero.y+.032,'footing at '+frame+' '+bottom);
}
console.log('PASS original PlayerArt meshes, materials, proportions and contact over 900 frames');
