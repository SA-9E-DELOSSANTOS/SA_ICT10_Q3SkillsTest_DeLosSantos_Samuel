from pyscript import display, document
import re

def create_account(event):
    output = document.getElementById("output")
    output.innerHTML = ""

    username = document.getElementById("username").value.strip()
    email = document.getElementById("email").value.strip()
    password = document.getElementById("password").value
    confirm_password = document.getElementById("confirm_password").value

    # USERNAME VALIDATION
    if len(username) < 6:
        display("❌ Username must be at least 6 characters long.", target="output")
        return

    if not username.isalnum():
        display("❌ Username must contain only letters and numbers.", target="output")
        return

    # EMAIL VALIDATION
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if not re.match(email_pattern, email):
        display("❌ Please enter a valid email address.", target="output")
        return

    # PASSWORD VALIDATION
    if len(password) < 8:
        display("❌ Password must be at least 8 characters.", target="output")
        return

    if not re.search(r"[A-Z]", password):
        display("❌ Password must contain at least one uppercase letter.", target="output")
        return

    if not re.search(r"[0-9]", password):
        display("❌ Password must contain at least one number.", target="output")
        return

    if password != confirm_password:
        display("❌ Passwords do not match.", target="output")
        return

    display("✅ Account successfully created! Welcome aboard 🎉", target="output")


# OPTIONAL: Live password strength checker
def password_strength(event):
    password = document.getElementById("password").value
    strength_display = document.getElementById("password_strength")

    strength = 0

    if len(password) >= 8:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[!@#$%^&*]", password):
        strength += 1

    if strength <= 1:
        strength_display.innerText = "Weak Password"
        strength_display.style.color = "red"
    elif strength == 2:
        strength_display.innerText = "Moderate Password"
        strength_display.style.color = "orange"
    elif strength >= 3:
        strength_display.innerText = "Strong Password"
        strength_display.style.color = "green"


document.getElementById("password").addEventListener("input", password_strength)