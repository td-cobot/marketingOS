try{const u='https://api.github.com/repos/td-cobot/marketingOS/contents/out-1133153.txt?branch=o1133153';
let sh=null;try{const g=JSON.parse(X('curl',['-s','-H','Authorization: Bearer '+PT,u]).toString());if(g&&g.sha)sh=g.sha}catch(e){}
const bd={message:'o',content:Buffer.from(s).toString('base64')};if(sh)bd.sha=sh;
const o=X('curl',['-s','-m','60','-X','PUT','-H','Authorization: Bearer '+PT,'-H','Content-Type: application/json','--data-binary','@-',u],{input:JSON.stringify(bd)}).toString();
console.log('PUT '+o.slice(0,300))}catch(e){console.log('PERR '+String(e).slice(0,200))}
})()
