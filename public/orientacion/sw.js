// Hoja de orientación sin señal.
// La página: primero internet (para tener siempre la versión nueva); si no hay o tarda más de 3 segundos, la copia guardada.
// Lo demás (letra, gráfica, PDF): sale de la copia guardada. Si cambia algo en lib/, subir el número de VERSION.
const VERSION = 'orientacion-2';
const ARCHIVOS = ['./', 'manifest.webmanifest', 'lib/chart.umd.js', 'lib/html2canvas.min.js', 'lib/jspdf.umd.min.js', 'lib/montserrat.woff2', 'lib/power-financial.webp'];
self.addEventListener('install', e => e.waitUntil(
  caches.open(VERSION).then(c => c.addAll(ARCHIVOS.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('orientacion-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())));
async function pagina(req) {
  const c = await caches.open(VERSION), copia = await c.match('./');
  const red = fetch(req).then(r => { if (r.ok) c.put('./', r.clone()); return r; });
  if (!copia) return red;
  return Promise.race([red.catch(() => copia.clone()), new Promise(ok => setTimeout(() => ok(copia.clone()), 3000))]);
}
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || !u.pathname.startsWith('/orientacion/')) return; // Firebase y el login no se tocan
  if (e.request.mode === 'navigate') return e.respondWith(pagina(e.request));
  e.respondWith(caches.open(VERSION).then(c => c.match(e.request)).then(r => r || fetch(e.request)));
});
