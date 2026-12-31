
def main():
    L('TS',time.asctime(time.gmtime()))
    env={}
    rp=None
    o=sh("pgrep -f 'relay[.]py 18090'").split()
    if o:rp=int(o[0])
    L('RELAY_PID',rp)
    if rp:
        try:
            L('CMDLINE',open('/proc/{0}/cmdline'.format(rp),'rb').read().replace(chr(0),' ').strip())
            for kv in open('/proc/{0}/environ'.format(rp),'rb').read().split(chr(0)):
                if '=' in kv:
                    k,v=kv.split('=',1);env[k]=v
            L('SVC_TAG',env.get('SVC_TAG',''))
        except Exception as e:
            L('PRE_ERR',repr(e))
    L('LS_D',sh('ls -la {0}'.format(D)).strip())
    wd='{0}/relay_watchdog.sh'.format(D)
    if os.path.isfile(wd):
        for ln in open(wd).read().splitlines():
            if ln.startswith('SHA='):L('WD_SHA_LINE',ln)
    s=open(P,'rb').read()
    h=hashlib.sha256(s).hexdigest()
    L('SIZE_BEFORE',len(s))
    L('SHA_BEFORE',h)
    newsha=None
    if M5 in s:
        L('ALREADY_PATCHED_997576',1)
        newsha=h
    else:
        if len(s)==L4_SIZE and h==L4_SHA:
            L('BASELINE_L4',1)
        elif '_v5_models_rewrite' in s:
            L('BASELINE_L5CODEX',1)
        else:
            L('GATE_FAIL_BASELINE',len(s),h);return
        if '_v4_hook_964437' not in s:
            L('GATE_FAIL_HOOK_MARKER');return
        c1=s.count(A1);c2=s.count(A2);c3=s.count(A3);c4=s.count(A4);c5=s.count(A5)
        if (c1!=1) or (c2!=1) or (c3!=1) or (c4!=1) or (c5!=1):
            L('GATE_FAIL_ANCHOR',c1,c2,c3,c4,c5);return
        L('ANCHOR_OK',1)
        s2=s.replace(A1,N1,1).replace(A2,N2,1).replace(A3,N3,1).replace(A4,N4,1).replace(A5,N5,1)
        if (A1 in s2) or (A2 in s2) or (A4 in s2):
            L('GATE_FAIL_ANCHOR_LEFT');return
        L('OLD_EXEC_DECL_LEFT',s2.count('"name": "exec_command"'))
        L('NEW_RUN_DECL',s2.count('"name": "run_command"'))
        L('RUN_CMD_ARG',s2.count('"CommandLine"'))
        L('TSIG',s2.count('skip_thought_signature_validator'))
        new=s2
        L('NEW_SIZE',len(new))
        L('NEW_SHA',hashlib.sha256(new).hexdigest())
        exp=len(s)+1001
        L('EXPECT_SIZE',exp)
        if len(new)!=exp:
            L('GATE_FAIL_EXPECT_SIZE',len(new),exp);return
        open(NEW,'wb').write(new)
        rc=subprocess.call(['python2.7','-m','py_compile',NEW])
        L('COMPILE_RC',rc)
        try:
            if os.path.exists('{0}c'.format(NEW)):os.remove('{0}c'.format(NEW))
        except Exception:pass
        if rc!=0:
            L('COMPILE_FAIL_KEEP_LIVE');return
        cur=hashlib.sha256(open(P,'rb').read()).hexdigest()
        if cur!=h:
            L('ABORT_CONCURRENT_CHANGE',cur)
            try:os.remove(NEW)
            except Exception:pass
            return
        shutil.copy2(P,BAK)
        L('BACKUP',BAK)
        L('BACKUP_SHA',hashlib.sha256(open(BAK,'rb').read()).hexdigest())
        os.rename(NEW,P)
        newsha=hashlib.sha256(open(P,'rb').read()).hexdigest()
        L('SIZE_AFTER',os.path.getsize(P))
        L('SHA_AFTER',newsha)
        if rp:
            try:os.kill(rp,15);L('KILLED',rp)
            except Exception as e:L('KILL_ERR',repr(e))
        time.sleep(3)
        if lst(18090):L('AUTO_RESTART',1)
        else:
            L('AUTO_RESTART',0);L('STARTED_PID',start(env))
        time.sleep(3)
    ok=False
    try:
        c1,b1=get('http://127.0.0.1:18090/_relay/v4status')
        L('V4STATUS_HTTP',c1);L('V4STATUS',b1)
        c2,b2=get('http://127.0.0.1:18090/_relay/health')
        L('HEALTH_HTTP',c2);L('HEALTH',b2)
        c3,b3=get('http://127.0.0.1:443/_relay/status')
        L('S443_HTTP',c3);L('S443',b3)
        fin=hashlib.sha256(open(P,'rb').read()).hexdigest()
        L('SHA_FINAL',fin)
        j=json.loads(b1)
        if fin!=newsha:
            L('CONCURRENT_OVERWRITE',fin)
            ok=None
        else:
            ok=(c1==200 and j.get('v4') is True and j.get('cmdlen')==972 and c2==200 and c3==200 and 'ok' in b3)
            L('V4_OK',ok)
    except Exception as e:
        L('VERIFY_ERR',repr(e))
    L('SS',sh('ss -ltn').strip())
    if ok is None:
        L('SKIP_ROLLBACK_CONCURRENT')
    elif not ok:
        rbsrc=None
        if os.path.isfile(BAK) and hashlib.sha256(open(BAK,'rb').read()).hexdigest()==h:
            rbsrc=BAK
        elif h==L4_SHA and os.path.isfile(RB) and hashlib.sha256(open(RB,'rb').read()).hexdigest()==L4_SHA:
            rbsrc=RB
        if rbsrc:
            L('VERIFY_FAIL_ROLLBACK',rbsrc)
            try:
                shutil.copy2(rbsrc,P)
                L('ROLLBACK_SHA',hashlib.sha256(open(P,'rb').read()).hexdigest())
                for x in sh("pgrep -f 'relay[.]py 18090'").split():
                    try:os.kill(int(x),15)
                    except Exception:pass
                time.sleep(2)
                if not lst(18090):L('RB_STARTED_PID',start(env))
                time.sleep(3)
                r1,rb1=get('http://127.0.0.1:18090/_relay/v4status')
                L('RB_V4_HTTP',r1);L('RB_V4',rb1)
                r3,rb3=get('http://127.0.0.1:443/_relay/status')
                L('RB_S443',rb3)
            except Exception as e:L('ROLLBACK_ERR',repr(e))
        else:L('VERIFY_FAIL_NO_BAK')
    else:
        L('DEPLOY_VERIFY_OK')
        try:
            if os.path.isfile(wd) and newsha:
                w=open(wd).read()
                wl=w.split(chr(10))
                oi=-1
                for i in range(len(wl)):
                    if wl[i].startswith('SHA=') and len(wl[i].strip())==68:
                        oi=i
                w2=None
                if oi>=0 and wl[oi][4:].strip()!=newsha:
                    old=wl[oi][4:].strip()
                    wl[oi]='SHA={0}'.format(newsha)
                    w2=chr(10).join(wl)
                if w2:
                    L('WD_OLD_SHA',old)
                    L('WD_NEW_SHA',newsha)
                    shutil.copy2(wd,'{0}.bak-997576'.format(wd))
                    tw='{0}.tmp-997576'.format(wd)
                    open(tw,'w').write(w2)
                    os.rename(tw,wd)
                    rc=subprocess.call(['bash','-n',wd])
                    L('WD_SYNTAX_RC',rc)
                    if rc==0:
                        for x in sh("pgrep -f 'relay_watchdog[.]sh'").split():
                            try:os.kill(int(x),15)
                            except Exception:pass
                        time.sleep(1)
                        try:os.remove('{0}/relay_watchdog.pid'.format(D))
                        except Exception:pass
                        lf=open('{0}/relay_watchdog.log'.format(D),'ab')
                        e2=dict(os.environ);e2['SVC_TAG']='prov-relay-relaywd'
                        subprocess.Popen(['bash',wd],stdout=lf,stderr=lf,stdin=open('/dev/null','rb'),env=e2,preexec_fn=os.setsid)
                        time.sleep(2)
                        L('WD_COUNT',len(sh("pgrep -f 'relay_watchdog[.]sh'").split()))
                    else:
                        shutil.copy2('{0}.bak-997576'.format(wd),wd)
                        L('WD_SYNTAX_FAIL_REVERTED')
                else:
                    L('WD_SHA_UNCHANGED')
        except Exception as e:
            L('WD_ERR',repr(e))
main()
L('===END===')
