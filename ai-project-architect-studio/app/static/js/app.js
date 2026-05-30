document.querySelectorAll("form").forEach((form) => {
  form.addEventListener("submit", () => {
    const button = form.querySelector("button[type='submit']");
    if (!button) return;
    const loadingText = button.dataset.loadingText;
    if (loadingText) {
      button.textContent = loadingText;
    }
    button.disabled = true;
  });
});

