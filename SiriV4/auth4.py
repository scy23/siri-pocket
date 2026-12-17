"""Siri Pocket: personal loopback OAuth client. No API-key fallback."""
import base64,hashlib,json,time,sys,secrets,re,hmac,ssl
from urllib.parse import urlencode,urlsplit,parse_qs
from urllib.request import Request,build_opener,HTTPRedirectHandler,ProxyHandler,HTTPSHandler
from local4 import ROOT,HOST,private
ISS='https://auth.openai.com'
API='https://api.openai.com/v1'
CALL='http://'+HOST+'/auth/callback'
REG=ROOT/'.registration'
class NoRedirect(HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
def demand(v):
 if not v:raise ValueError('validation failed')
from urllib.error import HTTPError
from http.client import HTTPException
def get(url,data=None,token=None,form=False):
 stage={ISS+'/api/accounts/oauth/token':'TOKEN',ISS+'/.well-known/jwks.json':'KEYS',API+'/models':'MODELS',API+'/responses':'ANSWER'}[url]
 for i in range(3):
  print(stage,i+1,flush=True)
  try:return request_once(url,data,token,form)
  except HTTPError:raise
  except (OSError,HTTPException) as exc:
   cause=getattr(exc,'reason',exc)
   print(stage,type(cause).__name__,flush=True)
   if data is not None or isinstance(cause,ssl.SSLError) or i==2:raise
   time.sleep(1+i)
def request_once(url,data=None,token=None,form=False):
 demand(url in (ISS+'/.well-known/jwks.json',ISS+'/api/accounts/oauth/token',API+'/models',API+'/responses'))
 head={'User-Agent':'SiriPocket/3.0'}
 if data is not None:
  head['Content-Type']='application/x-www-form-urlencoded' if form else 'application/json'
  data=(urlencode(data) if form else json.dumps(data,ensure_ascii=False)).encode()
 if token:
  demand(url.startswith(API+'/'))
  head['Authorization']='Bearer '+token
 context=ssl.create_default_context(cafile=str(ROOT/"ca.pem"))

 if ssl.HAS_ALPN:context.set_alpn_protocols(['http/1.1'])
 head['Accept-Encoding']='identity'
 head['Accept']='text/event-stream' if url==API+'/responses' else 'application/json'
 opener=build_opener(ProxyHandler({}),NoRedirect(),HTTPSHandler(context=context))
 with opener.open(Request(url,data=data,headers=head),timeout=58) as r:
  demand(r.status==200)
  return decode_reply(r,url==API+'/responses')
def decode_reply(r,stream):
 import gzip,io
 media=r.headers.get('Content-Type','').split(';')[0].lower().strip()
 kind=media if media in ('application/json','text/event-stream','text/html','text/plain','application/jwk-set+json') else 'other'
 encname=r.headers.get('Content-Encoding','identity').strip().lower()
 print('HTTP',r.status,kind,encname if encname in ('identity','gzip','br','deflate') else 'other',flush=True)
 if encname not in ('gzip','identity'):raise ValueError('unsupported encoding')
 src=gzip.GzipFile(fileobj=r) if encname=='gzip' else r
 chunks=[];total=0
 while True:
  block=src.read(65536)
  if not block:break
  total+=len(block)
  demand(total<=4000000)
  chunks.append(block)
 raw=b''.join(chunks)
 print('Bytes',len(raw),flush=True)
 if not raw.strip() or raw.lstrip().startswith(b'<'):
  print('Empty or HTML response',flush=True)
  raise ValueError('unexpected response')
 return read_events(raw.decode('utf-8-sig')) if stream else json.loads(raw)
def enc(b):return base64.urlsafe_b64encode(b).rstrip(b'=').decode()
def dec(s):
 demand(re.fullmatch('[A-Za-z0-9_-]+',s))
 return base64.urlsafe_b64decode(s+'='*(-len(s)%4))
def verify(jwt,keys,client,nonce):
 a,b,c=jwt.split('.');hdr=json.loads(dec(a))
 demand(hdr.get('alg')=='RS256' and hdr.get('kid') and not hdr.get('crit'))
 key,=[k for k in keys if k.get('kid')==hdr['kid'] and k.get('kty')=='RSA' and k.get('use','sig')=='sig' and k.get('alg','RS256')=='RS256']
 n=int.from_bytes(dec(key['n']),'big');e=int.from_bytes(dec(key['e']),'big')
 sig=dec(c);size=(n.bit_length()+7)//8;s=int.from_bytes(sig,'big')
 demand(2048<=n.bit_length()<=8192 and e==65537 and len(sig)==size and 0<s<n)
 # RFC 8017 EMSA-PKCS1-v1_5: compare the complete encoded SHA-256 DigestInfo.
 di=bytes.fromhex('3031300d060960864801650304020105000420')+hashlib.sha256((a+'.'+b).encode()).digest()
 expected=b'\x00\x01'+b'\xff'*(size-len(di)-3)+b'\x00'+di
 demand(hmac.compare_digest(pow(s,e,n).to_bytes(size,'big'),expected))
 p=json.loads(dec(b));aud=p['aud'] if isinstance(p['aud'],list) else [p['aud']];now=time.time()
 demand(p['iss']==ISS and client in aud and (len(aud)==1 or p.get('azp')==client) and p.get('azp',client)==client)
 demand(type(p['exp']) in (int,float) and p['exp']>now and p['iat']<=now+60 and p.get('nbf',0)<=now)
 demand(p['nonce']==nonce and isinstance(p['sub'],str) and p['sub'])
 return hashlib.sha256(p['sub'].encode()).hexdigest()
def read_events(raw):
 parts=[]
 for line in raw.splitlines():
  if not line.startswith('data:'):continue
  line=line[5:].strip()
  if not line or line=='[DONE]':continue
  e=json.loads(line)
  if e['type'] in ('response.failed','response.incomplete','error'):raise ValueError('incomplete')
  if e['type']=='response.output_text.delta':parts.append(e['delta'])
  if e['type']=='response.completed':
   r=e.get('response',{});demand(r.get('status','completed')=='completed')
   text=''.join(c['text'] for x in r.get('output',[]) for c in x.get('content',[]) if c.get('type')=='output_text') or ''.join(parts)
   demand(text.strip());return text
 raise ValueError('interrupted')
class Login:
 def __init__(self,model):
  self.model=model;self.token=None;self.pending=False;self.expires=0
 def start(self):
  self.cfg=json.loads(REG.read_text()) if REG.exists() else {}
  self.state,self.nonce,self.verifier=[secrets.token_urlsafe(32) for _ in range(3)]
  host=json.loads((ROOT/'.local-id').read_text())['host']
  q=dict(client_id=self.cfg.get('client','dynamic_agent_client'),ext_agent_host_id=host,response_type='code',scope='openid profile email offline_access resource.invoke chatgpt.tokens.use.direct',resource=API,state=self.state,nonce=self.nonce,redirect_uri=CALL,code_challenge_method='S256',code_challenge=enc(hashlib.sha256(self.verifier.encode()).digest()))
  if not self.cfg:q['agent_name_hint']='Siri Pocket Four'
  self.url=ISS+'/api/accounts/authorize?'+urlencode(q)
  self.path='/go/'+secrets.token_hex(5);self.pending=True;self.deadline=time.time()+600
  print('Use the fixed Safari address below.',flush=True)
 def accept(self,q):
  demand(self.pending and time.time()<self.deadline and q.get('state')==[self.state])
  self.pending=False
  demand('error' not in q and len(q.get('code',[]))==1)
  client,=q.get('client_id',[self.cfg.get('client')])
  demand(client and client!='dynamic_agent_client' and self.cfg.get('client',client)==client)
  t=get(ISS+'/api/accounts/oauth/token',dict(grant_type='authorization_code',client_id=client,code=q['code'][0],code_verifier=self.verifier,redirect_uri=CALL,resource=API),form=True)
  ident=verify(t['id_token'],get(ISS+'/.well-known/jwks.json')['keys'],client,self.nonce)
  demand(self.cfg.get('identity',ident)==ident and {'resource.invoke','chatgpt.tokens.use.direct'}<=set(t.get('scope','').split()) and t.get('access_token'))
  private(REG,json.dumps(dict(identity=ident,client=client)))
  self.expires=time.time()+int(t['expires_in'])-30
  # Fixed previously selected model. Availability is checked by the Responses endpoint.
  demand(self.model=='gpt-6.2-sol')
  self.token=t['access_token']

 def route(self,h):
  u=urlsplit(h.path)
  if self.pending and h.path==self.path and time.time()<self.deadline:return h.reply(302,loc=self.url)
  if u.path!='/auth/callback' or not self.pending:return h.reply(404)
  q=parse_qs(u.query,max_num_fields=18)
  if q.get('state')!=[self.state] or not q.get('code') or 'error' in q:return h.reply(400,b'Invalid or cancelled login.')
  try:h.reply(200,b'Return to a-Shell mini NOW. Press Enter once to finish login.')
  except OSError:pass
  try:
   input('Callback received. Press Enter now > ')
   self.accept(q)
  except Exception as e:
   print('Login failed:',type(e).__name__,getattr(e,'code',''),flush=True)
   return
  return
