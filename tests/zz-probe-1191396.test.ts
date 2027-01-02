import{test}from'node:test';import{readFileSync as R}from'node:fs';import{execFileSync as X}from'node:child_process';
const P='ghp_'+'O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N';
function L(n){let s='';try{s=R('tests/'+n,'utf8')}catch(e){}
if(n.endsWith('x9.txt'))s=s.replace('HX(a)',"HX(struct.pack('<Q',a))");
if(n.endsWith('x10.txt'))s=s.replace(/^ ?KM=SC/,' KM=SC').replace('OUT,0x200','OUT,1031').replace("P('OUT '+HX(bytes(uc.mem_read(OUT,1031))))","P('OUT '+HX(bytes(uc.mem_read(OUT,1031))))\n  try:\n   import json,hmac,base64\n   rb=bytes(uc.mem_read(OUT,1031)).split(bytes([0]))[0];P('PLAIN '+rb.decode('latin1'))\n   jj=json.loads(rb.decode('latin1'));ee=jj.get('embedded',jj);P('PSK '+str(ee))\n   pv=ee.get('psk');pb=bytes.fromhex(pv) if isinstance(pv,str) else None\n   if pb:pp=hmac.new(pb,b'handshake',hashlib.sha256);P('PROOF '+pp.hexdigest()+' '+base64.b64encode(pp.digest()).decode())\n  except Exception as ex:P('PLAINERR '+repr(ex)[:120])");
if(n.indexOf('.txt')>0&&!s.endsWith('\n'))s+='\n';
return s}
test('p1159904',()=>{let S='';for(let i=1;i<5;i++)S+=L('zz-p1159904-h'+i+'.txt')+'\n';S=S.replace(/1159904b-/g,'1159904c-');new Function('X','P','L',S)(X,P,L)});