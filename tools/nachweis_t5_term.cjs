#!/usr/bin/env node
// Nachweis zur Technikprüfung T5_TERM: Lücken-Aufgaben mit dem echten Render- und Auswertungscode der App (lernAufgabe in lernen.js, geladen über
// index.html) im lokalen Chromium (Playwright) nachstellen. Liest nur, ändert nichts. Wird von tools/nachweis_t5_term.py aufgerufen:
//   node tools/nachweis_t5_term.cjs EINGABE.json AUSGABE.json [--regel-a]
// --regel-a: Simulation von Weg (a) – der Browser bekommt lernen.js NUR IN DER LEITUNG mit einer engeren lernIstTermVorlage (Datei bleibt unverändert):
//   Term nur, wenn jeder Buchstabe direkt nach einem □ steht (oder nach Buchstabe/Hochzahl) und kein „−“ unmittelbar vor einem □ steht.
// EINGABE: [{ schluessel, gruppe ('gemeldet' | 'gegenprobe'), pool, schablone, soll: [Zahlen], aufgabe: <Aufgabe wie die App sie vom Server bekommt> }]
// AUSGABE: je Aufgabe { schluessel, gruppe, pool, schablone, soll, felder, tasten, hinweis, eingabezeile, varianten: [{ name, text, werte, fehler, server, passt }] }
// Pro Aufgabe wird für jede Schreibweise eine NEUE Bordkarte gebaut, die Eingabe ins sichtbare Feld getippt (Playwright fill = echte input-Ereignisse),
// dann auf.antwort() gelesen (das ist exakt der Wert, den „Prüfen“ als antwort an schule_uebung_pruefen schickt, lernen.js Zeile „const w = auf.antwort()“)
// und mit einem Nachbau von schule.antwort_bewerten (Lücken: Leerraum raus, − → -, führendes +, nur ganze Zahlen, Zahlenvergleich) bewertet.
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');

const WURZEL = path.resolve(__dirname, '..');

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

// ---- im Browser ----
// Karte bauen, Felder lesen (wie kinderansicht.cjs)
function bauen({ a, opts }) {
  const sichtbar = (e) => !!e && e.getClientRects().length > 0 && getComputedStyle(e).visibility !== 'hidden' && !e.closest('[hidden]');
  let buehne = document.getElementById('nachweis-buehne');
  if (!buehne) {
    document.body.innerHTML = '';
    buehne = document.createElement('main'); buehne.id = 'nachweis-buehne'; buehne.className = 'lern'; buehne.style.cssText = 'padding:12px;max-width:420px;background:#fff';
    document.body.append(buehne);
  }
  buehne.innerHTML = '';
  const karte = document.createElement('div'); karte.className = 'card'; buehne.append(karte);
  const auf = lernAufgabe(a, null, opts); karte.append(auf.node); window.__auf = auf;
  const n = auf.node;
  const felder = [...n.querySelectorAll('input')].filter(sichtbar).map((x) => ({
    art: x.type === 'radio' ? 'auswahl' : x.classList.contains('lern-term') ? 'term' : x.classList.contains('lern-zahlfeld') ? 'bedingung'
      : x.classList.contains('lern-luecke') ? 'luecke' : x.classList.contains('lern-eingabe') ? 'zahl/text' : x.type,
    beschriftung: x.getAttribute('aria-label'), platzhalter: x.getAttribute('placeholder') || null }));
  const zeile = n.querySelector('.lern-lueckenzeile');
  let eingabezeile = null;
  if (zeile) { const k = zeile.cloneNode(true); k.querySelectorAll('input').forEach((x) => x.replaceWith('[ ]')); eingabezeile = k.textContent.replace(/\s+/g, ' ').trim(); }
  return {
    felder, eingabezeile,
    tasten: [...n.querySelectorAll('.lern-tasten button')].filter(sichtbar).map((b) => b.textContent),
    hinweis: [...n.querySelectorAll(':scope > p.small.muted')].filter(sichtbar).map((p) => p.textContent.trim()).join(' | ') || null,
    termVorlage: lernIstTermVorlage(a.frage?.schablone),
  };
}
function lesen() {
  const w = window.__auf.antwort();
  return { werte: w && w.werte ? w.werte : null, antwort: w, fehler: window.__auf.fehlerText() };
}
function zahlText(n) { return lernZahlText(n); }

// ---- Schreibweisen ----
const fuellen = (s, w) => { const st = String(s).split('□'); return st.map((t, i) => t + (i < st.length - 1 ? w[i] : '')).join(''); };
function varianten(s, soll, term) {
  const w = soll.map(zahlText);
  const v = [];
  const neu = (name, text) => { if (text && !v.some((x) => x.text === text)) v.push({ name, text }); };
  if (term) {
    const gefuellt = (typeof lernVorlageFuellen === 'function') ? lernVorlageFuellen(s, w) : fuellen(s, w);   // so stellt es die Technikprüfung (und die Vorbelegung der App) her
    neu('Schablone gefüllt', gefuellt);
    neu('ohne Leerzeichen', gefuellt.replace(/\s+/g, ''));
    neu('ASCII (^2, -, ohne Leerzeichen)', gefuellt.replace(/²/g, '^2').replace(/³/g, '^3').replace(/−/g, '-').replace(/\s+/g, ''));
    neu('ASCII mit Leerzeichen', gefuellt.replace(/²/g, '^2').replace(/³/g, '^3').replace(/−/g, '-'));
    // gekürzt: Koeffizient 1 weglassen, 0-Glieder weglassen (so schreibt man Terme meistens)
    let k = gefuellt.replace(/\s+/g, '');
    k = k.replace(/(^|[+−-])1(?=[a-z(])/g, '$1').replace(/[+−-]0[a-z²³]*(?![\d,a-z²³])/g, '').replace(/^\+/, '');
    if (!/^[+−-]?0/.test(k) || k === '0') neu('gekürzt (1x→x, 0-Glieder weg)', k);
    // natürlich: „− □“ mit negativem Wert wird „+ Betrag“ („(x − −1)“ schreibt niemand), dann gekürzt
    const st = s.split('□'); let nat = '';
    st.forEach((t, i) => { nat += t; if (i < st.length - 1) { const v = soll[i]; if (v < 0 && /[−-]\s*$/.test(nat)) { nat = nat.replace(/[−-](\s*)$/, '+$1'); nat += zahlText(-v); } else nat += zahlText(v); } });
    nat = nat.replace(/\+ ?[−-]/g, '− ').replace(/\s+/g, '').replace(/(^|[+−-])1(?=[a-z(])/g, '$1').replace(/[+−-]0[a-z²³]*(?![\d,a-z²³])/g, '').replace(/^\+/, '');
    neu('natürlich geschrieben (Vorzeichen aufgelöst, gekürzt)', nat);
    if (/−/.test(s)) neu('„−“ der Schablone durch „+“ ersetzt', fuellen(s.replace(/−/g, '+'), w).replace(/\s+/g, ''));
    neu('nur Zahlen, Leerzeichen', w.join(' '));
    neu('nur Zahlen, Semikolon', w.join('; '));
    neu('nur Zahlen, „und“', w.join(' und '));
  } else {
    neu('Soll-Zahlen', null);
  }
  return v;
}

// ---- Nachbau von schule.antwort_bewerten (Lücken) ----
function serverLuecken(werte, soll) {
  if (!Array.isArray(werte) || werte.length !== soll.length) return { klasse: 'format', hinweis: 'Bitte fülle alle Felder aus.' };
  let ok = true;
  for (let i = 0; i < soll.length; i++) {
    let s = String(werte[i] ?? '').replace(/[\s  ]/g, '').replace(/[−–]/g, '-');
    if (s.startsWith('+')) s = s.slice(1);
    if (s === '') return { klasse: 'format', hinweis: 'Bitte fülle alle Felder aus. Fehlt ein Glied, trage 0 ein.' };
    if (/[.,]/.test(s)) return { klasse: 'format', hinweis: 'In jedes Feld gehört eine ganze Zahl mit Vorzeichen' };
    if (!/^-?\d+$/.test(s)) return { klasse: 'format', hinweis: 'In jedes Feld gehört eine ganze Zahl mit Vorzeichen' };
    if (Number(s) !== Number(soll[i])) ok = false;
  }
  return { klasse: ok ? 'richtig' : 'falsch' };
}

async function main() {
  const [ein, aus, opt] = process.argv.slice(2);
  const liste = JSON.parse(fs.readFileSync(ein, 'utf8'));
  const { chromium } = require(path.join(WURZEL, 'node_modules/playwright'));
  const srv = await server();
  const browser = await chromium.launch({ headless: true, ...(process.env.PW_TEST_EXECUTABLE ? { executablePath: process.env.PW_TEST_EXECUTABLE } : {}) });
  const out = [];
  try {
    const page = await browser.newPage({ viewport: { width: 420, height: 900 } });
    const seitenfehler = [];
    page.on('pageerror', (e) => seitenfehler.push(e.message));
    await page.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => r.abort());   // nur lokal
    if (opt === '--regel-a') {
      await page.route(/\/lernen\.js(\?.*)?$/, async (route) => {
        const q = fs.readFileSync(path.join(WURZEL, 'lernen.js'), 'utf8');
        const alt = /const lernIstTermVorlage = \(schablone\) => \{[^\n]*\};/;
        if (!alt.test(q)) throw new Error('lernIstTermVorlage nicht gefunden');
        const neu = q.replace(alt, "const lernIstTermVorlage = (schablone) => { const t = String(schablone || ''); return /[a-z]/.test(t) && /^[\\s□+\\-−·()a-z²³]*$/.test(t) && !/(^|[^□a-z²³])[a-z]/.test(t) && !/[−-]\\s*□/.test(t); };");
        await route.fulfill({ status: 200, contentType: 'text/javascript', body: neu });
      });
    }
    await page.goto(`http://127.0.0.1:${srv.address().port}/index.html`);
    await page.waitForFunction(() => typeof lernAufgabe === 'function', null, { timeout: 20000 });
    for (const x of liste) {
      const opts = ['uebung', 'bonus', 'expedition'].includes(x.pool) ? { tasten: true } : {};
      const sicht = await page.evaluate(bauen, { a: x.aufgabe, opts });
      const r = { schluessel: x.schluessel, gruppe: x.gruppe, pool: x.pool, schablone: x.schablone, soll: x.soll, ...sicht, varianten: [] };
      const termFeld = sicht.felder.length === 1 && sicht.felder[0].art === 'term';
      // Schreibweisen im Browser erzeugen (nutzt lernVorlageFuellen/lernZahlText der App)
      let vs = await page.evaluate(({ s, soll, term, fn }) => new Function('return ' + fn)()(s, soll, term), { s: x.schablone, soll: x.soll, term: termFeld,
        fn: `(function(){ const zahlText = ${zahlText.toString()}; const fuellen = ${fuellen.toString()}; return ${varianten.toString()}; })()` });
      if (!termFeld) {
        const ok = sicht.felder.length === x.soll.length;
        vs = [{ name: 'Soll-Zahlen je Feld', text: x.soll.map((n) => String(n).replace('-', '−')).join(' | ') }];
        if (x.soll.some((n) => n < 0)) vs.push({ name: 'Soll-Zahlen je Feld, ASCII-Minus', text: x.soll.map((n) => String(n)).join(' | ') });
        r.felderZahl = ok;
      }
      for (const v of vs) {
        await page.evaluate(bauen, { a: x.aufgabe, opts });
        const eing = page.locator('#nachweis-buehne input:not([type=radio])');
        const n = await eing.count();
        if (termFeld) await eing.nth(0).fill(v.text);
        else { const teile = v.text.split(' | '); for (let i = 0; i < n && i < teile.length; i++) await eing.nth(i).fill(teile[i]); }
        const l = await page.evaluate(lesen);
        const srv_ = l.werte ? serverLuecken(l.werte, x.soll) : { klasse: 'app-lehnt-ab' };
        r.varianten.push({ name: v.name, text: v.text, werte: l.werte, fehler: l.fehler, server: srv_.klasse, passt: srv_.klasse === 'richtig' });
      }
      out.push(r);
    }
    if (seitenfehler.length) out.push({ seitenfehler: [...new Set(seitenfehler)].slice(0, 5) });
  } finally { await browser.close(); srv.close(); }
  fs.writeFileSync(aus, JSON.stringify(out));
  console.log(`${out.length} Einträge -> ${aus}`);
}
main().catch((e) => { console.error(e); process.exit(1); });
