/* Progressive enhancement. Navigation works without this file. */
document.addEventListener("DOMContentLoaded", () => {
  const nav = document.getElementById("primaryNavigation");
  if (!nav || !window.bootstrap) return;
  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      if (window.matchMedia("(max-width: 991.98px)").matches && nav.classList.contains("show")) {
        window.bootstrap.Collapse.getOrCreateInstance(nav).hide();
      }
    });
  });
});
