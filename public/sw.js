// Service worker mínimo: permite que Android instale cada herramienta como app.
// No intercepta ni guarda nada: todas las páginas y datos siguen saliendo de la red como antes.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', () => {});
