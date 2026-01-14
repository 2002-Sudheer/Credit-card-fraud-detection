
// FAQ toggle
document.querySelectorAll('.faq-question').forEach(button => {
  button.addEventListener('click', () => {
    const answer = button.nextElementSibling;
    answer.style.display = answer.style.display === 'block' ? 'none' : 'block';
  });
});

// Scrollspy
const sections = document.querySelectorAll("main section");
const navLinks = document.querySelectorAll(".sidebar nav a");

window.addEventListener("scroll", () => {
  let current = "";
  sections.forEach(section => {
    const sectionTop = section.offsetTop - 150;
    if (scrollY >= sectionTop) {
      current = section.getAttribute("id");
    }
  });

  navLinks.forEach(link => {
    link.classList.remove("active");
    if (link.getAttribute("href") === "#" + current) {
      link.classList.add("active");
    }
  });
});

// Search filter
const searchInput = document.getElementById("searchInput");
const guideContent = document.getElementById("guideContent");

searchInput.addEventListener("input", () => {
  const value = searchInput.value.toLowerCase();
  const sections = guideContent.querySelectorAll("section");

  sections.forEach(section => {
    const text = section.textContent.toLowerCase();
    section.style.display = text.includes(value) ? "block" : "none";
  });
});
