#!/usr/bin/env node
// Kinderansicht (Werkstatt 1295/1297): erzeugt für eine Liste von Aufgaben die Fassung, die das Kind in der App wirklich sieht – mit dem echten
// Render-Code der App (lernAufgabe in lernen.js, geladen über index.html) im lokalen Chromium (Playwright). Liest nur, ändert nichts.
//
// Aufruf:  node tools/kinderansicht.cjs --schluessel T:funktionen.linear#14,T:funktionen.linear#28 [Optionen]
//          node tools/kinderansicht.cjs --liste datei.txt            (ein Schlüssel je Zeile)
//          node tools/kinderansicht.cjs --thema funktionen.linear [--lernziel ablesen] [--quelle thema] [--pool uebung] [--je-vorlage] [--grenze 50]
// Optionen: --aus VERZEICHNIS (Vorgabe inhalte/aufgabenpruefung/erzeugt/kinderansicht)  --fotos (Bildschirmfoto je Aufgabe)
//           --modus uebung|test (Vorgabe: je Pool – Übung/Bonus/Expedition mit Tastenfeld wie im Flug, Test-Vorräte ohne)
//           --stellen (Zahlfelder als Stellenwert-Kacheln wie in Klasse 5/6)
//           --mit-gesperrten (bei --thema: auch live gesperrte Aufgaben; Vorgabe: auslassen, die Zahl steht auf stderr; --schluessel/--liste filtern nie)
// Browser: PW_TEST_EXECUTABLE=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome (wie die Tests); node_modules mit playwright im Repo-Wurzelordner.
//
// Ausgabe <aus>/blind.jsonl – je Aufgabe eine Zeile, OHNE Lösung und Lösungsweg (für den Blindleser):
//   { nr, schluessel, hash, thema, lernziel, pool, sicht: { text, optionen[], felder: [{art, beschriftung, platzhalter}], eingabezeile, einheit,
//     tasten[], hinweis (sichtbarer Feldhinweis oder null), grafik (true/false), grafik_text, tipp: {text, wann} | null }, foto }
// Zweiter Schritt (Soll, Tipp, Lösungsweg, Grafikwerte daneben): python3 -I tools/aufgaben_register.py --soll-blatt <aus>/blind.jsonl > soll.jsonl
// Grenzen: gezeigt wird die Bordkarte allein (ohne Lernkarte, Kopf, Tastenfeld unten); im Test mischt die App die Optionen – hier stehen sie in
// Dateireihenfolge. Was die App erst nach dem Prüfen zeigt (Rückmeldung, Lösung), ist nicht Teil der Ansicht.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const { execFileSync } = require('node:child_process');

const WURZEL = path.resolve(__dirname, '..');
const TIPP_WANN = 'erst nach Knopfdruck „Tipp“ (oder als Rückmeldung nach einem Fehlversuch)';

function argumente(argv) {
  const o = { fotos: false, jeVorlage: false, stellen: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i]; const w = () => argv[++i];
    if (a === '--schluessel') o.schluessel = w().split(',').map((s) => s.trim()).filter(Boolean);
    else if (a === '--liste') o.schluessel = fs.readFileSync(w(), 'utf8').split('\n').map((s) => s.trim()).filter((s) => s && !s.startsWith('#'));
    else if (a === '--thema') o.thema = w(); else if (a === '--lernziel') o.lernziel = w(); else if (a === '--quelle') o.quelle = w();
    else if (a === '--pool') o.pool = w(); else if (a === '--grenze') o.grenze = Number(w()); else if (a === '--je-vorlage') o.jeVorlage = true;
    else if (a === '--mit-gesperrten') o.mitGesperrten = true;
    else if (a === '--aus') o.aus = w(); else if (a === '--fotos') o.fotos = true; else if (a === '--modus') o.modus = w(); else if (a === '--stellen') o.stellen = true;
    else throw new Error(`unbekannte Option ${a}`);
  }
  return o;
}

function exportiere(o) {
  const spec = o.schluessel ? { schluessel: o.schluessel } : { thema: o.thema, lernziel: o.lernziel, quelle: o.quelle, pool: o.pool, je_vorlage: o.jeVorlage, grenze: o.grenze, mit_gesperrten: !!o.mitGesperrten };
  const out = execFileSync('python3', ['-I', path.join(WURZEL, 'tools/aufgaben_register.py'), '--export'], { input: JSON.stringify(spec), encoding: 'utf8', maxBuffer: 1 << 30 });
  return JSON.parse(out);
}

function server() {
  const typen = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.webmanifest': 'application/manifest+json' };
  const s = http.createServer((req, res) => {
    const name = new URL(req.url, 'http://localhost').pathname;
    const f = path.join(WURZEL, name.endsWith('/') ? name + 'index.html' : name);
    if (!f.startsWith(WURZEL + path.sep) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.setHeader('Content-Type', typen[path.extname(f)] || 'text/plain'); res.end(fs.readFileSync(f));
  });
  return new Promise((r) => s.listen(0, '127.0.0.1', () => r(s)));
}

// Im Browser: eine Bordkarte mit dem App-Code bauen und auslesen, was sichtbar ist.
function lesenImBrowser({ a, opts }) {
  const sichtbar = (e) => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden' && !e.closest('[hidden]');
  // Brüche (lern-bruch-text: Zähler über Nenner) als „z/n“ lesen, damit der Text für den Blindleser eindeutig bleibt
  const text = (e) => {
    if (!e) return null;
    const k = e.cloneNode(true);
    const f = (x) => { const t = x.textContent.trim(); return /[ +−-]/.test(t) ? `(${t})` : t; };
    k.querySelectorAll('.lern-bruch-text').forEach((b) => { const [z, nn] = b.children; b.replaceWith(`${f(z)}/${f(nn)}`); });
    const host = document.createElement('div'); host.style.cssText = 'position:absolute;left:-9999px;width:400px'; host.append(k); document.body.append(host);
    const t = k.innerText; host.remove();
    return t.replace(/ /g, ' ').replace(/[ \t]+\n/g, '\n').trim();
  };
  let buehne = document.getElementById('kinderansicht-buehne');
  if (!buehne) {
    document.body.innerHTML = '';
    buehne = document.createElement('main'); buehne.id = 'kinderansicht-buehne'; buehne.className = 'lern';
    buehne.style.cssText = 'padding:12px;max-width:420px;background:#fff'; document.body.append(buehne);
  }
  buehne.innerHTML = '';
  const karte = document.createElement('div'); karte.className = 'card'; buehne.append(karte);
  const auf = lernAufgabe(a, null, opts); karte.append(auf.node);
  const n = auf.node;
  const frage = n.querySelector('.lern-frage');
  const radios = [...n.querySelectorAll('input[type=radio]')].filter(sichtbar).length;
  const felder = [...n.querySelectorAll('input:not([type=radio])')].filter(sichtbar).map((x) => ({
    art: x.type === 'radio' ? 'auswahl' : x.classList.contains('lern-term') ? 'term' : x.classList.contains('lern-zahlfeld') ? 'bedingung'
      : x.classList.contains('lern-luecke') ? 'luecke' : x.classList.contains('lern-eingabe') ? (a.antworttyp === 'text' ? 'text' : 'zahl') : x.type,
    beschriftung: x.getAttribute('aria-label'), platzhalter: x.getAttribute('placeholder') || null }));
  if (radios) felder.unshift({ art: 'auswahl', beschriftung: `${radios} Optionen, eine wählen`, platzhalter: null });
  const ziele = [...n.querySelectorAll('.ziel')].filter(sichtbar).length;
  if (ziele) felder.push({ art: 'markierung', beschriftung: `${ziele} Markierungen zum Antippen`, platzhalter: null });
  const zeile = n.querySelector('.lern-lueckenzeile, .lern-bruch');
  let eingabezeile = null;
  if (zeile) { const k = zeile.cloneNode(true); k.querySelectorAll('input').forEach((x) => x.replaceWith('[ ]')); eingabezeile = k.textContent.replace(/\s+/g, ' ').trim(); }
  if (n.querySelector('.lern-bruch')) eingabezeile = '[ ] / [ ] (Bruch: Zähler über Nenner)';
  const hinweise = [...n.querySelectorAll(':scope > p.small.muted')].filter(sichtbar).map(text);
  const kandidaten = [...n.querySelectorAll('.lr-bild, svg')].filter((e) => sichtbar(e) && !e.closest('.lern-option') && !e.closest('button') && !e.closest('.lern-frage'));
  const bilder = kandidaten.filter((e) => !kandidaten.some((o) => o !== e && o.contains(e)));   // nur äußerste Grafik-Elemente
  const grafikText = bilder.length ? [...new Set(bilder.map((b) => (b.tagName.toLowerCase() === 'svg' ? b.textContent : b.innerText).replace(/\s+/g, ' ').trim()))].join(' | ') : null;
  const tasten = [...n.querySelectorAll('.lern-tasten button')].filter(sichtbar).map((b) => b.textContent);
  return {
    text: text(frage),
    optionen: [...n.querySelectorAll('.lern-option')].filter(sichtbar).map(text),
    felder, eingabezeile,
    einheit: text(n.querySelector('.lern-einheit-zeichen')),
    tasten,
    hinweis: hinweise.length ? hinweise.join('\n') : null,
    grafik: bilder.length > 0,
    grafik_text: grafikText || null,
  };
}

async function main() {
  const o = argumente(process.argv.slice(2));
  if (!o.schluessel && !o.thema) { console.error('Bitte --schluessel, --liste oder --thema angeben (siehe Kopf der Datei).'); process.exit(2); }
  const aus = path.resolve(o.aus || path.join(WURZEL, 'inhalte/aufgabenpruefung/erzeugt/kinderansicht'));
  fs.mkdirSync(aus, { recursive: true });
  if (o.fotos) fs.mkdirSync(path.join(aus, 'fotos'), { recursive: true });
  const liste = exportiere(o);
  const ergebnis = await ansehen(liste, o, aus);
  fs.writeFileSync(path.join(aus, 'blind.jsonl'), ergebnis.map((x) => JSON.stringify(x)).join('\n') + '\n');
  console.log(`${ergebnis.length} Aufgaben -> ${path.relative(WURZEL, path.join(aus, 'blind.jsonl'))}` + (o.fotos ? ` (+ Fotos in ${path.relative(WURZEL, path.join(aus, 'fotos'))})` : ''));
  console.log(`Zweiter Schritt: python3 -I tools/aufgaben_register.py --soll-blatt ${path.relative(WURZEL, path.join(aus, 'blind.jsonl'))} > ${path.relative(WURZEL, path.join(aus, 'soll.jsonl'))}`);
}

// Auch für Tests: liste = Ausgabe von aufgaben_register.py --export
async function ansehen(liste, o = {}, aus = null) {
  const { chromium } = require(path.join(WURZEL, 'node_modules/playwright'));
  const srv = await server();
  const browser = await chromium.launch({ headless: true, ...(process.env.PW_TEST_EXECUTABLE ? { executablePath: process.env.PW_TEST_EXECUTABLE } : {}) });
  const fehler = [];
  try {
    const page = await browser.newPage({ viewport: { width: 420, height: 900 } });
    page.on('pageerror', (e) => fehler.push(e.message));
    await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());   // nur lokal: keine Netzabrufe
    await page.goto(`http://127.0.0.1:${srv.address().port}/index.html`);
    await page.waitForFunction(() => typeof lernAufgabe === 'function', null, { timeout: 20000 });
    const out = [];
    for (const [i, x] of liste.entries()) {
      const testVorrat = !['uebung', 'bonus', 'expedition'].includes(x.pool);
      const modus = o.modus || (testVorrat ? 'test' : 'uebung');
      const opts = modus === 'test' ? {} : { tasten: true, stellen: !!o.stellen };
      fehler.length = 0;
      const sicht = await page.evaluate(lesenImBrowser, { a: x.aufgabe, opts });
      sicht.tipp = x.aufgabe.tipp ? { text: x.aufgabe.tipp, wann: TIPP_WANN } : null;
      const z = { nr: i + 1, schluessel: x.schluessel, hash: x.hash, thema: x.thema, lernziel: x.lernziel, pool: x.pool, modus, sicht };
      if (o.fotos && aus) {
        const f = path.join('fotos', `${String(i + 1).padStart(5, '0')}.png`);
        await page.locator('#kinderansicht-buehne').screenshot({ path: path.join(aus, f) });
        z.foto = f;
      }
      if (fehler.length) z.seitenfehler = fehler.slice(0, 3);
      out.push(z);
    }
    return out;
  } finally { await browser.close(); srv.close(); }
}

module.exports = { ansehen, exportiere };
if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
