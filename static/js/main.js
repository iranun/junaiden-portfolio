// Simple light/dark theme toggle na may saved preference.
(function () {
  const root = document.documentElement;
  const button = document.getElementById("themeToggle");
  const saved = localStorage.getItem("ja-theme");
  if (saved) root.setAttribute("data-theme", saved);

  function updateIcon() {
    if (button) button.textContent = root.getAttribute("data-theme") === "light" ? "☾" : "☀";
  }
  updateIcon();

  if (button) {
    button.addEventListener("click", function () {
      const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
      root.setAttribute("data-theme", next);
      localStorage.setItem("ja-theme", next);
      updateIcon();
    });
  }
})();
