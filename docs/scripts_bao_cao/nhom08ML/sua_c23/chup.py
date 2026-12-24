"""Chụp giao diện demo qua giao thức gỡ lỗi của Edge (chỉ trên localhost)."""
import asyncio,base64,json,subprocess,sys,tempfile,time,urllib.request
from tornado.websocket import websocket_connect
E=r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
async def main():
    p=subprocess.Popen([E,'--headless=new','--disable-gpu','--remote-debugging-port=9333','--user-data-dir='+tempfile.mkdtemp(),'--window-size=1124,900','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        for _ in range(40):
            try: T=json.load(urllib.request.urlopen('http://127.0.0.1:9333/json')); break
            except OSError: time.sleep(.5)
        w=await websocket_connect([t for t in T if t['type']=='page'][0]['webSocketDebuggerUrl'],max_message_size=10**8); n=0
        async def g(m,**k):
            nonlocal n; n+=1; i=n; await w.write_message(json.dumps(dict(id=i,method=m,params=k)))
            while True:
                r=json.loads(await w.read_message())
                if r.get('id')==i: return r.get('result',r)
        for ten,q,h in (('test_A','bo=A&sid=46',1500),):
            await g('Emulation.setDeviceMetricsOverride',width=860,height=h,deviceScaleFactor=2,mobile=False); await g('Page.navigate',url='http://localhost:8598/?'+q)
            for _ in range(50):
                await asyncio.sleep(.5); r=await g('Runtime.evaluate',expression="document.body.innerText.includes('láng giềng bỏ phiếu')||document.body.innerText.includes('Phù hợp nhất')")
                if r['result'].get('value'): break
            await asyncio.sleep(2.5); r=await g('Page.captureScreenshot',format='png'); open(sys.argv[1]+'/'+ten+'.png','wb').write(base64.b64decode(r['data'])); r=await g('Runtime.evaluate',expression='document.body.innerText'); print(ten,r['result']['value'][:1500].replace('\n',' | '))
    finally: p.terminate()
asyncio.run(main())
