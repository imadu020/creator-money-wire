// Home: live countdown to the YPP terms deadline + client-side post search.
(function () {
  // Deadline: 31 January 2027, end of day (visitor's local time).
  var target = new Date(2027, 0, 31, 23, 59, 59);
  var dEl = document.getElementById("cd-days"), hEl = document.getElementById("cd-hours"),
      mEl = document.getElementById("cd-mins"), sEl = document.getElementById("cd-secs");
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function tick() {
    if (!dEl) return;
    var diff = target - new Date();
    if (diff <= 0) {
      dEl.textContent = "0"; hEl.textContent = "00"; mEl.textContent = "00"; sEl.textContent = "00";
      return;
    }
    var s = Math.floor(diff / 1000);
    dEl.textContent = Math.floor(s / 86400);
    hEl.textContent = pad(Math.floor(s % 86400 / 3600));
    mEl.textContent = pad(Math.floor(s % 3600 / 60));
    sEl.textContent = pad(s % 60);
  }
  tick();
  setInterval(tick, 1000);

  // Search: filter the rendered post cards, backed by the build-generated index.
  var input = document.getElementById("post-search");
  var grid = document.getElementById("post-grid");
  var empty = document.getElementById("search-empty");
  if (input && grid) {
    fetch("/posts-index.json").then(function (r) { return r.json(); }).then(function (idx) {
      window.POST_INDEX = idx; // build-generated JSON post index, available to the page
    }).catch(function () { /* cards still filter via their data-search text */ });
    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase(), shown = 0;
      Array.prototype.forEach.call(grid.children, function (card) {
        var hit = !q || (card.getAttribute("data-search") || "").indexOf(q) !== -1;
        card.style.display = hit ? "" : "none";
        if (hit) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
    });
  }
})();
