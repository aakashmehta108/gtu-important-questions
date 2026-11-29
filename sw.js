self.addEventListener('install', function (e) { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });

self.addEventListener('fetch', function (e) {
  var url = new URL(e.request.url);
  if (e.request.method === 'POST' && url.searchParams.get('share') === '1') {
    e.respondWith((async function () {
      try {
        var form = await e.request.formData();
        var file = form.get('pdf');
        if (file) {
          var cache = await caches.open('pdf2md-v1');
          await cache.put('shared-file', new Response(file, {
            headers: {
              'Content-Type': file.type || 'application/pdf',
              'X-Filename': file.name || 'shared.pdf'
            }
          }));
        }
      } catch (err) { /* fall through to the page anyway */ }
      return Response.redirect(new URL('convert.html?fromshare=1', self.registration.scope).href, 303);
    })());
  }
});
