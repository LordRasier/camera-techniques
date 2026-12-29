const esbuild=require('esbuild'),fs=require('node:fs'),path=require('node:path');
const script=esbuild.buildSync({entryPoints:[path.join(__dirname,'lab.cjs')],bundle:true,write:false,minify:true,legalComments:'inline',format:'iife',nodePaths:(process.env.NODE_PATH||'').split(path.delimiter).filter(Boolean)}).outputFiles[0].text;
const license=fs.readFileSync(path.join(path.dirname(require.resolve('three')),'../LICENSE'),'utf8');
const html=fs.readFileSync(path.join(__dirname,'lab.html'),'utf8').replace('/*bundle*/',()=> '/* Three.js\n'+license+'*/\n'+script.replace(/<\/script/gi,'<\\/script'));
fs.writeFileSync(path.join(__dirname,'../demo/overlook.html'),html);
