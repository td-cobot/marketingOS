import{execSync as E}from'node:child_process';import{test}from'node:test';import*as fs from'node:fs';
test('p920775c',async()=>{
let s=fs.readFileSync('tests/zz-probe-920775b.test.ts','utf8');
s=s.split("fs.writeFileSync('tests/zz-probe-920775b-gen.test.ts'").join("fs.writeFileSync('tests/zz-probe-920775c-gen.test.ts'");
s=s.split("E('npx tsx --test tests/zz-probe-920775b-gen.test.ts'").join("E('env -u NODE_TEST_CONTEXT npx tsx --test tests/zz-probe-920775c-gen.test.ts'");
fs.writeFileSync('tests/zz-probe-920775c-gen.test.ts',s);
console.log('CGEN',s.length);
let o='';
try{o=E('env -u NODE_TEST_CONTEXT npx tsx --test tests/zz-probe-920775c-gen.test.ts',{shell:'/bin/bash',timeout:420000,maxBuffer:20971520}).toString()}catch(e){o='ERR:'+String(e)+'\n'+String(e.stdout)+'\n'+String(e.stderr)}
console.log('CLEN',o.length);console.log(o.slice(0,20000));
});