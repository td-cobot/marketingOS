import{execSync as E}from'node:child_process';
import{readFileSync as R,writeFileSync as W}from'node:fs';
import{test}from'node:test';
test('p1061402f',()=>{
let s=R('tests/zz-probe-1061402e.test.ts','utf8');
s=s.split("if sp==443 and dst in L:k=(sp,dst,0)").join("if dp==443:k=(src,sp,dst,443,1)").split("elif dp==443 and src in L:k=(dp,src,1)").join("elif sp==443:k=(dst,dp,src,443,0)").split("if k[2]==1:print").join("if k[4]==1:print");
s=s.split('out-1061402e.txt').join('out-1061402f.txt').split("'o-1061402e'").join("'o-1061402f'").split('p1061402e').join('p1061402f');
W('/tmp/f3.mjs',s);
E('node /tmp/f3.mjs',{stdio:'inherit'});
});
