# Problem 1
# Search the list and print whether "tiger" is found.
animals = ["cat", "dog", "tiger", "lion"]
if "tiger" in animals:
    print("tiger is found")


# Problem 2
# Count how many words have length greater than 5.
words = ["python", "cat", "elephant", "dog", "computer"]
count = 0
for word in words:
    if len(word) > 5:
        count += 1
print("Number of words with length greater than 5:", count)



# Problem 3
# Find and print the sum of all the numbers greater than 25 in the list.
numbers = [10, 32, 27, 8, 50]
total = 0
for n in numbers:
    if n > 25:
        total += n
print("Sum of numbers greater than 25:", total)


# Problem 4
# Find and print the biggest number in the list.
numbers = [12, 7, 33, 5]
biggest = numbers[0]
for n in numbers:
    if n > biggest:
        biggest = n
print("Biggest number in the list:", biggest)


# Problem 5
# Find and print the biggest number less than 100 in the list.
numbers = [104, 99, 86, 120, 101]
biggest_less_than_100 = 0
for n in numbers:
    if n < 100 and n > biggest_less_than_100:
        biggest_less_than_100 = n
print("Biggest number less than 100:", biggest_less_than_100)