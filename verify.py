from pathlib import Path
import re,threading,http.server,urllib.request as req,os,subprocess,tempfile
from PIL import Image
os.chdir('docs')
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),http.server.SimpleHTTPRequestHandler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:'+str(server.server_port)
for p in Path('.').rglob('*.html'):
 for link in re.findall('(?:href|src)="(/[^"]*)"',p.read_text(encoding='utf8')):
  assert req.urlopen(url+link).status==200
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
 test=Path(tmp)/'mobile.html'
 for w in (1300,390):
  test.write_text(f'<body style="margin:0"><iframe style="border:0" width="{w}" height="850" src="{url}"></iframe>')
  path=tmp+'/shot.png'
  subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless','--disable-gpu','--user-data-dir='+tmp+'/profile',f'--window-size={w},850','--screenshot='+path,test.as_uri()],check=True)
  im=Image.open(path);assert im.height>=850;im.thumbnail((550,400));im.save(tempfile.gettempdir()+f'/check{w}.png')
print(tempfile.gettempdir())


