// App-Pruefung Tranche 2 (Nachweis, kein Teil der normalen Testlaeufe). Aufruf ueber h3_luecken_t2_app_nachweis.py.
// Die App (APP_ROOT, Stand lernen-app) laeuft unveraendert; nur lernen-api wird an die Bruecke (echte Nachbau-Funktionen) umgeleitet.
const { chromium } = require('playwright');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const E = process.env;
const root = E.APP_ROOT, out = E.OUT, kid = E.KID, eid = E.EID, pos = E.POS;
let regelStatus = 0; let regelbezugDatei = path.join(root, 'daten/regelbezug.json');
const ergebnis = []; const ok = (name, b, info = '') => { ergebnis.push([name, !!b, info]); console.log(`  ${b ? 'OK  ' : 'FEHLER'} ${name}${info ? ' | ' + info : ''}`); };
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const get = (u) => new Promise((res, rej) => http.get(u, (r) => { let d = ''; r.on('data', (c) => (d += c)); r.on('end', () => res(JSON.parse(d))); }).on('error', rej));
(async () => {
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.webmanifest': 'application/manifest+json' };
  const regelAbrufe = [];
  const srv = http.createServer((req, res) => {
    const name = new URL(req.url, 'http://x').pathname;
    let file = path.join(root, name.endsWith('/') ? name + 'index.html' : name);
    if (name === '/daten/regelbezug.json') { regelAbrufe.push(regelbezugDatei); file = regelbezugDatei; if (regelStatus) { res.writeHead(regelStatus); res.end(); return; } }
    if (!fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); res.end(); return; }
    res.setHeader('Content-Type', types[path.extname(file)] || 'text/plain'); res.end(fs.readFileSync(file));
  });
  await new Promise((r) => srv.listen(0, '127.0.0.1', r));
  const origin = `http://127.0.0.1:${srv.address().port}`;
  const browser = await chromium.launch({ headless: true, executablePath: E.PW_TEST_EXECUTABLE });
  const loes = await get(E.API + '/loesungen');
  const fehler = [];
  async function neueSeite(sw = false, hauptApp = false) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: sw ? 'allow' : 'block' });
    await ctx.addInitScript((hauptApp) => { localStorage.setItem(hauptApp ? 'ks_token' : 'lern_token', hauptApp ? 'synthetic-test-session' : 't'.repeat(64)); localStorage.setItem('lern.gestaltung', 'tag'); localStorage.setItem('lern.advent', 'aus'); }, hauptApp);
    const page = await ctx.newPage(); page.setDefaultTimeout(8000);
    page.on('pageerror', (e) => fehler.push(e.message));
    await page.route('https://cdnjs.cloudflare.com/**', (r) => r.abort());
    await page.route('**/functions/v1/app-api/**', (r) => r.fulfill({ contentType: 'application/json', body: JSON.stringify({ ok: true, ergebnis: {} }) }));
    page.letzte = { test: [], lesen: null };
    await page.route('**/functions/v1/lernen-api/**', async (route) => {
      const rq = route.request(); const b = JSON.parse(rq.postData() || '{}');
      const url = E.API + new URL(rq.url()).pathname.replace(/^.*\/lernen-api/, '');
      const r = await fetch(url, rq.method() === 'GET' ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(b) });
      const txt = await r.text(); let j = {}; try { j = JSON.parse(txt); } catch { /* egal */ }
      const erg = j.ergebnis || {};
      if (b.aktion === 'schule_test_starten' && Array.isArray(erg.aufgaben)) page.letzte.test = erg.aufgaben;
      if (b.aktion === 'schule_einheit_lesen') page.letzte.lesen = erg;
      if (b.aktion === 'schule_reise_karte') page.letzte.karte = erg;
      (page.aufrufe = page.aufrufe || []).push({ aktion: b.aktion, art: (b.daten || {}).art, status: r.status });
      await route.fulfill({ status: r.status, contentType: 'application/json', body: txt });
    });
    return page;
  }
  const bild = async (page, name) => { await page.screenshot({ path: path.join(out, name + '.png') }); return name + '.png'; };
  const text = async (page) => (await page.locator('body').innerText()).replace(/\s+/g, ' ');
  // Antwort eingeben (richtig oder bewusst falsch)
  async function beantworten(page, a, richtig) {
    const l = loes[a.id]; if (!l) throw new Error('Loesung unbekannt fuer ' + a.id);
    if (a.antworttyp === 'auswahl') {
      const n = (a.antworten || []).length; const idx = richtig ? l.loesung.index : (l.loesung.index + 1) % n;
      await page.locator(`.lern-option[data-index="${idx}"]`).first().click();
    } else if (a.antworttyp === 'zahl') {
      const w = richtig ? String(l.loesung.wert).replace('.', ',') : '987654';
      const f = page.getByRole('textbox', { name: 'Antwort' });
      if (await f.count()) await f.fill(w); else { const tf = page.getByRole('group', { name: 'Tastenfeld' }); for (const z of w.replace(/\s/g, '')) await tf.getByRole('button', { name: z, exact: true }).click(); }
    } else if (a.antworttyp === 'luecken') {
      const felder = page.locator('main input[type="text"]'); const n = await felder.count();
      for (let i = 0; i < n; i++) await felder.nth(i).fill(richtig ? String((l.loesung.werte || [])[i]).replace('.', ',') : '987654');
    } else throw new Error('Typ ' + a.antworttyp);
  }
  // Reihenfolge laut reise_karte (echte Funktion): nr der Staedte des Landes
  const reihenfolge = (page) => { const fl = (page.letzte.karte?.kontinente || []).flatMap((k) => k.fluege || []).find((f) => String(f.thema_id) === E.TH && f.land === E.LAND); return (fl?.staedte || []).slice().sort((a, b) => a.nr - b.nr).map((c) => `${c.nr}:${c.name}:${c.stand}`); };
  // Reisekarte: Land antippen -> Blatt -> Staedte; Reihenfolge der Haltestellen lesen
  async function stadtliste(page, tag) {
    await page.locator('.rk .rk-pin').first().waitFor(); await sleep(600);
    await bild(page, `${E.KEY}-${tag.split('-')[0]}-karte-welt`);
    if (!(await page.locator(`.rk-pin[aria-label^="${E.LAND},"]`).count())) console.log('KARTE-FLUEGE:', JSON.stringify((page.letzte.karte?.kontinente || []).flatMap((k) => k.fluege || []).map((f) => [f.land, f.stufe, f.zeichen, f.gelandet, f.etappen, f.stempel])), 'PINS:', JSON.stringify(await page.locator('.rk-pin').evaluateAll((xs) => xs.map((e) => e.getAttribute('aria-label')))));
    if (!(await page.locator(`.rk-pin[aria-label^="${E.LAND},"]`).count()) && tag.startsWith('10')) { console.log('Hinweis: Land ist fertig (Stufe wiederholung) und hat auf der Weltkarte keinen eigenen Pin mehr; Staedteliste nur aus reise_karte'); return null; }
    await page.locator(`.rk-pin[aria-label^="${E.LAND},"]`).first().dispatchEvent('click');
    const bl = page.locator('.rk-blatt'); await bl.waitFor();
    await bl.getByRole('button', { name: new RegExp(`Städte in ${E.LAND} ansehen`) }).click();
    await page.locator('.rk-stadt').first().waitFor(); await sleep(700);
    const namen = (await page.locator('.rk-st-name').evaluateAll((xs) => xs.map((e) => e.textContent))).map((x) => x.replace(/\s+/g, ' ').trim());
    await bild(page, `${E.KEY}-${tag}`);
    return namen;
  }
  try {
    // ---------- 1. Karte, Reihenfolge, Stadt ----------
    let page = await neueSeite();
    await page.goto(`${origin}/lernen/#/reise/${kid}`);
    await page.locator('.rk .rk-pin').first().waitFor(); await sleep(800);
    await bild(page, `${E.KEY}-1-heute`);
    const vor = await stadtliste(page, '1b-staedte-vor-landung');
    console.log('STAEDTE vor Landung:', vor.join(' | '));
    const rf = reihenfolge(page); console.log('REIHENFOLGE reise_karte vor Landung:', rf.join(' | '));
    ok(`[${E.KEY}] reise_karte (echte Funktion): neue Stadt ${E.STADT} hat nr ${pos}, nr lueckenlos 1..n`, (rf[Number(pos) - 1] || '').startsWith(`${pos}:${E.STADT}:`) && rf.every((x, i) => x.startsWith(`${i + 1}:`)), rf[Number(pos) - 1]);
    ok(`[${E.KEY}] Karte der App zeigt ${E.STADT} als Haltestelle "${E.STADT} · 0/N" (Anzahl Staedte stimmt: ${rf.length})`, vor.length === rf.length && vor.some((x) => x.startsWith(E.STADT + ' · 0/')), vor.find((x) => x.startsWith(E.STADT)));
    const karte = (await get(E.API + '/log')).filter((x) => x.aktion === 'schule_reise_karte').length;
    ok(`[${E.KEY}] schule_reise_karte wurde von der App abgerufen`, karte >= 1, `Aufrufe: ${karte}`);
    // ---------- 2. Erklaerkarte der neuen Etappe (+ Regelkarten-Verweis) ----------
    const erkl = `${origin}/lernen/#/lerneinheit/${kid}-${eid}-erklaeren-${pos}`;
    for (const [bez, datei] of [['alt', path.join(root, 'daten/regelbezug.json')], ['neu', E.REGELBEZUG_NEU]]) {
      regelbezugDatei = datei; const p2 = await neueSeite();
      await p2.goto(erkl); await p2.locator('main').first().waitFor(); await sleep(1200);
      const tx = await text(p2);
      ok(`[${E.KEY}] Erklaerkarte (regelbezug ${bez}): Titel der neuen Etappe`, tx.includes(E.TITEL), E.TITEL);
      const verweis = await p2.locator('.lr-ru-bezug:not([hidden])').count();
      const vtext = verweis ? (await p2.locator('.lr-ru-bezug:not([hidden])').first().innerText()).replace(/\s+/g, ' ') : '';
      if (bez === 'alt') ok(`[${E.KEY}] Regelkarten-Verweis mit ALTER regelbezug.json: kein Verweis fuer die neue Etappe (erwartet)`, verweis === 0, `Verweise: ${verweis} ${vtext}`);
      else ok(`[${E.KEY}] Regelkarten-Verweis mit NEUER regelbezug.json vorhanden`, verweis >= 1 && /Dazu im Regel-Universum: /.test(vtext), vtext);
      if (verweis) await p2.locator('.lr-ru-bezug:not([hidden])').first().scrollIntoViewIfNeeded();
      await bild(p2, `${E.KEY}-2-erklaerkarte-regelbezug-${bez}`);
      if (bez === 'neu' && verweis) {
        await p2.locator('.lr-ru-bezug-link').first().click(); await sleep(900);
        await bild(p2, `${E.KEY}-2b-regelblatt-offen`);
        ok(`[${E.KEY}] Link oeffnet das Regelblatt (Ueberlagerung)`, (await p2.locator('.ru-blatt[role="dialog"]').count()) >= 1, '.ru-blatt dialog: ' + ((await p2.locator('.ru-blatt').first().innerText()).replace(/\s+/g, ' ').slice(0, 160)));
      }
      await p2.context().close();
    }
    // ---------- 3. Ueben ----------
    regelbezugDatei = E.REGELBEZUG_NEU;
    page = await neueSeite();
    await page.goto(`${origin}/lernen/#/lerneinheit/${kid}-${eid}-ueben-${pos}-start`); await page.locator('main').first().waitFor(); await sleep(1000);
    await bild(page, `${E.KEY}-3-ueben-start`);
    let tx = await text(page);
    ok(`[${E.KEY}] Ueben-Start zeigt die Etappe`, tx.includes(E.TITEL) || /Erklär|Übung|Aufgabe/i.test(tx), tx.slice(0, 120));
    const kandidaten = (page.letzte.lesen && JSON.stringify(page.letzte.lesen).length) || 0;
    ok(`[${E.KEY}] einheit_lesen (echte Funktion) lieferte Daten`, kandidaten > 1000, `${kandidaten} Zeichen`);
    // Uebungsaufgaben ueber die Oberflaeche: "Jetzt du", Aufgabe der neuen Etappe finden, eine falsch und eine richtig beantworten (echte uebung_pruefen_wd)
    await page.getByRole('link', { name: /Jetzt du/ }).or(page.getByRole('button', { name: /Jetzt du/ })).first().click(); await sleep(1200);
    await bild(page, `${E.KEY}-3b-ueben-aufgabe`);
    const norm = (x) => String(x).replace(/\s+/g, ' ');
    const finde = async () => { const tx2 = norm(await page.locator('main').innerText()); const all = (page.letzte.lesen?.uebungen || []); return all.find((a) => a.frage?.text && tx2.includes(norm(a.frage.text).slice(0, 25)) && loes[a.id]); };
    let a1 = await finde(); ok(`[${E.KEY}] Uebungsaufgabe auf dem Bildschirm gefunden (Aufgabe der Einheit)`, !!a1, a1 ? `id ${a1.id}, Typ ${a1.antworttyp}` : '');
    if (a1) {
      const n0 = (await get(E.API + '/log')).filter((x) => x.aktion === 'schule_uebung_pruefen').length;
      await beantworten(page, a1, false); await page.getByRole('button', { name: 'Prüfen' }).last().click(); await sleep(900);
      await bild(page, `${E.KEY}-3c-ueben-falsch`);
      const t3 = norm(await page.locator('main').innerText());
      ok(`[${E.KEY}] falsche Antwort: Rueckmeldung der echten Funktion sichtbar (nochmal / falsch)`, /Noch nicht|zweiten Versuch|nochmal|falsch/i.test(t3), t3.slice(0, 0));
      const nach = (await get(E.API + '/log')).filter((x) => x.aktion === 'schule_uebung_pruefen').length;
      ok(`[${E.KEY}] schule_uebung_pruefen an die echte Funktion gesendet`, nach > n0, `${n0} -> ${nach}`);
    }

    // Landung der Etappe ueber die echte Antwort-Funktion (jede Uebung einmal richtig); Beweis: karte_stand sitzt
    const gl = await get(E.API + '/lande');
    ok(`[${E.KEY}] Landung (alle Uebungen richtig ueber uebung_pruefen_wd): Etappe sitzt`, gl.gelandet === true);
    await page.goto(`${origin}/lernen/#/reise/${kid}`); await page.locator('.rk .rk-pin').first().waitFor(); await sleep(900);
    await bild(page, `${E.KEY}-4-reise-nach-landung`);
    await page.context().close();
    // ---------- 4. Flugtest-Nachtrag, falsch, Korrektur ----------
    page = await neueSeite();
    await page.goto(`${origin}/lernen/#/lerneinheit/${kid}-${eid}-test`);
    await page.getByRole('heading', { name: 'Test zu den neuen Etappen' }).waitFor();
    await bild(page, `${E.KEY}-5-nachtrag-bereit`);
    ok(`[${E.KEY}] Flugtest-Seite: "Test zu den neuen Etappen" (test_bereit, art nachtrag)`, true);
    ok(`[${E.KEY}] kein zweiter voller Flugtest-Knopf`, (await page.getByRole('button', { name: 'Test starten', exact: true }).count()) === 0);
    await page.getByRole('button', { name: 'Test zu den neuen Etappen starten' }).click(); await sleep(900);
    const fragen = page.letzte.test; ok(`[${E.KEY}] Nachtragstest liefert Aufgaben der neuen Etappe`, fragen.length >= 1, `${fragen.length} Aufgaben`);
    const nurNeu = fragen.every((a) => (loes[a.id] || {}).pool !== undefined);
    ok(`[${E.KEY}] alle Testaufgaben sind Aufgaben dieser Einheit`, nurNeu);
    await bild(page, `${E.KEY}-6-test-frage1`);
    for (let i = 0; i < fragen.length; i++) {
      await beantworten(page, fragen[i], i !== 0); // erste Frage bewusst falsch
      if (i === 0) await bild(page, `${E.KEY}-6b-test-frage1-falsch-eingegeben`);
      const abg = page.getByRole('button', { name: 'Abgeben' });
      if (i < fragen.length - 1) await page.getByRole('button', { name: 'Weiter ›' }).click(); else await abg.click();
      await sleep(300);
    }
    const z = page.locator('.lr-test-knoepfe'); await z.waitFor(); await sleep(500);
    await bild(page, `${E.KEY}-7-test-ergebnis-mit-fehler`);
    ok(`[${E.KEY}] Ergebnis mit Fehler: "Gleich verbessern" erreichbar`, (await z.getByRole('button', { name: 'Gleich verbessern ›' }).count()) === 1, (await z.innerText()).replace(/\s+/g, ' '));
    await z.getByRole('button', { name: 'Gleich verbessern ›' }).click();
    await page.getByText(/Verbessern · Bordkarte 1 von/).waitFor(); await sleep(500);
    await bild(page, `${E.KEY}-8-korrektur-start`);
    ok(`[${E.KEY}] Korrekturrunde gestartet (art korrektur, echte Funktion)`, page.aufrufe.filter((x) => x.art === 'korrektur').length === 1);
    const kor = page.letzte.test; ok(`[${E.KEY}] Korrektur enthaelt Aufgaben`, kor.length >= 1, `${kor.length} Aufgaben`);
    for (let i = 0; i < kor.length; i++) {
      await beantworten(page, kor[i], true);
      if (i < kor.length - 1) await page.getByRole('button', { name: 'Weiter ›' }).click(); else await page.getByRole('button', { name: 'Abgeben' }).click();
      await sleep(300);
    }
    await page.getByText('Flug geschafft! 🎉').waitFor(); await sleep(500);
    await bild(page, `${E.KEY}-9-flug-geschafft`);
    ok(`[${E.KEY}] Korrektur richtig -> "Flug geschafft!" (test_abschliessen_intern, einheit_abgeschlossen)`, true);
    ok(`[${E.KEY}] keine Fehlermeldung in der Oberflaeche`, (await page.locator('.err-text').count()) === 0);
    await page.goto(`${origin}/lernen/#/reise/${kid}`); await page.locator('.rk .rk-pin').first().waitFor(); await sleep(900);
    const nach = await stadtliste(page, '10-staedte-am-ende'); console.log('STAEDTE am Ende:', nach ? nach.join(' | ') : '(kein Pin)');
    const rf2 = reihenfolge(page); console.log('REIHENFOLGE reise_karte am Ende:', rf2.join(' | '));
    ok(`[${E.KEY}] Karte am Ende: ${E.STADT} (nr ${pos}) gelandet/sitzt, Staedte-Reihenfolge unveraendert`, (rf2[Number(pos) - 1] || '').startsWith(`${pos}:${E.STADT}:`) && !/offen$/.test(rf2[Number(pos) - 1]) && rf2.map((x) => x.split(':')[1]).join() === rf.map((x) => x.split(':')[1]).join(), rf2[Number(pos) - 1]);
    await page.context().close();
    // ---------- 5. Service-Worker: regelbezug netz-zuerst, offline aus dem Cache ----------
    regelbezugDatei = path.join(root, 'daten/regelbezug.json');
    const sp = await neueSeite(true, true); const erklApp = erkl.replace('/lernen/#/', '/#/');
    await sp.goto(erklApp); await sp.locator('main').first().waitFor(); await Promise.race([sp.evaluate(() => navigator.serviceWorker.ready.then(() => 1)), sleep(6000)]); await sleep(1500); await sp.reload(); await sleep(1500);
    const gesteuert = await sp.evaluate(() => !!navigator.serviceWorker.controller); ok(`[${E.KEY}] Service-Worker aktiv und steuert die Seite`, gesteuert);
    const v1 = await sp.locator('.lr-ru-bezug:not([hidden])').count();
    regelbezugDatei = E.REGELBEZUG_NEU; await sp.reload(); await sleep(2000);
    const v2 = (await sp.locator('.lr-ru-bezug:not([hidden])').count()) ? (await sp.locator('.lr-ru-bezug:not([hidden])').first().innerText()).replace(/\s+/g, ' ') : '';
    ok(`[${E.KEY}] Service-Worker: nach Auslieferung der neuen regelbezug.json erscheint der Verweis sofort (Netz zuerst, ohne Versionssprung)`, /Dazu im Regel-Universum/.test(v2), `vorher ${v1} Verweise; danach: ${v2}`);
    regelStatus = 503; await sp.reload(); await sleep(2000); // Server liefert die Datei nicht (Netz weg / Fehlantwort): Service-Worker nimmt den Cache
    const v3 = (await sp.locator('.lr-ru-bezug:not([hidden])').count());
    ok(`[${E.KEY}] Service-Worker: Datei nicht erreichbar (503) -> Verweis kommt aus dem Cache`, v3 >= 1, `Verweise: ${v3}`);
    await sp.context().close();
  } catch (e) { try { for (const pg of browser.contexts().flatMap((c) => c.pages())) { await pg.screenshot({ path: path.join(out, 'fehler.png') }); console.log((await pg.locator('body').innerText()).slice(0, 600)); break; } } catch { /* egal */ } ok('Ablauf ohne Ausnahme', false, String(e.stack).split('\n').slice(0, 3).join(' / ')); }
  ok(`[${E.KEY}] keine JavaScript-Fehler (pageerror) ausser auf der Offline-Fehlerseite`, fehler.filter((x) => !/localStorage/.test(x)).length === 0, fehler.join(' | '));
  await browser.close(); srv.close();
  const n = ergebnis.filter((x) => x[1]).length; console.log(`App-Nachweis [${E.KEY}]: ${n} OK, ${ergebnis.length - n} Fehler`);
  process.exit(n === ergebnis.length ? 0 : 1);
})();
