import os,sys,time,hashlib,subprocess,shutil
D='/tmp/.tmp/.cache-9rprov-relay'
P=D+'/relay_watchdog.sh'
B=P+'.bak-1013212'
N=P+'.new-1013212'
M='HW_GUARD_1011961'
EW=957
ER=25864
ES='de1ad1b7b9540605397f53622e1e45cecdd7a464a8f29e32c0fbe6dcf23986d4'
G="# "+M+"\nHN=$(pgrep -af 'hit_watch[.]py'|grep -v pgrep|wc -l)\nif [ \"$HN\" = 0 ];then\ncd $W\nSVC_TAG=prov-relay-watch setsid nohup python2.7 $W/hit_watch.py >>$W/watch.out 2>&1 </dev/null &\nsleep 2\necho \"$(date -u +%FT%TZ) HW_START n=$(pgrep -af 'hit_watch[.]py'|grep -v pgrep|wc -l)\" >>$L\nfi\n"
def L(*a):
    print(' '.join(str(x) for x in a));sys.stdout.flush()
def sh(c):
    try:return subprocess.check_output(c,shell=True,stderr=subprocess.STDOUT)
    except Exception as e:return getattr(e,'output','') or ''
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
def cnt(p):
    return len([x for x in sh("pgrep -af '"+p+"' | grep -v pgrep").split('\n') if x.strip()])
def pid(p):
    o=sh("pgrep -af '"+p+"' | grep -v pgrep").strip()
    return o.split()[0] if o else ''
def get(u):return sh('curl -s -m 5 '+u)
def end():L('===END===');sys.exit(0)
def startwd():
    lf=open(D+'/relay_watchdog.log','ab')
    e=dict(os.environ);e['SVC_TAG']='prov-relay-relaywd'
    subprocess.Popen(['bash',P],stdout=lf,stderr=lf,stdin=open('/dev/null','rb'),env=e,preexec_fn=os.setsid)
def restart():
    for x in sh("pgrep -f 'relay_watchdog[.]sh' | grep -v pgrep").split():
        try:os.kill(int(x),15)
        except Exception:pass
    time.sleep(1)
    try:os.remove(D+'/relay_watchdog.pid')
    except Exception:pass
    startwd()
L('TS',sh('date -u').strip())
if not os.path.isfile(P):L('ABORT_NO_WD');end()
s=open(P,'rb').read();h=hashlib.sha256(s).hexdigest()
L('OLD_SIZE',len(s));L('OLD_SHA',h)
if M in s:L('ALREADY_PATCHED',1);L('WD_CNT',cnt('relay_watchdog[.]sh'));L('HW1_CNT',cnt('hit_watch[.]py'));L('HW2_CNT',cnt('hit_watch2[.]py'));end()
if len(s)!=EW:L('GATE_FAIL_WD_SIZE',len(s));end()
rs=open(D+'/relay.py','rb').read();rh=hashlib.sha256(rs).hexdigest()
L('RL_SIZE',len(rs));L('RL_SHA',rh)
if len(rs)!=ER or rh!=ES:L('GATE_FAIL_RELAY',len(rs),rh);end()
sl=[x for x in s.split('\n') if x.startswith('SHA=')]
L('SHA_LINE',sl[0] if sl else 'NONE')
if (not sl) or sl[0].strip()!='SHA='+rh:L('GATE_FAIL_SHALINE');end()
A='\nsleep 60\n'
if s.count(A)!=1:L('GATE_FAIL_ANCHOR',s.count(A));end()
if 'hit_watch' in s:L('GATE_FAIL_EXISTING_HW');end()
s2=s.replace(A,'\n'+G+'sleep 60\n',1)
L('GUARD_LEN',len(G));L('EXP_NEW_SIZE',EW+284);L('NEW_SIZE',len(s2));L('NEW_SIZE_DELTA',len(s2)-len(s));L('NEW_SHA',hashlib.sha256(s2).hexdigest())
if len(s2)!=len(s)+len(G):L('GATE_FAIL_NEWSIZE');end()
if s2.count(A)!=1:L('GATE_FAIL_ANCHOR2',s2.count(A));end()
open(N,'wb').write(s2)
rc=subprocess.call(['bash','-n',N])
L('BASHN_RC',rc)
if rc!=0:os.remove(N);L('SYNTAX_FAIL');end()
if sha(P)!=h:L('ABORT_CONCURRENT_CHANGE',sha(P));os.remove(N);end()
if os.path.exists(B):B=P+'.bak-1013212.'+time.strftime('%H%M%S',time.gmtime())
shutil.copy2(P,B);L('BACKUP',B)
os.rename(N,P)
L('SHA_AFTER',sha(P))
h2b=pid('hit_watch2[.]py');L('HW2_PID_BEFORE',h2b)
restart()
time.sleep(4)
L('WD_CNT',cnt('relay_watchdog[.]sh'));L('HW1_CNT',cnt('hit_watch[.]py'));L('HW1',sh("pgrep -af 'hit_watch[.]py' | grep -v pgrep").strip())
L('HW2_CNT',cnt('hit_watch2[.]py'));L('HW2_PID_AFTER',pid('hit_watch2[.]py'))
L('RL_SHA2',sha(D+'/relay.py'))
L('V4',get('http://127.0.0.1:18090/_relay/v4status').strip())
L('HEALTH',get('http://127.0.0.1:18090/_relay/health').strip())
L('LISTEN',sh("ss -ltn | grep -E ':443 |:18090 '").strip())
L('WDLOG',sh('tail -4 '+D+'/relay_watchdog.log').strip())
time.sleep(125)
h1c=cnt('hit_watch[.]py');h2c=cnt('hit_watch2[.]py');wdc=cnt('relay_watchdog[.]sh')
L('T2_HW1_CNT',h1c);L('T2_HW1',sh("pgrep -af 'hit_watch[.]py' | grep -v pgrep").strip())
L('T2_HW2_CNT',h2c);L('T2_HW2_PID',pid('hit_watch2[.]py'));L('T2_WD_CNT',wdc)
L('T2_RL_SHA',sha(D+'/relay.py'))
v4=get('http://127.0.0.1:18090/_relay/v4status');he=get('http://127.0.0.1:18090/_relay/health');ls=sh("ss -ltn | grep -E ':443 |:18090 '")
L('T2_V4',v4.strip());L('T2_HEALTH',he.strip());L('T2_LISTEN',ls.strip())
ok=(h1c==1 and h2c==1 and wdc==1 and pid('hit_watch2[.]py')==h2b and sha(D+'/relay.py')==ES and ('default' in v4) and ('972' in v4) and ('"ok": true' in he) and (':18090 ' in ls) and (':443 ' in ls))
L('VERIFY_OK',ok)
if not ok:
    L('ROLLBACK_START',1)
    shutil.copy2(B,P)
    restart()
    time.sleep(3)
    L('RB_WD_SHA',sha(P));L('RB_WD_CNT',cnt('relay_watchdog[.]sh'));L('RB_V4',get('http://127.0.0.1:18090/_relay/v4status').strip());L('RB_HW1_CNT',cnt('hit_watch[.]py'))
end()
