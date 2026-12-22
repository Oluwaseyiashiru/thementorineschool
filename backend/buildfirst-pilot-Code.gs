/**
 * THE MENTORINE SCHOOL — Build First pilot: the sign-up site's memory
 * (Google Apps Script). Module 6 saves sign-ups, Module 7 is the control
 * room's server side, Module 8 is the server's own rules.
 *
 * This is a SEPARATE Apps Script project from the live "Mentorine Backend".
 * It lives on the pilot's own Sheet ("Mentorine Teaching Copy: Sign-ups"),
 * owned by mentorineschooltd@gmail.com. It never touches the live Students,
 * Partners or ERJ tabs.
 *
 * Emails go out through Brevo, the same way the live backend sends them,
 * from admin@thementorineschool.com: one when a student registers (with
 * their reference code) and one when the admin approves them.
 *
 * SECRETS — never put these in the website or GitHub.
 *   Apps Script editor ▸ Project Settings (gear) ▸ Script properties ▸ Add:
 *     ADMIN_KEY     the pilot's admin key (NOT the live site's key)
 *     BREVO_KEY     xkeysib-…  (the same Brevo key the live backend uses)
 *     SEND_EMAILS   yes        (leave it out to save sign-ups without emailing)
 *
 * SETUP (signed in as mentorineschooltd@gmail.com)
 *   1. Open the pilot Sheet ▸ Extensions ▸ Apps Script. Paste this file over Code.gs. Save.
 *   2. Add the script properties above.
 *   3. Deploy ▸ New deployment ▸ Web app. Execute as: Me. Who has access: Anyone. Deploy, approve.
 *   4. Put the /exec URL in buildfirst/signup/config.js.
 *   If you edit this file later: Deploy ▸ Manage deployments ▸ ✏️ ▸ Version: New version ▸ Deploy.
 */

const SHEET_NAME = "SignUps";
const HEADERS = ["Timestamp", "Ref", "Name", "Email", "Phone", "Course", "Status", "Approved At", "Access code"];

// Course access through the live site's existing login. On approval this script
// mints a normal Mentorine access code for the course the student chose, the same
// kind admissions issues, signed the same way as assets/app.js. Pilot codes have BF
// at the start of the random part (MS-DATA-60-BF..), so the site knows they are on
// the pilot. The tags must match the courses in assets/buildfirst-course.js.
const CODE_SALT = "Mentorine-Ona-2026";               // must match CODE_SALT in assets/app.js
const CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
const PILOT_DAYS = 60;
// Sign-up form course  ->  the live site's course (its training portal) and code tag
const COURSE_TRACKS = {
  "FullStack Web Development": { slug: "fullstack-developer", name: "Full-Stack Developer",     tag: "FULL" },
  "Frontend Basics":           { slug: "frontend-developer",  name: "Front-End Web Developer",  tag: "FRON" },
  "Data Analysis":             { slug: "data-analyst",        name: "Data Analyst",             tag: "DATA" },
  "UI/UX Design":              { slug: "product-designer",    name: "Product Designer (UI/UX)", tag: "PROD" }
};
const COURSES = Object.keys(COURSE_TRACKS);

// Email (Brevo), same sender as the live backend.
const SENDER = { name: "The Mentorine School", email: "admin@thementorineschool.com" };
const SITE = "https://thementorineschool.com";
const EMAILS_PER_DAY = 100; // a public practice form shouldn't be able to send unlimited mail

/* ---------- Entry points ---------- */

// Opening the /exec link in a browser shows this. Handy to check the script is live.
function doGet() {
  return reply({ ok: true, message: "Mentorine Build First pilot is running." });
}

// The site sends every request here as JSON text.
function doPost(e) {
  let data;
  try {
    data = JSON.parse(e.postData.contents);
  } catch (err) {
    return reply({ ok: false, error: "The request wasn't valid JSON." });
  }

  switch (data.action) {
    case "register": return reply(register(data));
    case "list":     return reply(listSignUps(data));
    case "approve":  return reply(approve(data));
    default:         return reply({ ok: false, error: "Unknown action." });
  }
}

/* ---------- Module 6 and 8: save a sign-up ---------- */

function register(data) {
  const name = clean(data.name);
  const email = clean(data.email).toLowerCase();
  const phone = clean(data.phone);
  const course = clean(data.course);

  // Module 8: the server owns the rules. Check again here, even though the page checked.
  if (name.length < 3) return { ok: false, error: "Please enter your full name." };
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return { ok: false, error: "That email doesn't look right." };
  const digits = phone.replace(/\D/g, "");
  if (digits.length < 10 || digits.length > 14) return { ok: false, error: "Enter a phone number of 10 to 14 digits." };
  if (COURSES.indexOf(course) === -1) return { ok: false, error: "Please choose a course from the list." };

  // Only one request writes at a time, so two sign-ups can't clash.
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = getSheet();
    const rows = readRows(sheet);

    // Module 8: no double sign-ups for the same course.
    const existing = rows.find(r => r.email === email && r.course === course);
    if (existing) {
      return { ok: false, error: "You've already registered for this course. Your code is " + existing.ref + "." };
    }

    const ref = newRef(rows);
    // The ' in front keeps the phone as text, so the leading 0 isn't dropped.
    sheet.appendRow([new Date(), ref, name, email, "'" + phone.replace(/^'/, ""), course, "PENDING", ""]);
    const emailed = sendRegistered(name, email, course, ref);
    return { ok: true, ref: ref, emailed: emailed };
  } finally {
    lock.releaseLock();
  }
}

/* ---------- Module 7: list and approve (admin key needed) ---------- */

function listSignUps(data) {
  if (!keyIsRight(data.key)) return { ok: false, error: "Wrong admin key." };
  const rows = readRows(getSheet()).reverse(); // newest first
  return { ok: true, signups: rows };
}

function approve(data) {
  if (!keyIsRight(data.key)) return { ok: false, error: "Wrong admin key." };
  const ref = clean(data.ref);

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = getSheet();
    const values = sheet.getDataRange().getValues();
    for (let i = 1; i < values.length; i++) {
      if (values[i][1] === ref) {
        const track = trackFor_(values[i][5]);
        if (!track) return { ok: false, error: "This sign-up's course (" + values[i][5] + ") isn't one the pilot knows." };
        const rightCode = codeFits_(values[i][8], track);
        if (values[i][6] === "APPROVED" && rightCode) return { ok: true, ref: ref, already: true };
        // New approval, approved before codes existed, or holding a code for another
        // course (early pilot codes were all Full-stack): issue the right code now.
        const code = rightCode ? String(values[i][8]) : pilotCode_(track);
        if (sheet.getRange(1, 9).getValue() === "") sheet.getRange(1, 9).setValue("Access code");
        sheet.getRange(i + 1, 7, 1, 3).setValues([["APPROVED", values[i][7] || new Date(), code]]);
        const emailed = sendApproved(String(values[i][2]), String(values[i][3]), code, track);
        return { ok: true, ref: ref, emailed: emailed };
      }
    }
    return { ok: false, error: "No sign-up with code " + ref + "." };
  } finally {
    lock.releaseLock();
  }
}

/* ---------- Helpers ---------- */

function keyIsRight(key) {
  const realKey = PropertiesService.getScriptProperties().getProperty("ADMIN_KEY");
  if (!realKey) return false; // no key set means nobody gets in
  return String(key || "") === realKey;
}

function getSheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    sheet.setFrozenRows(1);
  }
  return sheet;
}

// Turns the sheet into an array of objects: [{ ref, name, email, ... }]
function readRows(sheet) {
  const values = sheet.getDataRange().getValues();
  return values.slice(1).filter(r => r[1]).map(r => ({
    ref: String(r[1]),
    name: String(r[2]),
    email: String(r[3]).toLowerCase(),
    phone: String(r[4]),
    course: String(r[5]),
    status: String(r[6] || "PENDING"),
    // true only when the row holds a code for its own course; the admin page shows
    // "Send code" for approved rows where this is false.
    hasCode: codeFits_(r[8], trackFor_(r[5]))
  }));
}

function newRef(rows) {
  const taken = new Set(rows.map(r => r.ref));
  let ref;
  do {
    ref = "MTC-" + Utilities.getUuid().replace(/-/g, "").slice(0, 6).toUpperCase();
  } while (taken.has(ref));
  return ref;
}

// Trims text and stops a value like "=SUM(...)" from turning into a formula in the sheet.
function clean(value) {
  let text = String(value == null ? "" : value).trim().slice(0, 200);
  if (/^[=+\-@]/.test(text)) text = "'" + text;
  return text;
}

function reply(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/* ---------- Email through Brevo (same setup as the live backend) ---------- */

function sendRegistered(name, email, course, ref) {
  return sendEmail_(name, email, "Your Build First sign-up code: " + ref,
    "<p>Hi " + esc_(firstName_(name)) + ",</p>" +
    "<p>You're registered for <strong>" + esc_(course) + "</strong> on the Build First pilot sign-up site.</p>" +
    codeBox_(ref) +
    "<p>We'll email you again once the admin approves your sign-up.</p>");
}

function sendApproved(name, email, code, track) {
  const link = SITE + "/access.html?via=buildfirst&code=" + encodeURIComponent(code);
  return sendEmail_(name, email, "You're in: open your " + track.name + " course",
    "<p>Hi " + esc_(firstName_(name)) + ",</p>" +
    "<p><strong>You're in.</strong> Your place in the Build First pilot for <strong>" + esc_(track.name) + "</strong> is approved. Here is your access code:</p>" +
    codeBox_(code, "Your access code") +
    '<p><a href="' + link + '" style="display:inline-block;background:#0D8C4F;color:#fff;text-decoration:none;padding:12px 20px;border-radius:6px;font-weight:600">Open my course</a></p>' +
    "<p>On that page, type your name, this email (<strong>" + esc_(email) + "</strong>) and a password you will remember. Your code is filled in for you. Then press <strong>Open my course</strong>. Your course lessons open straight away, with your class group link at the top.</p>" +
    "<p>Next time, log in at thementorineschool.com with the same email and password and press <strong>Open training portal</strong> on your dashboard. Your login is saved on the phone or laptop you use, so if you switch devices, use the button above again.</p>");
}

function trackFor_(course) { return COURSE_TRACKS[String(course || "").replace(/^'/, "")] || null; }

// Does this cell hold a pilot code for this course?
function codeFits_(code, track) {
  return !!track && String(code || "").indexOf("MS-" + track.tag + "-" + PILOT_DAYS + "-BF") === 0;
}

// MS-<TAG>-60-BFxx-SIG: a normal code for the student's course for 60 days, marked as a pilot code.
function pilotCode_(track) {
  let rand = "BF";
  for (let i = 0; i < 2; i++) rand += CODE_ALPHABET.charAt(Math.floor(Math.random() * CODE_ALPHABET.length));
  const base = "MS-" + track.tag + "-" + PILOT_DAYS + "-" + rand;
  return base + "-" + signChars_(base + "|" + CODE_SALT, 4);
}

// Same maths as signChars() in assets/app.js, so the site accepts the code offline.
function signChars_(str, n) {
  let h1 = 0x811c9dc5, h2 = 0x1234567;
  for (let i = 0; i < str.length; i++) {
    const c = str.charCodeAt(i);
    h1 = (h1 ^ c) >>> 0; h1 = (h1 * 0x01000193) >>> 0;
    h2 = (((h2 << 5) - h2) + c) >>> 0;
  }
  let out = "", mix = (h1 ^ h2) >>> 0;
  for (let k = 0; k < n; k++) {
    out += CODE_ALPHABET.charAt(mix % CODE_ALPHABET.length);
    mix = (Math.floor(mix / CODE_ALPHABET.length) + h1 + (k + 1) * 2654435761) >>> 0;
  }
  return out;
}

function sendEmail_(name, email, subject, body) {
  const props = PropertiesService.getScriptProperties();
  const key = props.getProperty("BREVO_KEY");
  if (!key || props.getProperty("SEND_EMAILS") !== "yes") return false;
  if (!email || /@example\.(com|org|net)$/i.test(email)) return false; // made-up test students

  // Daily cap, so the public practice form can't be used to send lots of mail.
  const today = Utilities.formatDate(new Date(), "Africa/Lagos", "yyyy-MM-dd");
  const sentToday = props.getProperty("SENT_ON") === today ? Number(props.getProperty("SENT_COUNT") || 0) : 0;
  if (sentToday >= EMAILS_PER_DAY) return false;
  props.setProperties({ SENT_ON: today, SENT_COUNT: String(sentToday + 1) });

  const html = '<div style="font-family:Segoe UI,Arial,sans-serif;font-size:15px;line-height:1.6;color:#0A0A0A;max-width:560px;margin:auto">' +
    '<div style="font-family:Georgia,serif;font-weight:700;font-size:18px;color:#0D8C4F;margin-bottom:18px">THE MENTORINE SCHOOL</div>' +
    body +
    "<p>With you,<br>The Mentorine School team<br><span style=\"color:#8A8378\">Build First pilot · practice site</span></p></div>";
  const payload = { sender: SENDER, to: [{ email: email, name: name }], replyTo: SENDER, subject: subject, htmlContent: html };
  try {
    const r = UrlFetchApp.fetch("https://api.brevo.com/v3/smtp/email", {
      method: "post", contentType: "application/json",
      headers: { "api-key": key, accept: "application/json" },
      payload: JSON.stringify(payload), muteHttpExceptions: true
    });
    return r.getResponseCode() >= 200 && r.getResponseCode() < 300;
  } catch (err) {
    return false; // the sign-up is already saved; a failed email shouldn't undo it
  }
}

function codeBox_(ref, label) {
  return '<div style="margin:20px 0;padding:16px 20px;border:2px solid #0D8C4F;border-radius:10px;text-align:center">' +
    '<div style="font-size:12px;letter-spacing:2px;color:#5A5A5A;text-transform:uppercase">' + (label || "Your reference code") + '</div>' +
    '<div style="font-family:Consolas,Menlo,monospace;font-size:22px;letter-spacing:3px;font-weight:700;color:#0D8C4F;margin-top:6px">' + esc_(ref) + "</div></div>";
}

function firstName_(name) { return String(name).replace(/^'/, "").split(" ")[0] || "there"; }
function esc_(s) { return String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }

/* ---------- For learners' own copies ---------- */

// Run this once from the Apps Script editor to fill an empty sheet with made-up students.
function seedTestData() {
  const sheet = getSheet();
  if (sheet.getLastRow() > 1) {
    Logger.log("The sheet already has rows, so nothing was added.");
    return;
  }
  const t = new Date();
  const fake = [
    ["MTC-A1B2C3", "Adaeze Okonkwo", "adaeze.test@example.com", "08000000001", "FullStack Web Development", "APPROVED"],
    ["MTC-D4E5F6", "Tunde Bakare", "tunde.test@example.com", "08000000002", "Frontend Basics", "PENDING"],
    ["MTC-G7H8J9", "Halima Sani", "halima.test@example.com", "08000000003", "Data Analysis", "APPROVED"],
    ["MTC-K1L2M3", "Chinedu Eze", "chinedu.test@example.com", "08000000004", "UI/UX Design", "PENDING"],
    ["MTC-N4P5Q6", "Funmi Adeyemi", "funmi.test@example.com", "08000000005", "FullStack Web Development", "PENDING"]
  ];
  fake.forEach(f => sheet.appendRow([t, f[0], f[1], f[2], "'" + f[3], f[4], f[5], f[5] === "APPROVED" ? t : ""]));
}
