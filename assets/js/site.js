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
    if (window.matchMedia("(min-width: 1201px)").matches) setOpen(false);
  });

  var scene = document.querySelector(".hero-anim");
  if (!scene) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var hero = scene.closest(".hero") || scene;
  function heroInView() {
    var rect = hero.getBoundingClientRect();
    var view = window.innerHeight || document.documentElement.clientHeight || 0;
    return rect.bottom > 0 && rect.top < view;
  }
  function syncScene() {
    var play = !reduce.matches && document.visibilityState !== "hidden" && heroInView();
    if (play) hero.classList.add("is-playing");
    else hero.classList.remove("is-playing");
  }
  syncScene();
  window.addEventListener("load", syncScene);
  window.addEventListener("pageshow", syncScene);
  document.addEventListener("visibilitychange", syncScene);
  if (reduce.addEventListener) reduce.addEventListener("change", syncScene);
  if ("IntersectionObserver" in window) {
    var watch = new IntersectionObserver(function (entries) {
      var visible = false;
      for (var i = 0; i < entries.length; i++) {
        if (entries[i].isIntersecting) visible = true;
      }
      if (!visible && !heroInView()) hero.classList.remove("is-playing");
      else syncScene();
    }, { threshold: 0 });
    watch.observe(hero);
  }
})();
