const C="jarvis-77dc6efa";const F=["./","index.html","manifest.webmanifest","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)));self.skipWaiting();});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))));self.clients.claim();});
// Red primero para recibir las versiones nuevas; si en 2,5 s no responde (sótano del gym), usa la copia guardada
self.addEventListener("fetch",e=>{const q=e.request;if(q.method!=="GET"||new URL(q.url).origin!==location.origin)return;
  const local=()=>caches.match(q).then(r=>r||(q.mode==="navigate"?caches.match("index.html"):undefined));
  const net=fetch(q).then(r=>{if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(q,cp));}return r;});
  const slow=new Promise(ok=>setTimeout(ok,2500)).then(local).then(r=>r||net);
  e.waitUntil(net.catch(()=>{}));
  e.respondWith(Promise.race([net,slow]).catch(()=>local().then(r=>r||Response.error())));});
