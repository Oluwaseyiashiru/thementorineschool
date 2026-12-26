/**
 * THE MENTORINE SCHOOL — Students, Partners & Thank-you emails (Google Apps Script)
 * Replaces signups-Code.gs (it still accepts the birthday-page sign-ups).
 *
 * What it does
 *   • register  — stores every student (name, email, course, plan) in the "Students" tab.
 *                 Free Starter = 7 days, ONE per email (checked here, not in the browser).
 *   • confirm   — called by /partner/thanks.html after Paystack redirects back.
 *                 Asks Paystack whether the payment is real, then records the partner,
 *                 mints an access code tied to their email, and emails it via Brevo.
 *   • erj       — ERJ Foundation Training students activate with name, email and the code
 *                 from their ERJ dashboard (ERJM-CORE-… / ERJM-FULL-…). Stored in the "ERJ" tab.
 *                 3 months, every course. The 3 months run from the FIRST activation of that
 *                 email, so activating again on a new phone doesn't restart the clock.
 *   • gift      — Christmas Gift 2027. Called by /YourGiftforChristmas/thanks.html after
 *                 Paystack redirects back: confirms the payment, lets them choose one course,
 *                 emails the gift pass, counts seats. Everything is in the "Gifts" tab.
 *   • transfer  — Paid by direct bank transfer on /YourGiftforChristmas/transfer.html: the details go
 *                 to the "Transfers" tab and the receipt is emailed to admin@. Check your bank, then press
 *                 the button in that email, or tick "Money seen" in the tab (sent at the next hourly check).
 *                 Nobody gets a pass before that. A receipt alone proves nothing.
 *                 By hand still works too: a row in "Gifts" with Name, Email and Amount only.
 *   • request   — Course wait list, from /request-course.html: saved in the "Course requests" tab, then the
 *                 person pays ₦5,000 as a 3-month partner. The hourly check marks who has paid. When 3
 *                 different people have paid for the same course, you get one email saying build it.
 *                 Two spellings of one course? Make them the same in the tab and they count together.
 *                 Paid by transfer or with another email? Type  Paid  under Status yourself.
 *   • syncPayments (hourly trigger) — catches renewals and anyone who closed the tab
 *                 before the redirect. Same checks, same email. Never emails twice for
 *                 the same Paystack reference. Payments that are not Mentorine's (ERJ, AI Sprint)
 *                 get no email; they are only listed in the "Other payments" tab.
 *
 *   • follow-ups — at most TWO short emails to people on the free 7 days who have not paid:
 *                 day 5 and day 8. Offers 90 days for ₦5,000, and the Christmas gift until it closes.
 *                 Off until you switch it on:  previewFollowUps  shows who would get one and
 *                 sends you both samples;  startFollowUps  turns it on;  stopFollowUps  turns it off.
 *                 Who got what, and who asked to stop, is in the "Follow-ups" tab.
 *
 * SECRETS — never put these in the website or GitHub.
 *   Apps Script editor ▸ Project Settings (gear) ▸ Script properties ▸ Add:
 *     PAYSTACK_SECRET   sk_live_…   (Paystack ▸ Settings ▸ API Keys & Webhooks)
 *     PAYSTACK_GIFT_SECRET  sk_live_…  (ONLY if the gift page is on a different Paystack
 *                                       business from the partner pages)
 *     BREVO_KEY         xkeysib-…   (Brevo ▸ SMTP & API ▸ API keys)
 *
 * SETUP
 *   1. Paste this file over Code.gs in the "Mentorine Sign-ups" project. Save.
 *   2. Add the two script properties above.
 *   3. Run  setup  once (select it in the toolbar ▸ Run) and approve permissions.
 *      It creates the tabs and the hourly payment check.
 *   4. Deploy ▸ Manage deployments ▸ ✏️ ▸ Version: New version ▸ Deploy
 *      (keeps the same /exec URL the website already uses).
 *   5. On each Paystack payment page ▸ Edit ▸ Redirect URL:
 *        https://thementorineschool.com/partner/thanks.html
 *      On the Christmas gift page:
 *        https://thementorineschool.com/YourGiftforChristmas/thanks.html
 */

var SITE_SECRET = 'MS-signups-2026';          // must match SIGNUP_SECRET in assets/app.js
var CODE_SALT   = 'Mentorine-Ona-2026';       // must match CODE_SALT in assets/app.js
var ALPHABET    = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
var SENDER      = { name: 'The Mentorine School', email: 'admin@thementorineschool.com' };
var ADMIN_COPY  = 'admin@thementorineschool.com'; // gets a BCC of every thank-you email
var SITE        = 'https://thementorineschool.com';
var EXEC_URL = 'https://script.google.com/macros/s/AKfycbxsVsv4n0SZXwTj1JWZqITT1vYXly7WnBWDbYX6TM7txugxIansNDNZQ7RNmpzad9A8/exec';   // fixed, because Google can return the private /dev address when the hourly check asks
var TRIAL_DAYS  = 7;

// Amounts are in kobo (₦1 = 100 kobo)
function tierFor(amountKobo) {
  var n = amountKobo / 100;
  if (n >= 50000) return { id: 'lifetime', label: 'Lifetime Partner', days: 999, period: 'for life, including every new course we add as the school grows' };
  if (n >= 15000) return { id: 'year',     label: 'Year Partner',     days: 365, period: 'for a full year' };
  if (n >= 5000)  return { id: 'quarter',  label: 'Partner',          days: 90,  period: 'for 3 months' };
  return null;    // below ₦5,000: thanked as a supporter, no code
}

var TABS = {
  Students: ['Timestamp', 'Name', 'Email', 'Course', 'Plan', 'Source'],
  Partners: ['Timestamp', 'Name', 'Email', 'Tier', 'Amount (₦)', 'Paystack reference', 'Access code', 'Days', 'Email sent', 'Via'],
  Birthday: ['Timestamp', 'Name', 'Email', 'Course', 'Source', 'Device time'],
  ERJ:      ['First activated', 'Name', 'Email', 'Course', 'ERJ code', 'ERJ cohort', 'Last activated', 'Activations'],
  Gifts:    ['Timestamp', 'Name', 'Email', 'Phone', 'Amount (₦)', 'Reference', 'Status', 'Course', 'Gift pass', 'Pass emailed', 'Link emailed', 'Via'],
  Transfers: ['Timestamp', 'Name', 'Email', 'Phone', 'Amount (₦)', 'Course', 'Name on the bank account', 'Money seen', 'Reference', 'Sent to Gifts'],
  'Course requests': ['Timestamp', 'Course wanted', 'Name', 'Email', 'Phone', 'Status', 'Paid for this course', 'You were told'],
  'Follow-ups': ['Email', 'First email', 'Second email', 'Stopped'],
  'Other payments': ['Timestamp', 'Email', 'Amount (₦)', 'Reference', 'What Paystack says it was for']
};

/* Christmas Gift 2027 */
var GIFT_PAGE  = 'mentorine-christmas-gift';                    // the end of the Paystack page link
var GIFT_MIN   = 1000, GIFT_SEATS = 100;
var GIFT_CLOSE = '2027-01-03T23:59:59+01:00';
var GIFT_THANKS = SITE + '/YourGiftforChristmas/thanks.html?reference=';
var G = { AT: 1, NAME: 2, EMAIL: 3, PHONE: 4, AMOUNT: 5, REF: 6, STATUS: 7, COURSE: 8, PASS: 9, PASS_SENT: 10, LINK_SENT: 11, VIA: 12 };
var COURSES = {
  "software-development-full": "Software Development — Full Program",
  "software-development": "Software Development — Core (JS + HTML)",
  "javascript-developer": "JavaScript Developer",
  "frontend-developer": "Front-end Web Developer",
  "backend-developer": "Back-end Web Developer",
  "fullstack-developer": "Full-stack Developer",
  "mobile-developer": "Mobile App Developer (iOS/Android)",
  "data-analyst": "Data Analyst",
  "data-scientist": "Data Scientist",
  "ml-engineer": "Machine Learning Engineer",
  "cybersecurity-analyst": "Cybersecurity Analyst",
  "cloud-architect": "Cloud Architect (AWS/Azure)",
  "devops-engineer": "DevOps Engineer",
  "sdet": "SDET (Software Dev Engineer in Test)",
  "database-admin": "Database Administrator",
  "graphic-designer": "Graphic Designer",
  "product-designer": "Product Designer (UI/UX)",
  "motion-designer": "Motion Graphics Designer",
  "video-editor": "Video Editor",
  "ai-video-image-creator": "AI Video & Image Creator",
  "3d-artist": "3D Artist / Animator",
  "brand-designer": "Brand Identity Designer",
  "digital-marketer": "Digital Marketer",
  "content-creator": "Content Creator",
  "paid-ads-specialist": "Paid Ads Specialist",
  "seo-specialist": "SEO Specialist",
  "social-media-manager": "Social Media Manager",
  "email-marketer": "Email Marketing Specialist",
  "copywriter": "Copywriter",
  "project-manager": "Project Manager",
  "product-manager": "Product Manager",
  "sales-development": "Sales Development Rep (SDR)",
  "business-analyst": "Business Analyst",
  "shopify-assistant": "E-commerce & Shopify Assistant",
  "operations-manager": "Operations Manager",
  "bookkeeper": "Bookkeeper",
  "scrum-master": "Scrum Master",
  "recruiter": "Recruiter & Talent Sourcer",
  "healthcare-analyst": "Healthcare Analyst",
  "salesforce-admin": "Salesforce Administrator",
  "legal-assistant": "Legal Assistant",
  "virtual-assistant": "Virtual Assistant",
  "medical-virtual-assistant": "Medical Virtual Assistant",
  "customer-support": "Customer Support Specialist",
  "customer-success-manager": "Customer Success Manager",
  "community-manager": "Community Manager",
  "executive-assistant": "Executive Assistant (Remote)",
  "technical-support": "Technical Support Specialist",
  "remote-team-lead": "Remote Team Lead",
  "nocode-developer": "No-Code Developer (Bubble/Adalo)",
  "automation-specialist": "Zapier/Make Automation Specialist",
  "ai-data-trainer": "AI Data Trainer",
  "ai-prompt-engineer": "AI Prompt Engineer",
  "lowcode-builder": "Low-Code App Builder",
  "git-github": "Git & GitHub",
  "node-js": "Node.js",
  "react": "React",
  "javascript": "JavaScript",
  "ai-agent-creation": "AI Agent Creation",
  "cloudflare": "Cloudflare",
  "microsoft-office": "Microsoft Office",
  "google-workspace": "Google Workspace",
  "time-management": "Time Management"
};
var ERJ_DAYS = 90;

/* ============================ setup ============================ */
function setup() {
  Object.keys(TABS).forEach(tab_);
  giftSeatsTab_();
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (t.getHandlerFunction() === 'syncPayments') ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('syncPayments').timeBased().everyHours(1).create();
  var p = PropertiesService.getScriptProperties();
  Logger.log('Tabs ready. Hourly payment check on. PAYSTACK_SECRET ' + (p.getProperty('PAYSTACK_SECRET') ? 'set' : 'MISSING') +
             ', BREVO_KEY ' + (p.getProperty('BREVO_KEY') ? 'set' : 'MISSING') + '.');
}

/* ============================ web entry ============================ */
function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.paid) return paidPage_(String(p.paid), p.yes === '1');
  if (p.stop) return stopPage_(lower_(p.stop), String(p.k || ''), p.yes === '1');
  return json_({ ok: true, service: 'Mentorine students & partners', version: 6, courses: Object.keys(COURSES).length });
}

function doPost(e) {
  try {
    var b = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (b.secret !== SITE_SECRET) return json_({ ok: false, error: 'bad_secret' });
    var action = String(b.action || 'birthday');
    if (action === 'register') return json_(register_(b));
    if (action === 'confirm')  return json_(confirm_(String(b.reference || '')));
    if (action === 'erj')      return json_(erj_(b));
    if (action === 'gift')     return json_(gift_(String(b.reference || ''), String(b.course || '')));
    if (action === 'transfer') return json_(transfer_(b));
    if (action === 'request')  return json_(request_(b));
    if (action === 'birthday') { append_('Birthday', [new Date(), clip_(b.name), lower_(b.email), clip_(b.course), clip_(b.source), clip_(b.at)]); return json_({ ok: true }); }
    return json_({ ok: false, error: 'unknown_action' });
  } catch (err) {
    return json_({ ok: false, error: String(err && err.message || err) });
  }
}

/* ============================ students ============================ */
function register_(b) {
  var email = lower_(b.email), plan = clip_(b.plan);
  if (!email) return { ok: false, error: 'missing_email' };
  var isFree = /^free/i.test(plan);
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    if (isFree) {
      var used = rows_('Students').some(function (r) { return lower_(r[2]) === email && /^free/i.test(String(r[4])); });
      if (used) return { ok: true, trialUsed: true };
    }
    append_('Students', [new Date(), clip_(b.name), email, clip_(b.course), plan, clip_(b.source || 'register')]);
    return { ok: true, trialUsed: false, trialDays: isFree ? TRIAL_DAYS : 0 };
  } finally { lock.releaseLock(); }
}

/* ============================ ERJ students ============================ */
function erj_(b) {
  var email = lower_(b.email), code = clip_(b.code).toUpperCase().replace(/\s+/g, '');
  if (!email || !/^(ERJM-|ERJ-ALL|COHORT)/.test(code)) return { ok: false, error: 'bad_code' };
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var sh = tab_('ERJ'), rows = rows_('ERJ');
    for (var i = 0; i < rows.length; i++) {
      if (lower_(rows[i][2]) === email) {
        sh.getRange(i + 2, 7, 1, 2).setValues([[new Date(), Number(rows[i][7] || 1) + 1]]);
        return { ok: true, firstActivatedAt: new Date(rows[i][0]).toISOString(), days: ERJ_DAYS, again: true };
      }
    }
    var now = new Date();
    sh.appendRow([now, clip_(b.name), email, clip_(b.course), code, clip_(b.cohort), now, 1]);
    append_('Students', [now, clip_(b.name), email, clip_(b.course), 'ERJ Partner — 3 months', 'erj']);
    return { ok: true, firstActivatedAt: now.toISOString(), days: ERJ_DAYS, again: false };
  } finally { lock.releaseLock(); }
}

/* ============================ partners ============================ */
function confirm_(reference) {
  if (!/^[A-Za-z0-9_.\-]{4,100}$/.test(reference)) return { ok: false, error: 'bad_reference' };
  var done = findPartner_(reference);
  if (done) return publicResult_(done);                      // already processed: same answer, no 2nd email
  var tx = paystack_('/transaction/verify/' + encodeURIComponent(reference));
  if (!tx || !tx.status || !tx.data || tx.data.status !== 'success') return { ok: false, error: 'not_paid' };
  var from = origin_(tx.data);
  if (from === 'gift' || from === 'other') return { ok: false, error: 'not_partner' };
  return publicResult_(process_(tx.data, 'redirect'));
}

/* Which page was this payment made on? One Paystack business sells several brands,
   so the amount alone says nothing. 'unknown' = Paystack gave no page or plan. */
function origin_(tx) {
  var about = JSON.stringify([tx.metadata, tx.source, tx.plan, tx.plan_object]).toLowerCase();
  if (about.indexOf(GIFT_PAGE) !== -1) return 'gift';
  if (/tms-|tmspartners/.test(about)) return 'partner';
  return /\/pay\/|pln_/.test(about) ? 'other' : 'unknown';
}

function syncPayments() {
  var own = PropertiesService.getScriptProperties().getProperty('PAYSTACK_GIFT_SECRET');
  syncAccount_('LAST_SYNC', undefined, function (tx) {
    var from = origin_(tx);
    if (from === 'partner') { if (!findPartner_(tx.reference)) process_(tx, 'hourly check'); }
    else if (from === 'gift') addGift_(tx, 'hourly check');
    else if (!findPartner_(tx.reference) && !giftRow_(tx.reference)) logOther_(tx);
  });
  if (own) syncAccount_('LAST_GIFT_SYNC', own, function (tx) { if (origin_(tx) === 'gift') addGift_(tx, 'hourly check'); });
  rows_('Transfers').forEach(function (v) { if (v[7] === true && !v[9]) approveTransfer_(v[8]); });
  courseRequests_();
  giftFollowUps_();
  if (PropertiesService.getScriptProperties().getProperty('FOLLOW_UPS') === 'on') sendFollowUps_(new Date());
}

function syncAccount_(prop, key, each) {
  var props = PropertiesService.getScriptProperties();
  var last = props.getProperty(prop), started = new Date().toISOString(), page = 1, more = true;
  // look back a day further: a bank transfer can settle hours after the page was opened
  var since = new Date((last ? Date.parse(last) : Date.now() - 2 * 86400000) - 86400000).toISOString();
  while (more && page <= 10) {
    var res = paystack_('/transaction?status=success&perPage=100&page=' + page + '&from=' + encodeURIComponent(since), key);
    if (!res || !res.status) throw new Error('Paystack did not answer the hourly check');   // LAST_SYNC stays, so nothing is skipped
    res.data.forEach(each);
    more = res.data.length === 100; page++;
  }
  props.setProperty(prop, started);
}

function logOther_(tx) {
  if (rows_('Other payments').some(function (r) { return String(r[3]) === String(tx.reference); })) return;
  var plan = (tx.plan_object && tx.plan_object.name) || (tx.plan && tx.plan.name) || '';
  append_('Other payments', [new Date(), lower_((tx.customer || {}).email), Math.round(tx.amount / 100), tx.reference,
    clip_(plan || (tx.metadata && tx.metadata.referrer) || JSON.stringify(tx.metadata || ''))]);
}

function process_(tx, via) {
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var existing = findPartner_(tx.reference); if (existing) return existing;
    var c = tx.customer || {}, email = lower_(c.email);
    var name = clip_([c.first_name, c.last_name].filter(String).join(' ')) || email.split('@')[0];
    var naira = Math.round(tx.amount / 100), tier = tierFor(tx.amount);
    var code = tier ? mintCode_(email, tier.days) : '';
    var sent = sendThanks_(name, email, tier, code, naira);
    var rec = [new Date(), name, email, tier ? tier.label : 'Supporter', naira, tx.reference, code, tier ? tier.days : '', sent ? 'yes' : 'FAILED', via];
    append_('Partners', rec);
    return rec;
  } finally { lock.releaseLock(); }
}

function publicResult_(rec) {
  // Shown on the thanks page; the code also goes by email.
  return { ok: true, name: rec[1], email: rec[2], tier: rec[3], amount: rec[4], code: rec[6], days: rec[7], emailed: rec[8] === 'yes' };
}

/* ============================ course wait list ============================ */
var ASK_NEED = 3, ASK_MIN = 5000;
var A = { AT: 0, COURSE: 1, EMAIL: 3, STATUS: 5, COUNT: 6, TOLD: 7 };
function request_(b) {
  var course = plain_(b.course).slice(0, 80), name = plain_(b.name), email = lower_(b.email);
  if (!course || !name || !/^[^\s@=+\-][^\s@]*@[^\s@]+\.[^\s@]+$/.test(email)) return { ok: false, error: 'missing' };
  var row = [new Date(), course, name, email, plain_(b.phone), 'Waiting for payment', '', ''];
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var rows = rows_('Course requests');
    for (var i = 0; i < rows.length; i++) if (lower_(rows[i][A.EMAIL]) === email && rows[i][A.STATUS] === 'Waiting for payment') {
      tab_('Course requests').getRange(i + 2, 1, 1, row.length).setValues([row]);   // not paid yet: the newest choice replaces it
      return { ok: true };
    }
    append_('Course requests', row);
    return { ok: true };
  } finally { lock.releaseLock(); }
}
function courseRequests_() {
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var rows = rows_('Course requests'), partners = rows_('Partners'), sh = tab_('Course requests'), by = {};
    var paid = function (r) { return /^paid$/i.test(String(r[A.STATUS]).trim()); };
    rows.forEach(function (r, i) {
      if (r[A.STATUS] === 'Waiting for payment' && partners.some(function (p) { return lower_(p[2]) === lower_(r[A.EMAIL]) && Number(p[4]) >= ASK_MIN && new Date(p[0]) >= new Date(r[A.AT]); }))
        sh.getRange(i + 2, A.STATUS + 1).setValue(r[A.STATUS] = 'Paid');
      var key = String(r[A.COURSE]).toLowerCase().replace(/[^a-z0-9]/g, '');
      (by[key] = by[key] || []).push(i);
    });
    Object.keys(by).forEach(function (k) {
      var who = {}, mine = by[k]; mine.forEach(function (i) { if (paid(rows[i])) who[lower_(rows[i][A.EMAIL])] = rows[i]; });
      var n = Object.keys(who).length, told = mine.some(function (i) { return rows[i][A.TOLD] === 'yes'; });
      if (n >= ASK_NEED && !told) told = mail_('Mentorine', ADMIN_COPY, 'Time to build: ' + rows[mine[0]][A.COURSE],
        '<p><strong>' + n + ' people have paid for this course:</strong> ' + esc_(rows[mine[0]][A.COURSE]) + '</p><p>' +
        Object.keys(who).map(function (e) { return esc_(who[e][2]) + ', ' + esc_(e) + ', ' + esc_(who[e][4]); }).join('<br>') + '</p><p>Build it, put it live, then tell them.</p>', true);
      mine.forEach(function (i) {
        if (rows[i][A.COUNT] !== n) sh.getRange(i + 2, A.COUNT + 1).setValue(n);
        if (told && rows[i][A.TOLD] !== 'yes') sh.getRange(i + 2, A.TOLD + 1).setValue('yes');
      });
    });
  } finally { lock.releaseLock(); }
}

/* ============================ Christmas gifts ============================ */
function giftKey_() { return PropertiesService.getScriptProperties().getProperty('PAYSTACK_GIFT_SECRET') || undefined; }

function giftRow_(ref) {      // {n: sheet row number, v: values} or null
  var rows = rows_('Gifts');
  for (var i = 0; i < rows.length; i++) if (String(rows[i][G.REF - 1]) === String(ref)) return { n: i + 2, v: rows[i] };
  return null;
}
function giftSet_(n, col, value) { tab_('Gifts').getRange(n, col).setValue(value); }

function addGift_(tx, via) {
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    if (giftRow_(tx.reference)) return;
    var c = tx.customer || {}, naira = Math.floor(tx.amount / 100);
    var status = tx.currency && tx.currency !== 'NGN' ? 'Check: not naira' :
      naira < GIFT_MIN ? 'Below ₦1,000' :
      Date.parse(tx.paid_at || tx.paidAt || new Date()) > Date.parse(GIFT_CLOSE) ? 'Paid after 3 January' : 'Choose course';
    append_('Gifts', [new Date(), clip_([c.first_name, c.last_name].filter(String).join(' ')), lower_(c.email), clip_(c.phone), naira, tx.reference, status, '', '', '', '', via]);
  } finally { lock.releaseLock(); }
}

/* The thanks page calls this twice: first to confirm the payment, then with the chosen course. */
function gift_(ref, slug) {
  if (!/^[A-Za-z0-9_.\-]{4,100}$/.test(ref)) return { ok: false, error: 'bad_reference' };
  if (!giftRow_(ref)) {
    var tx = paystack_('/transaction/verify/' + encodeURIComponent(ref), giftKey_());
    if (!tx || !tx.status || !tx.data || tx.data.status !== 'success') return { ok: false, error: 'not_paid' };
    var from = origin_(tx.data);
    if (from === 'partner' || from === 'other' || findPartner_(ref)) return { ok: false, error: 'not_gift' };
    addGift_(tx.data, 'redirect');
  }
  if (slug) { var err = givePass_(ref, slug); if (err) return { ok: false, error: err, full: fullCourses_() }; }
  var v = giftRow_(ref).v, slugNow = slugOf_(v[G.COURSE - 1]);
  return { ok: true, name: v[G.NAME - 1], email: lower_(v[G.EMAIL - 1]), amount: v[G.AMOUNT - 1], status: v[G.STATUS - 1],
           course: slugNow, code: v[G.PASS - 1], emailed: v[G.PASS_SENT - 1] === 'yes', full: fullCourses_() };
}

/* Locked, so two people can never take the 100th seat together. */
function givePass_(ref, slug) {
  if (!COURSES.hasOwnProperty(slug)) return 'bad_course';
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var row = giftRow_(ref);
    if (row.v[G.PASS - 1]) return '';                               // already chosen: the first choice stands
    if (row.v[G.STATUS - 1] !== 'Choose course') return 'not_eligible';
    if (fullCourses_().indexOf(slug) !== -1) return 'full';
    var email = lower_(row.v[G.EMAIL - 1]);
    var code = mintGift_(slug, email);
    tab_('Gifts').getRange(row.n, G.STATUS, 1, 3).setValues([['Pass given', COURSES[slug], code]]);
    giftSet_(row.n, G.PASS_SENT, sendPass_(row.v[G.NAME - 1], email, slug, code) ? 'yes' : 'FAILED');
    return '';
  } finally { lock.releaseLock(); }
}

function giftFollowUps_() {
  rows_('Gifts').forEach(function (v, i) {
    var n = i + 2, email = lower_(v[G.EMAIL - 1]), ref = v[G.REF - 1], status = v[G.STATUS - 1];
    if (!email) return;
    if (!ref && Number(v[G.AMOUNT - 1]) >= GIFT_MIN) {               // a bank transfer you added by hand
      ref = 'TRANSFER-' + Utilities.getUuid(); status = 'Choose course';
      tab_('Gifts').getRange(n, G.REF, 1, 2).setValues([[ref, status]]);
      giftSet_(n, G.AT, new Date()); giftSet_(n, G.VIA, 'bank transfer');
    }
    if (status === 'Choose course' && v[G.LINK_SENT - 1] !== 'yes') giftSet_(n, G.LINK_SENT, sendGiftLink_(v[G.NAME - 1], email, ref) ? 'yes' : 'FAILED');
    if (v[G.PASS - 1] && v[G.PASS_SENT - 1] !== 'yes' && slugOf_(v[G.COURSE - 1]))
      giftSet_(n, G.PASS_SENT, sendPass_(v[G.NAME - 1], email, slugOf_(v[G.COURSE - 1]), v[G.PASS - 1]) ? 'yes' : 'FAILED');
  });
}

function slugOf_(name) { return Object.keys(COURSES).filter(function (k) { return COURSES[k] === name; })[0] || ''; }
/* Bank transfers. The reference is secret: only the email to admin@ and the sheet show it before you approve. */
function transfer_(b) {
  var name = plain_(b.name), email = lower_(b.email), payer = plain_(b.payer), naira = Math.floor(Number(b.amount)), slug = String(b.course || ''), file = String(b.file || '');
  if (new Date() > new Date(GIFT_CLOSE)) return { ok: false, error: 'closed' };
  if (!name || !payer || !/^[^\s@=+\-][^\s@]*@[^\s@]+\.[^\s@]+$/.test(email)) return { ok: false, error: 'missing' };
  if (!(naira >= GIFT_MIN && naira < 1e8)) return { ok: false, error: 'amount' };
  if (!COURSES.hasOwnProperty(slug)) return { ok: false, error: 'bad_course' };
  if (fullCourses_().indexOf(slug) !== -1) return { ok: false, error: 'full', full: fullCourses_() };
  var kind = b.type === 'application/pdf' ? 'pdf' : b.type === 'image/jpeg' ? 'jpg' : '';
  if (!kind || file.length < 100 || file.length > 5e6 || /[^A-Za-z0-9+\/=]/.test(file)) return { ok: false, error: 'bad_file' };
  var ref = 'TRANSFER-' + Utilities.getUuid(), day = Date.now() - 86400000;
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var rows = rows_('Transfers');
    if (rows.some(function (v) { return !v[9] && lower_(v[2]) === email; })) return { ok: true, already: true };
    // shortcut: at most 40 in a day, so a prankster cannot use up Brevo's daily emails; raise it if a real day gets that busy
    if (rows.filter(function (v) { return new Date(v[0]).getTime() > day; }).length >= 40) return { ok: false, error: 'busy' };
    append_('Transfers', [new Date(), name, email, plain_(b.phone), naira, COURSES[slug], payer, false, ref, '']);
    var sh = tab_('Transfers'); sh.getRange(sh.getLastRow(), 8).insertCheckboxes();
  } finally { lock.releaseLock(); }
  var line = function (a, v) { return '<strong>' + a + ':</strong> ' + esc_(v) + '<br>'; };
  mail_('Mentorine', ADMIN_COPY, 'Check your bank: ₦' + naira.toLocaleString() + ' from ' + payer,
    '<p>Someone says they paid for a Christmas gift course by bank transfer. The receipt is attached.</p><p>' + line('Money should come from', payer) + line('Amount', '₦' + naira.toLocaleString()) +
    line('Student', name) + line('Email', email) + line('Phone', clip_(b.phone)) + line('Course', COURSES[slug]) + '</p>' +
    '<p><strong>Open your bank app first.</strong> A receipt can be faked. When you have seen the money, press this:</p>' + bigLink_(EXEC_URL + '?paid=' + ref, 'I have seen the money') +
    '<p>If the money is not there, do nothing. No pass is sent.</p>', true, { name: 'receipt.' + kind, content: file });
  return { ok: true };
}
function approveTransfer_(ref) {
  var t = null, lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var rows = rows_('Transfers'), i = rows.map(function (v) { return String(v[8]); }).indexOf(ref);
    if (i === -1) return null;
    t = rows[i];
    if (!giftRow_(ref)) append_('Gifts', [new Date(), t[1], lower_(t[2]), t[3], t[4], ref, 'Choose course', '', '', '', '', 'bank transfer']);
    tab_('Transfers').getRange(i + 2, 8).setValue(true); tab_('Transfers').getRange(i + 2, 10).setValue('yes');
  } finally { lock.releaseLock(); }
  if (givePass_(ref, slugOf_(t[5]))) giftFollowUps_();   // the course filled up meanwhile: email the link to choose another
  return giftRow_(ref).v;
}
/* A button first, because some mail apps open every link by themselves. */
function paidPage_(ref, yes) {
  var t = rows_('Transfers').filter(function (v) { return String(v[8]) === ref; })[0];
  if (!t) return page_('We could not find this transfer. Open the Transfers tab in your sheet.');
  var who = esc_(t[1]) + ' (' + esc_(t[2]) + ')';
  if (t[9] || yes) {
    var g = t[9] ? giftRow_(ref).v : approveTransfer_(ref);
    return page_(g[G.PASS_SENT - 1] === 'yes' ? 'Done. The gift pass for ' + esc_(g[G.COURSE - 1]) + ' has been emailed to ' + who + '.' :
      g[G.PASS - 1] ? 'Approved, but the email did not go. It will be tried again within the hour for ' + who + '.' :
      'Approved. The course is full, so ' + who + ' will get a link to choose another one.');
  }
  return page_('Have you seen ₦' + Number(t[4]).toLocaleString() + ' from <strong>' + esc_(t[6]) + '</strong> in your bank account?</p><p>This sends the pass for ' + esc_(t[5]) + ' to ' + who + '.</p><p>' +
    bigLink_(EXEC_URL + '?paid=' + encodeURIComponent(ref) + '&yes=1', 'Yes, send the pass'));
}
function bigLink_(url, label) { return '<a target="_top" style="display:inline-block;background:#0D8C4F;color:#fff;text-decoration:none;font-weight:700;padding:12px 22px;border-radius:8px" href="' + esc_(url) + '">' + label + '</a>'; }
function page_(msg) {
  return HtmlService.createHtmlOutput('<div style="font:18px/1.6 Segoe UI,Arial,sans-serif;max-width:480px;margin:60px auto;padding:0 20px"><p style="font-weight:700;color:#0D8C4F">The Mentorine School</p><p>' + msg + '</p></div>')
    .setTitle('The Mentorine School').addMetaTag('viewport', 'width=device-width, initial-scale=1');
}
function fullCourses_() {
  var n = {}; rows_('Gifts').forEach(function (v) { if (v[G.PASS - 1]) n[v[G.COURSE - 1]] = (n[v[G.COURSE - 1]] || 0) + 1; });
  return Object.keys(COURSES).filter(function (k) { return (n[COURSES[k]] || 0) >= GIFT_SEATS; });
}
function giftSeatsTab_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(); if (ss.getSheetByName('Gift seats')) return;
  var rows = [['Course', 'Seats taken (of ' + GIFT_SEATS + ')']].concat(Object.keys(COURSES).map(function (k, i) {
    return [COURSES[k], '=COUNTIFS(Gifts!H:H,A' + (i + 2) + ',Gifts!I:I,"MS-*")']; }));
  var sh = ss.insertSheet('Gift seats'); sh.getRange(1, 1, rows.length, 2).setValues(rows); sh.setFrozenRows(1);
}
/* Same pass as mintGiftCode() in assets/app.js: one email, one course, 1 Jan to 1 Dec 2027. */
function mintGift_(slug, email) {
  var base = 'MS-' + slug.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 4) + '-334-' + rand4_();
  return base + '-' + signChars_(base + '|' + email + '|' + slug + '|GIFT|' + CODE_SALT, 4);
}
function sendGiftLink_(name, email, ref) {
  return mail_(name, email, 'Your Christmas gift is confirmed. Choose your course',
    '<p>Hello ' + first_(name) + ',</p><p>Thank you. Your gift is confirmed.</p><p>One step is left. Choose the one course you will finish in 2027:</p>' +
    '<p><a href="' + GIFT_THANKS + encodeURIComponent(ref) + '">Choose my course</a></p>' +
    '<p>There are 100 seats per course, so please choose early.</p><p>Thank you,<br>Oluwaseyi Ashiru<br>The Mentorine School</p>');
}
function sendPass_(name, email, slug, code) {
  var link = SITE + '/access.html?via=gift&course=' + encodeURIComponent(slug) + '&email=' + encodeURIComponent(email) + '&code=' + encodeURIComponent(code);
  return mail_(name, email, 'Your gift pass: ' + COURSES[slug],
    '<p>Hello ' + first_(name) + ',</p><p>Thank you for your gift. Your seat is confirmed.</p>' +
    '<p>Course: <strong>' + esc_(COURSES[slug]) + '</strong><br>Open from 1 January to 1 December 2027</p>' + codeBox_('Your gift pass', code, email) +
    '<p>From 1 January, <a href="' + esc_(link) + '">open your course here</a> and create a password. Please keep this email until then.</p>' +
    '<p>Take one step at a time and give 2027 your best.</p><p>Thank you,<br>Oluwaseyi Ashiru<br>The Mentorine School</p>');
}

/* ============================ free 7 days: at most two follow-ups ============================ */
var FOLLOW_MAX = 10;   // shortcut: 10 an hour, 8 AM to 8 PM, so passes and codes always fit in Brevo's daily limit; raise it on a bigger Brevo plan
function startFollowUps() { PropertiesService.getScriptProperties().setProperty('FOLLOW_UPS', 'on'); Logger.log('Follow-ups are ON.'); }
function stopFollowUps()  { PropertiesService.getScriptProperties().setProperty('FOLLOW_UPS', 'off'); Logger.log('Follow-ups are OFF.'); }
function previewFollowUps() {
  var due = dueFollowUps_(new Date());
  [1, 2].forEach(function (n) { followUp_(n, 'Sample', ADMIN_COPY, 'bookkeeper', new Date()); });
  Logger.log('Both samples sent to ' + ADMIN_COPY + '. Waiting for an email right now: ' + due.length + '\n' +
    due.map(function (d) { return (d.n === 1 ? 'first   ' : 'second  ') + d.email; }).join('\n'));
}

function dueFollowUps_(now) {
  var DAY = 86400000, giftOpen = now < new Date(GIFT_CLOSE), skip = {}, log = {}, seen = {}, due = [];
  rows_('Partners').forEach(function (r) { if (r[6]) skip[lower_(r[2])] = 1; });
  rows_('ERJ').forEach(function (r) { skip[lower_(r[2])] = 1; });
  rows_('Gifts').forEach(function (r) { if (r[G.STATUS - 1] === 'Choose course' || r[G.PASS - 1]) skip[lower_(r[G.EMAIL - 1])] = 1; });
  rows_('Follow-ups').forEach(function (r) { log[lower_(r[0])] = r; });
  rows_('Students').forEach(function (r) {
    var email = lower_(r[2]), age = (now - new Date(r[0])) / DAY, l = log[email] || [];
    if (!/^free/i.test(String(r[4])) || !/^\S+@\S+\.\S+$/.test(email) || seen[email]) return;
    seen[email] = 1;
    if (skip[email] || l[2] || l[3]) return;
    var n = age >= 8 ? 2 : age >= 5 && !l[1] ? 1 : 0;
    if (n === 2 && l[1] && (now - new Date(l[1])) / DAY < 2) return;     // never two emails close together
    if (n === 2 && age > 30 && !giftOpen) return;                        // too long ago, and no gift to tell them about
    if (n) due.push({ n: n, name: r[1], email: email, course: r[3] });
  });
  return due;
}
function sendFollowUps_(now) {
  var hour = (now.getUTCHours() + 1) % 24; if (hour < 8 || hour >= 20) return;   // Lagos time
  dueFollowUps_(now).slice(0, FOLLOW_MAX).every(function (d) {
    var ok = followUp_(d.n, d.name, d.email, d.course, now);
    followLog_(d.email, d.n + 1, ok ? now : 'FAILED');
    return ok;                                                           // Brevo is down: try the others next hour
  });
}
function followLog_(email, col, value) {
  var rows = rows_('Follow-ups');
  for (var i = 0; i < rows.length; i++) if (lower_(rows[i][0]) === email) { tab_('Follow-ups').getRange(i + 2, col).setValue(value); return; }
  var row = [email, '', '', '']; row[col - 1] = value; append_('Follow-ups', row);
}
function followUp_(n, name, email, course, now) {
  var title = COURSES.hasOwnProperty(course) ? COURSES[course] : '', gift = now < new Date(GIFT_CLOSE);
  var button = function (url, text) { return '<p style="margin:14px 0 26px"><a href="' + url + '" style="display:inline-block;background:#0D8C4F;color:#fff;text-decoration:none;font-weight:700;padding:12px 22px;border-radius:8px">' + text + '</a></p>'; };
  var stop = EXEC_URL + '?stop=' + encodeURIComponent(email) + '&k=' + stopKey_(email);
  var body = '<p>Hello ' + first_(name) + ',</p>' + (n === 1
      ? '<p>Your free 7 days' + (title ? ' on <strong>' + esc_(title) + '</strong>' : '') + ' are nearly over.</p><p>How far have you gone?</p><p>If you have started, do not stop now. Here is how to continue.</p>'
      : '<p>Your free 7 days' + (title ? ' on <strong>' + esc_(title) + '</strong>' : '') + ' are over.</p><p>Did you finish what you started?</p><p>You can still continue. This is my last email about it.</p>') +
    '<p><strong>Every course for 90 days: ₦5,000</strong><br>Use this same email on Paystack. Your access code will come to it.</p>' + button('https://paystack.shop/pay/tms-monthly', 'Continue for 90 days') +
    (gift ? '<p><strong>Or one course for 2027: a gift of ₦1,000 or more</strong><br>Choose the one course you will finish. It opens on 1 January. Claims close on 3 January.</p>' + button(SITE + '/YourGiftforChristmas/', 'Choose my one course') : '') +
    '<p>Choose one skill. Finish it.</p><p>Thank you,<br>Oluwaseyi Ashiru<br>The Mentorine School</p>' +
    '<p style="font-size:12px;color:#6B655C;border-top:1px solid #E5E0D8;padding-top:12px">You registered for the free 7 days at thementorineschool.com. We send at most two of these emails. <a href="' + esc_(stop) + '" style="color:#6B655C">Stop these emails</a></p>';
  return mail_(name, email, n === 1 ? 'Your free 7 days are nearly over' : 'Your free 7 days are over. Do you want to continue?', body, true);
}
function stopKey_(email) { return signChars_('stop|' + email + '|' + CODE_SALT, 8); }
/* A button first, because some mail apps open every link by themselves. */
function stopPage_(email, key, yes) {
  var good = key === stopKey_(email); if (good && yes) followLog_(email, 4, new Date());
  var msg = !good ? 'This link is not complete. Please write to ' + ADMIN_COPY + ' and we will stop the emails.' :
    yes ? 'Done. You will not get these emails again. Emails about something you buy still reach you.' :
    'Stop the reminder emails to ' + esc_(email) + '?</p><p>' + bigLink_(EXEC_URL + '?stop=' + encodeURIComponent(email) + '&k=' + key + '&yes=1', 'Yes, stop them');
  return page_(msg);
}

/* ============================ access codes ============================
   Same format as the site: MS-ALL-<days>-<rand>-<sig>. "ALL" = every course.
   The signature includes the email, so a code only works for that email. */
function signChars_(str, n) {
  var h1 = 0x811c9dc5, h2 = 0x1234567;
  for (var i = 0; i < str.length; i++) {
    var c = str.charCodeAt(i);
    h1 = (h1 ^ c) >>> 0; h1 = (h1 * 0x01000193) >>> 0;   // same (float) maths as assets/app.js
    h2 = (((h2 << 5) - h2) + c) >>> 0;
  }
  var out = '', mix = (h1 ^ h2) >>> 0;
  for (var k = 0; k < n; k++) {
    out += ALPHABET.charAt(mix % ALPHABET.length);
    mix = (Math.floor(mix / ALPHABET.length) + h1 + (k + 1) * 2654435761) >>> 0;
  }
  return out;
}
function rand4_() { var r = ''; for (var i = 0; i < 4; i++) r += ALPHABET.charAt(Math.floor(Math.random() * ALPHABET.length)); return r; }
function mintCode_(email, days) {
  var base = 'MS-ALL-' + days + '-' + rand4_();
  return base + '-' + signChars_(base + '|' + email + '|' + CODE_SALT, 4);
}

/* ============================ email (Brevo) ============================ */
function first_(name) { return esc_(String(name || '').split(' ')[0] || 'friend'); }
function codeBox_(label, code, email) {
  return '<div style="margin:24px 0;padding:18px 20px;border:2px solid #0D8C4F;border-radius:10px;text-align:center">' +
    '<div style="font-size:12px;letter-spacing:2px;color:#5A5A5A;text-transform:uppercase">' + label + '</div>' +
    '<div style="font-family:Consolas,Menlo,monospace;font-size:22px;letter-spacing:3px;font-weight:700;color:#0D8C4F;margin-top:6px">' + code + '</div>' +
    '<div style="font-size:12px;color:#8A8378;margin-top:6px">Works only with ' + esc_(email) + '</div></div>';
}
function sendThanks_(name, email, tier, code, naira) {
  var first = first_(name);
  var naira_ = '₦' + Number(naira).toLocaleString('en-NG');
  var subject, body;
  if (tier) {
    subject = 'Congratulations, Partner! Your Mentorine access code is inside';
    body =
      '<p>Dear ' + first + ',</p>' +
      '<p><strong>Congratulations, and thank you.</strong> Your partnership of ' + naira_ + ' is confirmed. ' +
      'You are now a <strong>' + esc_(tier.label) + '</strong> of The Mentorine School, with every course open to you ' + esc_(tier.period) + '.</p>' +
      '<p>Your partnership does more than open the courses for you. It pays for hosting, new course uploads and the day-to-day logistics ' +
      'that keep learning free for others who are just starting out. Thank you for making that possible.</p>' +
      codeBox_('Your access code', code, email) +
      '<p><strong>To start:</strong></p><ol>' +
      '<li>Go to <a href="' + SITE + '/register.html?plan=partner">thementorineschool.com</a> and register (or log in) with <strong>' + esc_(email) + '</strong>.</li>' +
      '<li>Open <a href="' + SITE + '/access.html">Enter access code</a> and paste the code above.</li>' +
      '<li>Every course is now open. Pick one and begin.</li></ol>' +
      '<p>Questions? Just reply to this email.</p>' +
      '<p>With gratitude,<br>The Mentorine School team<br><span style="color:#8A8378">by Ona Services Ltd</span></p>';
  } else {
    subject = 'Thank you for supporting The Mentorine School';
    body =
      '<p>Dear ' + first + ',</p><p>Thank you for your gift of ' + naira_ + '. It goes straight into hosting, new course uploads and logistics, ' +
      'so more people can learn for free.</p><p>Partnerships start at ₦5,000 and open every course for you too. ' +
      'If you meant to partner, reply to this email and we\'ll sort it out.</p><p>With gratitude,<br>The Mentorine School team</p>';
  }
  return mail_(name, email, subject, body);
}
function mail_(name, email, subject, body, noCopy, file) {
  var key = PropertiesService.getScriptProperties().getProperty('BREVO_KEY');
  if (!key || !email) return false;
  var html = '<div style="font-family:Segoe UI,Arial,sans-serif;font-size:15px;line-height:1.6;color:#0A0A0A;max-width:560px;margin:auto">' +
             '<div style="font-family:Georgia,serif;font-weight:700;font-size:18px;color:#0D8C4F;margin-bottom:18px">THE MENTORINE SCHOOL</div>' + body + '</div>';
  var payload = { sender: SENDER, to: [{ email: email, name: name || email }], replyTo: SENDER, subject: subject, htmlContent: html };
  if (ADMIN_COPY && ADMIN_COPY !== email && !noCopy) payload.bcc = [{ email: ADMIN_COPY }];
  if (file) payload.attachment = [file];
  var r = UrlFetchApp.fetch('https://api.brevo.com/v3/smtp/email', {
    method: 'post', contentType: 'application/json', headers: { 'api-key': key, accept: 'application/json' },
    payload: JSON.stringify(payload), muteHttpExceptions: true
  });
  return r.getResponseCode() >= 200 && r.getResponseCode() < 300;
}

/* ============================ helpers ============================ */
function paystack_(path, otherKey) {
  var key = otherKey || PropertiesService.getScriptProperties().getProperty('PAYSTACK_SECRET');
  if (!key) throw new Error('PAYSTACK_SECRET not set in Script properties');
  var r = UrlFetchApp.fetch('https://api.paystack.co' + path, { headers: { Authorization: 'Bearer ' + key }, muteHttpExceptions: true });
  try { return JSON.parse(r.getContentText()); } catch (e) { return null; }
}
function tab_(name) {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(name);
  if (!sh) {
    // first run: reuse the old single tab for the birthday sign-ups
    if (name === 'Birthday' && ss.getSheets().length && ss.getSheets()[0].getRange(1, 1).getValue() === 'Timestamp' &&
        ss.getSheets()[0].getRange(1, 5).getValue() === 'Source') { sh = ss.getSheets()[0]; sh.setName('Birthday'); }
    else { sh = ss.insertSheet(name); }
  }
  if (sh.getLastRow() === 0) { sh.appendRow(TABS[name]); sh.setFrozenRows(1); sh.getRange(1, 1, 1, TABS[name].length).setFontWeight('bold'); }
  return sh;
}
function append_(name, row) { tab_(name).appendRow(row); }
function rows_(name) { var sh = tab_(name); return sh.getLastRow() < 2 ? [] : sh.getRange(2, 1, sh.getLastRow() - 1, TABS[name].length).getValues(); }
function findPartner_(ref) { var r = rows_('Partners').filter(function (x) { return String(x[5]) === String(ref); }); return r.length ? r[0] : null; }
function plain_(v) { return clip_(v).trim().replace(/^[=+\-@]+/, ''); }   // a sheet would run a text that starts with =
function clip_(v) { return String(v == null ? '' : v).slice(0, 200); }
function lower_(v) { return clip_(v).trim().toLowerCase(); }
function esc_(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
