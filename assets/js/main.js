// Tiny helpers: mobile menu and copy-to-clipboard command chips. No tracking, no external requests.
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

  document.querySelectorAll("button.copy").forEach(function (el) {
    el.addEventListener("click", function () {
      var text = el.getAttribute("data-copy") || el.textContent;
      var done = function () {
        var old = el.textContent;
        el.classList.add("done");
        el.textContent = "copied";
        setTimeout(function () { el.classList.remove("done"); el.textContent = old; }, 1100);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () {});
      }
    });
  });

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
