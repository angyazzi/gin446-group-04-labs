## Overview

`review.js` catches the form submission, validates it with the browser's own rules, and opens a read-only review panel. **Edit** goes back to the filled form and **Confirm & Submit** sends it to `confirmation.html`. The page never reloads before the user confirms. All 6 tasks and the 3 bonuses are done; only `review.js` was edited.

{{PREVIEW}}

## Answers to the lab questions

<div class="qa"><h3>Task 1 – Which event fires when a form is submitted? Which method cancels the default action?</h3><p>The <code>submit</code> event fires on the <code>&lt;form&gt;</code> element, not on the button. <code>e.preventDefault()</code> cancels its default action, so the browser doesn't send the form to <code>confirmation.html</code> and the page stays where it is.</p></div>
<div class="qa"><h3>Task 2 – Which form method answers true/false? Which one shows the warning bubbles?</h3><p><code>form.checkValidity()</code> returns <code>true</code> if every field respects its rules and <code>false</code> otherwise; it shows nothing. <code>form.reportValidity()</code> runs the same check and also shows the browser's warning bubble on the first invalid field.</p><p><strong>Why the form has <code>novalidate</code>:</strong> it stops the browser from blocking the submission on its own, so the JavaScript decides when to check and when to warn. The rules in <code>profile.html</code> are still used; they are only triggered from JavaScript.</p></div>
<div class="qa"><h3>Why textContent and not innerHTML (Task 4)?</h3><p>The values were typed by the user. <code>textContent</code> displays them as plain text, so <code>&lt;b&gt;hi&lt;/b&gt;</code> in the bio shows the tags as text instead of running them as HTML. This keeps the panel read-only and prevents HTML injection.</p></div>
<div class="qa"><h3>Why form.submit() and not requestSubmit() (Task 6)?</h3><p><code>requestSubmit()</code>, or clicking the submit button, fires the <code>submit</code> event again: the listener would cancel it and reopen the panel, an endless loop. <code>form.submit()</code> sends the form directly, without firing the event and without re-validating.</p></div>

## Code by task

### Tasks 1 and 2 – Intercept and validate

```js
form.addEventListener("submit", (e) => {
  e.preventDefault();                  // Task 1: stay on this page
  if (!form.checkValidity()) {         // Task 2: are ALL the rules respected?
    form.reportValidity();             // no -> show the browser's warning bubbles
    return;                            // and stop here: the panel never opens
  }
  showReview(collectData());           // valid -> collect and open the review
});
```

The listener is on the form, not the button, so it also catches pressing Enter in a field. The `return` is what stops invalid data from ever reaching the panel.

### Task 3 – `collectData()`

| Control | How it is read | Why |
|---|---|---|
| Text, email, textarea | `.value` | Always a string; `.trim()` removes extra spaces |
| Age (number) | `Number(...value)` | `.value` is a string, so it is converted |
| Major (single select) | `selectedOptions[0].text` | `.text` gives the readable label (bonus B1) |
| Graduation (radio) | `querySelector('...:checked')?.value` | Only the checked radio; `?.` avoids a null error if none is checked |
| Skills (checkboxes) | `[...querySelectorAll(':checked')].map(...)` | `[...]` turns the NodeList into an array so `.map` works |
| Software (multiple select) | `[...selectedOptions].map(opt => opt.text)` | `selectedOptions` is an HTMLCollection, copied to an array first |
| Consent (checkbox) | `.checked` | `true` / `false`, shown as Yes / No |

Arrays are joined with `", "`; empty optional fields show `(empty)`.

### Task 4 – `showReview(rows)`

```js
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
```

Clearing the list first means Submit → Edit → Submit still shows 10 rows, not 20.

### Tasks 5 and 6 – Edit, Confirm & Submit

```js
function closeReview() {
  panel.classList.remove("open");
  form.classList.remove("hidden");
  document.getElementById("fullname").focus();   // B3
}
editBtn.addEventListener("click", closeReview);

confirmBtn.addEventListener("click", () => {
  form.submit();
});
```

The form was only hidden with a CSS class, never removed or reloaded, so every answer is still there after Edit.

## Bonus

| Bonus | What was done | Concept |
|---|---|---|
| B1 – Readable labels | Major and Software show the option text ("Computer Engineering", "MATLAB") instead of the value | `selectedOptions`, `option.text` |
| B2 – Keyboard | Escape while the panel is open does the same as Edit | `keydown` event, `e.key` |
| B3 – Focus | After Edit, the cursor goes back into Full name | `element.focus()` |

B1 only changes what the review panel shows. The form still sends the option values (`major=computer`), so `confirmation.html` receives the same data as a direct submission.

## Testing

| Test | Expected | Result |
|---|---|---|
| Empty form → Submit | Warning on the first invalid field; no panel | <span class="pass">Pass</span> |
| Student ID `123` | Warning on Student ID (8 digits) | <span class="pass">Pass</span> |
| Age `15` | Warning on Age (17–70) | <span class="pass">Pass</span> |
| Consent not ticked | Warning on the consent box | <span class="pass">Pass</span> |
| Valid data | Panel opens with every field's value | <span class="pass">Pass</span>: 10 dt/dd pairs |
| Multi-value fields | All selected values shown | <span class="pass">Pass</span>: "programming, ai" and "MATLAB, Wireshark" |
| Bio `<b>hi</b>` | Shown as text, not bold | <span class="pass">Pass</span> |
| Edit | Panel closes, answers kept, cursor in Full name | <span class="pass">Pass</span> |
| Submit → Edit → Submit | List not duplicated | <span class="pass">Pass</span>: still 10 rows |
| Confirm & Submit | Opens `confirmation.html` with the same data | <span class="pass">Pass</span> |
| Console | No red error | <span class="pass">Pass</span> |

URL after Confirm & Submit with the test data:

```text
confirmation.html?fullname=Lea+Haddad&email=lea%40usek.edu.lb&studentId=20231234&age=21&major=computer&graduation=summer&skills=programming&skills=ai&software=matlab&software=wireshark&bio=%3Cb%3Ehi%3C%2Fb%3E&consent=on
```

## AI use

Claude (Anthropic) was used for this lab, as permitted by the instructor. Claude generated the code in `review.js`; I reviewed it, ran it, and checked it against every requirement in the handout. What I learned: a form's submit event can be cancelled and replaced with my own flow while the browser still enforces the rules declared in the HTML; each control type is read differently, and multi-value controls must become arrays before `map`; hiding with CSS classes keeps the user's answers; and `form.submit()` avoids the interceptor loop.

<div class="callout note"><p>The course's <code>profile.html</code>, <code>style.css</code> and <code>confirmation.html</code> weren't in the files, so the demo rebuilds them from the fields <code>review.js</code> reads. <code>review.js</code> is the submitted code, unchanged.</p></div>

## Source files

{{SOURCES}}
