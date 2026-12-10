/* =========================================================================
   GIN446 – Web Programming · Chapter 7 - JavaScript Part 2
   Lab: Review Before You Submit
   Student name : Angy Azzi

   Only HTML, CSS and JavaScript. Do not modify profile.html, style.css or
   confirmation.html: all your work is in this file.
   ========================================================================= */

// The elements you need (already selected for you)
const form = document.getElementById("profile-form");
const panel = document.getElementById("review");
const list = document.getElementById("review-list");
const editBtn = document.getElementById("edit-btn");
const confirmBtn = document.getElementById("confirm-btn");

/* TASK 1 + TASK 2 – Intercept and validate the submission */
form.addEventListener("submit", (e) => {
  e.preventDefault();                  // Task 1: stay on this page
  if (!form.checkValidity()) {         // Task 2: are ALL the rules respected?
    form.reportValidity();             // no -> show the browser's warning bubbles
    return;                            // and stop here: the panel never opens
  }
  showReview(collectData());           // valid -> collect and open the review
});

/* Small helper: turn an array into readable text, or "(empty)" */
function listOrEmpty(values) {
  return values.length > 0 ? values.join(", ") : "(empty)";
}

/* TASK 3 – Collect every value (array of { label, value }, in form order) */
function collectData() {
  const rows = [];

  // Text-like fields: .value is always a string
  const fullname = document.getElementById("fullname").value.trim();
  const email = document.getElementById("email").value.trim();
  const studentId = document.getElementById("studentId").value.trim();
  const age = Number(document.getElementById("age").value);
  const bio = document.getElementById("bio").value.trim();

  // Single select – B1: show the option's text ("Computer Engineering"),
  // not its value ("computer")
  const majorSelect = document.getElementById("major");
  const major = majorSelect.selectedOptions[0]?.text ?? "";

  // Radio group: only the checked one; ?. avoids an error if none is checked
  const graduationRadio = document.querySelector('input[name="graduation"]:checked');
  const graduation = graduationRadio?.value ?? "(none)";

  // Checkboxes: ALL the checked ones -> NodeList -> array with [...] -> map
  const skills = [...document.querySelectorAll('input[name="skills"]:checked')]
    .map((cb) => cb.value);

  // Select multiple: selectedOptions is an HTMLCollection -> copy with [...]
  // B1: option.text gives the readable label
  const software = [...document.getElementById("software").selectedOptions]
    .map((opt) => opt.text);

  // Single checkbox: .checked is true / false
  const consent = document.getElementById("consent").checked;

  rows.push({ label: "Full name", value: fullname });
  rows.push({ label: "Email", value: email });
  rows.push({ label: "Student ID", value: studentId });
  rows.push({ label: "Age", value: age });
  rows.push({ label: "Major", value: major });
  rows.push({ label: "Expected graduation", value: graduation });
  rows.push({ label: "Skills", value: listOrEmpty(skills) });
  rows.push({ label: "Software", value: listOrEmpty(software) });
  rows.push({ label: "Bio", value: bio || "(empty)" });
  rows.push({ label: "Consent", value: consent ? "Yes" : "No" });
  return rows;
}

/* TASK 4 – Fill and open the review panel */
function showReview(rows) {
  list.textContent = "";               // clear first: no duplicated rows
  rows.forEach((row) => {
    const dt = document.createElement("dt");
    dt.textContent = row.label;        // textContent: user input stays plain text
    const dd = document.createElement("dd");
    dd.textContent = row.value;
    list.appendChild(dt);
    list.appendChild(dd);
  });
  form.classList.add("hidden");        // hide the form (its data stays in the page)
  panel.classList.add("open");         // show the read-only panel
}

/* TASK 5 – Edit: close the panel and show the form again (no reload) */
function closeReview() {
  panel.classList.remove("open");
  form.classList.remove("hidden");
  document.getElementById("fullname").focus();   // B3: cursor back in Full name
}
editBtn.addEventListener("click", closeReview);

/* B2 – Escape closes the panel, same as Edit */
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && panel.classList.contains("open")) {
    closeReview();
  }
});

/* TASK 6 – Confirm & Submit: form.submit() sends the form WITHOUT firing the
   "submit" event again, so our listener does not catch it (no loop). */
confirmBtn.addEventListener("click", () => {
  form.submit();
});
