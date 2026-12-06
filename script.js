"use strict";

const themeButton = document.getElementById("theme-toggle");
let isDarkMode = false;

function toggleTheme() {
  if (isDarkMode) {
    document.body.classList.remove("dark-theme");
    themeButton.textContent = "Karanlık moda geç";
    themeButton.setAttribute("aria-pressed", "false");
  } else {
    document.body.classList.add("dark-theme");
    themeButton.textContent = "Aydınlık moda geç";
    themeButton.setAttribute("aria-pressed", "true");
  }

  isDarkMode = !isDarkMode;
}

themeButton.addEventListener("click", toggleTheme);
