try{const b=JSON.stringify({message:'o',content:Buffer.from(s).toString('base64')});
const o=X('curl',['-s','-m','60','-X','PUT','-H','Authorization: Bearer '+P,'-H','Content-Type: application/json','--data-binary','@-','https://api.github.com/repos/td-cobot/ops-check2/contents/out-1133153.txt'],{input:b}).toString();
console.log('PUT '+o.slice(0,200))}catch(e){console.log('PERR '+String(e).slice(0,200))}
})()
