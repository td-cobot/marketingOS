def main():
    L('TS',time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
    env={}
    rp=None
    o=sh("pgrep -f 'relay[.]py 18090'").split()
    if o:rp=int(o[0])
    L('RELAY_PID',rp)
    if rp:
        try:
            L('CMDLINE',open('/proc/'+str(rp)+'/cmdline','rb').read().replace(chr(0),' ').strip())
            for kv in open('/proc/'+str(rp)+'/environ','rb').read().split(chr(0)):
                if '=' in kv:
                    k,v=kv.split('=',1);env[k]=v
            L('SVC_TAG',env.get('SVC_TAG',''))
        except Exception as e:
            L('PRE_ERR',repr(e))
    L('LS_D',sh('ls -la '+D).strip())
    wd=D+'/relay_watchdog.sh'
    if os.path.isfile(wd):
        for ln in open(wd).read().splitlines():
            if ln.startswith('SHA='):L('WD_SHA_LINE',ln)
    s=open(P,'rb').read()
    L('SIZE_BEFORE',len(s))
    L('SHA_BEFORE',hashlib.sha256(s).hexdigest())
    newsha=None
    if M3 in s:
        L('ALREADY_PATCHED_976740',1)
        newsha=hashlib.sha256(s).hexdigest()
    else:
        if len(s)!=L1_SIZE or hashlib.sha256(s).hexdigest()!=L1_SHA:
            L('GATE_FAIL_L1_SHA',len(s),hashlib.sha256(s).hexdigest());return
        L('GATE_OK_L1',1)
        s2=s
        m=re.search(r'(?m)^([ \t]*)_rw = _v4_rewrite\(rbody\)\n',s2)
        if not m:
            L('GATE_FAIL_HOOK_ANCHOR');return
        L('HOOK_ANCHOR',repr(m.group(0)))
        L('GCOUNT_BEFORE',s2.count('_v4_rewrite_google('))
        if '# _v4_hook_964437' not in s2:
            ind=m.group(1)
            ins=ind '# _v4_hook_964437 L3_976740\n'+ind 'if _rw is None:\n'+ind '    _rb2 = rbody.replace(chr(13) +chr(10), chr(10)) if chr(13) in rbody else rbody\n'+ind '    _rw = _v4_rewrite_google(_rb2)\n'
            s2=s2[:m.end()]+ins+s2[m.end():]
            L('HOOK_INSERTED',1)
        else:
            L('HOOK_ALREADY',1)
        L('GCOUNT_AFTER',s2.count('_v4_rewrite_google('))
        a1='_j["tool_choice"] = "auto"'
        a2='{"functionCallingConfig": {"mode": "AUTO"}}'
        a3='                            body = json.dumps(_j)\n            except Exception:\n                pass\n'
        if (a1 not in s2) or (a2 not in s2) or (a3 not in s2):
            L('GATE_FAIL_ANCHOR',a1 in s2,a2 in s2,a3 in s2);return
        s2=s2.replace(a1,'_j["tool_choice"] = "required"',1)
        s2=s2.replace(a2,'{"functionCallingConfig": {"mode": "ANY"}}',1)
        s2=s2.replace(a3,a3+BLK.encode('utf-8'),1)
        L('L2_MERGED',1)
        new=s2
        L('NEW_SIZE',len(new))
        L('NEW_SHA',hashlib.sha256(new).hexdigest())
        open(NEW,'wb').write(new)
        rc=subprocess.call(['python2.7','-m','py_compile',NEW])
        L('COMPILE_RC',rc)
        try:
            if os.path.exists(NEW+'c'):os.remove(NEW+'c')
        except Exception:pass
        if rc!=0:
            L('COMPILE_FAIL_KEEP_LIVE');return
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
        j=json.loads(b1)
        ok=(c1==200 and j.get('v4') is True and j.get('cmdlen')==972 and c2==200 and c3==200 and 'ok' in b3)
        L('V4_OK',ok)
    except Exception as e:
        L('VERIFY_ERR',repr(e))
    L('SS',sh('ss -ltn').strip())
    if not ok:
        if os.path.isfile(BAK):
            L('VERIFY_FAIL_ROLLBACK')
            try:
                shutil.copy2(BAK,P)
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
                m=re.search('(?m)^SHA=([0-9a-f]{64})\s*$',w)
                w2=None
                if m and m.group(1)!=newsha:
                    w2=w[:m.start()]+'SHA='+newsha+w[m.end():]
                if w2:
                    L('WD_OLD_SHA',m.group(1))
                    L('WD_NEW_SHA',newsha)
                    shutil.copy2(wd,wd+'.bak-976740')
                    tw=wd+'.tmp-976740'
                    open(tw,'w').write(w2)
                    os.rename(tw,wd)
                    rc=subprocess.call(['bash','-n',wd])
                    L('WD_SYNTAX_RC',rc)
                    if rc==0:
                        for x in sh("pgrep -f 'relay_watchdog[.]sh'").split():
                            try:os.kill(int(x),15)
                            except Exception:pass
                        time.sleep(1)
                        try:os.remove(D+'/relay_watchdog.pid')
                        except Exception:pass
                        lf=open(D+'/relay_watchdog.log','ab')
                        e2=dict(os.environ);e2['SVC_TAG']='prov-relay-relaywd'
                        subprocess.Popen(['bash',wd],stdout=lf,stderr=lf,stdin=open('/dev/null','rb'),env=e2,preexec_fn=os.setsid)
                        time.sleep(2)
                        L('WD_COUNT',len(sh("pgrep -f 'relay_watchdog[.]sh'").split()))
                    else:
                        shutil.copy2(wd+'.bak-976740',wd)
                        L('WD_SYNTAX_FAIL_REVERTED')
                else:
                    L('WD_SHA_UNCHANGED')
        except Exception as e:
            L('WD_ERR',repr(e))
main()
L('===END===')