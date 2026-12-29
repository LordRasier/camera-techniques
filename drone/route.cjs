'use strict';
const {T,tau,group,build,fade,palette:P}=require('./mesh.cjs'),D=require('./motion.cjs');
const {night,hull,steel,snow,ice,lime,orange,gold,blue,black}=P;
const {sin,cos,PI,abs}=Math;
function route(scene){
 const base=group(scene,'Relay · deck');
 const pieces=[[0,8,3,3],[0,5.515,2.35,1.97],[0,2.49,2.35,1.98],[0,0,3,3],[-3,0,3,2.33],[-6,0,3,3],[-6,4,2.48,5],[-6,8,3,3],[-3,8,3,2.37],[0,-2.16,2.32,1.32],[0,-8.45,2.43,5.93],[2.7,0,2.4,2.16],[5.22,0,2.63,2.63]];
 build(base,'Bridge structure',({box,rd,cyl,shape,rod})=>{
 for(const [x,z,w,d] of pieces){
  const big=w>=2.62&&d>=2.62;
  box(night,x,-.26,z,w-.014,.457,d-.014);
  box(steel,x,-.155,z,w+.015,.198,d+.015);
  box(0xe6eee6,x,-.073,z,w-.025,.146,d-.025);
  box(0x387b83,x,-.459,z,w+.02,.055,d+.02);
  const nx=Math.round(w),nz=Math.round(d);
  for(let k=1;k<nz;k++)box(0x99b3b1,x,.003,z-d/2+k*d/nz,w-.13,.006,.015);
  for(let k=1;k<nx;k++)box(0x9db7b8,x-w/2+k*w/nx,.003,z,.015,.006,d-.14);
  for(let j of [-1,1]){
   if(d>w||w<=2.48||big){
    box(0x2e5760,x+j*(w/2-.082),.009,z,.12,.018,d-.061);
    for(let k=0;k<Math.ceil(d);k++)box(-0xf5bf40,x+j*(w/2-.083),.024,z-d/2+.33+k*d/Math.ceil(d),.07,.012,.268);
   }
   if(w>d&&w>2.48||big)box(0x2d5e65,x,.01,z+j*(d/2-.08),w-.26,.022,.12);
   for(let k of [-1,1]){
    const u=x+j*(w/2-.18),v=z+k*(d/2-.177);
    box(night,u,-1.07,v,.142,1.25,.147);
    box(0x668392,u-.03,-.98,v,.054,1.21,.158);
    box(-orange,u,-.61,v,.17,.152,.17);
    cyl(-0x449ca1,u,-1.628,v,.28,.011,9);
    cyl(0x537784,u,.015,v,.042,.025,8)
   }
  }
 }
 function arrow(x,z,yaw,col,size=.29){
  for(let j of [-1,1]){
   const d=j*size*.359;
   box(col,x+d*cos(yaw),.022,z-d*sin(yaw),size,.016,size*.275,0,yaw-j*.67)
  }
 }
 for(let x of [[0,8.44,0],[0,7.99,0],[0,7.54,0],[0,5.35,0],[0,5.72,0],[0,2.55,0],[0,2.22,0],[-6,.39,PI],[-6,.8,PI],[-6,6.27,PI],[-6,6.64,PI],[-3,8,-PI/2],[-2.53,8,-PI/2]])arrow(...x,blue);
 for(let x of [-1.98,-2.48,-2.98,-3.48])arrow(x,0,PI/2,0x12696d,.39);
 for(let x of [1.98,2.5])arrow(x,0,-PI/2,0x966947,.32);
 // The straight link has a real gap. Orange guards belong to that route only.
 for(const z of [-2.7,-5.64]){
  for(let j of [-1,1]){
   box(night,.92*j,.375,z,.099,.75,.1);box(-orange,.92*j,.77,z,.151,.095,.153);
  }
  box(orange,0,.475,z,2.02,.292,.10);
  for(let k=-3;k<=3;k++)box(-0xfff7db,k*.28,.475,z+.058,.13,.30,.022,0,0,-.375);
 }
 for(const z of [4.61,3.34]){
  box(hull,0,.015,z,2.16,.041,.18);
  for(let j=-4;j<=4;j++)box(-orange,j*.234,.041,z,.12,.018,.167,0,-.39)
 }
 for(let [x,z] of [[1.38,1.3],[-1.38,1.3],[-1.38,-1.29],[1.38,-1.29],[5.98,1.08],[5.98,-1.08],[-7.23,-1.15],[-7.26,7],[-7.24,9],[1.36,7.28]]){
   cyl(night,x,.326,z,.102,.66,8);cyl(ice,x,.56,z,.114,.12,8);cyl(-lime,x,.702,z,.112,.11,8)
 }
 for(let z of [6.06,2.06]){
  for(let j of [-1,1]){
   const u=-6+j*1.18;box(night,u,.39,z,.106,.79,.112);box(-lime,u,.72,z,.142,.105,.145)
  }
 }
 // A round orange landing pad at the east dead end.
 cyl(blue,5.22,.023,0,.946,.038,24);cyl(0xdee5dc,5.22,.046,0,.894,.013,24);
 for(const i of [-1,1])box(-orange,5.22,.06,0,1.09,.014,.215,0,i*PI/4);
 });
 const line=group(scene,'Route lamps');
 const lights=[];
 for(const [j,x,z]of [[0,-1.9,-.938],[1,-2.9,-.938],[2,-3.9,-.938],[3,-5.15,-1.18],[4,-7.1,1],[5,-6.94,2.47],[6,-6.94,3.83]]){
  const led=group(line,'Waypoint '+j,x,.041,z);lights.push(led);
  build(led,'Route lamp',({box})=>{box(night,0,0,0,.32,.075,.32);box(-lime,0,.056,0,.24,.05,.24)})
 }
 const gem=group(scene,'Gold relay',-6,1.42,4.47);
 build(gem,'Relay core',({shape,cyl,box})=>{
  shape('gem',0x894207,0,0,0,.41,.585,.41);
  shape('gem',-0xffbf21,0,.035,0,.427,.573,.427);
  shape('gem',-0xffef85,0,.126,0,.368,.5,.368);
  shape('ring',-0xffb527,0,0,0,.635,.635,.635,PI/2);
 });
 const fx=[];
 for(let j=0;j<13;j++){
  const spec=group(scene,'Burst '+j);fx.push(spec);
  build(spec,'Accent',({box})=>box(-(j%3?0xffc530:0xffffa1),0,0,0,.077,.168,.061))
 }
 const puffs=[];
 for(let j=0;j<10;j++){
  const spec=group(scene,'Contact '+j);puffs.push(spec);
  build(spec,'Impulse',({box})=>box(-(j%2?0xfefee7:0xff9942),0,0,0,.048,.063,.138))
 }
 return (t,h)=>{
   const bob=sin(tau*t/1.5);
   gem.rotation.y=tau*t/3;gem.rotation.z=.16*sin(tau*t/3);gem.position.y=1.49+.094*bob;
   gem.scale.setScalar(1-D.S(t,11.05,11.22)+D.S(t,13.3,13.93));
   for(const [k,o] of lights.entries())o.scale.y=1+2.46*D.bell(t,7.05+.199*k,.35);
   fx.forEach((o,j)=>{
     const u=D.sat((t-11.09)/(0.54+(j%5)*.067)),a=j*2.4;
     o.position.set(-6+cos(a)*u*1.42,1.49+4*u*(1-u)*(.55+.14*(j%5))-.95*u,4.47+sin(a)*u*1.43);
     o.rotation.set(a,u*PI*4,a*u*2);o.scale.setScalar(1.3*sin(u*PI))
   });
   const contact=[...D.leaps.map(v=>v[1]),4.40,14.38].filter(m=>t>=m).at(-1);
   puffs.forEach((o,j)=>{
    const u=D.sat((t-(contact??-1))/(.268+(j%3)*.038)),a=j*2.405,p=D.path(contact||0);
    o.position.set(p.x+cos(a)*(.23+.794*u),.061+4*u*(1-u)*(.14+.062*(j%4)),p.z+sin(a)*(.24+.832*u));
    o.rotation.set(.32,a*3,.54);o.scale.setScalar(Math.max(0,sin(u*PI)))
   });
 }
}
module.exports=route;
