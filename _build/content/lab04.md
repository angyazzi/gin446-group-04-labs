## What was built

A page with a Flexbox navigation bar and a **CSS Grid** of six cards: 3 columns on desktop, 2 on tablet and 1 on mobile. The starter HTML was used unchanged; all the layout work is in `style.css`. AI (Claude) was used as a tutor and reviewer after the manual grid worked, and every interaction is recorded in [`AI_LOG.md`](AI_LOG.md).

{{PREVIEW}}

## Part 1 – Manual grid (no AI)

```css
nav {
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 10px;
  background: #2c5282;
  padding: 10px;
}

.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}
```

- **Grid container:** `<main class="cards">`, because it has `display: grid`.
- **Grid items:** the six `<section class="card">` elements, its direct children.
- `display: grid` turns the element into a grid, so its children are placed in rows and columns instead of stacking.
- `repeat(3, 1fr)` is shorthand for `1fr 1fr 1fr`: three columns, each getting one equal share of the free space.
- `gap: 20px` puts 20 px between every row and column, but not around the outside, so the cards need no margins.

## Part 2 – AI as tutor and reviewer

The CSS was pasted into Claude with the lab's review prompt, then the tutor prompt. The AI was asked to explain and review, not to rewrite.

Key point from the tutor answer: with `gap: 20px`, three columns of 33.33 % overflow, because 3 × 33.33 % + 2 × 20 px is wider than 100 %. With `1fr`, the gap is subtracted first and only the remaining space is shared, so it always fits.

| AI suggestion | Decision | Reason | Verification |
|---|---|---|---|
| `box-sizing: border-box` on all elements | ACCEPT | Without it, padding is added on top of the column width and can cause small overflows | DevTools: card width matches the column width exactly |
| `max-width` and `margin: 0 auto` on `.cards` | ACCEPT | At 1920 px the cards became very wide and hard to read | At 1440 and 1920 px the grid stays centred at 1200 px max |
| `repeat(auto-fit, minmax(250px, 1fr))` instead of fixed counts | MODIFY | The lab requires exactly 3 / 2 / 1 columns; auto-fit picks the count from the width and can give 4. Kept `repeat(n, 1fr)` with media queries; auto-fit only in the debugging fix | Compared both at 768 and 1440 px |
| Replace `gap` with margins on each card | REJECT | The lab requires `gap`; margins add space on the outer edges and double up between cards | Not applied |

## Part 3 – Responsive grid

```css
/* Tablet: 2 columns */
@media (max-width: 1024px) {
  .cards { grid-template-columns: repeat(2, 1fr); }
}
/* Mobile: 1 column */
@media (max-width: 600px) {
  .cards { grid-template-columns: 1fr; padding: 12px; }
  nav { flex-direction: column; align-items: center; }
}
```

AI review: the breakpoints were correct; it pointed out that the nav links could overflow at 375 px and suggested `flex-wrap: wrap`. Accepted, and the links were also stacked in a column on mobile.

| Width | Columns shown | Horizontal scroll |
|---|---|---|
| 1440 px (desktop) | 3 | None |
| 768 px (tablet) | 2 | None |
| 375 px (mobile) | 1 | None |

<div class="gallery">
<figure><a href="img/desktop-1440.png"><img src="img/desktop-1440.png" alt="Desktop, 3 columns" loading="lazy"></a><figcaption>Desktop, 1440 px: 3 columns</figcaption></figure>
<figure><a href="img/tablet-768.png"><img src="img/tablet-768.png" alt="Tablet, 2 columns" loading="lazy"></a><figcaption>Tablet, 768 px: 2 columns</figcaption></figure>
<figure><a href="img/mobile-375.png"><img class="narrow" src="img/mobile-375.png" alt="Mobile, 1 column" loading="lazy"></a><figcaption>Mobile, 375 px: 1 column</figcaption></figure>
</div>

## Questions

<div class="qa"><h3>1. What does 1fr mean?</h3><p><code>fr</code> means "fraction of the free space". After fixed sizes and gaps are taken out, the space left in the grid is split into shares, and <code>1fr</code> is one share. In <code>1fr 2fr</code> the second column gets twice as much as the first.</p></div>
<div class="qa"><h3>2. Why is Grid more suitable than Flexbox for the six-card area?</h3><p>The cards form rows and columns at the same time, a two-dimensional layout. Grid controls both directions, so every card in a column lines up and all columns stay equal. Flexbox works in one direction; a 3-column grid with it needs width calculations like <code>calc(33.33% - gap)</code>, and the last row can stretch unevenly.</p></div>
<div class="qa"><h3>3. What does repeat(3, 1fr) do?</h3><p>It is shorthand for <code>1fr 1fr 1fr</code>: three columns that share the available width equally.</p></div>
<div class="qa"><h3>4. What is the purpose of gap?</h3><p>It sets the space between rows and columns of the grid, only between items and never on the outer edges, so cards don't need margins that would double up or push the layout out of line.</p></div>
<div class="qa"><h3>5. Name one AI suggestion you rejected or modified and explain why.</h3><p>I modified the suggestion to use <code>repeat(auto-fit, minmax(250px, 1fr))</code>. It is responsive without media queries, but it decides the number of columns from the screen width, and the lab asks for exactly 3 / 2 / 1 columns; auto-fit can show 4 on a wide screen. I kept <code>repeat(n, 1fr)</code> with media queries.</p></div>

## Homework

### 9.1 Complete responsiveness

Checked at 1440, 1024, 768, 600 and 375 px. No horizontal scrolling at any width; the nav wraps and stacks on mobile, so every link stays tappable, and the cards keep readable text at every size.

### 9.2 AI debugging challenge

```css
.cards {
  display: grid;
  grid-template-columns: 300px 300px 300px;
  gap: 30px;
  width: 100%;
}
```

**Prediction (before AI):** the grid needs 3 × 300 + 2 × 30 = 960 px. A 375 px screen is much narrower, so the cards won't shrink and the page scrolls sideways; `width: 100%` doesn't help, because fixed px columns ignore the container's width. **Tested:** at 375 px the page became about 970 px wide.

<figure><a href="img/debug-overflow-375.png"><img src="img/debug-overflow-375.png" alt="Broken 300px columns overflowing at 375px" loading="lazy" style="max-width:320px"></a><figcaption>The broken 300 px columns overflowing at 375 px.</figcaption></figure>

The AI explained that fixed pixel tracks cannot shrink and offered two fixes: `repeat(3, 1fr)` with media queries, or `auto-fit` with `minmax`. Correction implemented:

```css
.cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 30px;
}
```

`auto-fit` fits as many columns as the width allows and stretches them to fill the row; `minmax(250px, 1fr)` keeps a column at least 250 px wide while letting it grow to one equal share. At 375 px only one column fits, so the cards stack; at 960 px and above three fit.

### 9.3 Flexbox or Grid? Engineering judgment

| Scenario | My first choice | AI recommendation | Final decision and reason |
|---|---|---|---|
| Navigation menu | Flexbox | Flexbox | Flexbox: links sit in one row (one dimension), and `flex-wrap` handles small screens |
| 12-card product gallery | Grid | Grid with auto-fit and minmax | Grid: rows and columns must line up (two dimensions); auto-fit gives 4 → 3 → 2 → 1 columns |
| Login form | Flexbox | Grid for label/input alignment, or a Flexbox column | Flexbox column: a simple form is fields stacked top to bottom. Grid is only worth it if labels sit beside inputs and must align |

### 9.4 AI bad-advice critique

```css
.card1 { margin-left: 10px; }
.card2 { margin-left: 320px; }
.card3 { margin-left: 630px; }
```

**My reasoning:** this only looks right at the one width it was measured for. On a narrow screen card 3 starts 630 px from the left and runs off-screen; on a wide screen the cards don't spread out. Every card is positioned by hand, so a seventh card or a width change means recalculating every number. The browser isn't doing the layout; the numbers are.

**AI review:** it agreed the approach is fragile ("hard-coded positioning") and recommended a grid container with `repeat(3, 1fr)` and `gap`, with media queries changing the column count. It added one point I hadn't considered: margins on block elements still stack the cards vertically, so they shift them sideways without putting them side by side.

## Source files

{{SOURCES}}
