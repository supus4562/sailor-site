// Tiny helpers: mobile menu, the solid header, the feature switcher and the command search. No tracking, no external requests.
(function () {
  var btn = document.querySelector(".menu-btn");
  var list = document.getElementById("nav-list");
  if (btn && list) {
    btn.addEventListener("click", function () {
      var open = list.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    list.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { list.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    });
  }

  // the header turns solid once you've scrolled off the sea (and is solid from the start on other pages)
  var head = document.querySelector("header.site");
  if (head) {
    var sea = document.querySelector(".voyage");
    var solid = function () { head.classList.toggle("solid", !sea || window.scrollY > 40); };
    solid();
    window.addEventListener("scroll", solid, { passive: true });
  }

  // "watch them work": pick a feature, the Discord window shows it
  var tabs = document.querySelectorAll(".features button");
  if (tabs.length) {
    var show = function (btn) {
      var key = btn.getAttribute("data-k");
      tabs.forEach(function (b) { b.setAttribute("aria-selected", b === btn ? "true" : "false"); b.tabIndex = b === btn ? 0 : -1; });
      document.querySelectorAll(".window .pane").forEach(function (p) { p.classList.toggle("on", p.getAttribute("data-k") === key); });
      var label = document.getElementById("win-channel");
      if (label) label.textContent = btn.getAttribute("data-ch");
    };
    tabs.forEach(function (b, i) {
      b.addEventListener("click", function () { show(b); });
      b.addEventListener("keydown", function (e) {
        var j = e.key === "ArrowDown" ? i + 1 : e.key === "ArrowUp" ? i - 1 : -1;
        if (j >= 0 && j < tabs.length) { e.preventDefault(); tabs[j].focus(); show(tabs[j]); }
      });
    });
  }

  var search = document.getElementById("cmd-search");
  if (search) {
    var filters = document.querySelectorAll(".filter");
    var bot = "all";
    var run = function () {
      var q = search.value.trim().toLowerCase();
      var any = false;
      document.querySelectorAll(".cat").forEach(function (cat) {
        var shown = 0;
        var botOk = bot === "all" || cat.getAttribute("data-bot") === bot;
        cat.querySelectorAll(".cmd").forEach(function (row) {
          var ok = botOk && (!q || row.getAttribute("data-s").indexOf(q) !== -1);
          row.style.display = ok ? "" : "none";
          if (ok) shown++;
        });
        cat.style.display = shown ? "" : "none";
        if (shown) any = true;
      });
      document.getElementById("cmd-empty").style.display = any ? "none" : "block";
    };
    search.addEventListener("input", run);
    filters.forEach(function (f) {
      f.addEventListener("click", function () {
        bot = f.getAttribute("data-f");
        filters.forEach(function (g) { g.setAttribute("aria-pressed", g === f ? "true" : "false"); });
        run();
      });
    });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
