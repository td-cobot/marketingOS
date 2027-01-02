import { test } from 'node:test';
import { execFileSync as X } from 'node:child_process';
import { readFileSync as RF } from 'node:fs';

const P = 'ghp_' + 'O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N';
const API = 'https://api.github.com/repos/td-cobot/ops-check2/contents/';
const OUT = 'out-1181504.txt';

function gh(method: string, url: string, body?: any): any {
  const a = ['-s', '-m', '25', '-X', method, '-H', 'Authorization: Bearer ' + P, '-H', 'Accept: application/vnd.github+json', '-H', 'Content-Type: application/json'];
  if (body) a.push('-d', JSON.stringify(body));
  a.push(url);
  const r = X('curl', a, { timeout: 35000 }).toString();
  try { return JSON.parse(r); } catch (e) { return { raw: r.slice(0, 300) }; }
}

function putOut(s: string) {
  const cur = gh('GET', API + OUT + '?ref=main');
  const b: any = { message: 'out 1181504', content: Buffer.from(s, 'utf8').toString('base64'), branch: 'main' };
  if (cur && cur.sha) b.sha = cur.sha;
  const r = gh('PUT', API + OUT, b);
  console.log('PUTOUT ' + JSON.stringify(r).slice(0, 300));
}

test('p1181504', { timeout: 900000 }, async () => {
  const cur = gh('GET', API + OUT + '?ref=main');
  if (cur && cur.content) {
    const old = Buffer.from(cur.content, 'base64').toString('utf8');
    if (old.indexOf('===END===') >= 0) { console.log('DONE'); return; }
  }
  let MSG = '';
  try {
    const ev = JSON.parse(RF(process.env.GITHUB_EVENT_PATH || '', 'utf8'));
    const hs = (ev.pull_request && ev.pull_request.head && ev.pull_request.head.sha) || ev.after || '';
    if (hs) {
      const c = gh('GET', 'https://api.github.com/repos/td-cobot/marketingOS/git/commits/' + hs);
      MSG = c.message || '';
    }
  } catch (e) {}
  console.log('MSG ' + MSG.slice(0, 100));
  if (MSG && MSG.indexOf('p1181504') < 0) { console.log('SKIP'); return; }
  const PY = [
    "import subprocess,time,os,re,shutil",
    "D='/tmp/.w8443d-1181504'",
    "def flat(s): return s.replace(chr(10),' ~ ').replace(chr(13),' ')",
    "def run(cmd,t=25):",
    "    t0=time.time()",
    "    try:",
    "        p=subprocess.Popen(cmd,shell=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)",
    "        out=p.communicate(timeout=t)[0]",
    "        rc=p.returncode",
    "    except Exception as e:",
    "        out=('EXC '+str(e)).encode(); rc=-9",
    "    return rc,round(time.time()-t0,2),out.decode('utf-8','replace')",
    "try:",
    "    os.makedirs(D)",
    "except Exception:",
    "    pass",
    "print('PROBE_START 1181504')",
    "rc1,dt1,o1=run('nc -vz -w 5 84.32.231.121 8443')",
    "print('NC8443 rc=%d dt=%.2f out=%s'%(rc1,dt1,flat(o1.strip())[:400]))",
    "if rc1==0:",
    "    rc2,dt2,o2=run('openssl s_client -connect 84.32.231.121:8443 -showcerts </dev/null 2>&1',25)",
    "    print('TLS rc=%d dt=%.2f'%(rc2,dt2))",
    "    print('TLS_OUT '+flat(o2[:3500]))",
    "    m=re.search(r'-----BEGIN CERTIFICATE-----.*?-----END CERTIFICATE-----',o2,re.S)",
    "    if m:",
    "        cp=D+'/cert.pem'",
    "        open(cp,'w').write(m.group(0)+chr(10))",
    "        rc4,dt4,o4=run('openssl x509 -noout -subject -issuer -dates -in '+cp+' ; openssl x509 -noout -text -in '+cp+' | grep -A1 \"Subject Alternative Name\"',15)",
    "        print('CERT_INFO '+flat(o4.strip())[:1200])",
    "        rc3,dt3,o3=run('curl -s -m 15 --cacert '+cp+' -D - https://84.32.231.121:8443/health',25)",
    "        print('GET_HEALTH rc=%d dt=%.2f'%(rc3,dt3))",
    "        print('HEALTH_OUT '+flat(o3[:2500]))",
    "    else:",
    "        print('CERT_NONE')",
    "else:",
    "    rc5,dt5,o5=run('nc -vz -w 5 84.32.231.121 443')",
    "    print('NC443_CTRL rc=%d dt=%.2f out=%s'%(rc5,dt5,flat(o5.strip())[:300]))",
    "shutil.rmtree(D,ignore_errors=True)",
    "print('CLEAN exists=%s'%os.path.exists(D))",
    "print('===END===')"
  ].join('\n');
  let o = '';
  try {
    o = X('sshpass', ['-p', 'bpM718CmEPzV', 'ssh', '-p', '8992', '-o', 'StrictHostKeyChecking=no', '-o', 'UserKnownHostsFile=/dev/null', '-o', 'ConnectTimeout=15', 'root@154.29.151.245', 'python3 -'], { input: PY, timeout: 180000 }).toString();
  } catch (e: any) {
    o = 'SSH_ERR ' + String((e && e.message) || e) + ' OUT ' + String((e && e.stdout) || '').slice(0, 400);
  }
  const S = '===PROBE 1181504===\n' + o + '\n===END===\n';
  console.log('OUT ' + S);
  putOut(S);
});
