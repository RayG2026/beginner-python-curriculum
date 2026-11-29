import random

# Problem 1
# Create a list of 3 operating systems.
# Print the last one using len().
# Then reverse the list and print it.



# Problem 2
# Create a list of 4 school subjects.
# Print the second subject.
# Then sort them alphabetically and print the result.
subjects = ["Science", "Math", "History", "English"]
print(subjects[1])
subjects.sort()
print(subjects)
# Problem 3 
# Create a list of 5 error codes.
# Print how many there are.
# Then use a for loop to print each error code.
error_codes = [ 400, 401, 403, 404, 500]
print(f"Total error codes: {len(error_codes)}")
for code in error_codes:
    print(f"Error Code: {code}")
# Problem 4 
# Create a list of 2 programming languages.
# Print a random one.
# Then append another language and print the list.
import random
languages = ["Java", "Ruby"]
print(f"Random choice: {random.choice(languages)}")
languages.append("Go")
print(f"Updated list: {languages}")
# Problem 5
# Create a list of 6 passwords.
# Print the one in the middle using len().
# Then remove the first password in the list and print it.
passwords = ["wjsjofjiojdoiwjdoijwio", "hiehnjdneja", "heufhoqhufheq", "iweuqudiwqsjapc", "jdpqjfpi32cdc. ddqded"]
middle_index = len(passwords) // 2
print(f"Middle password: {passwords[middle_index]}")
passwords.pop(0)
print(f"Updated list: {passwords}")