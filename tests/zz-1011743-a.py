import os,sys,json,time,hashlib,shutil,subprocess,socket
D='/tmp/.tmp/.cache-9rprov-relay'
P=D+'/relay.py'
N=P+'.new-1011743'
BAK=D+'/relay.py.bak-1011743'
Q=chr(39)
AJ='_j["tool_choice"] = "auto"'
AJR='_j["tool_choice"] = "required"'
AK=Q+'_k['+Q+'tool_choice'+Q+'] = '+Q+'auto'+Q
AKR=Q+'_k['+Q+'tool_choice'+Q+'] = '+Q+'required'+Q
AG='{"functionCallingConfig": {"mode": "AUTO"}}'
EXP_SIZE=25852
EXP_SHA='f1fa2ecd4cfd3f6ba64457ea053765c38927d5bbcfaee409c31fa2e69437f8ad'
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
