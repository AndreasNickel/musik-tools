// Service Worker: macht die App offline nutzbar (Aufbau wie beim Setlist-Tool).
//
// - Alle App-Dateien liegen im Cache „aktiv“ und werden von dort geliefert (auch ohne Internet).
// - Mit Internet lädt die Seite nach dem Start im Hintergrund alle Dateien neu in den Cache „neu“.
//   Unterscheiden sie sich, wird der neue Stand erst beim NÄCHSTEN Start der App übernommen –
//   nie mitten in einer laufenden Sitzung, und immer vollständig.
// - Auf localhost (Entwicklung) gilt „Netz zuerst“, damit Änderungen sofort sichtbar sind.
//
// - Klänge (Umbau Stufe 5, Teilstufe 5a): Die Liste klang/klangsaetze.json gehört zu den App-Dateien; alle
//   Töne der Stufe „sparsam“ darin werden mitgespeichert. Ihre Dateinamen enthalten eine Prüfsumme des Inhalts
//   (werkzeuge/klang_holen.py): Was unter demselben Namen schon im Cache liegt, wird übernommen statt neu geladen,
//   damit die Update-Prüfung nicht bei jedem Start alle Töne herunterlädt. Spätere Stufen („hoch“) lädt die App
//   bei Bedarf; der Service Worker merkt sie sich dann beim Ausliefern (liefere).
// - Eigene Aufnahmen (Teilstufe 5c) stehen als Sätze der Stufe „sparsam“ in derselben Liste und werden genauso
//   mitgespeichert.
//
// Wichtig: Alle Apps unter andreasnickel.github.io teilen sich einen Cache-Speicher.
// Die Cache-Namen müssen deshalb je App eindeutig sein (hier „griffbrett-…“).

const DATEIEN = [
  './',
  './index.html',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png',
  './icons/icon-maskable-512.png',
  './icons/apple-touch-icon.png',
  './klang/klangsaetze.json',
];
const KLANGSAETZE = './klang/klangsaetze.json';
const KLANG_STUFE = 'sparsam';                 // Stufe, die offline mitgespeichert wird

const AKTIV = 'griffbrett-app';
const NEU = 'griffbrett-app-neu';
const STAND = './__stand'; // Zeitpunkt, zu dem der Stand geladen wurde
const LOKAL = ['localhost', '127.0.0.1'].includes(self.location.hostname);

const url = (pfad) => new URL(pfad, self.registration.scope).href;

/** Töne der Klangsätze aus der (frisch geladenen) Liste: Pfade relativ zur App. */
async function klangDateien(cache) {
  const antwort = await cache.match(url(KLANGSAETZE));
  if (!antwort) return [];
  const daten = await antwort.json();
  return (daten.saetze || [])
    .filter((satz) => satz.stufe === KLANG_STUFE)
    .flatMap((satz) => Object.values(satz.toene).map((datei) => `./klang/${satz.ordner}/${datei}`));
}

/** Lädt alle Dateien frisch in den angegebenen Cache. Wirft, wenn eine fehlt. */
async function ladeAlle(name) {
  await caches.delete(name);
  const cache = await caches.open(name);
  await Promise.all(
    DATEIEN.map(async (pfad) => {
      const antwort = await fetch(url(pfad), { cache: 'reload' });
      if (!antwort.ok) throw new Error(`${pfad}: ${antwort.status}`);
      await cache.put(url(pfad), antwort);
    })
  );
  // Töne: gleichnamige aus dem aktiven Cache übernehmen (Prüfsumme im Namen), fehlende laden
  const aktiv = name === AKTIV ? null : await caches.open(AKTIV);
  await Promise.all(
    (await klangDateien(cache)).map(async (pfad) => {
      const vorhanden = aktiv && (await aktiv.match(url(pfad)));
      if (vorhanden) return cache.put(url(pfad), vorhanden);
      const antwort = await fetch(url(pfad), { cache: 'reload' });
      if (!antwort.ok) throw new Error(`${pfad}: ${antwort.status}`);
      await cache.put(url(pfad), antwort);
    })
  );
  await cache.put(url(STAND), new Response(JSON.stringify({ geladen: new Date().toISOString() })));
  return cache;
}

async function istLeer(name) {
  if (!(await caches.has(name))) return true;
  return !(await (await caches.open(name)).match(url('./index.html')));
}

/** Vergleicht zwei Caches inhaltlich (ohne den Zeitstempel): App-Dateien und Töne der Klangsätze. */
async function unterscheiden(a, b) {
  const [ka, kb] = await Promise.all([klangDateien(a), klangDateien(b)]);
  if (ka.length !== kb.length || ka.some((pfad) => !kb.includes(pfad))) return true;   // andere Töne: Namen genügen
  for (const pfad of DATEIEN) {
    const [x, y] = await Promise.all([a.match(url(pfad)), b.match(url(pfad))]);
    if (!x || !y) return true;
    const [tx, ty] = await Promise.all([x.arrayBuffer(), y.arrayBuffer()]);
    if (tx.byteLength !== ty.byteLength) return true;
    const ux = new Uint8Array(tx);
    const uy = new Uint8Array(ty);
    for (let i = 0; i < ux.length; i++) if (ux[i] !== uy[i]) return true;
  }
  return false;
}

/** Wartender neuer Stand → wird zum aktiven (nur beim Start der App aufgerufen). */
async function uebernehmeNeu() {
  if (!(await caches.has(NEU))) return;
  const neu = await caches.open(NEU);
  if (!(await neu.match(url(STAND)))) return; // unvollständig
  await caches.delete(AKTIV);
  const aktiv = await caches.open(AKTIV);
  for (const anfrage of await neu.keys()) await aktiv.put(anfrage, await neu.match(anfrage));
  await caches.delete(NEU);
}

self.addEventListener('install', (event) => {
  event.waitUntil(
    (async () => {
      // Erste Installation: direkt in den aktiven Cache. Sonst (neue sw.js) als wartendes Update.
      if (await istLeer(AKTIV)) await ladeAlle(AKTIV);
      else await ladeAlle(NEU).catch(() => caches.delete(NEU));
      await self.skipWaiting();
    })()
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(self.clients.claim());
});

// Die Seite schickt nach dem Start „pruefen“: neuen Stand im Hintergrund laden und bereitlegen.
self.addEventListener('message', (event) => {
  if (event.data?.art !== 'pruefen') return;
  event.waitUntil(
    (async () => {
      try {
        const kandidat = await ladeAlle(NEU + '-pruefung');
        const aktiv = await caches.open(AKTIV);
        if (await unterscheiden(kandidat, aktiv)) {
          await caches.delete(NEU);
          const neu = await caches.open(NEU);
          for (const anfrage of await kandidat.keys()) await neu.put(anfrage, await kandidat.match(anfrage));
        }
      } catch (e) {
        console.warn('Update-Prüfung fehlgeschlagen:', e);
      } finally {
        await caches.delete(NEU + '-pruefung');
      }
    })()
  );
});

self.addEventListener('fetch', (event) => {
  const anfrage = event.request;
  if (anfrage.method !== 'GET' || !anfrage.url.startsWith(self.registration.scope)) return;

  if (anfrage.mode === 'navigate') {
    event.respondWith(
      (async () => {
        if (!LOKAL) await uebernehmeNeu(); // neuer Stand nur beim Start der App
        return liefere(url('./index.html'), anfrage);
      })()
    );
    return;
  }
  event.respondWith(liefere(anfrage.url.split('#')[0].split('?')[0], anfrage));
});

async function liefere(schluessel, anfrage) {
  const aktiv = await caches.open(AKTIV);
  if (LOKAL) {
    try {
      const antwort = await fetch(anfrage);
      if (antwort.ok) aktiv.put(schluessel, antwort.clone());
      return antwort;
    } catch {
      return (await aktiv.match(schluessel)) || Response.error();
    }
  }
  const gespeichert = await aktiv.match(schluessel);
  if (gespeichert) return gespeichert;
  try {
    const antwort = await fetch(anfrage);
    if (antwort.ok) aktiv.put(schluessel, antwort.clone()); // vergessene Datei nachträglich merken
    return antwort;
  } catch {
    return Response.error();
  }
}
