## What was built

**CampusConnect**, a homepage for USEK student services: a semantic HTML page (header, nav, hero, service cards, details, team, footer) laid out entirely with **CSS Flexbox**. The base styles were supplied; the group implemented the eight layout TODOs in `styles.css`. Group 04: Dia Maria Dekess, Angy Azzi and Elsa Bou Kheir.

{{PREVIEW}}

## Layout tasks

| TODO | Area | Solution |
|---|---|---|
| 1 | Header | `display: flex; align-items: center; flex-wrap: wrap; gap: 1.5rem` |
| 2 | Push the nav right | `margin-left: auto` on the nav |
| 3 | Nav list | flex, wrapping, `gap: 1rem` |
| 4 | Hero | wrapping row; `.hero-copy { flex: 2 1 28rem }`, `.project-summary { flex: 1 1 16rem }`, `min-width: 0` on both |
| 5 | Cards container | wrapping flex, `gap: 1.25rem`, `align-items: stretch` |
| 6 | Each card | `flex: 1 1 16rem; min-width: 0`, nested flex column |
| 7 | Card buttons | `margin-top: auto; align-self: flex-start`, so every button sits at the bottom of its card |
| 8 | Footer | wrapping row, `justify-content: space-between` |

```css
/* TODO 6: Each card: flex:1 1 16rem; min-width:0; nested flex column. */
.card {
  flex: 1 1 16rem;
  min-width: 0;
  display: flex;
  flex-direction: column;
}
/* TODO 7: Pin card links with margin-top:auto; align-self:flex-start. */
.card .button {
  margin-top: auto;
  align-self: flex-start;
}
```

The fourth card has a deliberately long title and the second a longer description, to check that the cards still line up and every button stays at the bottom.

## Screenshots

<div class="gallery">
<figure><a href="img/desktop-1280px.png"><img src="img/desktop-1280px.png" alt="Desktop at 1280px" loading="lazy"></a><figcaption>Desktop, 1280 px</figcaption></figure>
<figure><a href="img/tablet-768px.png"><img src="img/tablet-768px.png" alt="Tablet at 768px" loading="lazy"></a><figcaption>Tablet, 768 px</figcaption></figure>
<figure><a href="img/mobile-375px.png"><img class="narrow" src="img/mobile-375px.png" alt="Mobile at 375px" loading="lazy"></a><figcaption>Mobile, 375 px</figcaption></figure>
<figure><a href="img/zoom-200pct.png"><img src="img/zoom-200pct.png" alt="Page zoomed to 200 percent" loading="lazy"></a><figcaption>Browser zoom at 200 %</figcaption></figure>
<figure><a href="img/keyboard-focus.png"><img src="img/keyboard-focus.png" alt="Keyboard focus outline" loading="lazy"></a><figcaption>Keyboard focus: visible outline on links</figcaption></figure>
</div>

## Challenge: removing properties

Two properties were removed one at a time to show what each one does.

<div class="gallery">
<figure><a href="img/challenge-no-flex-wrap.png"><img src="img/challenge-no-flex-wrap.png" alt="Layout without flex-wrap" loading="lazy"></a><figcaption>Without <code>flex-wrap</code>: the items can't move to a new line and get squeezed into one row.</figcaption></figure>
<figure><a href="img/challenge-no-auto-margin.png"><img src="img/challenge-no-auto-margin.png" alt="Layout without auto margin" loading="lazy"></a><figcaption>Without <code>margin-top: auto</code>: the buttons follow the text instead of lining up at the bottom of the cards.</figcaption></figure>
</div>

## Source files

{{SOURCES}}
