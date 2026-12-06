// Rundgang: jede Seite der Lern-App einmal mit typischen Daten öffnen – bei 390 und bei 1280 px Breite.
// Je Seite wird geprüft: keine Konsolen-/Seitenfehler, Hauptinhalt sichtbar, kein Querrollen, der wichtigste Knopf reagiert.
// Gedacht als schneller Grobtest nach jeder Änderung (3–6 Minuten); er ersetzt NICHT die Bereichs- und den vollen Lauf.
//
// Server-Nachbau, Testserver, Browser und Hilfsfunktionen kommen aus tests/lernen.test.cjs (per tests/hilfe/lernen-bausteine.cjs,
// ohne diese Datei zu verändern). Start: npm run test:rundgang
const { test } = require('node:test');
const assert = require('node:assert/strict');
const { laden } = require('./hilfe/lernen-bausteine.cjs');

const B = laden(['setup', 'AUFG', 'abLande', 'abLandung', 'landeEtappe1', 'wdhServer', 'wdhRichtig', 'exServer', 'ckOeffnen', 'ckWaehle', 'CK_S2', 'CK_S4_PARAM', 'eiOeffnen', 'ohneQuerrollen']);
const { setup } = B;
const BREITEN = [[390, 844], [1280, 900]];

// Allgemeine Prüfung einer geöffneten Seite
async function grundpruefung(page, was, { inhalt = '#main' } = {}) {
  await page.locator(inhalt).first().waitFor({ state: 'visible' });
  await page.waitForFunction((sel) => (document.querySelector(sel)?.innerText || '').trim().length > 15, inhalt);
  const text = await page.locator(inhalt).first().innerText();
  assert.ok(text.trim().length > 15, `${was}: Hauptinhalt leer`);
  assert.doesNotMatch(text, /undefined|NaN\b|\[object/, `${was}: kaputter Text`);
  assert.ok(await B.ohneQuerrollen(page), `${was}: Seite rollt quer`);
}
// Konsolenfehler sammeln (Seitenfehler sammelt setup() selbst und prüft sie am Testende)
function konsole(page) {
  const fehler = [];
  page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource|net::ERR_/.test(m.text())) fehler.push(m.text()); });
  return () => assert.deepEqual(fehler, [], 'Konsolenfehler');
}
const nachBreiten = (name, fn) => test(name, async (t) => { for (const [b, h] of BREITEN) { try { await fn(t, b, h); } catch (e) { e.message = `[${b} px] ${e.message}`; throw e; } } });
const fenster = async (page, b, h) => page.setViewportSize({ width: b, height: h });

// ---- Kind ----
nachBreiten('Rundgang Kind: Start (Abflugtafel/Reisekarte) öffnet, Hauptknopf führt weiter', async (t, b, h) => {
  const { page } = await setup(t, { gestaltung: b < 600 ? 'nacht' : 'tag' }); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/reise/1'); await grundpruefung(page, 'Start');
  const knopf = page.locator('#main a[href*="lerneinheit"], #main a[href*="wiederholen"], #main button.lr-start, #main .lr-start a').first(); await knopf.waitFor(); await knopf.click();
  await page.waitForFunction(() => /lerneinheit|wiederholen/.test(location.hash)); ok();
});
nachBreiten('Rundgang Kind: Üben einer Bordkarte – Antwort, Prüfen, Rückmeldung', async (t, b, h) => {
  const { page } = await setup(t, { gestaltung: 'nacht' }); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/lerneinheit/1-1-ueben-1'); await page.getByText(/BORDKARTE 1 · ROM/).waitFor(); await grundpruefung(page, 'Üben');
  for (const z of ['2', '0', '0', '0']) await page.getByRole('group', { name: 'Tastenfeld' }).getByRole('button', { name: z, exact: true }).click();
  await page.getByRole('group', { name: 'Tastenfeld' }).getByRole('button', { name: 'Prüfen' }).click(); await page.getByText(/An Bord/).waitFor(); ok();
});
nachBreiten('Rundgang Kind: Landung nach der letzten Bordkarte einer Etappe', async (t, b, h) => {
  const { page } = await B.abLande(t, 'direkt', { gestaltung: 'nacht', breite: b, hoehe: h }); const ok = konsole(page);
  await grundpruefung(page, 'Landung', { inhalt: '.lr-abschluss-etappe' }); ok();
});
nachBreiten('Rundgang Kind: Wiederholungsrunde (Check-in) – Karte beantworten', async (t, b, h) => {
  const { page } = await setup(t, { gestaltung: 'nacht' }); const ok = konsole(page); const srv = B.wdhServer({ runde: 3, faellig: 9 }); await page.route('**/functions/v1/lernen-api/**', srv.route); await fenster(page, b, h);
  srv.antwort = () => ({ ok: true, format_ok: true, richtig: true, loesung: { wert: 2000 }, wiederholung: { bestanden: true, sterne: 10, naechste_in: 7 } });
  await page.goto(B.origin + '/#/wiederholen/1'); await page.getByText('CHECK-IN · 1 VON 3').waitFor(); await grundpruefung(page, 'Wiederholung');
  await B.wdhRichtig(page); await page.locator('.lr-plus-stern').first().waitFor(); ok();
});
nachBreiten('Rundgang Kind: Flugtest – starten, beantworten, abgeben, Ergebnis', async (t, b, h) => {
  const { page } = await setup(t); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/lerneinheit/1-1-test'); await grundpruefung(page, 'Test');
  await page.getByRole('button', { name: 'Test starten' }).click();
  await page.getByText('elf Millionen vierhundertneunzigtausendeinundfünfzig').click(); await page.getByRole('button', { name: 'Weiter ›' }).click();
  await page.getByRole('button', { name: 'Markierung 2' }).click(); await page.getByRole('button', { name: 'Abgeben' }).click(); await page.getByText('1 von 2 richtig').waitFor(); ok();
});
nachBreiten('Rundgang Kind: Expedition auf der Abflugtafel – Karte und Startknopf', async (t, b, h) => {
  const ex = B.exServer(); const { page } = await setup(t, { gestaltung: 'tag', anpassen: ex.anpassen }); const ok = konsole(page);
  await page.addInitScript(() => { localStorage.setItem('lern.exfrei.1.7', '1'); }); page._ohneKarte = true; await fenster(page, b, h);
  await page.goto(B.origin + '/#/reise/1'); const karte = page.locator('.lr-ex-karte'); await karte.waitFor(); await grundpruefung(page, 'Expedition');
  await karte.getByRole('link', { name: /Expedition starten/ }).or(karte.getByRole('button', { name: /Expedition starten/ })).first().click();
  await page.waitForFunction(() => /expedition|ueben/.test(location.hash)); ok();
});

// ---- Eltern / Lehrer ----
nachBreiten('Rundgang Eltern: Startseite „Was ist los?“', async (t, b, h) => {
  const { page } = await setup(t); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/lernen'); await page.locator('.lern-zutun').waitFor(); await grundpruefung(page, 'Startseite');
  await page.locator('.lst-kind a, .lern-zutun a').first().click(); await page.waitForFunction(() => location.hash !== '#/lernen'); ok();
});
nachBreiten('Rundgang Eltern: Überblick eines Kindes', async (t, b, h) => {
  const { page } = await setup(t); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/kind/1-ueberblick'); await grundpruefung(page, 'Überblick'); ok();
});
nachBreiten('Rundgang Eltern: Cockpit „Was wackelt“ – Etappe wählen, Besprechung bereit', async (t, b, h) => {
  const { page } = await B.ckOeffnen(t, b, h, { hilfe: B.CK_S2, s2Themen: true }); const ok = konsole(page);
  await grundpruefung(page, 'Cockpit', { inhalt: '.wc-bereich.zb' }); await B.ckWaehle(page, 'Stellenwert');
  assert.equal(await page.locator('.wc-leiste button').innerText(), 'Besprechung starten · 1 gewählt'); ok();
});
nachBreiten('Rundgang Eltern: Besprechung – starten, „Besprochen“', async (t, b, h) => {
  const { page } = await B.ckOeffnen(t, b, h, { hilfe: B.CK_S2, s2Themen: true }); const ok = konsole(page);
  await B.ckWaehle(page, 'Stellenwert'); await page.locator('.wc-leiste button').click(); await page.locator('.bs-block').first().waitFor(); await grundpruefung(page, 'Besprechung', { inhalt: '.bs' });
  await page.locator('.bs-block').first().locator('.bs-fertig').click(); await page.getByText(/1 von 1 besprochen|besprochen/).first().waitFor(); ok();
});
nachBreiten('Rundgang Lehrer: Lehrplan – Matrix, Thema antippen, Detail', async (t, b, h) => {
  const { page } = await setup(t); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/lehrplan'); await page.locator('.mx-chip').first().waitFor(); await grundpruefung(page, 'Lehrplan');
  await page.locator('.mx-chip').first().click(); await page.waitForTimeout(300); ok();
});
nachBreiten('Rundgang Eltern: Einstellungen – Gruppe, Info aufklappen', async (t, b, h) => {
  const { page } = await B.eiOeffnen(t, b, h); const ok = konsole(page);
  await grundpruefung(page, 'Einstellungen', { inhalt: '.ei' });
  const info = page.locator('#ei-r-cockpit_fehler .ei-infoknopf'); await info.click(); assert.equal(await info.getAttribute('aria-expanded'), 'true'); ok();
});
nachBreiten('Rundgang Eltern: Regeln (Regel-Universum)', async (t, b, h) => {
  const { page } = await setup(t, { gestaltung: 'tag' }); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/regeln'); await page.locator('.ru-seite').first().waitFor(); await grundpruefung(page, 'Regeln', { inhalt: '.ru-seite' });
  await page.locator('.ru-seite a').first().click(); await page.waitForFunction(() => location.hash.startsWith('#/regeln/')); ok();
});
nachBreiten('Rundgang Eltern: Info-Seite „So funktioniert’s“', async (t, b, h) => {
  const { page } = await setup(t); const ok = konsole(page); await fenster(page, b, h);
  await page.goto(B.origin + '/#/info'); await grundpruefung(page, 'Info');
  await page.locator('#info-inhalt').waitFor(); await page.locator('#info-inhalt a').first().click();
  assert.equal(await page.locator('details.lern-info-frage[open]').count() >= 1, true, 'Abschnitt klappt auf'); ok();
});
