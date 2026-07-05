password =(input("Enter your password: "))
score = 0
# length Checker
if len(password) >= 8:
    score += 2
# Upper Case Checker
if password != password.lower():
    score += 2
# Number Checker
if(
    "0" in password
    or "1" in password
    or "2" in password
    or "3" in password
    or "4" in password
    or "5" in password
    or "6" in password
    or "7" in password
    or "8" in password
    or "9" in password
    
):
    score += 2
# Specail letter Checker 
if (
    "@" in password
    or "#" in password
    or "!" in password
    or "$" in password
    or "%" in password
    or "^" in password
    or "&" in password
    or "*" in password
):
    score += 2
# Final Score
    print(f"Password Score: {score}/8")