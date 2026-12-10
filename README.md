# Password Strength Checker

A basic Python tool that checks how strong a password is. Built as a Cyber Security internship project.

## Features
- Checks length, uppercase, lowercase, numbers and special characters
- Detects common passwords and simple patterns (repeats, sequences like `1234`)
- Estimates password entropy in bits
- Gives a score out of 100, a rating (Weak / Medium / Strong) and tips to improve
- Works fully offline. Passwords are never saved or sent anywhere

## Requirements
- Python 3.x (no extra libraries needed)

## How to run
```
python password_checker.py
```

## Sample Output
```
Score  : 70/100
Rating : MEDIUM
Entropy: 65.5 bits
Tips to improve:
  - Try 12 or more characters for better security.
```

## How scoring works
| Check | Points |
|---|---|
| Length (8 / 12 / 16+ characters) | up to 40 |
| Character variety (lower, upper, digit, special) | up to 40 |
| Entropy bonus | up to 20 |
| Penalties (common password, repeats, sequences) | deductions |

Rating: below 40 is Weak, 40 to 74 is Medium, 75 and above is Strong.

## Future Improvements
- Load a bigger common-passwords list from a file
- Add a GUI using tkinter
- Check breached passwords using an API

## Author
Shagufta Alam
