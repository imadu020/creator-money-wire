// Creator Money Wire — YPP eligibility checker. Pure in-browser; nothing is stored or sent.
// Rules: YouTube Help answers 12843009 (Feb 2027 changes) + 13429240 (expanded YPP), checked 5 Dec 2026.
(function () {
  var form = document.getElementById("ypp-form");
  if (!form) return;
  function num(id) { var v = parseFloat(document.getElementById(id).value); return isNaN(v) || v < 0 ? 0 : v; }
  function fmt(n) { return Math.ceil(n).toLocaleString("en-US"); }
  function box(cls, heading, lines) {
    return '<div class="verdict ' + cls + '"><h3>' + heading + "</h3><p>" + lines.join("<br>") + "</p></div>";
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var partner = document.getElementById("ck-status").value === "partner";
    var subs = num("ck-subs"), hours = num("ck-hours"), shorts = num("ck-shorts"), uploads = num("ck-uploads");
    var out = [];

    // Current rules (until 31 Jan 2027): 1,000 subs + 4,000 hrs OR 10M Shorts views
    var adNow = subs >= 1000 && (hours >= 4000 || shorts >= 10000000);
    if (partner) {
      out.push(box("ok", "Today’s rules — you are already in",
        ["You already earn ad and Premium revenue, so today’s entry bar is behind you.",
         "Your live task is administrative: accept the updated YPP terms in YouTube Studio by 31 January 2027."]));
    } else if (adNow) {
      out.push(box("ok", "Today’s rules — you can apply now",
        ["You meet 1,000 subscribers plus " + (hours >= 4000 ? "4,000 watch hours" : "10 million Shorts views") + ".",
         "Applying earns a policy review — it is not a guarantee of acceptance."]));
    } else {
      var l = [];
      if (subs < 1000) l.push("Subscribers: " + fmt(1000 - subs) + " to go (need 1,000).");
      if (hours < 4000 && shorts < 10000000)
        l.push("Watch path: " + fmt(4000 - hours) + " more watch hours (need 4,000) — or Shorts path: " + fmt(10000000 - shorts) + " more Shorts views in 90 days (need 10,000,000). You need one path, not both.");
      out.push(box("no", "Today’s rules — not yet", l));
    }

    // 1 February 2027 rules
    if (partner) {
      var fl = [];
      fl.push("You keep your partner status — the doubled entry bar applies to new applicants only. No re-qualification.");
      if (shorts >= 10000000) fl.push("Shorts floor: met — " + fmt(shorts) + " qualified Shorts views in 90 days is at or above the 10,000,000 floor, so Shorts pool earnings continue while you hold it.");
      else fl.push("Shorts floor: NOT met — you need 10,000,000 qualified Shorts views in the last 90 days (" + fmt(10000000 - shorts) + " to go) for Shorts pool earnings in a given month. Long-form revenue is unaffected.");
      out.push(box(shorts >= 10000000 ? "ok" : "warn", "1 February 2027 rules — existing partner", fl));
    } else {
      var adFeb = subs >= 1000 && (hours >= 8000 || shorts >= 20000000);
      if (adFeb) {
        out.push(box("ok", "1 February 2027 rules — you would still qualify",
          ["You meet the doubled bar: 1,000 subscribers plus " + (hours >= 8000 ? "8,000 watch hours" : "20 million Shorts views") + "."]));
      } else {
        var l2 = [];
        if (subs < 1000) l2.push("Subscribers: " + fmt(1000 - subs) + " to go (need 1,000 — unchanged).");
        if (hours < 8000 && shorts < 20000000)
          l2.push("Watch path: " + fmt(8000 - hours) + " more watch hours (need 8,000) — or Shorts path: " + fmt(20000000 - shorts) + " more Shorts views in 90 days (need 20,000,000).");
        if (adNow) l2.push("You qualify under today’s bar but not February’s — applying in January 2027 is the difference.");
        out.push(box("no", "1 February 2027 rules — not yet", l2));
      }
    }

    // Expanded tier (fan funding / Shopping) — eligible countries only; Pakistan is NOT on the list
    var fan = subs >= 500 && uploads >= 3 && (hours >= 3000 || shorts >= 3000000);
    if (fan) {
      out.push(box("warn", "500-subscriber tier — numbers met, country decides",
        ["You meet 500 subscribers, 3 valid public uploads in 90 days, and " + (hours >= 3000 ? "3,000 watch hours" : "3 million Shorts views") + ".",
         "This tier (fan funding + Shopping, no ad revenue) exists only in countries on YouTube’s published list. Pakistan is not on it — a Pakistani channel cannot use this tier."]));
    } else {
      var l3 = ["For reference — fan funding + Shopping tier (eligible countries only; not available in Pakistan):"];
      if (subs < 500) l3.push("Subscribers: " + fmt(500 - subs) + " to go (need 500).");
      if (uploads < 3) l3.push("Uploads: " + fmt(3 - uploads) + " more valid public uploads in the last 90 days (need 3).");
      if (hours < 3000 && shorts < 3000000) l3.push("Plus 3,000 watch hours (" + fmt(3000 - hours) + " to go) or 3 million Shorts views in 90 days (" + fmt(3000000 - shorts) + " to go).");
      out.push(box("info", "500-subscriber tier — not met", l3));
    }

    document.getElementById("ck-results").innerHTML = out.join("");
  });
})();
