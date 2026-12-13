/* ==============================================================
   MODULE 5: FORM BRAIN
   Read the form, check it, show friendly messages.
   Variables, if/else, functions and events.
   ============================================================== */

const form = document.getElementById("register-form");
const submitBtn = document.getElementById("submit-btn");
const statusEl = document.getElementById("form-status");

// If the visitor came from a course card, pick that course for them.
const chosen = new URLSearchParams(window.location.search).get("course");
if (chosen) {
  document.getElementById("course").value = chosen;
}

// Each rule returns an error message, or "" when the value is fine.
function checkName(value) {
  if (value.trim().length < 3) return "Please enter your full name.";
  return "";
}

function checkEmail(value) {
  const pattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!pattern.test(value.trim())) return "That email doesn't look right. Check for a missing @ or dot.";
  return "";
}

function checkPhone(value) {
  const digits = value.replace(/\D/g, "");
  // Module 5 check idea: change this rule to "exactly 11 digits".
  if (digits.length < 10 || digits.length > 14) return "Enter a phone number of 10 to 14 digits.";
  return "";
}

function checkCourse(value) {
  if (value === "") return "Please choose a course.";
  return "";
}

// Show or clear the message under one field.
function showError(fieldId, message) {
  const input = document.getElementById(fieldId);
  document.getElementById(fieldId + "-error").textContent = message;
  input.classList.toggle("invalid", message !== "");
}

function setStatus(message, kind) {
  statusEl.textContent = message;
  statusEl.className = "form-status" + (kind ? " is-" + kind : "");
}

function readForm() {
  return {
    name: form.name.value.trim(),
    email: form.email.value.trim().toLowerCase(),
    phone: form.phone.value.trim(),
    course: form.course.value
  };
}

function validate(data) {
  const errors = {
    name: checkName(data.name),
    email: checkEmail(data.email),
    phone: checkPhone(data.phone),
    course: checkCourse(data.course)
  };
  let ok = true;
  for (const field in errors) {
    showError(field, errors[field]);
    if (errors[field]) ok = false;
  }
  return ok;
}

/* ==============================================================
   MODULE 6 + JOIN 2: SEND THE SIGN-UP TO THE MEMORY
   fetch, async and await. The Apps Script saves the row and
   answers with a reference code.
   ============================================================== */

async function saveSignUp(data) {
  // Practice mode: no Apps Script link yet (modules 4 and 5).
  if (!SCRIPT_URL) {
    return practiceSave(data);
  }

  // text/plain keeps the browser from blocking the request (no "preflight").
  const response = await fetch(SCRIPT_URL, {
    method: "POST",
    headers: { "Content-Type": "text/plain;charset=utf-8" },
    body: JSON.stringify({ action: "register", ...data })
  });
  return response.json();
}

// Keeps practice sign-ups in this browser only, so the form can be tested before the Sheet exists.
function practiceSave(data) {
  const saved = JSON.parse(localStorage.getItem("practiceSignUps") || "[]");
  const duplicate = saved.some(s => s.email === data.email && s.course === data.course);
  if (duplicate) {
    return { ok: false, error: "You've already registered for this course." };
  }
  const ref = "PRACTICE-" + Math.random().toString(36).slice(2, 7).toUpperCase();
  saved.push({ ...data, ref });
  localStorage.setItem("practiceSignUps", JSON.stringify(saved));
  return { ok: true, ref, practice: true };
}

/* ==============================================================
   MODULE 8: POLISH AND PROTECT
   Loading message, a clear error if the internet drops,
   and no double clicks.
   ============================================================== */

form.addEventListener("submit", async function (event) {
  event.preventDefault();
  setStatus("");

  const data = readForm();
  if (!validate(data)) {
    setStatus("Please fix the highlighted fields.", "error");
    return;
  }

  submitBtn.disabled = true;           // stops double sign-ups from double clicks
  submitBtn.textContent = "Saving...";

  try {
    const result = await saveSignUp(data);
    if (!result.ok) {
      setStatus(result.error || "Something went wrong. Please try again.", "error");
      return;
    }
    showThankYou(result);
  } catch (err) {
    setStatus("We couldn't reach the server. Check your internet and try again.", "error");
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Register";
  }
});

function showThankYou(result) {
  form.hidden = true;
  document.getElementById("ref-code").textContent = result.ref;
  if (result.practice) {
    document.getElementById("thank-you-note").textContent =
      "Practice mode: this sign-up is only saved in this browser. Add the Apps Script link in config.js to save it to the Sheet.";
  } else if (result.emailed) {
    document.getElementById("thank-you-note").textContent =
      "Keep this code. We've also emailed it to you, and we'll email you again once you're approved.";
  }
  document.getElementById("thank-you").hidden = false;
}
