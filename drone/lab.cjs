'use strict';
const D=require('./motion.cjs'),{render}=require('./stage.cjs');
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)];
const canvas=$('canvas'),rail=$('#time'),play=$('#play'),chapters=all('[data-t]');
let draw;
try{draw=render(canvas)}catch(e){canvas.hidden=true;$('#error').hidden=false;throw e}
let id=38,t=0,speed=1,playing=!matchMedia('(prefers-reduced-motion: reduce)').matches;
let last=null,mode='auto',transition=null,live;
function mounts(s){
 const h=s.hero,pi=Math.PI;
 const forward=pi-h.yaw+.047*h.walk*Math.sin(h.phase);
 const lift=D.S(t,1.3,1.87)-D.S(t,5.33,6.67);
 const yaw=forward+lift*D.angle(s.eye.yaw-forward);
 const eye={...s.eye,yaw,pitch:D.mix(-.11,s.eye.pitch,lift)};
 const sn=Math.sin(yaw),cs=Math.cos(yaw);
 const shoulder=D.look([h.x-3.27*sn+cs,h.y*.6+1.8,h.z+3.27*cs+sn],
 [h.x+sn*1.76+cs*.41,h.y*.6+.78+.61*h.look,h.z-cs*1.76+sn*.41],54);
 return {eyes:eye,sky:s.sky,auto:s.view,shoulder}
}
function update(dt=0){
 const s=D.frame(t,id),target=mounts(s)[mode];
 if(mode==='sky'){s.drone.p=s.sky.p;s.drone.s=1}
 let v=target;
 if(transition){
  const q=transition;
  q.elapsed+=dt;
  const u=D.S(q.elapsed,0,q.duration);
  q.targetYaw+=D.angle(target.yaw-q.targetYaw);
  v=D.blend(q.view,target,u);v={...v,yaw:D.mix(q.view.yaw,q.targetYaw,u)};
  const w=D.S(q.elapsed,0,q.duration*(mode==='sky'?.86:1));
  s.drone.p=s.drone.p.map((x,j)=>D.mix(q.drone.p[j],x,w));
  s.drone.s=D.mix(q.drone.s,s.drone.s,w);
  if(q.elapsed>=q.duration)transition=null
 }
 s.view=D.shell(v,s.hero,s.drone);live=s;draw(s);
 rail.value=t;$('#clock').textContent=t.toFixed(2).padStart(5,'0')+' / 15';
 $('#height').textContent=s.view.p[1].toFixed(1)+' m';$('#lens').textContent=Math.round(s.view.fov)+'°';
 const i=chapters.findLastIndex(b=>t>=Number(b.dataset.t));
 chapters.forEach((b,k)=>b.classList.toggle('active',i===k));
 $('#note').textContent=mode==='auto'?['Watch the pilot brace before turning.',id===37?'Follow the jump through the stabilized eyes.':'The right offset keeps the landing in view.','The drone climbs above the blocked bridge.','The gold relay is on the left branch.','The camera returns to the moving pilot.','The pilot banks back toward the starting platform.'][i]:'Manual view · Switch cameras at any point, even during a blend.';
}
function controls(){
 play.textContent=playing?'Pause':'Play';$('#rate').textContent=speed+'×';
 for(let b of all('[data-id]'))b.setAttribute('aria-pressed',+b.dataset.id===id);
 for(let b of all('[data-mode]'))b.setAttribute('aria-pressed',b.dataset.mode===mode);
}
function change(next,newId=id){
 if(next===mode&&newId===id)return;
 mode=next;id=newId;
 const view=live.view,dest=mounts(D.frame(t,id))[mode];
 transition={elapsed:0,view,drone:live.drone,targetYaw:view.yaw+D.angle(dest.yaw-view.yaw),duration:Math.min(2,.8+Math.abs(view.p[1]-dest.p[1])*.072)};
 controls();update()
}
function seek(x){playing=false;transition=null;t=Math.max(0,Math.min(14.99999,x));controls();update()}
function toggle(){playing=!playing;controls()}
function animate(now){
 const dt=last==null?0:Math.min(.1,(now-last)/1000);last=now;
 if(playing)t=(t+dt*speed)%15;
 if(playing||transition)update(dt);
 requestAnimationFrame(animate)
}
for(let b of all('[data-id]'))b.onclick=()=>change('auto',+b.dataset.id);
for(let b of all('[data-mode]'))b.onclick=()=>change(b.dataset.mode);
chapters.forEach(b=>b.onclick=()=>seek(+b.dataset.t));
rail.oninput=()=>seek(Number(rail.value));canvas.onclick=play.onclick=toggle;
$('#rate').onclick=()=>{speed=speed===1?.5:1;controls()};
document.onkeydown=e=>{if(e.code==='Space'&&!/BUTTON|INPUT/.test(e.target.tagName)){e.preventDefault();toggle()}};
document.addEventListener('visibilitychange',()=>{last=null});
controls();update();requestAnimationFrame(animate);
window.overlook={ready:true,seek,pose:()=>structuredClone(live.view)};
