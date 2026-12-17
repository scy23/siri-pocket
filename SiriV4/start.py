from local4 import Local,Handler,private,ROOT,HOST
from auth4 import Login,demand
from seal import crypto_secretbox_xsalsa20poly1305_tweet
import secrets,sys,json,time,hmac,uuid,re
class Session(Login):
 packet=None
 until=0
 def start(self):
  super().start()
  print('Safari: http://'+HOST+'/start',flush=True)
 def accept(self,q):
  super().accept(q)
  try:
   now=int(time.time());exp=min(int(self.expires),now+1800)
   demand(exp>now+30)
   data=json.dumps(dict(v=4,start=now,end=exp,access=self.token),separators=(',',':')).encode()
   self.packet=wrap(self.key,data)
   self.until=now+300
   print('SIGNED IN | Ask Siri within 5 minutes | local expiry',time.strftime('%H:%M:%S',time.localtime(exp)),flush=True)
  finally:self.token=None
 def route(self,h):
  if h.path=='/start' and self.pending and time.time()<self.deadline:return h.reply(302,loc=self.url)
  return super().route(h)
def wrap(key,data):
 nonce=secrets.token_bytes(24)
 m=list(bytes(32)+data);c=[0]*len(m)
 demand(crypto_secretbox_xsalsa20poly1305_tweet(c,m,len(m),list(nonce),list(key))==0)
 return (nonce+bytes(c[16:])).hex().encode()
class Mobile(Handler):
 def do_GET(self):
  if not self.valid():return self.reply(403)
  if self.path=='/four.js':
   self.reply(200,(ROOT/'four.js').read_bytes(),'application/javascript; charset=utf-8')
   print('V4 SCRIPT SENT',flush=True);return
  if self.command=='GET' and self.server.login:return self.server.login.route(self)
  self.reply(404)
 def do_POST(self):
  login=self.server.login
  try:
   demand(self.valid() and self.path=='/pair' and not self.headers.get('Transfer-Encoding'))
   demand(128<int(self.headers['Content-Length'])<250)
   raw=self.rfile.read(int(self.headers['Content-Length']))
   proof,challenge=raw[:128],raw[128:]
   demand(login and login.packet and time.time()<login.until)
   demand(hmac.compare_digest(proof,hmac.digest(login.key,b'V4:'+challenge,'sha512').hex().encode()))
   demand(re.fullmatch(rb'[0-9]{13}:[a-f0-9]{40}',challenge) and abs(int(challenge[:13])/1000-time.time())<60)
  except Exception:return self.reply(403)
  data=login.packet;login.packet=None
  self.reply(200,data)
  print('SEALED SESSION SENT | wait for Siri confirmation',flush=True)
def main():
 with Local(('127.0.0.1',18794),Mobile) as server:
  cfg=ROOT/'.local-id'
  if not cfg.exists():private(cfg,json.dumps(dict(host=uuid.uuid4().urn,key=secrets.token_hex(32))))
  k=json.loads(cfg.read_text())['key'];demand(re.fullmatch('[0-9a-f]{64}',k))
  private(ROOT/'Four.module',(ROOT/'template.txt').read_text().replace('PAIRHEX',k))
  print('V4 READY | Four.module | Logs and iCloud sync must be off.')
  print('yes = authorize plan or credits for up to 30 minutes in Shadowrocket. Enter = script test only.')
  server.login=None
  if input('Continue with ChatGPT? > ').strip()=='yes':
   server.login=Session('gpt-6.2-sol');server.login.key=bytes.fromhex(k);server.login.start()
  else:print('TEST ONLY | Import Four.module',flush=True)
  server.timeout=1
  end=time.time()+1200
  while time.time()<end:
   server.handle_request()
   if server.login and server.login.until and time.time()>=server.login.until:server.login.packet=None
if __name__=='__main__':
 try:main()
 except KeyboardInterrupt:pass
