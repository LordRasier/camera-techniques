'use strict';
const {T}=require('./mesh.cjs'), {pilot,drone}=require('./actors.cjs');
function stage(){
 const scene=new T.Scene();
 scene.background=new T.Color(0x99d8eb);scene.fog=new T.Fog(0xc3e4e5,15,72);
 const sky=new T.HemisphereLight(0xfffaff,0xb2d7ee,1.98),sun=new T.DirectionalLight(0xffefd5,2.32);
 sun.position.set(-6,12,5);scene.add(sky,sun);
 const water=require('./alpine.cjs')(scene),deck=require('./route.cjs')(scene),hero=pilot(scene),craft=drone(scene);
 function apply(s){water(s.t);deck(s.t,s.hero);hero(s);craft(s)}
 return {scene,apply}
}
function pose(camera,v){
 camera.position.fromArray(v.p);camera.rotation.set(v.pitch,-v.yaw,0,'YXZ');
 camera.fov=v.fov;camera.updateProjectionMatrix()
}
function render(canvas){
 const {scene,apply}=stage(),cam=new T.PerspectiveCamera(54,canvas.width/canvas.height,.035,165);
 const gl=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true,powerPreference:'high-performance'});
 return s=>{apply(s);pose(cam,s.view);gl.render(scene,cam)}
}
module.exports={stage,pose,render};
