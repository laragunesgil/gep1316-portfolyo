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
// İletişim formunu ve alanlarını bulur.

const contactForm = document.getElementById("contact-form");

if (contactForm) {

  const nameInput = document.getElementById("name");

  const emailInput = document.getElementById("email");

  const messageInput = document.getElementById("message");

  const formStatus = document.getElementById("form-status");

  // Durum mesajını ekran okuyuculara duyurur.

  formStatus.setAttribute("aria-live", "polite");

  contactForm.noValidate = true;

  // Form gönderimini durdurur ve alanları kontrol eder.

  contactForm.addEventListener("submit", (event) => {

    event.preventDefault();

    const name = nameInput.value.trim();

    const email = emailInput.value.trim();

    const message = messageInput.value.trim();

    if (!name || !email || !message) {

      formStatus.textContent =

        "Lütfen ad, e-posta ve mesaj alanlarını doldurun.";

      return;

    }

    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {

      formStatus.textContent = "Lütfen geçerli bir e-posta adresi yazın.";

      return;

    }

    // Form doğrulanır; mesaj gönderilmez.

    formStatus.textContent = "Form doğrulandı; mesaj gönderilmedi.";

  });

}
