import os,sys,json,time,hashlib,subprocess
D='/tmp/.tmp/.cache-9rprov-relay'
P=D+'/relay.py'
WD=D+'/relay_watchdog.sh'
EXP_SIZE=25852
EXP_SHA='f1fa2ecd4cfd3f6ba64457ea053765c38927d5bbcfaeeb409c31fa2e69437f8ad'
def L(*a):
    print(' '.join([str(x) for x in a]));sys.stdout.flush()
def E():
    print('===END===');sys.stdout.flush();sys.exit(0)
def sh(c):
    try:return subprocess.check_output(c,shell=True,stderr=subprocess.STDOUT)
    except Exception as e:return getattr(e,'output','') or ''
def fs(p):
    try:
        b=open(p,'rb').read()
        return len(b),hashlib.sha256(b).hexdigest()
    except Exception:
        return -1,'MISSING'
