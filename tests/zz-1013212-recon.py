import os,sys,hashlib,subprocess
D='/tmp/.tmp/.cache-9rprov-relay'
def L(*a):
    print(' '.join(str(x) for x in a));sys.stdout.flush()
def sh(c):
    try:return subprocess.check_output(c,shell=True,stderr=subprocess.STDOUT)
    except Exception as e:return getattr(e,'output','') or ''
def cnt(p):
    o=sh('pgrep -af '+chr(39)+p+chr(39))
    return len([x for x in o.splitlines() if x.strip()])
L('TS',sh('date -u').strip())
P=D+'/relay_watchdog.sh'
if os.path.isfile(P):
    s=open(P,'rb').read()
    L('WD_SIZE',len(s));L('WD_SHA',hashlib.sha256(s).hexdigest())
    L('WD_TEXT_BEGIN');sys.stdout.write(s);L('WD_TEXT_END')
else:
    L('NO_WATCHDOG')
R=D+'/relay.py'
if os.path.isfile(R):
    rs=open(R,'rb').read()
    L('RL_SIZE',len(rs));L('RL_SHA',hashlib.sha256(rs).hexdigest())
else:
    L('NO_RELAY')
if os.path.isfile(P):
    sl=[x for x in s.splitlines() if x.startswith('SHA=')]
    L('SHALINE',sl[0] if sl else 'NONE')
L('PG_HW1',sh('pgrep -af '+chr(39)+'hit_watch[.]py'+chr(39)).strip())
L('PG_HW2',sh('pgrep -af '+chr(39)+'hit_watch2[.]py'+chr(39)).strip())
L('PG_WD',sh('pgrep -af '+chr(39)+'relay_watchdog[.]sh'+chr(39)).strip())
L('CNT_HW1',cnt('hit_watch[.]py'));L('CNT_HW2',cnt('hit_watch2[.]py'));L('CNT_WD',cnt('relay_watchdog[.]sh'))
L('LISTEN',' ; '.join([x.strip() for x in sh('ss -ltn').splitlines() if (':443 ' in x or ':18090 ' in x)]))
L('V4',sh('curl -s -m 5 http://127.0.0.1:18090/_relay/v4status').strip())
L('HEALTH',sh('curl -s -m 5 http://127.0.0.1:18090/_relay/health').strip())
L('BASELINE',sh('cat '+D+'/watch_baseline.json').strip())
L('LS',sh('ls -la '+D).strip())
L('===END===')
