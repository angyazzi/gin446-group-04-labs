// Live preview: switch the embedded page between desktop, tablet and phone widths.
document.querySelectorAll(".preview").forEach((preview) => {
  const frame = preview.querySelector("iframe");
  const buttons = preview.querySelectorAll(".sizes button");
  buttons.forEach((btn) => {
    btn.addEventListener("click", () => {
      buttons.forEach((b) => b.setAttribute("aria-pressed", "false"));
      btn.setAttribute("aria-pressed", "true");
      frame.style.width = btn.dataset.width === "100%" ? "100%" : btn.dataset.width + "px";
    });
  });
});
