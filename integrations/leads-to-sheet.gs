/**
 * AST Ventures — every website form → the Webinar-responses Google Sheet
 *
 *   Home-page popup + webinar "Reserve my seat"  →  Leads tab
 *   School / college / university / student / training / Intellistudio / GCC / contact forms
 *   Trainings "Apply for a seat" popup (form=booking)  →  Training applications, noted as a ₹500 booking
 *                                                →  one tab each (see FORMS below)
 *
 * Every row ends with: Page | Ad source | Ad campaign | Status (starts "New") | Follow-up notes
 *
 * Install (once, from the sheet itself):
 *   1. Open the sheet → Extensions → Apps Script.
 *   2. Replace everything in Code.gs with this file and press Save.
 *   3. Deploy → New deployment → type "Web app".
 *        Execute as: Me        Who has access: Anyone
 *   4. Authorise when asked, then copy the Web app URL (ends in /exec).
 *   5. Put that URL in SHEET_URL in build_site.py, rebuild and push.
 *
 * Updating this script later: Deploy → Manage deployments → pencil (edit) →
 * Version: "New version" → Deploy. The /exec URL stays the same, so the site needs no change.
 */

const LEADS_TAB = 'Leads';
const INDIAN_MOBILE = /^(\+?91[\s-]?)?[6-9]\d{4}[\s-]?\d{5}$/;
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const TAIL = ['Page', 'Ad source', 'Ad campaign', 'Status', 'Follow-up notes'];

// Enquiry forms. Keys match data-enquiry="…" on the site; field keys match the inputs' name="…".
// Columns are written in this order — keep it in step with the tab headers if you edit either.
const FORMS = {
  school: { tab: 'Schools', fields: [['name', 'Name'], ['role', 'Role'], ['school', 'School'], ['city', 'City / district'], ['students', 'Students on roll'], ['email', 'Email'], ['phone', 'Phone'], ['message', 'What they have in place']] },
  college: { tab: 'Colleges', fields: [['name', 'Name'], ['role', 'Role'], ['institution', 'College'], ['city', 'City / state'], ['type', 'Type'], ['course', 'Interested in'], ['email', 'Email'], ['phone', 'Phone'], ['message', 'About the college']] },
  university: { tab: 'Universities', fields: [['name', 'Name'], ['role', 'Role'], ['institution', 'Institution'], ['city', 'City / state'], ['size', 'Students per year'], ['departments', 'Departments'], ['email', 'Email'], ['phone', 'Phone'], ['message', 'What they want to solve']] },
  student: { tab: 'Student applications', fields: [['program', 'Program'], ['name', 'Student name'], ['grade', 'Class / qualification'], ['email', 'Email'], ['phone', 'Phone'], ['city', 'City'], ['message', 'Notes from student']] },
  intellistudio: { tab: 'Intellistudio', fields: [['name', 'Name'], ['role', 'Role'], ['company', 'Company'], ['product', 'Industry'], ['size', 'Employees'], ['area', 'Where it hurts most'], ['email', 'Email'], ['phone', 'Phone'], ['message', 'Anything else']] },
  gcc: { tab: 'GCC enquiries', fields: [['name', 'Name'], ['role', 'Role'], ['company', 'Company'], ['hq', 'Headquartered in'], ['function', 'Functions first'], ['size', 'Year-1 team'], ['email', 'Work email'], ['phone', 'Phone'], ['message', 'Anything else']] },
  training: { tab: 'Training applications', fields: [['track', 'Track'], ['centre', 'Centre'], ['training', 'Training type'], ['name', 'Student name'], ['phone', 'Phone'], ['email', 'Email'], ['college', 'College / university'], ['course', 'Course & semester'], ['message', 'Notes from student']] },
  booking: { tab: 'Training applications', note: 'Seat booking ₹500 · payment not yet checked', fields: [['track', 'Track'], ['centre', 'Centre'], ['training', 'Training type'], ['name', 'Student name'], ['phone', 'Phone'], ['email', 'Email'], ['college', 'College / university'], ['course', 'Course & semester'], ['message', 'Notes from student']] },
  general: { tab: 'Contact', fields: [['type', 'Getting in touch as'], ['name', 'Name'], ['org', 'Organisation'], ['email', 'Email'], ['phone', 'Phone'], ['city', 'City'], ['message', 'Message']] },
};

function doPost(e) {
  const p = (e && e.parameter) || {};

  // Honeypot: every form has a hidden "website" field people never see. Bots fill it in.
  if (p.website) return json({ ok: true });

  const def = FORMS[p.form];
  return def ? saveEnquiry(def, p) : saveLead(p);
}

// Popup and webinar seat reservations → Leads
function saveLead(p) {
  const name = clean(p.name, 80);
  const phone = String(p.phone || '').trim();
  const interest = clean(p.interest, 120);
  if (!name || !INDIAN_MOBILE.test(phone) || !interest) return json({ ok: false, error: 'invalid' });

  const mobile = phone.replace(/\D/g, '').slice(-10);           // store a plain 10-digit number
  const notes = p.form === 'webinar'
    ? 'Seat reserved' + (p.slot ? ' · ' + clean(p.slot, 20) + ' IST slot' : '') + ' · payment not yet checked'
    : '';

  append(LEADS_TAB, null, [
    new Date(), name, "'" + mobile, interest,                    // "'" keeps it text, never 9.87E+09
    clean(p.page, 120), clean(p.utm_source, 80), clean(p.utm_campaign, 120), 'New', notes
  ]);
  return json({ ok: true });
}

// Enquiry forms → their own tab
function saveEnquiry(def, p) {
  const name = clean(p.name, 80);
  const hasEmail = EMAIL.test(String(p.email || '').trim());
  const hasPhone = String(p.phone || '').replace(/\D/g, '').length >= 8;
  if (!name || !(hasEmail || hasPhone)) return json({ ok: false, error: 'invalid' });

  const row = [new Date()]
    .concat(def.fields.map(function (f) {
      if (f[0] === 'phone') return asText(p.phone, 30);
      return clean(p[f[0]], f[0] === 'message' ? 2000 : 160);
    }))
    .concat([clean(p.page, 120), clean(p.utm_source, 80), clean(p.utm_campaign, 120), 'New', def.note || '']);

  const headers = ['Submitted (IST)'].concat(def.fields.map(function (f) { return f[1]; }), TAIL);
  append(def.tab, headers, row);
  return json({ ok: true });
}

// One writer at a time; recreates a tab (with headers) if someone deleted or renamed it.
function append(tabName, headers, row) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const ss = SpreadsheetApp.getActive();
    let sh = ss.getSheetByName(tabName);
    if (!sh) {
      sh = ss.insertSheet(tabName);
      if (headers) {
        sh.appendRow(headers);
        sh.setFrozenRows(1);
        sh.getRange(1, 1, 1, headers.length).setFontWeight('bold');
      }
    }
    sh.appendRow(row);
  } finally {
    lock.releaseLock();
  }
}

// Visiting the /exec URL in a browser shows this — a quick way to check the deployment is live.
function doGet() {
  return json({ ok: true, service: 'AST leads endpoint', version: 2 });
}

// Trim, cap the length, and neutralise anything a spreadsheet would run as a formula.
function clean(value, max) {
  const v = String(value || '').trim().slice(0, max);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

// Phone numbers as typed (+91 …, international), kept as text.
function asText(value, max) {
  const v = String(value || '').trim().slice(0, max);
  return v ? "'" + v : '';
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
