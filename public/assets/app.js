// Colour variants on a language page. Without this file the primary palette shows and
// every variant is still in DESIGN.md and tokens.css.
document.querySelectorAll(".vchip").forEach(function (chip) {
  chip.addEventListener("click", function () {
    var key = chip.getAttribute("data-set");
    document.querySelectorAll(".pair .sp").forEach(function (sp) { sp.setAttribute("data-pal", key); });
    document.querySelectorAll(".pal-block").forEach(function (b) { b.hidden = b.getAttribute("data-block") !== key; });
    document.querySelectorAll(".vchip").forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
  });
});
