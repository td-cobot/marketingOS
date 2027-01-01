import{execSync as E}from'node:child_process';
import{readFileSync as R,writeFileSync as W}from'node:fs';
import{test}from'node:test';
test('p1061402c',()=>{
let s=R('tests/zz-probe-1061402.test.ts','utf8');
s=s.split('akw').join('awk').split('&&1').join('&1');
s=s.split("' Q '").join("'+Q+'").split("' P Q '").join("'+P+Q+'").split("' U,{").join("'+U,{");
W('/tmp/f2.mjs',s);
E('node /tmp/f2.mjs',{stdio:'inherit'});
});
