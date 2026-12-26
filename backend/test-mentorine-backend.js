// node backend/test-mentorine-backend.js : runs the real Apps Script against fake Sheets, Paystack and Brevo.
const fs = require('fs'), assert = require('assert'), path = require('path');
function world(txs, props) {
  const tabs = {}, mails = [], keys = [];
  const sheet = rows => ({ rows, getLastRow: () => rows.length, appendRow: r => { rows.push([...r]); }, setFrozenRows() {},
    getRange: (r, c, h = 1, w = 1) => ({ setFontWeight() {}, insertCheckboxes() {}, getValue: () => (rows[r - 1] || [])[c - 1] ?? '',
      setValue: v => { rows[r - 1][c - 1] = v; }, setValues: vs => vs.forEach((x, i) => { rows[r - 1 + i] = rows[r - 1 + i] || []; x.forEach((v, j) => { rows[r - 1 + i][c - 1 + j] = v; }); }),
      getValues: () => Array.from({ length: h }, (_, i) => Array.from({ length: w }, (_, j) => (rows[r - 1 + i] || [])[c - 1 + j] ?? '')) }) });
  const env = {
    PropertiesService: { getScriptProperties: () => ({ getProperty: k => props[k] ?? null, setProperty: (k, v) => { props[k] = v; } }) },
    LockService: { getScriptLock: () => ({ waitLock() {}, releaseLock() {} }) },
    SpreadsheetApp: { getActiveSpreadsheet: () => ({ getSheetByName: n => tabs[n] || null, insertSheet: n => (tabs[n] = sheet([])), getSheets: () => Object.values(tabs) }) },
    HtmlService: { createHtmlOutput: h => ({ setTitle: () => ({ addMetaTag: () => h }) }) },
    ScriptApp: { getProjectTriggers: () => [], newTrigger: () => ({ timeBased: () => ({ everyHours: () => ({ create() {} }) }) }) },
    Logger: { log() {} }, Utilities: { getUuid: () => 'uuid-' + Math.random().toString(16).slice(2) },
    ContentService: { MimeType: {}, createTextOutput: t => ({ setMimeType: () => t }) },
    UrlFetchApp: { fetch: (u, o) => {
      if (u.includes('brevo')) { mails.push(JSON.parse(o.payload)); return { getResponseCode: () => props.MAIL_DOWN ? 500 : 201 }; }
      keys.push(o.headers.Authorization); const m = u.match(/verify\/(.+)$/), mine = txs.filter(t => (t.acct || 'main') === (o.headers.Authorization.includes('gift') ? 'gift' : 'main'));
      const d = m ? mine.find(t => t.reference === decodeURIComponent(m[1])) : mine.filter(t => t.status === 'success');
      return { getContentText: () => JSON.stringify(d ? { status: true, data: d } : { status: false }) }; } } };
  const src = fs.readFileSync(path.join(__dirname, 'mentorine-backend-Code.gs'), 'utf8');
  const api = new Function(...Object.keys(env), src + '\nreturn { setup, syncPayments, doPost, doGet, COURSES, startFollowUps, stopFollowUps, previewFollowUps, sendFollowUps_, dueFollowUps_, stopKey_ };')(...Object.values(env));
  api.setup();
  return { ...api, tabs, mails, post: b => JSON.parse(api.doPost({ postData: { contents: JSON.stringify({ secret: 'MS-signups-2026', ...b }) } })) };
}
const tx = (reference, naira, about, more) => ({ reference, amount: naira * 100, currency: 'NGN', status: 'success', paid_at: '2026-12-23T10:00:00Z', customer: { first_name: 'Ada', last_name: 'Obi', email: reference + '@x.com' }, ...about, ...more });
const page = slug => ({ metadata: { referrer: 'https://paystack.shop/pay/' + slug } }), GIFT = page('mentorine-christmas-gift');
module.exports = { world, tx, page, GIFT };
if (require.main !== module) return;

let w = world([tx('gift5000', 5000, GIFT), tx('gift500', 500, GIFT), tx('late1', 2000, GIFT, { paid_at: '2027-01-04T08:00:00Z' }), tx('usd1', 2000, GIFT, { currency: 'USD' }),
  tx('failed1', 2000, GIFT, { status: 'failed' }), tx('partner1', 15000, page('TMS-Quarterly')), tx('renewal', 5000, { metadata: '', plan: { name: 'TMS-Monthly' } }),
  tx('erj1', 250000, page('rjmtstages1-4')), tx('sprint1', 10000, { plan: { name: 'AI Sprint', plan_code: 'PLN_x' } }), tx('mystery', 50000, { metadata: '' })], { PAYSTACK_SECRET: 'main', BREVO_KEY: 'k' });
w.syncPayments(); w.syncPayments();
const col = (t, i) => w.tabs[t].rows.slice(1).map(r => r[i]);
assert.deepStrictEqual(col('Partners', 5), ['partner1', 'renewal']);                       // ERJ, AI Sprint, unknown and gifts never become partners
assert.deepStrictEqual(col('Other payments', 3), ['erj1', 'sprint1', 'mystery']);
assert.deepStrictEqual(col('Gifts', 6), ['Choose course', 'Below ₦1,000', 'Paid after 3 January', 'Check: not naira']);
assert.deepStrictEqual(w.mails.map(m => m.to[0].email), ['partner1@x.com', 'renewal@x.com', 'gift5000@x.com']);   // once each, although it ran twice
const G = (reference, course) => w.post({ action: 'gift', reference, course });
assert.strictEqual(G('gift5000').status, 'Choose course');
const got = G('gift5000', 'data-analyst'); assert.match(got.code, /^MS-DATA-334-/); assert.ok(got.emailed);
assert.strictEqual(G('gift5000', 'react').code, got.code);                                 // the first choice stands
assert.strictEqual(G('gift500', 'react').error, 'not_eligible'); assert.strictEqual(G('late1', 'react').error, 'not_eligible');
assert.strictEqual(G('failed1').error, 'not_paid'); assert.strictEqual(G('partner1').error, 'not_gift'); assert.strictEqual(G('erj1').error, 'not_gift');
assert.strictEqual(w.post({ action: 'confirm', reference: 'gift5000' }).error, 'not_partner');
// bank transfer typed in by hand
w.tabs.Gifts.appendRow(['', 'Bola Ade', 'Bola@X.com', '', 1000]); w.syncPayments();
const ref = w.tabs.Gifts.rows.at(-1)[5]; assert.match(ref, /^TRANSFER-/); assert.strictEqual(G(ref, 'react').email, 'bola@x.com');
// 100 seats, then full
for (let i = 0; i < 99; i++) w.tabs.Gifts.appendRow(['', '', 'a' + i, '', 1000, 'r' + i, 'Pass given', 'React', 'MS-X', 'yes', 'yes', '']);
w.tabs.Gifts.appendRow(['', 'C', 'c@x.com', '', 1000, 'last', 'Choose course', '', '', '', 'yes', '']);
assert.strictEqual(G('last', 'react').error, 'full'); assert.deepStrictEqual(G('last').full, ['react']);
// separate Paystack business for gifts + email outage is retried
const p = { PAYSTACK_SECRET: 'main', PAYSTACK_GIFT_SECRET: 'gift', BREVO_KEY: 'k', MAIL_DOWN: 1 };
w = world([tx('gift-two', 1000, GIFT, { acct: 'gift' }), tx('biz', 90000, page('something'), { acct: 'gift' })], p); w.syncPayments();
assert.strictEqual(w.tabs.Gifts.rows.length, 2); assert.strictEqual(w.tabs.Partners.rows.length, 1);
assert.strictEqual(G('gift-two', 'react').emailed, false); delete p.MAIL_DOWN; w.syncPayments(); assert.strictEqual(G('gift-two').emailed, true);
// free 7 days: at most two follow-ups, only to people who have not paid or stopped
{ const day = 864e5, t0 = Date.parse('2026-12-20T10:00:00Z'), at = d => new Date(t0 + d * day), P = { PAYSTACK_SECRET: 'm', BREVO_KEY: 'k' }; w = world([], P);
  const join = (email, d, plan = 'Free Starter — 7 days') => w.tabs.Students.appendRow([at(d), 'Ada Obi', email, 'bookkeeper', plan, 'register']);
  join('a@x.com', 0); join('A@x.com', 0); join('paid@x.com', 0); join('gift@x.com', 0); join('erj@x.com', 0); join('p@x.com', 0, 'Partner — 3 months'); join('old@x.com', -60); join('bad', 0); join('stop@x.com', 0);
  w.tabs.Partners.appendRow(['', '', 'paid@x.com', '', 5000, 'r', 'MS-1']); w.tabs.Gifts.appendRow(['', '', 'gift@x.com', '', 1000, 'r', 'Choose course', '', '', '', 'yes']); w.tabs.ERJ.appendRow(['', '', 'erj@x.com']);
  const go = d => { w.mails.length = 0; w.sendFollowUps_(at(d)); return w.mails.map(m => m.to[0].email + (/nearly/.test(m.subject) ? 1 : 2)); };
  w.syncPayments(); assert.strictEqual(w.mails.length, 0);                                 // off until switched on
  assert.deepStrictEqual(go(4), ['old@x.com2']); assert.deepStrictEqual(go(5), ['a@x.com1', 'stop@x.com1']); assert.deepStrictEqual(go(5.1), []);
  assert.ok(!w.mails.some(m => m.bcc));
  assert.ok(w.mails.every(m => /macros\/s\/[\w-]+\/exec\?stop=/.test(m.htmlContent)));
  const q = { stop: 'stop@x.com', k: w.stopKey_('stop@x.com') };
  assert.match(w.doGet({ parameter: { ...q, k: 'no', yes: '1' } }), /not complete/); assert.match(w.doGet({ parameter: q }), /Yes, stop/); assert.strictEqual(w.dueFollowUps_(at(9)).length, 2);
  assert.match(w.doGet({ parameter: { ...q, yes: '1' } }), /Done/);
  assert.deepStrictEqual(go(8.5), []);                                                     // 10:00 + half a day = night in Lagos
  assert.deepStrictEqual(go(9), ['a@x.com2']); assert.match(w.mails[0].htmlContent, /₦1,000/); assert.match(w.mails[0].htmlContent, /₦5,000/); assert.deepStrictEqual(go(12), []);
  join('new@x.com', 13); assert.deepStrictEqual(go(18), ['new@x.com1']); assert.doesNotMatch(w.mails[0].htmlContent, /1,000|gift/i);   // after 3 January
  join('older@x.com', -40); assert.deepStrictEqual(go(18.1), []);
  for (let i = 0; i < 15; i++) join('m' + i + '@x.com', 13); P.MAIL_DOWN = 1; assert.strictEqual(go(18.1).length, 1); delete P.MAIL_DOWN; assert.strictEqual(go(18.1).length, 10); assert.strictEqual(go(18.1).length, 4);
  w.previewFollowUps(); assert.strictEqual(w.mails.length, 6); w.startFollowUps(); assert.strictEqual(P.FOLLOW_UPS, 'on'); }
// bank transfer with a receipt: nothing is sent to the student until the money is seen
{ const P = { PAYSTACK_SECRET: 'm', BREVO_KEY: 'k' }; w = world([], P); const open_ = Date.now() < Date.parse('2027-01-03T22:59:59Z'); if (!open_) console.log('gift closed: transfer checks skipped'); else {
  const T = m => w.post({ action: 'transfer', name: 'Gil <b>', email: 'Gil@X.com', phone: '+2348000000000', amount: '1000', course: 'react', payer: 'GIL PAUL', type: 'image/jpeg', file: 'A'.repeat(400), ...m });
  for (const [m, e] of [[{ amount: 999 }, 'amount'], [{ amount: 'x' }, 'amount'], [{ course: 'toString' }, 'bad_course'], [{ email: 'x' }, 'missing'], [{ email: '=a@x.com' }, 'missing'], [{ payer: '' }, 'missing'], [{ type: 'text/html' }, 'bad_file'], [{ file: '' }, 'bad_file'], [{ file: '<'.repeat(400) }, 'bad_file']]) assert.strictEqual(T(m).error, e);
  assert.deepStrictEqual(T({ name: '=IMPORTXML(1)' }), { ok: true }); assert.strictEqual(w.tabs.Transfers.rows[1][1], 'IMPORTXML(1)'); assert.strictEqual(T().already, true); assert.strictEqual(w.tabs.Transfers.rows.length, 2);
  assert.deepStrictEqual(w.mails.map(m => [m.to[0].email, m.attachment.length, !!m.bcc]), [['admin@thementorineschool.com', 1, false]]);
  const ref = w.tabs.Transfers.rows[1][8], gifts = () => (w.tabs.Gifts.rows.length - 1); w.syncPayments(); assert.strictEqual(gifts(), 0); assert.strictEqual(w.post({ action: 'gift', reference: ref, course: 'react' }).error, 'not_paid');
  assert.match(w.doGet({ parameter: { paid: ref } }), /Yes, send the pass/); assert.strictEqual(gifts(), 0); assert.match(w.doGet({ parameter: { paid: 'TRANSFER-guess', yes: '1' } }), /could not find/);
  assert.match(w.doGet({ parameter: { paid: ref, yes: '1' } }), /Done/); w.doGet({ parameter: { paid: ref, yes: '1' } }); w.syncPayments();
  assert.strictEqual(gifts(), 1); assert.strictEqual(w.mails.length, 2); assert.strictEqual(w.mails[1].to[0].email, 'gil@x.com'); assert.match(w.tabs.Gifts.rows[1][8], /^MS-/);
  T({ email: 'tick@x.com', name: 'Tick' }); w.tabs.Transfers.rows[2][7] = true; w.syncPayments(); w.syncPayments(); assert.strictEqual(gifts(), 2); assert.strictEqual(w.mails.filter(m => m.to[0].email === 'tick@x.com').length, 1);
  T({ email: 'full@x.com' }); assert.ok(!w.mails.at(-1).htmlContent.includes('<b>')); for (let i = 0; i < 100; i++) w.tabs.Gifts.appendRow(['', '', 'z' + i, '', 1000, 'z' + i, 'Pass given', 'React', 'MS-X', 'yes', 'yes', '']);
  assert.strictEqual(T({ email: 'late@x.com' }).error, 'full'); assert.match(w.doGet({ parameter: { paid: w.tabs.Transfers.rows[3][8], yes: '1' } }), /choose another/); assert.match(w.mails.at(-1).subject, /Choose your course/);
  for (let i = 0; i < 45; i++) T({ email: 'n' + i + '@x.com', course: 'data-analyst' }); assert.strictEqual(w.tabs.Transfers.rows.length, 41); } }
// course wait list: only payments made after the request count, three different people, one email to admin
{ const P = { PAYSTACK_SECRET: 'm', BREVO_KEY: 'k' }, paid = []; w = world(paid, P); const R = (email, course, m) => w.post({ action: 'request', name: 'Ada', email, course, phone: '+234', ...m });
  const pay = (id, n = 5000) => { paid.push(tx(id, n, page('tms-monthly'))); w.syncPayments(); }, st = () => col('Course requests', 5), told = () => w.mails.filter(m => /Time to build/.test(m.subject)).length;
  assert.strictEqual(R('x', 'Plumbing').error, 'missing'); assert.strictEqual(R('a@x.com', ' ').error, 'missing');
  pay('a'); w.tabs.Partners.rows[1][0] = new Date(Date.now() - 864e5);                       // paid yesterday, asks today
  R('A@x.com', 'Baking'); R('a@x.com', '=Plumbing'); assert.strictEqual(w.tabs['Course requests'].rows.length, 2); assert.strictEqual(w.tabs['Course requests'].rows[1][1], 'Plumbing');
  w.syncPayments(); assert.deepStrictEqual(st(), ['Waiting for payment']);
  pay('a', 4000); paid.push({ ...tx('a2', 5000, page('tms-monthly')), customer: { email: 'a@x.com' } }); w.syncPayments(); assert.deepStrictEqual(st(), ['Paid']);
  R('a@x.com', 'plumbing'); w.tabs['Course requests'].rows[2][5] = 'paid'; R('b@x.com', 'PLUMBING '); pay('b'); assert.strictEqual(told(), 0); assert.deepStrictEqual(col('Course requests', 6), [2, 2, 2]);   // the same person twice is one
  R('c@x.com', 'Tailoring'); R('d@x.com', 'Plumbing'); P.MAIL_DOWN = 1; pay('d'); assert.notStrictEqual(w.tabs['Course requests'].rows[1][7], 'yes'); delete P.MAIL_DOWN; w.mails.length = 0;
  w.syncPayments(); w.syncPayments(); assert.strictEqual(told(), 1); assert.deepStrictEqual(col('Course requests', 7), ['yes', 'yes', 'yes', '', 'yes']); assert.strictEqual(st()[3], 'Waiting for payment'); }
console.log('all backend checks passed');
