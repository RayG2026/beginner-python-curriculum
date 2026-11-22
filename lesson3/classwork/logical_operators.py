age = int(input("How old are you?"))
has_ticket =input("Do you have a ticket? (yes/no)")

if age >= 13 and has_ticket == "yes":
    print("You can enter the PG-13 movie theater.")
else:
    print("You cannot enter the PG-13 movie theater.")

print("Movie theater check complete.")

has_pass = input("Do you have a bus pass? (yes/no)")
has_coins = input("Do you have coins: (yes/no)" )

if has_pass == "yes" or has_coins == "yes": # OR: at least on condition must be true
    print("You can ride the bus.")
else:
    print("You cannot ride the bus.")

print("Bus ride check complete.")

homework_done = input("Did you do your homework? (yes/no) ")

if not homework_done == "yes":
    print("Go finish your homework!")
else:
    print("Nice job! You'r all done.")
    
print("Homework check complete.")