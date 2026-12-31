/* Island Readers sponsor site. Static, no backend. */
(function () {
  "use strict";

  /* Placeholder inbox. Swap in Justine's real sponsor email before launch. */
  var SPONSOR_EMAIL = "sponsor-placeholder@example.com";

  /* ---------- 30-second commercial: play the video once a file is dropped in ---------- */
  var video = document.getElementById("commercial");
  var poster = document.getElementById("poster");
  var playBtn = document.getElementById("playBtn");
  var note = document.getElementById("videoNote");
  var videoReady = false;

  function markReady() {
    if (videoReady) return;
    videoReady = true;
    if (note) note.textContent = "Press play to watch the 30-second Island Readers commercial.";
  }
  if (video) {
    video.addEventListener("loadedmetadata", markReady);
    Array.prototype.forEach.call(video.querySelectorAll("source"), function (s) {
      s.addEventListener("error", function () {});
    });
    video.addEventListener("ended", function () {
      video.hidden = true;
      poster.hidden = false;
    });
  }
  if (playBtn) {
    playBtn.addEventListener("click", function () {
      if (videoReady) {
        poster.hidden = true;
        video.hidden = false;
        var p = video.play();
        if (p && p.catch) p.catch(function () {});
      } else if (note) {
        note.textContent = "The commercial video is coming soon. Drop island_readers_30s_framework.mp4 into assets/video/ and it will play here.";
      }
    });
  }

  /* ---------- Sponsor recognition tabs (all panels visible without JS) ---------- */
  var tabs = Array.prototype.slice.call(document.querySelectorAll(".tab"));
  var panels = tabs.map(function (t) { return document.getElementById(t.getAttribute("aria-controls")); });
  function selectTab(i, focus) {
    tabs.forEach(function (t, j) {
      var on = i === j;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (panels[j]) panels[j].hidden = !on;
    });
    if (focus) tabs[i].focus();
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { selectTab(i); });
    t.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); selectTab((i + 1) % tabs.length, true); }
      if (e.key === "ArrowLeft") { e.preventDefault(); selectTab((i - 1 + tabs.length) % tabs.length, true); }
    });
  });
  if (tabs.length) selectTab(0);

  /* ---------- Monthly / One-Time toggle ---------- */
  var tgs = Array.prototype.slice.call(document.querySelectorAll(".tg"));
  tgs.forEach(function (b) {
    b.addEventListener("click", function () {
      var mode = b.getAttribute("data-mode");
      tgs.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      document.querySelectorAll("[data-monthly]").forEach(function (el) {
        el.textContent = el.getAttribute("data-" + mode);
      });
    });
  });

  /* ---------- Path and tier buttons preselect the form ---------- */
  var intentSelect = document.getElementById("fIntent");
  var tierSelect = document.getElementById("fTier");
  function setSelect(select, want) {
    if (!select || !want) return;
    Array.prototype.forEach.call(select.options, function (o) {
      if (o.text === want) select.value = o.value;
    });
  }
  document.querySelectorAll("[data-intent]").forEach(function (a) {
    a.addEventListener("click", function () {
      setSelect(intentSelect, a.getAttribute("data-intent"));
    });
  });
  document.querySelectorAll("[data-tier]").forEach(function (a) {
    a.addEventListener("click", function () {
      var want = a.getAttribute("data-tier").replace(/&amp;/g, "&");
      setSelect(tierSelect, want);
      setSelect(intentSelect, "Sponsor a school or district");
    });
  });

  /* ---------- Inquiry form: opens a prefilled email and shows a summary ---------- */
  var form = document.getElementById("sponsorForm");
  var confirmBox = document.getElementById("confirm");
  var err = document.getElementById("formError");
  var mailLink = document.getElementById("cMail");
  if (mailLink) { mailLink.href = "mailto:" + SPONSOR_EMAIL; mailLink.textContent = SPONSOR_EMAIL; }

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = form.name.value.trim();
      var org = form.organization.value.trim();
      var email = form.email.value.trim();
      var intent = intentSelect ? intentSelect.value : "";
      var tier = tierSelect ? tierSelect.value : "";
      var msg = form.note.value.trim();
      var emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      if (!name || !emailOk) { err.hidden = false; return; }
      err.hidden = true;

      var lines = [
        "Island Readers inquiry",
        "",
        "Name: " + name,
        "Business or Organization: " + (org || "(not given)"),
        "Email: " + email,
        "I want to: " + intent,
        "Preferred Sponsor Option: " + tier,
        "Note: " + (msg || "(none)")
      ];
      var summary = lines.join("\n");
      document.getElementById("cSummary").textContent = summary;
      document.getElementById("cName").textContent = name.split(" ")[0];

      form.hidden = true;
      confirmBox.hidden = false;
      confirmBox.focus();

      var subject = (intent || "Inquiry") + ": " + (org || name);
      window.location.href = "mailto:" + SPONSOR_EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(summary);
    });
  }
  var copyBtn = document.getElementById("copyBtn");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var text = document.getElementById("cSummary").textContent;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { copyBtn.textContent = "Copied"; }, function () {});
      }
    });
  }
  var againBtn = document.getElementById("againBtn");
  if (againBtn) {
    againBtn.addEventListener("click", function () {
      confirmBox.hidden = true;
      form.hidden = false;
      form.reset();
      if (copyBtn) copyBtn.textContent = "Copy Summary";
    });
  }
})();
