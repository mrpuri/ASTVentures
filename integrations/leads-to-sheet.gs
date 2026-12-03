/**
 * AST Ventures — website lead popup → Google Sheet
 *
 * Receives the home-page popup (name, mobile, course interest) and appends one row to the
 * "Leads" tab of the Webinar-responses sheet:
 *   Submitted (IST) | Name | Mobile | Interested in | Page | Ad source | Ad campaign | Status | Follow-up notes
 *
 * Install (once, from the sheet itself):
 *   1. Open the sheet → Extensions → Apps Script.
 *   2. Replace everything in Code.gs with this file and press Save.
 *   3. Deploy → New deployment → type "Web app".
 *        Execute as: Me        Who has access: Anyone
 *   4. Authorise when asked, then copy the Web app URL (ends in /exec).
 *   5. Put that URL in data-sheet="…" on #lead-pop in parts/index.html, rebuild and push.
 *
 * If you edit this script later, use Deploy → Manage deployments → edit → "New version",
 * so the /exec URL stays the same.
 */

const SHEET_NAME = 'Leads';
const INDIAN_MOBILE = /^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/;

function doPost(e) {
  const p = (e && e.parameter) || {};

  // Honeypot: the popup has a hidden "website" field people never see. Bots fill it in.
  if (p.website) return json({ ok: true });

  const name = clean(p.name, 80);
  const phone = String(p.phone || '').trim();
  const interest = clean(p.interest, 120);
  if (!name || !INDIAN_MOBILE.test(phone) || !interest) return json({ ok: false, error: 'invalid' });

  const mobile = phone.replace(/\D/g, '').slice(-10);          // store a plain 10-digit number

  const lock = LockService.getScriptLock();                     // two people submitting at once
  lock.waitLock(10000);
  try {
    SpreadsheetApp.getActive().getSheetByName(SHEET_NAME).appendRow([
      new Date(),
      name,
      "'" + mobile,                                             // keep it as text, never 9.87E+09
      interest,
      clean(p.page, 120),
      clean(p.utm_source, 80),
      clean(p.utm_campaign, 120),
      'New',
      ''
    ]);
  } finally {
    lock.releaseLock();
  }
  return json({ ok: true });
}

// Visiting the /exec URL in a browser shows this — a quick way to check the deployment is live.
function doGet() {
  return json({ ok: true, service: 'AST leads endpoint' });
}

// Trim, cap the length, and neutralise anything a spreadsheet would run as a formula.
function clean(value, max) {
  const v = String(value || '').trim().slice(0, max);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
