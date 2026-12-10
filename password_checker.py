"""
Password Strength Checker (Basic)
Cyber Security Internship Project
Author: Shagufta Alam

Checks a password against simple rules, gives a score out of 100,
a rating (Weak / Medium / Strong) and tips to improve it.
"""

import math
import re
import string

# A small sample list of very common passwords.
COMMON_PASSWORDS = {
    "password", "123456", "12345678", "qwerty", "abc123", "111111",
    "letmein", "admin", "welcome", "iloveyou", "monkey", "dragon",
    "password1", "passw0rd", "123456789", "india123", "qwerty123",
}


def estimate_entropy(password):
    """Rough entropy in bits = length * log2(size of character pool)."""
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"\d", password):
        pool += 10
    if re.search(r"[^A-Za-z0-9]", password):
        pool += len(string.punctuation)
    if pool == 0:
        return 0.0
    return len(password) * math.log2(pool)


def check_password(password):
    """Return (score, rating, feedback_list)."""
    score = 0
    feedback = []

    # 1. Length (max 40 points)
    length = len(password)
    if length >= 16:
        score += 40
    elif length >= 12:
        score += 30
    elif length >= 8:
        score += 20
        feedback.append("Try 12 or more characters for better security.")
    else:
        score += 5
        feedback.append("Use at least 8 characters (12+ is better).")

    # 2. Character variety (4 x 10 = 40 points)
    checks = [
        (r"[a-z]", "Add lowercase letters (a-z)."),
        (r"[A-Z]", "Add uppercase letters (A-Z)."),
        (r"\d", "Add numbers (0-9)."),
        (r"[^A-Za-z0-9]", "Add special characters (! @ # $ % ...)."),
    ]
    for pattern, tip in checks:
        if re.search(pattern, password):
            score += 10
        else:
            feedback.append(tip)

    # 3. Penalties for bad patterns
    if password.lower() in COMMON_PASSWORDS:
        score = min(score, 10)
        feedback.append("This is a very common password. Never use it.")

    if re.search(r"(.)\1{2,}", password):
        score -= 10
        feedback.append("Avoid repeating the same character (e.g. 'aaa').")

    lowered = password.lower()
    sequences = ["abcd", "1234", "qwer", "asdf", "zxcv", "9876"]
    if any(seq in lowered for seq in sequences):
        score -= 10
        feedback.append("Avoid simple sequences like '1234' or 'qwerty'.")

    # 4. Entropy bonus (max 20 points)
    entropy = estimate_entropy(password)
    if entropy >= 80:
        score += 20
    elif entropy >= 60:
        score += 10

    score = max(0, min(score, 100))

    if score < 40:
        rating = "WEAK"
    elif score < 75:
        rating = "MEDIUM"
    else:
        rating = "STRONG"

    return score, rating, feedback


def main():
    print("=== Password Strength Checker ===")
    print("(Nothing is saved or sent anywhere.)\n")
    while True:
        password = input("Enter a password (or press Enter to quit): ")
        if password == "":
            print("Goodbye!")
            break

        score, rating, feedback = check_password(password)
        print(f"\nScore  : {score}/100")
        print(f"Rating : {rating}")
        print(f"Entropy: {estimate_entropy(password):.1f} bits")
        if feedback:
            print("Tips to improve:")
            for tip in feedback:
                print(f"  - {tip}")
        else:
            print("Great password! No improvements needed.")
        print()


if __name__ == "__main__":
    main()
