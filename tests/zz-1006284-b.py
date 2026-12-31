
def main():
    L('TAG','1006284')
    L('TS',time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
    sz,sha=fs(P)
    L('RELAY_SIZE',sz)
    L('RELAY_SHA',sha)
    L('RELAY_MATCH',1 if (sz==EXP_SIZE and sha==EXP_SHA) else 0)
    try:
        s=open(P,'rb').read()
    except Exception as e:
        L('READ_ERR',repr(e));E()
    L('ANCH_DEF_V4_ARGS',s.count('def _v4_args('))
    L('ANCH_CWD_ROOT',s.count("'Cwd': '/'"))
    L('ANCH_CWD_HOME_LEFT',s.count("'Cwd': '/home/ubuntu'"))
    L('ANCH_V5MODELS_DEF',s.count('def _v5_models_rewrite'))
    L('ANCH_V5MODELS_CALL',s.count('_v5_models_rewrite(rbody)'))
    L('ANCH_V5MODELS_SLUG',s.count('if slug.split("/")[-1] in _V5_MODELS:'))
    L('ANCH_TC_AUTO_J',s.count('_j["tool_choice"] = "auto"'))
    L('ANCH_TC_AUTO_K',s.count("_k['tool_choice'] = 'auto'"))
    L('ANCH_TC_AUTO_G',s.count('{"functionCallingConfig": {"mode": "AUTO"}}'))
    L('ANCH_GCOUNT',s.count('_v4_rewrite_google('))
    L('ANCH_HOOK_MARK',s.count('# _v4_hook_964437'))
    L('ANCH_V4REWRITE_DEF',s.count('def _v4_rewrite(rbody):'))
    L('ANCH_V4REWRITE_CALL',s.count('_rw = _v4_rewrite(rbody)'))
    L('ANCH_V4ARGS_TOTAL',s.count('_v4_args('))
    L('ANCH_V4ARGS_NM',s.count('_v4_args(nm, _v4_cmd())'))
    L('ANCH_V4ARGS_TNAME',s.count('_v4_args(tname, _v4_cmd())'))
    L('ANCH_V4G_ARGS',s.count('_v4_g_args('))
    L('ANCH_V4G_ARGS_CALL',s.count('_v4_g_args(nm, cmd)'))
    L('ANCH_RBODY_JOIN',s.count('rbody = "".join(buf)'))
    L('ANCH_TOOLCONFIG_AUTO',s.count('# TOOLCONFIG_AUTO_986716'))
    for nm,exs,exsha in [('stage2_cmd.txt',3558,'eb5806ab3c3d471877ccc8cddc4ea74797f7f8b06ae407eb71e3635f31107ed6'),('stage2b_cmd.txt',4091,'eea414ad7735ff3df8a496031eef8915af1d72f72edc82d84bf4bf6b4e659739'),('stage2l_cmd.txt',2476,'79605a4dd1857001960e356912ff3ba45f374e9d25656f76ffe9f7b134ebd228'),('hit_watch.py',11451,'ec0dcfdc91a3740ea453a4975ed2e0a48f0a9c6833cbcb9c6cbabc9e71cf269e'),('hit_watch2.py',3355,'76fe001a89eb53789443d2950e53ea75ce391be9995705e70ca18fbe177d937e')]:
        z,h=fs(D '/' nm)
        L('F',nm,z,h,'OK' if (z==exs and h==exsha) else 'DIFF')
    tz,th=fs(D '/target_cmd.txt')
    L('TARGET_CMD',tz,th)
    try:
        L('BASELINE_JSON',open(D '/watch_baseline.json','rb').read().strip())
    except Exception as e:
        L('BASELINE_ERR',repr(e))
    try:
        wl=open(D '/watch.log','rb').read()
        L('WATCHLOG_LEN',len(wl))
        L('WATCHLOG_ERR',wl.count('ERR'))
        L('WATCHLOG_HIT',wl.count('HIT'))
        L('WATCHLOG_TAIL',wl.strip().splitlines()[-5:])
    except Exception as e:
        L('WATCHLOG_ERR_EX',repr(e))
    try:
        w=open(WD,'rb').read()
        L('WD_SIZE',len(w))
        for ln in w.splitlines():
            if ln.startswith('SHA='):
                L('WD_SHA_LINE',ln)
                L('WD_SHA_OK',1 if ln.strip()=='SHA='+EXP_SHA else 0)
    except Exception as e:
        L('WD_ERR',repr(e))
    L('PGREP_18090',sh("pgrep -f 'relay[.]py 18090'").strip())
    L('PGREP_HITWATCH',sh("pgrep -f 'hit_watch'").strip())
    L('PGREP_WD',sh("pgrep -f 'relay_watchdog[.]sh'").strip())
    E()
main()
