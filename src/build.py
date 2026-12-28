# Construye la PWA instalable (public/) a partir de app.html
import json, os
from PIL import Image, ImageDraw, ImageFont
here=os.path.dirname(os.path.abspath(__file__)); out=os.path.dirname(here)
app=open(os.path.join(here,"app.html"),encoding="utf-8").read()
head='''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#000000">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="JARVIS">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}[hidden]{display:none!important}img{max-width:100%}</style>
'''
tail='''
<script>if("serviceWorker" in navigator){addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));}</script>
</html>
'''
open(os.path.join(out,"index.html"),"w",encoding="utf-8").write(head+app+tail)
json.dump({"name":"JARVIS","short_name":"JARVIS","description":"Entrenamiento de running, HYROX, fuerza y nutrición",
  "lang":"es","start_url":"./","scope":"./","display":"standalone","orientation":"portrait",
  "background_color":"#000000","theme_color":"#000000",
  "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},
           {"src":"icon-512-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},
  open(os.path.join(out,"manifest.webmanifest"),"w"),indent=2)
import hashlib
ver=hashlib.sha1((head+app).encode()).hexdigest()[:8]
open(os.path.join(out,"sw.js"),"w").write('''const C="jarvis-'''+ver+'''";const F=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)));self.skipWaiting();});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim();});
// Red primero para recibir las versiones nuevas; si en 2,5 s no responde (sótano del gym), usa la copia guardada
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET"||new URL(q.url).origin!==location.origin)return;
  const local=()=>caches.match(q).then(r=>r||(q.mode==="navigate"?caches.match("index.html"):undefined));
  const net=fetch(q).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(q,cp));}return r;});
  const slow=new Promise(ok=>setTimeout(ok,2500)).then(local).then(r=>r||net);
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(Promise.race([net,slow]).catch(()=>local().then(r=>r||Response.error())));});
''')
def icon(size,name,safe=1.0):
    im=Image.new("RGB",(size,size),"#000000");d=ImageDraw.Draw(im)
    s=size*safe;o=(size-s)/2
    # anillo de progreso ámbar
    w=max(2,int(s*0.07));m=o+s*0.16
    d.arc([m,m,size-m,size-m],start=-90,end=200,fill="#D7FF3A",width=w)
    d.arc([m,m,size-m,size-m],start=200,end=270,fill="#262626",width=w)
    try:f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",int(s*0.42))
    except Exception:f=ImageFont.load_default()
    d.text((size/2,size/2),"J",font=f,fill="#F5F5F5",anchor="mm")
    im.save(os.path.join(out,name))
icon(192,"icon-192.png");icon(512,"icon-512.png");icon(512,"icon-512-maskable.png",0.78);icon(180,"apple-touch-icon.png")
print("ok")
