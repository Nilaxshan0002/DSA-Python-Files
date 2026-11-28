age = 18

if age >= 18:
    print("Adult")



number = 7

if number % 2 == 0:
    print("Even")
else:
    print("Odd")



marks = 65

if marks >= 75:
    print("Distinction")
elif marks >= 50:
    print("Pass")
else:
    print("Fail")


username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login successful")
else:
    print("Access denied")


age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Allowed")
    else:
        print("ID required")
else:
    print("Underage")



number = 10
result = "Even" if number % 2 == 0 else "Odd"
print(result)
