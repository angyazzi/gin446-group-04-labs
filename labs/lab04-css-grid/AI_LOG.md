# AI Development Log

## Interaction 1

Task:
Understand my manual CSS Grid code for the six cards (display: grid, repeat(), fr, gap) before making it responsive.

AI tool:
Claude (Anthropic).

My prompt:
"I am new to CSS Grid. Explain my CSS code line by line, especially display: grid, grid-template-columns, repeat(), fr, and gap. Do not rewrite my code. After the explanation, ask me three short questions to check whether I understand it."

AI recommendation:
It explained that .cards is the grid container and each .card is a grid item, that repeat(3, 1fr) means 1fr 1fr 1fr, and that gap only adds space between tracks. It recommended adding box-sizing: border-box and a max-width with margin: 0 auto on .cards.

My decision:
ACCEPT (box-sizing and max-width).

Why:
Without border-box, padding is added on top of the column width and can cause small overflows. Without max-width, the cards stretched too wide on large monitors and lines of text became hard to read.

Verification:
Inspected a card in Chrome DevTools: its width now matches the grid column exactly. Tested at 1440px and 1920px: the grid stays centred at 1200px.

What I learned:
fr shares the space that is left after gaps are removed, which is why it never overflows the way 33.33% columns do with a gap. The grid container controls the layout; the items don't need margins or widths of their own.

## Interaction 2

Task:
Fix the debugging-challenge CSS (grid-template-columns: 300px 300px 300px; gap: 30px) that overflows on a 375px screen.

AI tool:
Claude (Anthropic).

My prompt:
"Why does this CSS Grid cause horizontal overflow on a 375px screen? Give me possible corrections, but explain each one. Don't rewrite my whole stylesheet."

AI recommendation:
Fixed pixel tracks cannot shrink: 3 x 300px + 2 x 30px = 960px, wider than the screen. Fix 1: repeat(3, 1fr) plus media queries. Fix 2: repeat(auto-fit, minmax(250px, 1fr)).

My decision:
MODIFY

Why:
For the debugging challenge I used auto-fit with minmax(250px, 1fr), because it removes the overflow at any width without media queries. For my main page I kept repeat(3, 1fr) with media queries, because the lab requires exactly 3 / 2 / 1 columns and auto-fit can show 4 columns on wide screens.

Verification:
In DevTools at 375px the broken version made the page about 970px wide. After the fix the page width equals the screen width (375px) and the cards stack in one column. At 1440px three columns show.

What I learned:
auto-fit creates as many columns as fit, minmax(250px, 1fr) stops a column from getting narrower than 250px while letting it grow, and fr shares what is left. A layout that "works" on my laptop can still break on a phone if it uses fixed pixel widths.

## Interaction 3

Task:
Review my responsive media queries for the 3 / 2 / 1 column requirement.

AI tool:
Claude (Anthropic).

My prompt:
"Review my responsive CSS Grid. The requirement is 3 columns on desktop, 2 on tablet, and 1 on mobile. Identify problems and explain them. Do not provide a complete replacement stylesheet."

AI recommendation:
The breakpoints (1024px and 600px) were correct. The nav links could overflow at 375px; add flex-wrap: wrap to the nav.

My decision:
ACCEPT, and I also stacked the nav links in a column under 600px.

Why:
Four links with padding are close to 375px wide, so one long link name would push the page sideways.

Verification:
Tested at 1440px, 768px and 375px: 3, 2 and 1 columns, no horizontal scroll, all nav links visible.

What I learned:
Responsive work is not only about the main grid; small parts like the navigation can also cause overflow. Testing at real widths in DevTools catches this quickly.
