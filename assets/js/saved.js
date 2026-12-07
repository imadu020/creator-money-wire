// Creator Money Wire — saved articles.
// Saves live in localStorage ONLY: device-only, no accounts, nothing is sent
// anywhere. Each entry stores slug + title + url + category.
(function () {
  var KEY = "cmw-saved-articles";

  function load() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || "[]");
      return Array.isArray(v) ? v : [];
    } catch (e) { return []; }
  }
  function store(list) {
    try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) { /* private mode etc. */ }
  }
  function isSaved(list, slug) {
    return list.some(function (x) { return x && x.slug === slug; });
  }
  function paint(btn, saved) {
    btn.classList.toggle("is-saved", saved);
    btn.setAttribute("aria-pressed", saved ? "true" : "false");
    btn.textContent = saved ? "Saved ✓" : "Save";
  }
  function paintAll() {
    var list = load();
    document.querySelectorAll("[data-save-slug]").forEach(function (btn) {
      paint(btn, isSaved(list, btn.getAttribute("data-save-slug")));
    });
  }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  // Renders the /saved/ page list from localStorage (no-op on other pages).
  function renderSavedPage() {
    var wrap = document.getElementById("saved-list");
    if (!wrap) return;
    var list = load();
    if (!list.length) {
      wrap.innerHTML = '<p class="muted">You haven\u2019t saved anything yet \u2014 tap Save on any post and it will wait for you here, on this device.</p>';
      return;
    }
    wrap.innerHTML = list.map(function (x) {
      return '<div class="post-card"><a class="post-link" href="' + esc(x.url) + '">'
        + '<span class="post-cat">' + esc(x.category) + '</span>'
        + '<span class="post-title">' + esc(x.title) + '</span></a>'
        + '<button type="button" class="save-btn is-saved" data-save-slug="' + esc(x.slug) + '" '
        + 'data-save-title="' + esc(x.title) + '" data-save-url="' + esc(x.url) + '" '
        + 'data-save-category="' + esc(x.category) + '" aria-pressed="true">Saved \u2713</button></div>';
    }).join("");
  }

  // One delegated handler covers card buttons, article-page buttons and the
  // buttons rendered on /saved/ itself.
  document.addEventListener("click", function (ev) {
    var btn = ev.target && ev.target.closest ? ev.target.closest("[data-save-slug]") : null;
    if (!btn) return;
    ev.preventDefault();
    ev.stopPropagation();
    var slug = btn.getAttribute("data-save-slug");
    var list = load();
    if (isSaved(list, slug)) {
      list = list.filter(function (x) { return x.slug !== slug; });
    } else {
      list.push({
        slug: slug,
        title: btn.getAttribute("data-save-title") || slug,
        url: btn.getAttribute("data-save-url") || ("/posts/" + slug + "/"),
        category: btn.getAttribute("data-save-category") || ""
      });
    }
    store(list);
    renderSavedPage();
    paintAll();
  });

  function init() { renderSavedPage(); paintAll(); }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else { init(); }
})();
