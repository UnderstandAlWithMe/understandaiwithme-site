// Quote follow-up writer (/tools/quote-follow-up/, 19 Dec 2026).
// Fills tried wording (from our quote follow-up guide and the free fix desk) with the user's details.
// No AI call, no server: everything you type stays in this browser. The only thing sent anywhere is
// one anonymous "the button was pressed" count per page load (see functions/api/tool-use.js).
(function () {
  var form = document.getElementById("qf");
  if (!form) return;
  var out = document.getElementById("qf-out");
  var variant = 0;
  var counted = false;

  // ---------- helpers ----------
  var val = function (name) { return (form.elements[name] && form.elements[name].value || "").trim(); };
  var sentence = function (s) {
    s = s.trim().replace(/\s+/g, " ");
    if (!s) return "";
    s = s.charAt(0).toUpperCase() + s.slice(1);
    return /[.!?]$/.test(s) ? s : s + ".";
  };
  var money = function (s) {
    s = s.trim();
    if (!s) return "";
    if (/^[\d.,]+$/.test(s)) {
      var n = parseFloat(s.replace(/,/g, ""));
      if (!isFinite(n)) return s;
      return "£" + n.toLocaleString("en-GB", { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 });
    }
    return s;
  };
  var cap = function (s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; };
  var job = function (s) { return s.replace(/^(the|a|an|your)\s+/i, "").replace(/[.\s]+$/, ""); };
  var words = function (s) { return s.split(/\s+/).filter(Boolean).length; };

  // Pick the price out of a pasted quote: the amount on a "total" line, else the largest £ amount.
  var AMOUNT = /£\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d{1,2})?/g;
  var pickPrice = function (text) {
    var best = null;
    text.split(/\n/).forEach(function (line) {
      var m, nums = [];
      while ((m = AMOUNT.exec(line))) nums.push(parseFloat(m[1].replace(/,/g, "") + (m[2] || "")));
      if (!nums.length) return;
      var top = Math.max.apply(null, nums);
      var isTotal = /total|to pay|amount due|grand/i.test(line);
      if (isTotal && (!best || !best.total || top > best.n)) best = { n: top, total: true };
      else if (!best || (!best.total && top > best.n)) best = { n: top, total: false };
    });
    return best ? money(String(best.n)) : "";
  };

  var paste = form.elements.paste;
  var pasteNote = document.getElementById("qf-paste-note");
  if (paste) {
    paste.addEventListener("input", function () {
      var p = pickPrice(paste.value);
      if (p && !val("price")) { form.elements.price.value = p; }
      pasteNote.textContent = p ? "Found a total of " + p + ". Check it in the price box." : (paste.value.trim() ? "No £ amount found. Type the price in the box below (or leave it out)." : "");
    });
  }

  // ---------- wording ----------
  // Each message has two wordings per tone; "Another wording" swaps them.
  // d = { hi, name, job, price, add, sign, email, last }
  var T = {
    friendly: [
      [
        function (d) { return d.hi + " thanks for asking me to quote for the " + d.job + ". " + (d.price ? "It comes to " + d.price + ", all in. " : "Your quote is attached. ") + "If anything's unclear or you'd like something changed, just reply and I'll sort it."; },
        function (d) { return d.hi + " here's the quote for your " + d.job + " as promised" + (d.price ? ": " + d.price + " in total" : "") + ". Happy to talk it through or adjust anything, just reply here."; }
      ],
      [
        function (d) { return d.hi + " just checking the quote for the " + d.job + " came through OK. " + (d.add || "If you've got any questions, I'm happy to help.") + " No rush either way."; },
        function (d) { return d.hi + " did the " + d.job + " quote reach you OK? " + (d.add ? d.add + " " : "") + "Happy to answer any questions or tweak it to suit."; }
      ],
      [
        function (d) { return d.hi + " last note from me on the " + d.job + " quote. If it's on hold or you've gone elsewhere, no problem, a quick \"no thanks\" is fine. If you'd still like it done, reply and I'll get you booked in."; },
        function (d) { return d.hi + " I won't keep chasing about the " + d.job + ". If the timing's not right or you've found someone, that's fine, just let me know. If you'd like to go ahead, reply and we'll pick a date."; }
      ]
    ],
    direct: [
      [
        function (d) { return d.hi + " quote for the " + d.job + (d.price ? ": " + d.price + " all in" : " attached") + ". Any questions or changes, just reply."; },
        function (d) { return d.hi + " here's your " + d.job + " quote" + (d.price ? ", " + d.price + " in total" : "") + ". Reply if you want anything changed."; }
      ],
      [
        function (d) { return d.hi + " checking the " + d.job + " quote arrived OK. " + (d.add || "Any questions, just ask."); },
        function (d) { return d.hi + " did the " + d.job + " quote come through? " + (d.add ? d.add + " " : "") + "Happy to adjust it."; }
      ],
      [
        function (d) { return d.hi + " last message about the " + d.job + ". A \"no thanks\" is fine. If you want to go ahead, reply and I'll book you in."; },
        function (d) { return d.hi + " I'll close off the " + d.job + " quote unless I hear from you. Yes or no, either is fine, just let me know."; }
      ]
    ],
    formal: [
      [
        function (d) { return d.hi + " thank you for asking us to quote for the " + d.job + ". " + (d.price ? "The total comes to " + d.price + ". " : "Please find the quote attached. ") + "If you have any questions or would like anything changed, please reply and we will be glad to help."; },
        function (d) { return d.hi + " as promised, here is our quote for the " + d.job + (d.price ? ", " + d.price + " in total" : "") + ". We are happy to go through it with you or adjust it to suit."; }
      ],
      [
        function (d) { return d.hi + " I wanted to check that our quote for the " + d.job + " reached you. " + (d.add || "If you have any questions, please let us know.") + " There is no rush."; },
        function (d) { return d.hi + " a short note to confirm you received our quote for the " + d.job + ". " + (d.add ? d.add + " " : "") + "We are happy to answer any questions."; }
      ],
      [
        function (d) { return d.hi + " this is our last note about the " + d.job + " quote. If you have decided not to go ahead, that is no problem, and a short reply would be appreciated. If you would like to proceed, please reply and we will arrange a date."; },
        function (d) { return d.hi + " we will close the " + d.job + " quote shortly. If plans have changed, no problem at all. If you would still like the work done, simply reply and we will book it in."; }
      ]
    ]
  };
  var SUBJECTS = [
    function (d) { return "Your quote for the " + d.job; },
    function (d) { return "Re: your " + d.job + " quote"; },
    function (d) { return cap(d.job) + " quote: last note"; }
  ];

  var build = function () {
    var tone = val("tone") || "friendly";
    var email = val("channel") === "email";
    var name = val("name");
    var d = {
      job: job(val("job")) || "job",
      price: money(val("price")),
      add: sentence(val("add")),
      sign: val("sign")
    };
    var greet = tone === "formal" ? (email ? "Dear" : "Hello") : "Hi";
    d.hi = greet + " " + (name || "[name]") + ",";
    var last = form.elements.big.checked ? 10 : 7;
    var when = ["Send with the quote (today)", "Day 3: the check-in", "Day " + last + ": the last note"];
    var msgs = T[tone].map(function (pair, i) {
      var body = pair[variant % 2](d);
      var close = !d.sign ? "" : email
        ? "\n\n" + (tone === "formal" ? "Kind regards," : "Thanks,") + "\n" + d.sign
        : "\n" + (tone === "formal" ? "Kind regards, " : "") + d.sign;
      if (email) body = d.hi + "\n\n" + cap(body.slice(d.hi.length + 1));
      return { when: when[i], text: body + close, subject: email ? SUBJECTS[i](d) : "" };
    });
    return { msgs: msgs, email: email, last: last, job: d.job };
  };

  var render = function () {
    var r = build();
    var cards = out.querySelectorAll("[data-msg]");
    r.msgs.forEach(function (m, i) {
      var c = cards[i];
      c.querySelector("[data-when]").textContent = (i + 1) + ". " + m.when;
      var subj = c.querySelector("[data-subject]");
      subj.textContent = m.subject ? "Subject: " + m.subject : "";
      subj.hidden = !m.subject;
      var ta = c.querySelector("textarea");
      ta.value = m.text;
      fit(ta);
      c.setAttribute("data-subject-text", m.subject);
      updateCount(c);
      var open = c.querySelector("[data-open]");
      open.textContent = r.email ? "Open in email" : "Open in WhatsApp";
    });
    out.setAttribute("data-last", r.last);
    out.setAttribute("data-email", r.email ? "1" : "");
    out.querySelector("[data-o=lastday2]").textContent = r.last;
  };

  var fit = function (ta) {
    ta.style.height = "auto";
    if (ta.scrollHeight) ta.style.height = ta.scrollHeight + 4 + "px";
  };

  var updateCount = function (c) {
    c.querySelector("[data-count]").textContent = words(c.querySelector("textarea").value) + " words";
  };

  var countUse = function () {
    if (counted) return;
    counted = true;
    try {
      var body = JSON.stringify({ tool: "quote-follow-up" });
      if (navigator.sendBeacon) navigator.sendBeacon("/api/tool-use", new Blob([body], { type: "application/json" }));
      else fetch("/api/tool-use", { method: "POST", body: body, headers: { "Content-Type": "application/json" }, keepalive: true });
    } catch (e) { /* counting is optional */ }
  };

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (!val("job")) {
      form.elements.job.focus();
      document.getElementById("qf-job-err").hidden = false;
      return;
    }
    document.getElementById("qf-job-err").hidden = true;
    out.classList.remove("hidden");
    render();
    countUse();
    out.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  // Re-render live once results are showing, so changes show straight away.
  form.addEventListener("input", function (ev) {
    if (ev.target.name === "paste" || out.classList.contains("hidden") || !val("job")) return;
    if (ev.target.tagName === "TEXTAREA" && ev.target.closest("[data-msg]")) return;
    render();
  });
  form.addEventListener("change", function (ev) {
    if (out.classList.contains("hidden") || !val("job")) return;
    if (ev.target.closest && ev.target.closest("[data-msg]")) return;
    render();
  });

  document.getElementById("qf-again").addEventListener("click", function () {
    variant += 1;
    render();
  });

  out.addEventListener("input", function (ev) {
    var c = ev.target.closest("[data-msg]");
    if (c) { updateCount(c); fit(ev.target); }
  });
  window.addEventListener("resize", function () {
    if (!out.classList.contains("hidden")) out.querySelectorAll("[data-msg] textarea").forEach(fit);
  });

  out.addEventListener("click", function (ev) {
    var btn = ev.target.closest("button, a");
    if (!btn) return;
    var c = btn.closest("[data-msg]");
    if (btn.hasAttribute("data-copy") && c) {
      var text = c.querySelector("textarea").value;
      var done = function () { btn.textContent = "Copied"; setTimeout(function () { btn.textContent = "Copy"; }, 1600); };
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(c.querySelector("textarea")); done(); });
      else { fallbackCopy(c.querySelector("textarea")); done(); }
    }
    if (btn.hasAttribute("data-open") && c) {
      ev.preventDefault();
      var t = c.querySelector("textarea").value;
      var url = out.getAttribute("data-email")
        ? "mailto:?subject=" + encodeURIComponent(c.getAttribute("data-subject-text")) + "&body=" + encodeURIComponent(t)
        : "https://wa.me/?text=" + encodeURIComponent(t);
      window.open(url, "_blank", "noopener");
    }
    if (btn.id === "qf-ics") { ev.preventDefault(); downloadIcs(); }
  });

  var fallbackCopy = function (ta) {
    ta.focus();
    ta.select();
    try { document.execCommand("copy"); } catch (e) { /* user can copy by hand */ }
  };

  // Two all-day calendar reminders (day 3 and the last day), made in the browser.
  var downloadIcs = function () {
    var r = build();
    var cards = out.querySelectorAll("[data-msg] textarea");
    var start = new Date();
    var ymd = function (dt) { return dt.getFullYear() + String(dt.getMonth() + 1).padStart(2, "0") + String(dt.getDate()).padStart(2, "0"); };
    var esc = function (s) { return s.replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n"); };
    var stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+Z$/, "Z");
    var ev = function (offset, title, text, i) {
      var d1 = new Date(start.getFullYear(), start.getMonth(), start.getDate() + offset);
      var d2 = new Date(start.getFullYear(), start.getMonth(), start.getDate() + offset + 1);
      return [
        "BEGIN:VEVENT",
        "UID:qf-" + stamp + "-" + i + "@understandaiwithme.com",
        "DTSTAMP:" + stamp,
        "DTSTART;VALUE=DATE:" + ymd(d1),
        "DTEND;VALUE=DATE:" + ymd(d2),
        "SUMMARY:" + esc(title),
        "DESCRIPTION:" + esc("If they've replied, skip this. Otherwise send:\n\n" + text),
        "BEGIN:VALARM", "ACTION:DISPLAY", "TRIGGER:PT9H", "DESCRIPTION:" + esc(title), "END:VALARM",
        "END:VEVENT"
      ].join("\r\n");
    };
    var ics = [
      "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//UnderstandAIwithMe//Quote follow-up writer//EN", "CALSCALE:GREGORIAN",
      ev(3, "Day 3: check in on the " + r.job + " quote", cards[1].value, 1),
      ev(r.last, "Day " + r.last + ": last note on the " + r.job + " quote", cards[2].value, 2),
      "END:VCALENDAR"
    ].join("\r\n");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar;charset=utf-8" }));
    a.download = "quote-follow-up-reminders.ics";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
  };
})();
