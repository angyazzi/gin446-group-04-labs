## What was built

A quiz whose questions are **not** written in the JavaScript: they are downloaded from `data/questions.json` and `data/quiz-info.json` with `fetch()`. Each question is checked before it is used, broken ones are skipped with a warning, network and JSON errors show a message with a **Retry** button, and the best score is kept in `localStorage`.

{{PREVIEW}}

<div class="callout"><p><code>questions.json</code> contains two broken entries on purpose (an empty question and an answer index out of range), so the yellow "2 question(s) skipped" warning is expected: it shows Task 2 and Task 3.2 working.</p></div>

## Tasks

| Task | Function | Key idea |
|---|---|---|
| 1 – Download one JSON file | `getJSON(url)` | `await fetch()`, throw if `!response.ok`, then `await response.json()` |
| 2 – Check one question | `validateQuestion(q)` | Throws `Error` for missing text or fewer than 2 choices, `RangeError` for a bad answer index |
| 3 – Load the quiz | `loadQuiz()` | Loader on, both files in parallel with `Promise.all`, invalid questions skipped, `try / catch / finally` |
| 4 – Show and check | `showQuestion()`, `checkAnswer(i)` | One button per choice, lock the choices, highlight the right one, feedback |
| 5 – Best score | `readBestScore()`, `saveBestScore()` | JSON in `localStorage`; a corrupted value is removed; scores compared as ratios |
| 6 – Result | `finishQuiz()` | Percentage, pass/fail against `passMark`, "New best score!" |

### Task 1 – `getJSON`

```js
async function getJSON(url) {
  const response = await fetch(url);                     // 1.1
  if (!response.ok) {                                    // 1.2
    throw new Error(`HTTP ${response.status} for ${url}`);
  }
  return await response.json();                          // 1.3
}
```

`fetch()` only rejects on a network failure. A 404 or 500 still resolves, which is why `response.ok` has to be checked by hand.

### Task 3 – Parallel requests and error handling

```js
const infoPromise = getJSON(INFO_URL);
const questionsPromise = getJSON(QUESTIONS_URL);
const [quizInfo, all] = await Promise.all([infoPromise, questionsPromise]);
```

Both requests start before either is awaited, so they run at the same time. The single `catch` handles every failure (network, HTTP status, invalid JSON, no valid question), and `finally` always hides the loader. `questions` is reset at the start, so **Retry** doesn't duplicate questions.

### Task 5 – Best score in `localStorage`

```js
function saveBestScore(score, total) {
  const best = readBestScore();
  if (best === null || score / total > best.score / best.total) {
    localStorage.setItem(BEST_KEY, JSON.stringify({
      score,
      total,
      date: new Date().toLocaleDateString()
    }));
    return true;
  }
  return false;
}
```

`localStorage` only stores strings, so the object goes through `JSON.stringify` and comes back with `JSON.parse` inside a `try`. Comparing ratios keeps quizzes of different lengths comparable.

<div class="callout note"><p>Only <code>quiz.js</code> was in the files, so the demo's <code>quiz.html</code>, <code>style.css</code> and the two JSON files were rebuilt to match the IDs and data format the script expects. <code>quiz.js</code> is the submitted file, unchanged.</p></div>

## Source files

{{SOURCES}}
