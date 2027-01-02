export const R2=`echo ===OUT_HEAD===
head~-c~3000~/tmp/.relay863145.out
echo
echo ===OUT_FULL===
python2.7~-~<<'PY'
s=open('/tmp/.relay863145.out','rb').read()
print('OUT_LEN',len(s))
if~len(s)<=200000:
    print('OUT_FULL_BEGIN')
    print(s)
    print('OUT_FULL_END')
PY
echo ===POST_FULL===
python2.7~-~<<'PY'
import~urllib2,json
j=json.loads(urllib2.urlopen('http://127.0.0.1:443/_relay/status?full=1',timeout=10).read())
print('POST_FULL_OK',j.get('ok'),'TS',j.get('ts'))
print('POST_FULL_STATE',json.dumps(j.get('state'),sort_keys=True))
c=j.get('captures')~or~[]
print('POST_FULL_CAPS_N',len(c))
PY
echo ===RESET===
python2.7~-~<<'PY'
import~json,os
p='/tmp/.tmp/.codex-relay-a1/state.json'
d=json.load(open(p))
cn=d.get('chat_next',0)
if~cn>=1:
    os.system('cp~-a~{0}~{0}.bak.863145'.format(p))
    d['chat_next']=0
    d['chat_injected']=[]
    tmp='{0}.tmp.863145'.format(p)
    f=open(tmp,'w')
    f.write(json.dumps(d))
    f.close()
    os.rename(tmp,p)
    print('RESET_DONE')
else:
    print('RESET_SKIP_NO_CHAT_NEXT',cn)
d2=json.load(open(p))
print('RESET_STATE',json.dumps({k:d2.get(k)~for~k~in~('next','injected','captured','chat_next','chat_injected')},sort_keys=True))
PY
echo ===POST_RESET_FULL===
python2.7~-~<<'PY'
import~urllib2,json
j=json.loads(urllib2.urlopen('http://127.0.0.1:443/_relay/status?full=1',timeout=10).read())
print('RESET_FULL_OK',j.get('ok'),'TS',j.get('ts'))
print('RESET_FULL_STATE',json.dumps(j.get('state'),sort_keys=True))
PY
echo ===END===
`;