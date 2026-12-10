## What was built

A five-question quiz on the basics of Chapter 6, built from a JavaScript array of question objects. The page renders every question as radio buttons, then **Check my answers** shows the score, a message and a correction line for each question. Group work: Dia Maria Dekess, Elsa Bou Kheir and Angy Azzi.

{{PREVIEW}}

## Tasks

| Task | Function | What it does |
|---|---|---|
| 1 – The questions | `questions` array | 5 objects `{ question, choices, answer }`; two have `answer: 0`, as required |
| 2 – One question | `buildQuestionHTML(q, index)` | Template string plus a loop over `q.choices`; radios named `"q" + index` with the choice index as value |
| 3 – The whole quiz | `renderQuiz()` | Concatenates every question's HTML and shows it with `showInPage("quiz", html)` |
| 4 – The score | `calculateScore()` | Compares `getSelectedAnswer(i)` with `questions[i].answer` using `===` |
| 5 – The message | `getMessage(score)` | 5 → "Excellent!", 3–4 → "Good job…", 0–2 → "Review Chapter 6…" |
| 6 – Submit | `submitQuiz()` | Score, message, and one line per question: correct, incorrect (with both answers) or not answered |

```js
function buildQuestionHTML(q, index) {
  let html = "";
  html += `<div class="question">`;
  html += `<p class="question-text">${index + 1}. ${q.question}</p>`;
  for (let i = 0; i < q.choices.length; i++) {
    html += `<label class="choice"><input type="radio" name="q${index}" value="${i}"> ${q.choices[i]}</label>`;
  }
  html += `</div>`;
  return html;
}
```

`getSelectedAnswer(i)` returns `undefined` for an unanswered question, so `submitQuiz()` checks for that first, then compares with `===`. That way a missing answer is never counted as wrong, and the number `0` is never mistaken for "no answer".

<div class="callout note"><p>Only <code>lab05.js</code> was in the files, so the demo's HTML and CSS were rebuilt to match the IDs and classes the script uses. The JavaScript is the submitted file, unchanged apart from removing student ID numbers from the header comment.</p></div>

## Source files

{{SOURCES}}
