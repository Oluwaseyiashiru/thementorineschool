/* ==============================================================
   MODULE 7: CONTROL ROOM
   Arrays, objects, building a list from data, and keeping the
   key out of the page. The key the admin types is kept only for
   this browser tab (sessionStorage) and sent to the Apps Script,
   which checks it.
   ============================================================== */

const keyBox = document.getElementById("key-box");
const panel = document.getElementById("admin-panel");
const rowsEl = document.getElementById("signup-rows");
const panelStatus = document.getElementById("panel-status");

async function callScript(payload) {
  if (!SCRIPT_URL) {
    throw new Error("No Apps Script link in config.js yet.");
  }
  const response = await fetch(SCRIPT_URL, {
    method: "POST",
    headers: { "Content-Type": "text/plain;charset=utf-8" },
    body: JSON.stringify(payload)
  });
  return response.json();
}

function getKey() {
  return sessionStorage.getItem("adminKey") || "";
}

// Build one table row per sign-up. textContent keeps any odd input from running as code.
function renderRows(signups) {
  rowsEl.innerHTML = "";
  if (signups.length === 0) {
    panelStatus.textContent = "No sign-ups yet.";
    return;
  }
  panelStatus.textContent = signups.length + " sign-ups.";

  signups.forEach(function (s) {
    const tr = document.createElement("tr");
    [s.ref, s.name, s.email, s.phone, s.course].forEach(function (value) {
      const td = document.createElement("td");
      td.textContent = value;
      tr.appendChild(td);
    });

    const statusTd = document.createElement("td");
    const badge = document.createElement("span");
    badge.className = "badge badge-" + s.status;
    badge.textContent = s.status;
    statusTd.appendChild(badge);
    tr.appendChild(statusTd);

    const actionTd = document.createElement("td");
    if (s.status === "PENDING") {
      const btn = document.createElement("button");
      btn.className = "btn btn-small";
      btn.textContent = "Approve";
      btn.addEventListener("click", function () { approve(s.ref, btn); });
      actionTd.appendChild(btn);
    } else if (s.status === "APPROVED" && s.hasCode === false) {
      // Approved, but no code for their own course yet (approved before codes existed,
      // or given an early Full-stack code for another course): send the right code now.
      const btn = document.createElement("button");
      btn.className = "btn btn-small";
      btn.textContent = "Send code";
      btn.addEventListener("click", function () { approve(s.ref, btn); });
      actionTd.appendChild(btn);
    }
    // Module 7 check idea: add a "Remove" button here that calls action "remove".
    tr.appendChild(actionTd);

    rowsEl.appendChild(tr);
  });
}

async function loadSignUps() {
  panelStatus.textContent = "Loading...";
  try {
    const result = await callScript({ action: "list", key: getKey() });
    if (!result.ok) {
      lock(result.error || "Wrong key.");
      return;
    }
    keyBox.hidden = true;
    panel.hidden = false;
    renderRows(result.signups);
  } catch (err) {
    lock(err.message.includes("config.js") ? err.message : "We couldn't reach the server. Check your internet.");
  }
}

async function approve(ref, btn) {
  btn.disabled = true;
  btn.textContent = "Approving...";
  try {
    const result = await callScript({ action: "approve", key: getKey(), ref: ref });
    if (!result.ok) {
      panelStatus.textContent = result.error;
      btn.disabled = false;
      btn.textContent = "Approve";
      return;
    }
    loadSignUps();
  } catch (err) {
    panelStatus.textContent = "We couldn't reach the server. Try again.";
    btn.disabled = false;
    btn.textContent = "Approve";
  }
}

function lock(message) {
  sessionStorage.removeItem("adminKey");
  panel.hidden = true;
  keyBox.hidden = false;
  document.getElementById("key-status").textContent = message || "";
}

document.getElementById("key-form").addEventListener("submit", function (event) {
  event.preventDefault();
  sessionStorage.setItem("adminKey", document.getElementById("admin-key").value);
  document.getElementById("admin-key").value = "";
  loadSignUps();
});

document.getElementById("refresh-btn").addEventListener("click", loadSignUps);
document.getElementById("lock-btn").addEventListener("click", function () { lock("Locked."); });

// Already unlocked in this tab? Load straight away.
if (getKey()) loadSignUps();
