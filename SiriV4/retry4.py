from local4 import Local,Handler,ROOT
import time,sys
class Server(Local):
 phase='READ'
 def get_request(self):
  self.phase='READ'
  return super().get_request()
 def handle_error(self,*args):
  print('V4',self.phase,type(sys.exc_info()[1]).__name__,'| READY AGAIN',flush=True)
class Script(Handler):
 def do_GET(self):
  if not self.valid() or self.path.split('?',1)[0]!='/four.js':
   print('OTHER 404',flush=True)
   return self.reply(404)
  self.server.phase=self.command+' SEND'
  self.reply(200,self.server.content,'application/javascript; charset=utf-8')
  self.wfile.flush()
  print('V4',self.command,'SENT 200',len(self.server.content),flush=True)
 def do_POST(self):
  print('TEST ONLY | no active session',flush=True)
  self.reply(403)
if __name__=='__main__':
 with Server(('127.0.0.1',18794),Script) as s:
  s.content=(ROOT/'four.js').read_bytes();s.timeout=1
  end=time.monotonic()+900
  print('V4 RETRY READY | 15 minutes',flush=True)
  try:
   while time.monotonic()<end:s.handle_request()
  except KeyboardInterrupt:pass
