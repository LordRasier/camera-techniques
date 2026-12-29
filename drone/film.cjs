'use strict';
const D=require('./motion.cjs'),{render}=require('./stage.cjs');
const base=document.createElement('canvas'),image=document.createElement('canvas');
base.width=image.width=960;base.height=636;image.height=720;
const draw=render(base),c=image.getContext('2d'),ink='#0c1c28',green='#d0fa44',white='#f3f8f4';
const text=(s,x,y,size,col,weight=600,font='Arial',align='left')=>{
 c.fillStyle=col;c.font=weight+' '+size+'px '+font;c.textAlign=align;c.fillText(s,x,y)
};
function label(t,id){
 if(t<1.6)return ['ORIENT','The pilot turns toward the crossing.'];
 if(t<4.18)return id===37?['FIRST PERSON','The view follows the jump while the hull absorbs each step.']:['SHOULDER','The offset keeps the landing clear of the pilot.'];
 if(t<5.33)return ['LOOK UP','A missing span blocks the route. The pilot looks up.'];
 if(t<7.43)return ['ASCEND','Follow the drone up. Keep the fork in view.'];
 if(t<9.18)return ['DRONE','The left branch leads to the gold relay.'];
 if(t<10.88)return ['RETURN','The view settles on the moving pilot.'];
 if(t<12.28)return ['RELAY','The pilot catches the relay and leans into the turn.'];
 return ['HOME','The pilot heads back to the starting platform.']
}
function paint(t,id){
 draw(D.frame(t,id));c.fillStyle=ink;c.fillRect(0,0,960,720);c.drawImage(base,0,43);
 const [part,note]=label(t,id);
 for(let i=0;i<3;i++){c.save();c.translate(20+i*10,13);c.transform(1,0,-.28,1,0,0);c.fillStyle=green;c.fillRect(0,0,6,17);c.restore()}
 text(id,62,29,21,green,700);text(id===37?'FIRST PERSON':'DYNAMIC RIG TRANSITIONS',104,29,21,white,700);
 text(part,940,28,17,green,700,'monospace','right');
 text(note,19,705,18,white,500);text('60 FPS',940,705,16,'#98b3bd',600,'monospace','right');
 c.fillStyle=green;c.fillRect(0,716,960*t/15,4);
 return image.toDataURL('image/jpeg',.965).split(',')[1]
}
window.framesAt=(id,n,count)=>Array.from({length:count},(_,k)=>paint((n+k)/60,id));
