(function () {
  const cards = document.querySelectorAll(
    ".service-card, .trust-item, .principle-card, .journal-card, .value-card, .team-card",
  );
  const prefersReducedMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)",
  ).matches;

  if (!("IntersectionObserver" in window) || prefersReducedMotion) return;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 },
  );

  cards.forEach((card) => {
    card.classList.add("reveal-on-scroll");
    observer.observe(card);
  });
})();
