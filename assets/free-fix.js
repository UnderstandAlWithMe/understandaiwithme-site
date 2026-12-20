// Free fix buttons (20 Dec 2026). Counts one anonymous "FIX email button pressed" per page load,
// tagged with where the visitor came from (?src= on the page URL, else the button's data-fix),
// and gives a "copy the address" fallback for phones whose browser can't open a mail app
// (Facebook and TikTok in-app browsers). Nothing the visitor types is read or sent.
(function () {
  var sent = false;
  var src = (function () {
    var m = /[?&]src=([a-z0-9-]{1,30})/i.exec(location.search);
    return m ? m[1].toLowerCase() : "";
  })();
  var count = function (where) {
    if (sent) return;
    sent = true;
    try {
      var body = JSON.stringify({ tool: "free-fix", src: src || where || "site" });
      if (navigator.sendBeacon) navigator.sendBeacon("/api/tool-use", new Blob([body], { type: "application/json" }));
      else fetch("/api/tool-use", { method: "POST", body: body, headers: { "Content-Type": "application/json" }, keepalive: true });
    } catch (e) { /* counting is optional */ }
  };
  document.querySelectorAll("[data-fix]").forEach(function (a) {
    a.addEventListener("click", function () { count(a.getAttribute("data-fix")); });
  });
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    b.hidden = false;
    b.addEventListener("click", function () {
      var text = b.getAttribute("data-copy");
      var ok = function () { b.textContent = "Copied: " + text; };
      count(b.getAttribute("data-where"));
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(ok, function () { b.textContent = text; });
      else b.textContent = text;
    });
  });
})();
