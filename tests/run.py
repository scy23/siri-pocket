from pathlib import Path
import os,secrets,json,threading,subprocess,time,sys,tempfile,shutil
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'SiriV4'))
import start
with start.Local(('127.0.0.1',18794),start.Mobile) as s:
 k=secrets.token_bytes(32)
 s.login=start.Session('gpt-6.2-sol');s.login.key=k;s.login.until=time.time()+300
 now=int(time.time())
 s.login.packet=start.wrap(k,json.dumps(dict(v=4,start=now,end=now+1800,access='FAKE-ACCESS')).encode())
 threading.Thread(target=s.serve_forever,daemon=True).start()
 try:subprocess.run(['node',str(root/'tests/runtime.cjs')],env={**os.environ,'TESTKEY':k.hex()},check=True,timeout=15)
 finally:s.shutdown()
