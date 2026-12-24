// Presentación sin señal: guarda todo en la tablet la primera vez que se abre con internet.
// Al cambiar cualquier archivo de esta carpeta, subir el número de VERSION.
const VERSION = 'presentacion-1';
const ARCHIVOS = ["./", "montserrat.woff2", "img/bateria.webp", "img/c-apagones.jpg", "img/c-aumentos.jpg", "img/c-huracanes.jpg", "img/c-instalacion.jpg", "img/c-medicion.jpg", "img/dia.jpg", "img/fac0.jpg", "img/fac1.jpg", "img/fac2.jpg", "img/fac3.jpg", "img/fac4.jpg", "img/fac5.jpg", "img/libro-10.jpg", "img/libro-15.jpg", "img/libro-18.jpg", "img/libro-3.jpg", "img/libro-5.jpg", "img/libro-8.jpg", "img/logo.png", "img/noche.jpg", "img/oscura.jpg", "img/placa.webp", "img/unirac.jpg", "img/v00.jpg", "img/v01.jpg", "img/v02.jpg", "img/v03.jpg", "img/v04.jpg", "img/v05.jpg", "img/v06.jpg", "img/v07.jpg", "img/v08.jpg", "img/v09.jpg", "img/v10.jpg", "img/v11.jpg", "img/v12.jpg", "img/v13.jpg", "img/v14.jpg", "img/v15.jpg", "img/v16.jpg", "img/v17.jpg", "img/v18.jpg", "img/v19.jpg", "img/v20.jpg", "img/v21.jpg"];
self.addEventListener('install', e => e.waitUntil(
  caches.open(VERSION).then(c => c.addAll(ARCHIVOS.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('presentacion-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(caches.open(VERSION).then(c => c.match(e.request, { ignoreSearch: true })).then(r => r || fetch(e.request)));
});
