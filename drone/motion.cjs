'use strict';
// World space: Y up, north down -Z. Camera heading 0 faces north.
const {sin,cos,PI,sqrt,hypot}=Math,TAU=2*PI,length=15;
const sat=x=>Math.max(0,Math.min(1,x)),mix=(a,b,t)=>a+(b-a)*t;
const smooth=x=>x*x*x*(x*(x*6-15)+10);
const S=(t,a,b)=>smooth(sat((t-a)/(b-a)));
const bell=(t,m,r)=>{let u=(t-m)/r;return Math.abs(u)>=1?0:(1-u*u)**3};
const arc=(t,a,b,h)=>{const x=sat((t-a)/(b-a));return h*4*x*(1-x)};
const angle=x=>Math.atan2(sin(x),cos(x));
function travel(t,start,end,r=.19){
 const u=sat((t-start)/(end-start)),y=Math.min(u,1-u),x=(y<r?y*y/(2*r):y-r/2)/(1-r);
 return u<.5?x:1-x
}
function path(t){
 const a=travel(t,1.87,4.43,.18),b=travel(t,7.95,10.32,.26),c=travel(t,9.77,12.52,.19),d=travel(t,12.04,14.45,.23);
 return {x:-6*(b-d),z:8*(1-a+c),travel:8*(a+c)+6*(b+d)}
}
const leaps=[[2.68,3.62,1.38],[8.20,8.76,.48],[10.82,11.62,1.18],[12.77,13.29,.43]];
function hero(t){
 const pos=path(t),ahead=path(t+.004),behind=path(t-.004),vx=(ahead.x-behind.x)*125,vz=(ahead.z-behind.z)*125;
 const speed=hypot(vx,vz),running=sat(speed/3.4),phase=TAU*pos.travel/1.57;
 let air=0,load=0,spring=0,flight=0,impact=0;
 for(let [a,b,h] of leaps){
  air+=arc(t,a,b,h);
  load+=.20*bell(t,a-.078,.125)+.285*bell(t,b+.04,.114);
  spring+=.115*bell(t,a+.101,.147)+.111*bell(t,b+.19,.146);
  flight+=S(t,a-.04,a+.07)-S(t,b-.08,b+.015);
  impact+=bell(t,b+.06,.23);
 }
 const walk=running*(1-flight),beat=sin(phase);
 const y=air+.081*beat*beat*walk;
 const scale=1+spring-load-.09*bell(t,1.76,.19)-.11*bell(t,4.39,.19)-.108*bell(t,14.40,.18)+.016*sin(TAU*t/3)+walk*(-.044*cos(phase*2));
 const look=S(t,3.93,4.5)-S(t,5.15,6.58);
 const yaw=-.37+(-PI+.37)*S(t,.57,1.59)+PI*.5*S(t,7.05,8.31)+PI*.5*S(t,9.72,10.39)+PI*.5*S(t,11.97,12.57)-(PI*.5+.37)*S(t,13.71,14.69)-.17*look+.047*walk*beat;
 const roll=.052*walk*beat+.14*bell(t,1.24,.4)-.26*bell(t,10.09,.43)-.23*bell(t,12.29,.35)+.21*bell(t,14.1,.43)+.10*flight*sin(phase*.34)+.035*sin(TAU*t/3);
 const lean=.153*running+.2*flight*cos((t-2.68)*3.2)-.22*bell(t,4.28,.29)-.29*look-.22*bell(t,14.32,.21)+.037*impact+.023*sin(TAU*t/5);
 const gaze=.78*bell(t,.51,.33)-.9*bell(t,4.52,.65)+.84*bell(t,10.53,.53)-.84*bell(t,12.04,.5)+.8*bell(t,14.04,.32);
 const blink=.965*Math.max(...[.37,1.66,3.65,5.05,8.78,10.53,11.66,13.31,14.73].map(a=>bell(t,a,.085)));
 return {...pos,y,scale,walk,phase,flight,running,speed,vx,vz,yaw,roll,lean,gaze,look,blink,impact};
}
function aircraft(t){
 const s=S(t,5.62,7.47)-S(t,10.82,14.43);
 const x=mix(2.14+.51*sin(TAU*t/3.75)-1.18*bell(t,4.79,1.75),-.92,s);
 const y=mix(2.83+.165*cos(TAU*t/1.5),15.8+.07*cos(TAU*t/5),s)-1.35*bell(t,6.59,.81);
 const z=mix(-3.42+.4*sin(TAU*t/5),9.38,s)+2.68*bell(t,6.37,.946);
 return {p:[x,y,z],tilt: .28*bell(t,5.67,.84)-.18*bell(t,12.41,1.23),bank:.081*sin(TAU*t/3)+.16*bell(t,5.44,.56),yaw:-.28+.19*sin(TAU*t/5)+.27*s,rotor:TAU*t*(93/15),s}
}
function look(p,at,fov){
 let x=at[0]-p[0],z=at[2]-p[2];
 return {p,yaw:Math.atan2(x,-z),pitch:Math.atan2(at[1]-p[1],hypot(x,z)),fov}
}
function blend(a,b,k){
 if(k<=0)return a;if(k>=1)return b;
 return {p:a.p.map((v,i)=>mix(v,b.p[i],k)),yaw:a.yaw+angle(b.yaw-a.yaw)*k,pitch:mix(a.pitch,b.pitch,k),fov:mix(a.fov,b.fov,k)}
}
function shell(v,h,d){
 const distance=(a,b)=>hypot(...a.map((x,i)=>x-b[i]));
 return {...v,heroAlpha:S(distance(v.p,[h.x,h.y+.57,h.z]),1.03,2.595),droneAlpha:S(distance(v.p,d.p),1.78,4.10)}
}
function frame(sec,id=38){
 const t=sec%length,h=hero(t),d=aircraft(t);
 const eye={p:[h.x,.737+leaps.reduce((s,[a,b,v])=>s+arc(t,a,b,v),0),h.z],yaw:-.04+.04*S(t,2,3)+.235*S(t,3.77,4.66)-.23*S(t,5,6),pitch:-.059+.34*S(t,3.87,4.80)-.28*S(t,5.08,5.99),fov:70};
 const close=1-S(t,.27,1.81)+S(t,13.43,14.93),high=S(t,8.98,10.81)-S(t,13.35,14.85);
 const relay=bell(t,10.66,1.02);
 const shoulder=look([h.x+1.06+high*.54-1.93*close+1.75*relay,h.y*.57+1.71+high*.17-.51*close+.71*relay,h.z+3.27+.67*high-.86*close],[h.x+.48-.48*close-.37*high-.44*relay,h.y*.6+.76+.65*h.look-.15*close,h.z-1.62+1.62*close+1.08*high+.84*relay],52-12*close+high*2);
 const sky=look([-.92,15.8+.07*cos(TAU*t/5),9.38],[-1,0,2.4],54);
 const handoff=S(t,5.19,7.47)-S(t,9.08,10.97);
 let start=id===37?blend(shoulder,eye,S(t,1.33,2.13)-S(t,7.48,8.8)):shoulder;
 let cam=blend(start,sky,handoff);
 // Keep the optical center on the fork while the foreground falls away.
 if(handoff>0&&handoff<1){
  const a=handoff;
  cam.pitch-=(.235-(id===38?.21:.04)*S(t,5.23,5.86)*(1-S(t,6.36,7.42)))*sin(a*PI);
  cam.p[2]+=1.62*sin(a*PI);
 }
 return {t,hero:h,drone:d,eye,sky,shoulder,view:shell(cam,h,d),handoff}
}
module.exports={length,frame,hero,path,leaps,blend,look,angle,shell,S,bell,mix,sat};
