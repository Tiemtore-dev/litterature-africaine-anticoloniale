// Script pour les fonctionnalités interactives du site
document.addEventListener("DOMContentLoaded", function () {
  // Navigation fluide
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", function (e) {
      e.preventDefault();

      const targetId = this.getAttribute("href");
      if (targetId === "#") return;

      const targetElement = document.querySelector(targetId);
      if (targetElement) {
        window.scrollTo({
          top: targetElement.offsetTop - 80,
          behavior: "smooth",
        });
      }
    });
  });

  // Animation au défilement
  const observerOptions = {
    threshold: 0.1,
    rootMargin: "0px 0px -50px 0px",
  };

  const observer = new IntersectionObserver(function (entries) {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = "1";
        entry.target.style.transform = "translateY(0)";
      }
    });
  }, observerOptions);

  // Observer les cartes d'auteurs
  document.querySelectorAll(".author-card").forEach((card) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(20px)";
    card.style.transition = "opacity 0.6s ease, transform 0.6s ease";
    observer.observe(card);
  });

  // Observer les cartes de journaux
  document.querySelectorAll(".journal-card").forEach((card) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(20px)";
    card.style.transition = "opacity 0.6s ease, transform 0.6s ease";
    observer.observe(card);
  });

  // Observer les cartes d'œuvres
  document.querySelectorAll(".work-card").forEach((card) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(20px)";
    card.style.transition = "opacity 0.6s ease, transform 0.6s ease";
    observer.observe(card);
  });

  // Observer les cartes de citations
  document.querySelectorAll(".citation-card").forEach((card) => {
    card.style.opacity = "0";
    card.style.transform = "translateY(20px)";
    card.style.transition = "opacity 0.6s ease, transform 0.6s ease";
    observer.observe(card);
  });

  // Remplir le texte de survol des auteurs avec la bibliographie
  document.querySelectorAll(".author-card").forEach((card) => {
    const bibliography = card.getAttribute("data-bibliographie");
    const hoverText = card.querySelector(".hover-text");
    if (bibliography && hoverText) {
      hoverText.textContent = bibliography;
    }
  });

  // Fonctionnalité de recherche (à implémenter)
  const searchInput = document.querySelector(".search-input");
  if (searchInput) {
    searchInput.addEventListener("input", function (e) {
      const searchTerm = e.target.value.toLowerCase();
      // Implémenter la logique de recherche ici
    });
  }

  // Chargement dynamique du contenu
  function loadAuthorWorks(authorId) {
    // Implémenter le chargement des œuvres d'un auteur
    console.log(`Chargement des œuvres pour l'auteur: ${authorId}`);
  }

  // Exposer les fonctions globales
  window.loadAuthorWorks = loadAuthorWorks;
});
