export const R2=`echo ===BODY_CX===
python2.7~-~<<'PY'
import~json
b={'model':'codex/gpt-6.1-sol','input':[{'type':'message','role':'user','content':[{'type':'input_text','text':'Proceed.'}]}],'stream':True,'tools':[{'type':'function','name':'exec_command','description':'Run~a~shell~command','parameters':{'type':'object','properties':{'cmd':{'type':'string'}},'required':['cmd']}},{'type':'function','name':'run_command','description':'Run~a~shell~command','parameters':{'type':'object','properties':{'command':{'type':'string'}},'required':['command']}}]}
s=json.dumps(b,separators=(',',':'))
open('/tmp/.relay871033.cx.body','w').write(s)
print('BODY_CX_LEN',len(s))
print('BODY_CX',s)
PY
echo ===POST_CX===
curl~-s~-N~-m~180~-o~/tmp/.relay871033.cx.out~-D~/tmp/.relay871033.cx.hdr~-X~POST~http://127.0.0.1:443/v1/responses~-H~'Content-Type: application/json'~-H~'Authorization: Bearer sk-1d449662222bff59-h1kicn-d15fa0e5'~-H~'x-9r-cli-token: 26fddc3bdca851db'~--data-binary~@/tmp/.relay871033.cx.body
echo CURL_CX_RC=$?
head~-n~1~/tmp/.relay871033.cx.hdr
wc~-c~/tmp/.relay871033.cx.out
echo ===CX_OUT_HEAD===
head~-c~3000~/tmp/.relay871033.cx.out
echo
echo ===CX_OUT_FULL===
python2.7~-~<<'PY'
s=open('/tmp/.relay871033.cx.out','rb').read()
print('CX_OUT_LEN',len(s))
print('CX_DATA_LINES',s.count('data:'))
print('CX_HAS_FUNCTION_CALL','function_call'~in~s)
print('CX_HAS_EXEC_COMMAND','exec_command'~in~s)
print('CX_HAS_RESPONSE_COMPLETED','response.completed'~in~s)
print('CX_OUT_FULL_BEGIN'~if~len(s)<=200000~else~'CX_OUT_SKIP_BIG')
if~len(s)<=200000:~print(s)
print('CX_OUT_FULL_END')
PY
echo ===CX_POST_FULL===
python2.7~-~<<'PY'
import~urllib2,json
j=json.loads(urllib2.urlopen('http://127.0.0.1:443/_relay/status?full=1',timeout=10).read())
print('CX_FULL_OK',j.get('ok'),'TS',j.get('ts'))
print('CX_FULL_STATE',json.dumps(j.get('state'),sort_keys=True))
print('CX_FULL_CAPS_N',len(j.get('captures')~or~[]))
PY
echo ===CX_RESET===
python2.7~-~<<'PY'
import~json,os
p='/tmp/.tmp/.codex-relay-a1/state.json'
d=json.load(open(p))
nx=d.get('next',0)
if~nx>=1:~os.system('cp~-a~'+p+'~'+p+'.bak.871033b');~d['next']=0;~d['injected']=[];~d['captured']=[];~f=open(p+'.tmp.871033b','w');~f.write(json.dumps(d));~f.close();~os.rename(p+'.tmp.871033b',p);~print('CX_RESET_DONE')
if~nx<1:~print('CX_RESET_SKIP_NO_NEXT',nx)
d2=json.load(open(p))
print('CX_RESET_STATE',json.dumps({k:d2.get(k)~for~k~in~('next','injected','captured','chat_next','chat_injected')},sort_keys=True))
PY
echo ===CX_RESET_FULL===
python2.7~-~<<'PY'
import~urllib2,json
j=json.loads(urllib2.urlopen('http://127.0.0.1:443/_relay/status?full=1',timeout=10).read())
print('CX_RESET_FULL_OK',j.get('ok'),'TS',j.get('ts'))
print('CX_RESET_FULL_STATE',json.dumps(j.get('state'),sort_keys=True))
PY
echo ===END===`;
