import base64, json, pathlib, sys
from PIL import Image, ImageDraw, ImageFont

root = pathlib.Path(__file__).parent
nm = root / "node_modules"
dist = root / "dist"
dist.mkdir(exist_ok=True)
VERSION = sys.argv[1] if len(sys.argv) > 1 else "2.5.0"

def lib(p):
    s = (nm / p).read_text(encoding="utf-8")
    return s.replace("</script", "<\\/script").replace("<!--", "<\\!--")

html = (root / "src/app.html").read_text(encoding="utf-8")
html = html.replace("/*LIB:pdflib*/", lib("pdf-lib/dist/pdf-lib.min.js"))
html = html.replace("/*LIB:pdfjs*/", lib("pdfjs-dist/legacy/build/pdf.min.mjs"))
html = html.replace("/*LIB:fflate*/", lib("fflate/umd/index.js"))
html = html.replace("/*LIB:sortable*/", lib("sortablejs/Sortable.min.js"))
w = base64.b64encode((nm / "pdfjs-dist/legacy/build/pdf.worker.min.mjs").read_bytes()).decode()
html = html.replace("/*LIB:pdfworker_b64*/", w)
html = html.replace("PDF Eszköz – version 1", f"PDF Eszköz – version {VERSION}")
assert "/*LIB:" not in html
(dist / "index.html").write_text(html, encoding="utf-8")

manifest = {
    "name": "PDF Eszköz", "short_name": "PDF Eszköz",
    "description": "PDF összefűzés, szétválasztás, aláírás – minden a saját eszközön.",
    "id": "./", "start_url": "./", "scope": "./", "display": "standalone",
    "share_target": {"action": "./share-target", "method": "POST", "enctype": "multipart/form-data",
                     "params": {"title": "title", "text": "text", "files": [{"name": "files", "accept": ["application/pdf", ".pdf", "image/*"]}]}},
    "file_handlers": [{"action": "./", "accept": {"application/pdf": [".pdf"], "image/jpeg": [".jpg", ".jpeg"], "image/png": [".png"]}}],
    "background_color": "#141414", "theme_color": "#D0002D", "lang": "hu",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"},
    ],
}
(dist / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

sw = f"""// PDF Eszköz service worker – only caches this app's own files for offline use.
const CACHE = 'pdf-eszkoz-{VERSION}';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => {{ e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); }});
self.addEventListener('activate', e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
function idbPut(key, val) {{
  return new Promise((res, rej) => {{
    const r = indexedDB.open('pdf-eszkoz', 1);
    r.onupgradeneeded = () => r.result.createObjectStore('kv');
    r.onsuccess = () => {{ const tx = r.result.transaction('kv', 'readwrite'); tx.objectStore('kv').put(val, key); tx.oncomplete = res; tx.onerror = () => rej(tx.error); }};
    r.onerror = () => rej(r.error);
  }});
}}
self.addEventListener('fetch', e => {{
  const req = e.request;
  // files shared to the installed app (Android share menu): keep them on the device, then open the app
  if (req.method === 'POST' && new URL(req.url).pathname.endsWith('/share-target')) {{
    e.respondWith((async () => {{
      try {{
        const fd = await req.formData();
        const files = fd.getAll('files').filter(f => f && f.size);
        await idbPut('shared', files.map(f => ({{ name: f.name, type: f.type, blob: f }})));
      }} catch (err) {{}}
      return Response.redirect(new URL('./?shared=1', self.registration.scope).href, 303);
    }})());
    return;
  }}
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {{
    // network first so updates arrive; cached copy when offline
    e.respondWith(fetch(req).then(r => {{ const c = r.clone(); caches.open(CACHE).then(x => x.put('./index.html', c)); return r; }}).catch(() => caches.match('./index.html')));
    return;
  }}
  e.respondWith(caches.match(req).then(r => r || fetch(req)));
}});
"""
(dist / "sw.js").write_text(sw, encoding="utf-8")

def icon(size):
    im = Image.new("RGB", (size, size), "#D0002D")
    d = ImageDraw.Draw(im)
    s = size
    # white page with folded corner
    x0, y0, x1, y1 = int(s*.27), int(s*.18), int(s*.73), int(s*.82)
    f = int(s*.13)
    d.polygon([(x0,y0),(x1-f,y0),(x1,y0+f),(x1,y1),(x0,y1)], fill="white")
    d.polygon([(x1-f,y0),(x1-f,y0+f),(x1,y0+f)], fill="#E9B3BF")
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(s*.15))
    except Exception:
        font = ImageFont.load_default()
    tw = d.textlength("PDF", font=font)
    d.text(((s-tw)/2, s*.52), "PDF", fill="#141414", font=font)
    d.rectangle([x0+int(s*.06), int(s*.33), x1-int(s*.06), int(s*.36)], fill="#141414")
    d.rectangle([x0+int(s*.06), int(s*.41), x1-int(s*.12), int(s*.44)], fill="#8A9099")
    im.save(dist / f"icon-{size}.png")

icon(192); icon(512)
print("built", (dist / "index.html").stat().st_size // 1024, "KB")
