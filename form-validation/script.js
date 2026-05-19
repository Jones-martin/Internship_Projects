const form          = document.getElementById("signupForm");
const fullNameInput = document.getElementById("fullName");
const emailInput    = document.getElementById("email");
const phoneInput    = document.getElementById("phone");
const passwordInput = document.getElementById("password");
const confirmInput  = document.getElementById("confirmPassword");
const termsCheckbox = document.getElementById("terms");
const strengthBar   = document.getElementById("strengthBar");
const strengthText  = document.getElementById("strengthText");
const successBox    = document.getElementById("successBox");
const resetBtn      = document.getElementById("resetBtn");

function showError(inputEl, errorId, message) {
  const errorEl = document.getElementById(errorId);

  if (message) {
    inputEl.classList.add("invalid");
    inputEl.classList.remove("valid");
    errorEl.textContent = message;
    errorEl.classList.add("show");
  } else {
    inputEl.classList.add("valid");
    inputEl.classList.remove("invalid");
    errorEl.textContent = "";
    errorEl.classList.remove("show");
  }
}

function validateFullName() {
  const value = fullNameInput.value.trim();

  if (value === "") {
    showError(fullNameInput, "fullName-error", "Full name is required.");
    return false;
  } else if (value.length < 2) {
    showError(fullNameInput, "fullName-error", "Name must be at least 2 characters.");
    return false;
  } else if (!/^[a-zA-Z\s]+$/.test(value)) {
    showError(fullNameInput, "fullName-error", "Name can only contain letters and spaces.");
    return false;
  } else {
    showError(fullNameInput, "fullName-error", "");
    return true;
  }
}

function validateEmail() {
  const value = emailInput.value.trim();
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  if (value === "") {
    showError(emailInput, "email-error", "Email is required.");
    return false;
  } else if (!emailPattern.test(value)) {
    showError(emailInput, "email-error", "Enter a valid email (e.g. user@example.com).");
    return false;
  } else {
    showError(emailInput, "email-error", "");
    return true;
  }
}

function validatePhone() {
  const value = phoneInput.value.trim();
  const phonePattern = /^\+?[0-9]{7,15}$/;

  if (value === "") {
    showError(phoneInput, "phone-error", "Phone number is required.");
    return false;
  } else if (!phonePattern.test(value)) {
    showError(phoneInput, "phone-error", "Enter a valid phone number (digits only, 7–15 numbers).");
    return false;
  } else {
    showError(phoneInput, "phone-error", "");
    return true;
  }
}

function validatePassword() {
  const value = passwordInput.value;

  if (value === "") {
    showError(passwordInput, "password-error", "Password is required.");
    updateStrengthBar("");
    return false;
  } else if (value.length < 8) {
    showError(passwordInput, "password-error", "Password must be at least 8 characters.");
    updateStrengthBar(value);
    return false;
  } else if (!/[A-Z]/.test(value)) {
    showError(passwordInput, "password-error", "Include at least one uppercase letter (A–Z).");
    updateStrengthBar(value);
    return false;
  } else if (!/[0-9]/.test(value)) {
    showError(passwordInput, "password-error", "Include at least one number (0–9).");
    updateStrengthBar(value);
    return false;
  } else {
    showError(passwordInput, "password-error", "");
    updateStrengthBar(value);
    return true;
  }
}

function validateConfirm() {
  const value   = confirmInput.value;
  const pwValue = passwordInput.value;

  if (value === "") {
    showError(confirmInput, "confirm-error", "Please confirm your password.");
    return false;
  } else if (value !== pwValue) {
    showError(confirmInput, "confirm-error", "Passwords do not match.");
    return false;
  } else {
    showError(confirmInput, "confirm-error", "");
    return true;
  }
}

function validateTerms() {
  const errorEl = document.getElementById("terms-error");

  if (!termsCheckbox.checked) {
    errorEl.textContent = "You must agree to the Terms and Conditions.";
    errorEl.classList.add("show");
    return false;
  } else {
    errorEl.textContent = "";
    errorEl.classList.remove("show");
    return true;
  }
}

function updateStrengthBar(password) {
  strengthBar.className = "strength-bar";

  if (password.length === 0) {
    strengthBar.style.width = "0";
    strengthText.textContent = "";
    return;
  }

  let score = 0;
  if (password.length >= 8)          score++;
  if (/[A-Z]/.test(password))        score++;
  if (/[0-9]/.test(password))        score++;
  if (/[^a-zA-Z0-9]/.test(password)) score++;

  if (score <= 1) {
    strengthBar.classList.add("weak");
    strengthText.textContent = "Strength: Weak";
  } else if (score === 2 || score === 3) {
    strengthBar.classList.add("medium");
    strengthText.textContent = "Strength: Medium";
  } else {
    strengthBar.classList.add("strong");
    strengthText.textContent = "Strength: Strong";
  }
}

fullNameInput.addEventListener("blur", validateFullName);
emailInput.addEventListener("blur", validateEmail);
phoneInput.addEventListener("blur", validatePhone);
passwordInput.addEventListener("blur", validatePassword);
confirmInput.addEventListener("blur", validateConfirm);
termsCheckbox.addEventListener("change", validateTerms);

passwordInput.addEventListener("input", function () {
  updateStrengthBar(this.value);
  if (confirmInput.value !== "") {
    validateConfirm();
  }
});

form.addEventListener("submit", function (event) {
  event.preventDefault();

  const isNameValid     = validateFullName();
  const isEmailValid    = validateEmail();
  const isPhoneValid    = validatePhone();
  const isPasswordValid = validatePassword();
  const isConfirmValid  = validateConfirm();
  const isTermsValid    = validateTerms();

  if (isNameValid && isEmailValid && isPhoneValid && isPasswordValid && isConfirmValid && isTermsValid) {
    window.location.href = "../e-commerce.html";
  }
});

resetBtn.addEventListener("click", function () {
  form.reset();

  form.querySelectorAll("input").forEach(function (input) {
    input.classList.remove("valid", "invalid");
  });

  form.querySelectorAll(".error").forEach(function (err) {
    err.textContent = "";
    err.classList.remove("show");
  });

  strengthBar.className = "strength-bar";
  strengthBar.style.width = "0";
  strengthText.textContent = "";

  form.style.display = "block";
  successBox.style.display = "none";
});
