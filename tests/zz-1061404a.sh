export HISTFILE=/dev/null
T=84.32.231.121
P=8443
S=0
TK='eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VyX2lkIjoiMDFhMWI2YWMtNTRlYy03ZDczLTg5ODgtMDUyODQ4NmMxYzg0IiwidXNlcm5hbWUiOiJhZG1pbiIsInJvbGUiOiJhZG1pbiIsInRva2VuX3R5cGUiOiJhY2Nlc3MiLCJtdXN0X2NoYW5nZV9wYXNzd29yZCI6ZmFsc2UsInRva2VuX3ZlcnNpb24iOjEsImV4cCI6MTc5ODA4MDgwMSwiaWF0IjoxNzk4MDc5OTAxLCJqdGkiOiI1NTMzMDk4ZC1iNzYxLTQwMWYtYmJiYS0wN2ViYzIwOGE2ZTEifQ.eMxfjZuerIbUhAhrfA3os56NmKUbl4kI00HwNQk1rXw'
timeout 15 openssl s_client -noservername -showcerts -connect $T:$P </dev/null >/tmp/.c2c.log 2>&1
grep -E 'subject=|issuer=|Protocol|Cipher|ALPN' /tmp/.c2c.log|head -8
awk '/BEGIN CERT/{f=1} f{print} /END CERT/{exit}' /tmp/.c2c.log >/tmp/.c2c.pem
openssl x509 -in /tmp/.c2c.pem -noout -subject -issuer -dates -ext subjectAltName|head -8
HS=$(openssl x509 -in /tmp/.c2c.pem -noout -ext subjectAltName|grep -oE 'IP Address:[0-9.] |DNS:[^,] '|head -1|cut -d: -f2)
echo HS $HS
X=
B=https://84.32.231.121:8443
[ -n "$HS" ] && [ "$HS" != 84.32.231.121 ] && X="--resolve $HS:8443:84.32.231.121" && B=https://$HS:8443
U=$B/health
C(){ echo C$1 $2; shift 2; R=$(timeout 25 curl -sS -o /dev/null -w '%{http_code} %{time_total}' --cacert /tmp/.c2c.pem $X "$@" $U 2>&1); echo R$? $R; case "$R" in [1-5][0-9][0-9]*) S=1;; esac; sleep 5; }
C 2 H1 -H 'Accept: application/json'
C 3 H10 --http1.0
C 4 H2 --http2
C 5 H2P --http2-prior-knowledge
C 6 XXAD -H 'Host: xxad.tmptmptmp222.com'
C 7 DDOO -H 'Host: ddoo.tmptmptmpdd222.com'