## Overview

The student profile form is now checked by **Python on the server**, not only in the browser. Part A proves that browser checks can be bypassed and builds a validated Flask route; Part B (group work) completes every validator, styles the errors, adds a JavaScript pre-check that mirrors the server, and deploys the app to Render.

{{LIVE_FLASK}}

## Part A – In class

### Task 1 – Set-up

The project runs in a virtual environment: `python -m venv .venv`, activated, then `pip install -r requirements.txt` (Flask and gunicorn) and `flask --app app run --debug`. The VS Code interpreter is the one in `.venv`.

![Checkpoint 1: the home page with its three cards.](img/checkpoint1-home.png)

### Task 2 – Prove the problem

The Bypass page posts junk with `fetch()` and `FormData`: the old route answers **200 OK** and displays the profile of "Hacker" with GPA 999 and major "Hacking". The same happens with curl, with no browser at all, and after deleting the `max` attribute of the GPA input in DevTools.

```bash
$ curl -X POST http://127.0.0.1:5000/submit-profile \
    -d "student_id=hello" -d "email=x" -d "gpa=999" -d "major=Hacking"
# -> 200 OK
```

<div class="gallery">
<figure><a href="img/fig1-before-200.png"><img src="img/fig1-before-200.png" alt="Old route accepts junk" loading="lazy"></a><figcaption>Figure 1: before, the old route accepts junk (200 OK).</figcaption></figure>
<figure><a href="img/checkpoint3-400.png"><img src="img/checkpoint3-400.png" alt="New route answers 400" loading="lazy"></a><figcaption>Checkpoint 3: the new route answers 400 BAD REQUEST with 12 messages.</figcaption></figure>
</div>

### Task 3 – The validated route (`app.py`)

```python
@app.route("/profile-validated", methods=["GET", "POST"])
def profile_validated():
    if request.method == "GET":
        return render_template("profile-form-validated.html", errors={}, values={}, **CHOICES)

    errors, cleaned = validate_profile(request.form)
    if errors:
        # same form, a message under each wrong field, the values refilled, status 400
        return render_template("profile-form-validated.html",
                               errors=errors, values=cleaned, **CHOICES), 400
    return render_template("profile.html", data=cleaned, validated=True)
```

### Task 4 – Core validators (`validators.py`)

Each field follows the same pattern: read and clean the value, check it only if something was typed (an empty field already has "This field is required."), and store the clean value in `cleaned`.

```python
# 4.3 full name: collapse the inner spaces, then letters, spaces, ' and - only
fullname = " ".join(text("fullname").split())
if fullname and not NAME_RE.match(fullname):
    errors["fullname"] = "Name: 3 to 60 letters, spaces, ' or - only."
cleaned["fullname"] = fullname

# 4.4 e-mail: lower case, university address only
email = text("email").lower()
if email and not EMAIL_RE.match(email):
    errors["email"] = "Use your university e-mail (…@usek.edu.lb)."
cleaned["email"] = email

# 4.7 major: allow-list
major = text("major")
if major and major not in MAJORS:
    errors["major"] = "Choose a major from the list."
cleaned["major"] = major

# 4.8 GPA: a number between 40 and 100, stored as a float
gpa_text = text("gpa")
gpa = to_number(gpa_text)
if gpa_text and (gpa is None or not 40 <= gpa <= 100):
    errors["gpa"] = "GPA must be a number between 40 and 100."
    cleaned["gpa"] = gpa_text        # keep what was typed, to refill the form
else:
    cleaned["gpa"] = gpa if gpa is not None else ""
```

### Task 5 – Errors in the page and refilled values

Every field uses two macros: `class="{{ bad('gpa') }}"` on the label, `value="{{ values.get('gpa', '') }}"` on the input, and `{{ err('gpa') }}` for the message. Selects use `selected`, radios and checkboxes use `checked`.

```html
<label class="{{ bad('gpa') }}" data-field="gpa">GPA (40–100)
  <input id="gpa" type="number" name="gpa" required min="40" max="100" step="0.01"
         value="{{ values.get('gpa', '') }}">
  {{ err('gpa') }}</label>

<option value="{{ key }}" {% if values.get('major') == key %}selected{% endif %}>{{ label }}</option>
<input type="radio" name="graduation" value="{{ key }}" {% if values.get('graduation') == key %}checked{% endif %}>
<input type="checkbox" name="skills" value="{{ key }}" {% if key in values.get('skills', []) %}checked{% endif %}>
```

![Figure 2: after, a 400 with a message under each wrong field and the other values kept (ID 20231, lea@gmail.com, GPA 120).](img/fig2-after-errors.png)

**Escaping:** sending `<b>Hacker</b>` as the name on the old route shows the tags as text, not bold, because Jinja escapes every `{{ }}` automatically.

## Part B – Group work

### B1 – Remaining validators and tests

phone, birthdate, credits, graduation, skills, software, project_title, description, team_size, project_color, meeting_time and confirmation are validated with the exact messages of the guide. Numbers are stored as `int` / `float`, the colour defaults to `#336699` and is stored in lower case, and multi-value fields are read with `form.getlist()`. Two tests of our own were added:

```python
def test_our_valid_boundaries():
    """Valid edge cases: boundaries of every range are accepted."""
    errors, cleaned = validate_profile(form(gpa="40", credits="0", team_size="4",
                                            meeting_time="08:00",
                                            email="lea.h+lab@usek.edu.lb",
                                            project_color="#ABCDEF"),
                                       today=TODAY)
    assert errors == {}, errors
    assert cleaned["team_size"] == 4
    assert cleaned["project_color"] == "#abcdef"      # stored in lower case
    assert "meeting_time" not in errors_of(meeting_time="18:00")

def test_our_invalid_cases():
    """Invalid cases a browser would let through if its checks are removed."""
    assert "fullname" in errors_of(fullname="Lea Haddad 2")             # digits are not letters
    assert "phone" in errors_of(phone="+961 3 123 4567")                # one digit too many
    assert "email" in errors_of(email="lea@usek.edu.lb.evil.com")       # $ anchors the domain
    assert "birthdate" in errors_of(birthdate="1920-01-01")             # age 106
```

<figure><a href="img/checkpoint-b1-tests.png"><img src="img/checkpoint-b1-tests.png" alt="16 of 16 tests passed" loading="lazy" style="max-width:520px"></a><figcaption>Checkpoint B1: the 14 tests of the lab plus our 2 tests, 16 of 16 passed.</figcaption></figure>

### B2 and B3 – Every field refilled, errors styled

All 17 fields show their own message and keep their value, including the radio buttons, checkboxes and multi-select.

| Selector | Style |
|---|---|
| `.error` | Small (0.85rem), bold red text shown as a block under the field |
| `.invalid input / select / textarea` | 2 px red border and light red background (`#fdecea`) |
| `.group.invalid`, `label.inline.invalid` | Red bar on the left of the radio / checkbox groups |
| `.summary` | Light red box with a thick red left border, list of links to the fields |
| `@media (max-width: 600px)` | Smaller title and padding, full-width button for phones |

### B4 – JavaScript pre-check that mirrors the server

```js
const RULES = {
  student_id: { required: true, test: (v) => /^\d{9}$/.test(v),
                msg: "Student ID must be exactly 9 digits." },
  email:      { required: true, test: (v) => /^[a-z0-9._%+-]+@usek\.edu\.lb$/.test(v.toLowerCase()),
                msg: "Use your university e-mail (…@usek.edu.lb)." },
  phone:      { required: false, test: (v) => /^\+961 ?\d{1,2} ?\d{3} ?\d{3}$/.test(v),
                msg: "Phone must be a Lebanese number, e.g. +961 3 123 456." },
  gpa:        { required: true, test: (v) => !isNaN(Number(v)) && Number(v) >= 40 && Number(v) <= 100,
                msg: "GPA must be a number between 40 and 100." },
  team_size:  { required: true, test: (v) => /^[+-]?\d+$/.test(v) && Number(v) >= 1 && Number(v) <= 4,
                msg: "Team size must be 1, 2, 3 or 4." },
};
```

During the test of Figure 4, the browser sent no POST request: the rules stopped the submission before `fetch()`.

<div class="gallery">
<figure><a href="img/fig4-js-precheck.png"><img src="img/fig4-js-precheck.png" alt="JavaScript pre-check" loading="lazy"></a><figcaption>Figure 4: the JavaScript pre-check, same messages as the server, no request sent.</figcaption></figure>
<figure><a href="img/phone-375.png"><img class="narrow" src="img/phone-375.png" alt="Phone view" loading="lazy"></a><figcaption>Phone view (375 px, DevTools device toolbar).</figcaption></figure>
</div>

### B5 – Deployment on Render

| Setting | Value |
|---|---|
| Service | Web Service connected to the GitHub repository (`.venv/` excluded by `.gitignore`) |
| Build command | `pip install -r requirements.txt` |
| Start command | `gunicorn app:app` (no `--debug` in production) |
| Instance | Free |

## Bonus

| Bonus | Implementation |
|---|---|
| B+1 – Summary links | The summary box lists every message as `<a href="#gpa">`; each field has a matching `id`, so clicking "GPA" moves to the GPA field. |
| B+2 – JSON API | `POST /api/validate` returns `jsonify(errors)` with 400 or 200. When the JavaScript rules pass, `precheck.js` sends the form to this API with `fetch()`: on 400 it shows the server messages next to the fields; on 200 it calls `form.submit()`. |
| B+3 – Live check | The JavaScript rules also run on `input` events: the message appears while typing and disappears as soon as the value is valid. |

```python
@app.route("/api/validate", methods=["POST"])
def api_validate():
    errors, _ = validate_profile(request.form)
    return jsonify(errors), (400 if errors else 200)
```

## Test plan

| # | Input | Expected | Result |
|---|---|---|---|
| 1 | All fields valid | 200 + profile page with the "validated" badge | <span class="pass">Pass</span> |
| 2 | Bypass page → new route | 400 + 12 messages | <span class="pass">Pass</span> |
| 3 | Student ID 20231, lea@gmail.com, GPA 120 | 3 messages, other values kept | <span class="pass">Pass</span> |
| 4 | E-mail `LEA@USEK.EDU.LB` | Accepted, displayed in lower case | <span class="pass">Pass</span> |
| 5 | Birth date tomorrow / 2020-01-01 | "cannot be in the future" / "Age must be between 15 and 100." | <span class="pass">Pass</span> |
| 6 | Skills html + lock-picking | "Unknown value selected." | <span class="pass">Pass</span> |
| 7 | Meeting time 07:30 / 18:30 | Message; 08:00 and 18:00 accepted | <span class="pass">Pass</span> |
| 8 | Colour left empty (curl) | Accepted as `#336699` | <span class="pass">Pass</span> |

## Answers to the questions

<div class="qa"><h3>1. Why can HTML and JavaScript checks never protect the server?</h3><p>They run in the browser, which belongs to the user. Anyone can delete an attribute in DevTools, switch JavaScript off, or skip the form and send a request with <code>fetch()</code> or curl. The server receives only the data, not the checks, so it must validate everything itself. Browser checks are still useful for comfort: instant feedback, fewer useless requests and clearer messages for honest users.</p></div>
<div class="qa"><h3>2. Why does the server answer 400 and not 200 when the data is invalid? Who can use this code?</h3><p>400 Bad Request means "the server understood the request but the data sent is wrong"; a 200 would tell the client everything worked. Any program can read the status without parsing the page: in JavaScript, <code>response.ok</code> is false for 400, which <code>precheck.js</code> uses with <code>/api/validate</code>, and so do the Bypass page, curl, logs and monitoring tools.</p></div>
<div class="qa"><h3>3. Format check (regex) vs allow-list?</h3><p>A format check accepts any value with the right shape, e.g. <code>student_id</code> (9 digits) or <code>email</code> (…@usek.edu.lb). An allow-list accepts only a fixed set of known values, e.g. major, graduation or skills. For major an allow-list is safer: only the six planned values can ever be stored, and no regex could tell that "Hacking" is not a real major.</p></div>
<div class="qa"><h3>4. Why refill from cleaned and not as raw HTML? What would happen without escaping?</h3><p><code>cleaned</code> holds the normalised values (trimmed, lower-case e-mail, collapsed spaces, lists for checkboxes), so the form shows what the server will store. The values are written with <code>{{ }}</code>, which Jinja escapes. Without escaping, a name like <code>&lt;script&gt;…&lt;/script&gt;</code> or a value containing <code>"&gt;</code> would be inserted as real HTML and run in the browser (cross-site scripting).</p></div>
<div class="qa"><h3>5. What is the risk if the JavaScript and server rules differ? How to avoid writing them twice?</h3><p>If JavaScript is stricter, valid users are blocked in the browser; if it is looser, users see "OK" and then an error from the server, with different messages. To avoid duplication, keep the rules in one place on the server and let the browser ask it, as with <code>/api/validate</code> (bonus B+2), or describe the rules once in a shared file (e.g. a JSON schema) used by both sides.</p></div>

## AI use

Claude (Anthropic) was used for this lab, as permitted by the instructor. Claude wrote the code (validators, routes, templates, CSS and JavaScript) and ran the tests and the test plan; I reviewed the code, ran it and checked every requirement of the lab guide.
