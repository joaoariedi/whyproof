(function () {
  var email = window.WHYPROOF_CONTACT_EMAIL;
  if (email) {
    var subject = document.body.getAttribute("data-mail-subject") || "WhyProof pilot";
    var pilot = "mailto:" + email + "?subject=" + encodeURIComponent(subject);
    var plain = "mailto:" + email;
    document.querySelectorAll("[data-contact]").forEach(function (el) {
      el.href = el.getAttribute("data-contact") === "plain" ? plain : pilot;
    });
  }

  var toggle = document.querySelector(".nav-toggle");
  var bar = document.querySelector(".nav");
  var list = document.getElementById("site-nav");
  if (!toggle || !bar || !list) return;

  var label = toggle.querySelector(".sr-only");
  var closedLabel = toggle.getAttribute("data-label-closed") || "Menu";
  var openLabel = toggle.getAttribute("data-label-open") || "Close menu";

  function setOpen(open) {
    bar.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    if (label) label.textContent = open ? openLabel : closedLabel;
  }

  toggle.addEventListener("click", function () {
    setOpen(!bar.classList.contains("is-open"));
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") setOpen(false);
  });

  list.addEventListener("click", function (event) {
    if (event.target.closest("a")) setOpen(false);
  });

  window.addEventListener("resize", function () {
    if (window.matchMedia("(min-width: 1021px)").matches) setOpen(false);
  });
})();
