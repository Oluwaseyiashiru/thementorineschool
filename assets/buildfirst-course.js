/* ============================================================
   BUILD FIRST PILOT — shared settings for the four pilot courses.
   One place for: which sign-up course opens which training portal,
   the class times, and each course's WhatsApp group.
   Used by access.html (activation), the four training portals,
   training/fullstack/buildfirst.html and dashboard.html.
   Include AFTER assets/app.js.

   Pilot codes are normal Mentorine codes for the student's own
   course, marked with BF at the start of the random part:
     MS-FULL-60-BFxx-SIG  Full-Stack Developer
     MS-FRON-60-BFxx-SIG  Front-End Web Developer (Frontend Basics)
     MS-DATA-60-BFxx-SIG  Data Analyst
     MS-PROD-60-BFxx-SIG  Product Designer (UI/UX)
   backend/buildfirst-pilot-Code.gs mints them with the same tags.
   ============================================================ */
window.BF = (function () {
  var SESSIONS = "You learn at your own pace. The class meets in the WhatsApp group for accountability at 8 PM (Lagos time) every Thursday and Friday.";

  // label = the course name on the Build First sign-up form (and in the pilot Sheet)
  // project = a Build First project page for this course, if one exists yet
  var COURSES = [
    { label: "FullStack Web Development", slug: "fullstack-developer", tag: "FULL", folder: "fullstack",
      name: "Full-Stack Developer", group: "https://chat.whatsapp.com/CnlrVbHr1ru1NUZcLiasb1?s=cl&p=a&iam=2",
      groupLabel: "Full Stack Web Development", project: "training/fullstack/buildfirst.html" },
    { label: "Frontend Basics", slug: "frontend-developer", tag: "FRON", folder: "frontend",
      name: "Front-End Web Developer", group: "https://chat.whatsapp.com/JpUjDjVoZJVFYNC37251WL?s=cl&p=a&iam=2",
      groupLabel: "Front End Basis (How to Code)", project: "training/frontend/buildfirst.html" },
    { label: "Data Analysis", slug: "data-analyst", tag: "DATA", folder: "dataanalyst",
      name: "Data Analyst", group: "https://chat.whatsapp.com/LqA2oWJjdqCKjHSK457JF3?s=cl&p=a&iam=2",
      groupLabel: "Data Analyst", project: "training/dataanalyst/buildfirst.html" },
    { label: "UI/UX Design", slug: "product-designer", tag: "PROD", folder: "productdesign",
      name: "Product Designer (UI/UX)", group: "https://chat.whatsapp.com/FLoTt2sCDAP5aTpswz1PnI?s=cl&p=a&iam=2",
      groupLabel: "UI/UX Design", project: "training/productdesign/buildfirst.html" }
  ];
  var CODE_RE = /^MS-(FULL|FRON|DATA|PROD)-60-BF[A-Z0-9]{2}-[A-Z0-9]{4}$/;

  function bySlug(slug) { return COURSES.filter(function (c) { return c.slug === slug; })[0] || null; }
  function byTag(tag) { return COURSES.filter(function (c) { return c.tag === tag; })[0] || null; }
  function isPilotCode(code) { return CODE_RE.test(String(code || "").toUpperCase()); }
  function courseForCode(code) {
    var m = String(code || "").toUpperCase().match(CODE_RE);
    return m ? byTag(m[1]) : null;
  }
  // Is this logged-in student on the pilot?
  function isPilot(s) {
    if (!s) return false;
    return isPilotCode(s.accessCode) || localStorage.getItem("ms_buildfirst") === s.email;
  }
  // Path to the student's course portal from the site root.
  function homeFor(c) { return c ? "training/" + c.folder + "/index.html" : "dashboard.html"; }

  /* Banner at the top of a page for pilot students.
     root = path back to the site root ("../../" on training pages, "" at the root). */
  function banner(root) {
    var s = window.MS && MS.session();
    if (!isPilot(s)) return;
    var c = bySlug(s.course);
    if (!c) return;
    var onPortal = location.pathname.indexOf("/training/" + c.folder + "/") !== -1;
    var box = document.createElement("section");
    box.className = "bf-banner";
    box.setAttribute("aria-label", "Build First pilot");
    box.setAttribute("style",
      "max-width:1100px;width:calc(100% - 2rem);box-sizing:border-box;margin:1.2rem auto 1.4rem;padding:1.1rem 1.4rem;border:1px solid var(--accent);" +
      "border-radius:10px;background:var(--card);color:var(--ink);font-family:var(--sans);line-height:1.5");
    var btn = "display:inline-flex;align-items:center;gap:.4rem;margin:.6rem .6rem 0 0;padding:.6rem 1rem;" +
      "border-radius:8px;text-decoration:none;font-size:.9rem;font-weight:500;";
    var html =
      '<div style="font-size:.72rem;letter-spacing:2px;text-transform:uppercase;color:var(--accent);margin-bottom:.3rem">Build First pilot · ' + c.name + '</div>' +
      '<p style="margin:0 0 .3rem">' + (onPortal
        ? "These are your course lessons. Start with Part 0 and work down the list; each part you open is ticked off."
        : "Your course lessons are open.") + '</p>' +
      '<p style="margin:0;color:var(--ink-soft);font-size:.9rem">' + SESSIONS + '</p>';
    if (!onPortal) html += '<a style="' + btn + 'background:var(--accent);color:#fff" href="' + root + homeFor(c) + '">Open my lessons →</a>';
    if (c.project) html += '<a style="' + btn + 'border:1px solid var(--accent);color:var(--accent)" href="' + root + c.project + '">My Build First project path →</a>';
    if (/^https:\/\//.test(c.group)) html += '<a style="' + btn + 'border:1px solid var(--line-soft);color:var(--ink)" href="' + c.group + '" target="_blank" rel="noopener">Join the ' + c.groupLabel + ' WhatsApp group</a>';
    box.innerHTML = html;
    var main = document.querySelector("main") || document.body;
    main.insertBefore(box, main.firstChild);
  }

  /* The pages made by backend/build_buildfirst.py: saves the student's ticks, and shows
     pilot students their class times and WhatsApp group. */
  function path(slug) {
    var s = window.MS && MS.session(), key = "buildfirst-" + slug;
    if (!s) return; // gate.js has already sent them to log in
    var got = MS.getProgress(key), ticks = document.querySelectorAll("[data-m]");
    function count() {
      document.getElementById("bfDone").textContent =
        document.querySelectorAll("[data-m]:checked").length + "/" + ticks.length;
    }
    ticks.forEach(function (t) {
      t.checked = !!got[t.dataset.m];
      t.onchange = function () { MS.setProgress(key, t.dataset.m, t.checked); count(); };
    });
    count();
    var c = bySlug(slug), box = document.getElementById("bfClass");
    if (c && isPilot(s)) {
      box.querySelector("p span").textContent = SESSIONS;
      var a = box.querySelector("p a"); a.href = c.group; a.textContent = "Join the " + c.groupLabel + " WhatsApp group";
      box.hidden = false;
    }
  }

  return { path: path, SESSIONS: SESSIONS, COURSES: COURSES, bySlug: bySlug, byTag: byTag, isPilotCode: isPilotCode,
           courseForCode: courseForCode, isPilot: isPilot, homeFor: homeFor, banner: banner };
})();
