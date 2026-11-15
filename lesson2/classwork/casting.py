num_str = "42"
num_int = int(num_str)
print(num_int + 1)

# Error:
# print(num_str + 1)

float_str = "3.14"
float_num = float(float_str)
print(float_num + 2.19)

# Error :
# print(float_str + 2.19)

int_num = 7
float_num = float(int_num)
print(float_num)

float_num2 = 9.99
int_num2 = int(float_num2) # Convert float to integer (dosen't round, truncates the decimal part)
print(int_num2)

num = 20
num_str2 = str(num)
print("This shirt cost $" + num_str2)

# Error:
# print("This shirt cost $" + num)