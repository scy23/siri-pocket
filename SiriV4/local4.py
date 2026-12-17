import os,sys,json,time,secrets,hmac,re,uuid
from pathlib import Path
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent
HOST='127.0.0.1:18794'
def private(path,value):
 tmp=path.with_suffix('.tmp-'+secrets.token_hex(5))
 with os.fdopen(os.open(str(tmp),os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w',encoding='utf8') as f:f.write(value)
 os.replace(tmp,path)
class Local(HTTPServer):
 def handle_error(self,*args):print('Local request error',flush=True)
 def get_request(self):
  conn,addr=super().get_request();conn.settimeout(6);return conn,addr
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def reply(self,status,data=b'',kind='text/plain; charset=utf-8',loc=None):
  self.send_response(status);self.send_header('Content-Type',kind)
  self.send_header('Cache-Control','no-store');self.send_header('Referrer-Policy','no-referrer')
  self.send_header('X-Content-Type-Options','nosniff')
  if loc:self.send_header('Location',loc)
  self.send_header('Content-Length',str(len(data)));self.end_headers()
  if self.command!='HEAD':self.wfile.write(data)
 def valid(self):return self.headers.get('Host')==HOST and not self.headers.get('Origin')
 def do_HEAD(self):self.do_GET()
