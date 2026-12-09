/* Creator Money Wire — ad loader. Adsterra wired 5 Dec 2026 (site 6255163).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows.
   Per-placement invoke keys wired 9 Dec 2026 (Adsterra harvest): Native 32674822 · Smartlink 32674823 · 300x250 32674824 · 728x90 32674825. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'2d21cc777c4625ea995a83382729f04e','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/2d21cc777c4625ea995a83382729f04e/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'45206a11081885959ae7447b03fe4da5','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/45206a11081885959ae7447b03fe4da5/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/224d4fe0869e04e21bac511aa409a714/invoke.js\"></script><div id=\"container-224d4fe0869e04e21bac511aa409a714\"></div>",
    "in-content": "<script>atOptions={'key':'45206a11081885959ae7447b03fe4da5','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/45206a11081885959ae7447b03fe4da5/invoke.js\"></script>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
