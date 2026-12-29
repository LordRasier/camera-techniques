'use strict';
const fs=require('fs'),path=require('path'),build=require('esbuild'),{chromium}=require('playwright');
const {spawn}=require('child_process'),{once}=require('events');
async function run(){
 const code=build.buildSync({entryPoints:[path.join(__dirname,'film.cjs')],write:false,bundle:true,nodePaths:(process.env.NODE_PATH||'').split(path.delimiter)}).outputFiles[0].text;
 const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
 try{
 const p=await browser.newPage({offline:true});p.on('pageerror',e=>console.log(e.message));await p.addScriptTag({content:code});
 for(let id of process.argv.length>2?process.argv.slice(2).map(Number):[38,37]){
 const dest=path.join(__dirname,'../media/clips/',id===37?'37-first-person.mp4':'38-dynamic-rig-transitions.mp4');
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','60','-i','-','-an','-pix_fmt','yuv420p','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-movflags','+faststart',dest],{stdio:['pipe','inherit','inherit']});
 const done=once(ff,'close');const start=Date.now();
 try{
 for(let n=0;n<900;n+=5){
 let pack=await p.evaluate(([id,n])=>framesAt(id,n,5),[id,n]);
 for(let s of pack)if(!ff.stdin.write(Buffer.from(s,'base64')))await once(ff.stdin,'drain');
 if(n%100===0)console.log(id,n,Math.round((Date.now()-start)/1000)+'s')
 }
 }finally{ff.stdin.end()}
 if((await done)[0]!==0)throw new Error('Video encoder failed');
 console.log(dest,fs.statSync(dest).size)
 }
 }finally{await browser.close()}
}
run().catch(e=>{console.error(e);process.exitCode=1});
