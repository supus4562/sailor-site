// Tiny helpers: mobile menu, gentle reveal on scroll, and the command search. No tracking, no external requests.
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

  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { seen.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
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
