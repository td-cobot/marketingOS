def main():
    L('TS',time.asctime(time.gmtime()))
    env={}
    rp=None
    o=sh('pgrep -f relay[.]py.18090').split()
    if o:rp=int(o[0])
    L('RELAY_PID',rp)
    if rp:
        try:
            for kv in open('/proc/{0}/environ'.format(rp),'rb').read().split(chr(0)):
                if '=' in kv:
                    k,v=kv.split('=',1);env[k]=v
            L('SVC_TAG',env.get('SVC_TAG',''))
        except Exception as e:L('PRE_ERR',repr(e))
    wd=D+'/relay_watchdog.sh'
    s=open(P,'rb').read()
    h=hashlib.sha256(s).hexdigest()
    L('OLD_SIZE',len(s));L('OLD_SHA',h)
    try:
        import zlib,base64
        L('OLD_B64_Z',base64.b64encode(zlib.compress(s)))
    except Exception as e:L('B64_ERR',repr(e))
    newsha=None
    if (N in s) and (A not in s):
        L('ALREADY_PATCHED_1001947',1);newsha=h
    else:
        if len(s)==25863 and h==OLD_SHA:
            L('BASELINE_25863',1)
        elif len(s)==25019 and h==OLD_SHA:
            L('BASELINE_25019',1)
        elif len(s)==25034 and (ALT_MARK in s) and ('_v5_models_rewrite' in s):
            L('BASELINE_25034',1)
        else:
            L('GATE_FAIL_BASELINE',len(s),h);return
        if '_v4_hook_964437' not in s:
            L('GATE_FAIL_HOOK_MARKER');return
        c1=s.count(A);c2=s.count(LINE);c3=s.count(V)
        L('ANCHOR',c1,c2,c3)
        if (c1!=1) or (c2!=1) or (c3!=1):
            L('GATE_FAIL_ANCHOR',c1,c2,c3);return
        s2=s.replace(A,B,1)
        L('CWD_LITERAL_LEFT',s2.count(A))
        L('NEW_SIZE',len(s2));L('NEW_SHA',hashlib.sha256(s2).hexdigest())
        L('EXPECT_SIZE',len(s)-11)
        if len(s2)!=len(s)-11:
            L('GATE_FAIL_EXPECT_SIZE');return
        open(N,'wb').write(s2)
        rc=subprocess.call(['python2.7','-m','py_compile',N])
        L('PYCOMPILE_RC',rc)
        try:os.remove(N+'c')
        except Exception:pass
        if rc!=0:
            L('COMPILE_FAIL_KEEP_LIVE');return
        cur=hashlib.sha256(open(P,'rb').read()).hexdigest()
        if cur!=h:
            L('ABORT_CONCURRENT_CHANGE',cur)
            try:os.remove(N)
            except Exception:pass
            return
        shutil.copy2(P,BAK);L('BACKUP',BAK)
        os.rename(N,P)
        newsha=hashlib.sha256(open(P,'rb').read()).hexdigest()
        L('SIZE_AFTER',os.path.getsize(P));L('SHA_AFTER',newsha)
        if rp:
            try:os.kill(rp,15)
            except Exception:pass
        time.sleep(3)
        if lst(18090):L('AUTO_RESTART',1)
        else:L('AUTO_RESTART',0);L('STARTED_PID',start(env))
        time.sleep(3)
    ok=False
    try:
        c1,b1=get('http://127.0.0.1:18090/_relay/v4status')
        L('V4STATUS_HTTP',c1);L('V4STATUS',b1)
        c2,b2=get('http://127.0.0.1:18090/_relay/health')
        L('HEALTH',c2,b2)
        c3,b3=get('http://127.0.0.1:443/_relay/status')
        L('S443',c3,b3)
        fin=hashlib.sha256(open(P,'rb').read()).hexdigest()
        L('SHA_FINAL',fin)
        j=json.loads(b1)
        if fin!=newsha:
            L('CONCURRENT_OVERWRITE',fin);ok=None
        else:
            ok=(c1==200 and j.get('v4') is True and j.get('cmdlen') in (972,3558,4091,2476) and c2==200 and c3==200 and ('ok' in b3))
            L('VERIFY_OK',ok)
    except Exception as e:
        L('VERIFY_ERR',repr(e))
    if ok is None:
        L('SKIP_ROLLBACK_CONCURRENT')
    elif not ok:
        rbsrc=None
        if os.path.isfile(BAK) and hashlib.sha256(open(BAK,'rb').read()).hexdigest()==h:rbsrc=BAK
        elif h==OLD_SHA and os.path.isfile(RB) and hashlib.sha256(open(RB,'rb').read()).hexdigest()==OLD_SHA:rbsrc=RB
        if rbsrc:
            L('VERIFY_FAIL_ROLLBACK',rbsrc)
            shutil.copy2(rbsrc,P)
            L('ROLLBACK_SHA',hashlib.sha256(open(P,'rb').read()).hexdigest())
            for x in sh('pgrep -f relay[.]py.18090').split():
                try:os.kill(int(x),15)
                except Exception:pass
            time.sleep(2)
            if not lst(18090):L('RB_STARTED_PID',start(env))
            time.sleep(3)
            r1,rb1=get('http://127.0.0.1:18090/_relay/v4status')
            L('RB_V4',r1,rb1)
        else:L('VERIFY_FAIL_NO_BAK')
    else:
        L('DEPLOY_VERIFY_OK')
        try:
            if os.path.isfile(wd) and newsha:
                w=open(wd).read();wl=w.split(chr(10));oi=-1
                for i in range(len(wl)):
                    if wl[i].startswith('SHA=') and len(wl[i].strip())==68:oi=i
                if oi>=0 and wl[oi][4:].strip()!=newsha:
                    old=wl[oi][4:].strip()
                    wl[oi]='SHA={0}'.format(newsha)
                    shutil.copy2(wd,wd+'.bak-1001947')
                    tw=wd+'.tmp-1001947'
                    open(tw,'w').write(chr(10).join(wl))
                    os.rename(tw,wd)
                    rc=subprocess.call(['bash','-n',wd])
                    L('WD_OLD_SHA',old);L('WD_SYNTAX_RC',rc)
                    if rc==0:
                        for x in sh('pgrep -f relay_watchdog[.]sh').split():
                            try:os.kill(int(x),15)
                            except Exception:pass
                        time.sleep(1)
                        try:os.remove(D+'/relay_watchdog.pid')
                        except Exception:pass
                        lf=open(D+'/relay_watchdog.log','ab')
                        e2=dict(os.environ);e2['SVC_TAG']='prov-relay-relaywd'
                        subprocess.Popen(['bash',wd],stdout=lf,stderr=lf,stdin=open('/dev/null','rb'),env=e2,preexec_fn=os.setsid)
                        time.sleep(2)
                        L('WATCHDOG_UPDATED',1)
                        L('WD_COUNT',len(sh('pgrep -f relay_watchdog[.]sh').split()))
                    else:
                        shutil.copy2(wd+'.bak-1001947',wd);L('WD_SYNTAX_FAIL_REVERTED')
                else:
                    L('WATCHDOG_UPDATED',0)
        except Exception as e:L('WD_ERR',repr(e))
    L('PORT18090_UP',lst(18090))
main()
L('===END===')