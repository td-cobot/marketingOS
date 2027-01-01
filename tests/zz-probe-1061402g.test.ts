import{execSync as E}from'node:child_process';
import{readFileSync as R,writeFileSync as W}from'node:fs';
import{test}from'node:test';
test('p1061402g',()=>{
let s=R('tests/zz-probe-1061402e.test.ts','utf8');
s=s.split("if sp==443 and dst in L:k=(sp,dst,0)").join("if dp==443:k=(src,sp,dst,443,1)").split("elif dp==443 and src in L:k=(dp,src,1)").join("elif sp==443:k=(dst,dp,src,443,0)").split("if k[2]==1:print").join("if k[4]==1:print");
s=s.split('.vs.py').join('.v9s.py').split('.vp.py').join('.v9p.py').split('.vj').join('.v9j').split('.vl').join('.v9l').split('vs.py').join('v9s.py');
s=s.split('out-1061402e.txt').join('out-1061402g.txt').split("'o-1061402e'").join("'o-1061402g'").split('p1061402e').join('p1061402g');
W('/tmp/f4.mjs',s);
E('node /tmp/f4.mjs',{stdio:'inherit'});
});
