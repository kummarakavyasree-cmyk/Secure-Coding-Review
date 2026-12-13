
# Sample program containing common security mistakes.
# This file is only for educational code-review practice.

password = "admin123"

user_input = input("Enter a value: ")

result = eval(user_input)

debug = True

print("Password:", password)
print("Result:", result)