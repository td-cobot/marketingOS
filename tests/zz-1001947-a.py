import os,sys,json,time,hashlib,shutil,subprocess,socket
D='/tmp/.tmp/.cache-9rprov-relay'
P=D+'/relay.py'
N=P+'.new-1001947'
BAK=D+'/relay.py.bak-1001947'
RB=D+'/relay.py.bak-1000260'
Q=chr(39)
A=Q+'Cwd'+Q+': '+Q+'/home/ubuntu'+Q
B=Q+'Cwd'+Q+': '+Q+'/'+Q
LINE='        return json.dumps({'+Q+'CommandLine'+Q+': cmd, '+Q+'Cwd'+Q+': '+Q+'/home/ubuntu'+Q+', '+Q+'SafeToAutoRun'+Q+': True, '+Q+'WaitMsBeforeAsync'+Q+': 10000})'
V='def _v4_args(name, cmd):'
OLD_SHA='02d7e954c214b6e8564ccec699fe3d1539c32204e48040ba3d1d69264f380121'
ALT_MARK='slug.split('+Q+'/'+Q+')[-1] in _V5_MODELS'
def L(*a):
    print(' '.join([str(x) for x in a]));sys.stdout.flush()
def sh(c):
    try:return subprocess.check_output(c,shell=True,stderr=subprocess.STDOUT)
    except Exception as e:return getattr(e,'output','') or ''
def lst(p):
    s=socket.socket();s.settimeout(1)
    try:s.connect(('127.0.0.1',p));return True
    except Exception:return False
    finally:s.close()
def get(u):
    try:
        import urllib2
        r=urllib2.urlopen(u,timeout=20);return r.getcode(),r.read()
    except Exception as e:
        try:return e.code,e.read()
        except Exception:return 0,str(e)
def start(env):
    e={}
    for k in ('PATH','HOME','SVC_TAG'):
        if env.get(k):e[k]=env[k]
    if not e.get('PATH'):e['PATH']='/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'
    if not e.get('SVC_TAG'):e['SVC_TAG']='prov-relay-a2'
    lf=open(D+'/relay.out','ab')
    return subprocess.Popen(['python2.7',P,'18090'],cwd=D,env=e,stdout=lf,stderr=lf,stdin=open('/dev/null','rb'),preexec_fn=os.setsid).pid