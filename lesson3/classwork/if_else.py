# if statements: runs only when the condition is true
age = int(input("How old are you?"))

if age >= 19:
    print("You can vote!")
    print("Congratualations!")

print("Vote check complete!")

# if/else: choose one of two paths
temp = int(input("What is the temperature?"))

if temp < 10:
    print("It's cold outside.")
else:
    print("No jacket needed.")

print("Weather check done.")

# if/elif/else: handle multiple s[ecific cases
score = int(input("What is your score?"))
if score >= 90:
    print("You got an A!")
elif score >= 80:
    print("You got a B!")
else:
    print("You need to study more.")

print("Grading complete.")