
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
    if M4 in s:
        L('ALREADY_PATCHED_986716',1)
        newsha=hashlib.sha256(s).hexdigest()
    else:
        if len(s)!=L3_SIZE or hashlib.sha256(s).hexdigest()!=L3_SHA:
            L('GATE_FAIL_L3_SHA',len(s),hashlib.sha256(s).hexdigest());return
        L('GATE_OK_L3',1)
        if '# _v4_hook_964437' not in s:
            L('GATE_FAIL_HOOK_MARKER');return
        L('HOOK_PRESENT',1)
        L('GCOUNT',s.count('_v4_rewrite_google('))
        a1='{"functionCallingConfig": {"mode": "ANY"}}'
        a2="_fc['mode'] = 'ANY'"
        a3='_j["tool_choice"] = "required"'
        a4="_k['tool_choice'] = 'required'"
        a5='# TOOLCONFIG_ANY_969087'
        c1=s.count(a1);c2=s.count(a2);c3=s.count(a3);c4=s.count(a4);c5=s.count(a5)
        if (c1!=1) or (c2!=1) or (c3!=1) or (c4!=2) or (c5!=1):
            L('GATE_FAIL_ANCHOR',c1,c2,c3,c4,c5);return
        L('ANCHOR_OK',1)
        s2=s
        s2=s2.replace(a1,'{"functionCallingConfig": {"mode": "AUTO"}}',1)
        s2=re.sub(r"(?m)^[ \t]*_fc\['mode'\] = 'ANY'[ \t]*\n", '', s2, count=1)
        if a2 in s2:
            L('GATE_FAIL_A2_LEFT');return
        s2=s2.replace(a3,'_j["tool_choice"] = "auto"',1)
        s2=s2.replace(a4,"_k['tool_choice'] = 'auto'")
        s2=s2.replace(a5,'# TOOLCONFIG_AUTO_986716',1)
        L('ANY_LEFT',s2.count('ANY'))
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
        rbsrc=None
        if os.path.isfile(RB) and hashlib.sha256(open(RB,'rb').read()).hexdigest()==L3_SHA:
            rbsrc=RB
        elif os.path.isfile(BAK):
            rbsrc=BAK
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
                m=re.search('(?m)^SHA=([0-9a-f]{64})\\s*$',w)
                w2=None
                if m and m.group(1)!=newsha:
                    w2=w[:m.start()]+'SHA='+newsha+w[m.end():]
                if w2:
                    L('WD_OLD_SHA',m.group(1))
                    L('WD_NEW_SHA',newsha)
                    shutil.copy2(wd,wd+'.bak-986716')
                    tw=wd+'.tmp-986716'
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
                        shutil.copy2(wd+'.bak-986716',wd)
                        L('WD_SYNTAX_FAIL_REVERTED')
                else:
                    L('WD_SHA_UNCHANGED')
        except Exception as e:
            L('WD_ERR',repr(e))
main()
L('===END===')
