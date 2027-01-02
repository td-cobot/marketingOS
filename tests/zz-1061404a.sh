export HISTFILE=/dev/null
echo T 1061404 $(date -u -Iseconds) $(hostname)
PY=$(command -v python3||command -v python2)
cat >/tmp/.c2c.py <<'EOP'
import socket
for p in (8443,443,2083):
 s=socket.socket();s.settimeout(6)
 try:
  s.connect(('84.32.231.121',p));print('TCP',p,'OPEN')
 except Exception as e: print('TCP',p,'FAIL',repr(e))
 s.close()
EOP
$PY /tmp/.c2c.py
timeout 15 openssl s_client -showcerts -connect 84.32.231.121:8443 </dev/null >/tmp/.c2c.log 2>&1
echo RC_SSL $?
grep -E 'subject=|issuer=|Protocol|Cipher|errno|error' /tmp/.c2c.log | head -8
awk '/BEGIN CERT/{f=1} f{print} /END CERT/{exit}' /tmp/.c2c.log >/tmp/.c2c.pem
openssl x509 -in /tmp/.c2c.pem -noout -subject -issuer -dates -ext subjectAltName 2>&1 | head -6
timeout 20 curl -sS -o /dev/null --connect-timeout 8 --max-time 15 --cacert /tmp/.c2c.pem https://84.32.231.121:8443/health 2>&1 | head -c 300
echo
rm -f /tmp/.c2c.py /tmp/.c2c.log /tmp/.c2c.pem
echo ===END===